import json
import math
import random
from collections import defaultdict
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
from plotly.graph_objs import Figure

from surveyhero.chart import make_chart
from surveyhero.parser import parse_surveyhero_summary, parse_surveyhero_answers
from surveyhero.render import render_report_to_pdf
from surveyhero.report import ChartReport
from surveyhero.utils import is_nan

ROOT_DIR = Path(__file__).absolute().parent.parent.parent.parent


def analyze(including_secret_data: bool) -> ChartReport:
    summary_2025 = parse_surveyhero_summary(Path(ROOT_DIR / "data/2025/contributor/summary.csv"),
                                            year=2025)
    db_2025 = parse_surveyhero_answers(Path(ROOT_DIR / "data/2025/contributor/responses.csv"),
                                       year=2025, summary=summary_2025)

    summary = parse_surveyhero_summary(Path(ROOT_DIR / "data/2026/member/summary.csv"),
                                       year=2026)
    db = parse_surveyhero_answers(
        Path(ROOT_DIR / "data/2026/member/responses.csv"), year=2026, summary=summary)

    # money_columns = ["4-5 days per week (full-time)", "2-3 days per week (part-time)",
    #                  "1 day per week or less"]
    username_name = "What is your GitHub username?"

    # def fixup_reward(username: str, fixup: Callable[[int], int]):
    #     df = db.df
    #     row_index = df[df[username_name] == username].index[0]
    #     for col in money_columns:
    #         value = df.at[row_index, col]
    #         if value != "never" and not is_nan(value):
    #             print(f"Changing {value} to {fixup(value)}")
    #             df.at[row_index, col] = fixup(value)
    #
    # try:
    #     with open("usernames_yearly_to_monthly.csv", "r") as f:
    #         for row in f:
    #             username = row.strip()
    #             fixup_reward(username, lambda v: int(v) / 12)
    # except FileNotFoundError:
    #     pass

    open1 = db.open_answers_raw(
        "Do you have any other comments regarding Rust Project contributor funding and its sustainability?")
    with open("final-open-answers.txt", "w") as f:
        for answer in open1:
            f.write(f"{answer}\n---\n\n")

    open2 = db.open_answers_raw(
        "Do you have any thoughts on how the Rust Foundation Maintainers Fund has been operating so far?")
    with open("rfmf-open-answers.txt", "w") as f:
        for answer in open2:
            f.write(f"{answer}\n---\n\n")

    continent_to_country = {}

    try:
        with open("continent_to_country.json", "r") as f:
            continent_to_country = json.load(f)
    except FileNotFoundError:
        pass

    def get_continent(country: str) -> str:
        if isinstance(country, float) and math.isnan(country):
            return np.nan

        country = [c.strip() for c in country.split(",")][-1]
        if country in ["Europe"]:
            return country

        if country.islower():
            country = country[0].upper() + country[1:]

        # Country == continent
        if country in continent_to_country:
            return country
        for (continent, countries) in continent_to_country.items():
            if country in countries:
                return continent
        raise Exception(f"Continent not found for `{country}`")

    location = db.df["Where are you located?"]
    db.df["continent"] = location.apply(get_continent)
    db.df = db.df.rename(columns={
        "I am not studying, and I am unemployed or without a job": "Unemployed"
    })

    # Start of analysis
    report = ChartReport()

    contrib_reason_name = "Why did you start contributing to the Rust Project?"
    report.add_bar_chart("why-did-you-start-contributing",
                         db.q_simple_multi(contrib_reason_name),
                         xaxis_tickangle=45)

    contrib_start_name = "When did you start contributing to the Rust Project?"
    report.add_bar_chart("when-did-you-start-contributing",
                         db.q_simple_single(contrib_start_name),
                         sort_by_pct=False,
                         xaxis_tickangle=45)

    are_you_funded_name = "Are you funded for your Rust Project contributions?"
    are_you_funded_q = db.q_simple_single(are_you_funded_name)
    report.add_bar_chart("are-you-funded", are_you_funded_q,
                         sort_by_pct=False,
                         xaxis_tickangle=45)

    are_you_funded_comparison_q = are_you_funded_q.with_title(
        lambda t: f"{t}\n(comparison with 2025)")
    are_you_funded_comparison_q = are_you_funded_comparison_q.combine_answers({
        "Yes, I am currently funded for (at least some of) my contributions": [
            "Yes, significant funding (e.g. it is my job)",
            "Yes, partial funding (e.g. it covers at least some expenses)",
            "Yes, symbolical funding (e.g. it buys me a cup of coffee)"
        ]
    })
    report.add_bar_chart("are-you-funded-comparison", are_you_funded_comparison_q,
                         db_2025.q_simple_single(are_you_funded_name),
                         sort_by_pct=False,
                         xaxis_tickangle=45)

    contribution_start_df = db.df[contrib_start_name]

    def map_nan(value, func):
        if is_nan(value):
            return value
        return func(value)

    def iterate_teams(answer: str) -> Iterable[str]:
        if not is_nan(answer):
            for answer in answer.split(","):
                answer = answer.strip().lower()
                if answer.startswith("t-"):
                    answer = answer[2:]
                yield answer.replace(" ", "-")

    are_you_funded_df = db.df[are_you_funded_name].apply(
        lambda v: map_nan(v, lambda v: "yes" if v.startswith("Yes") else "no"))
    were_you_ever_funded_df = db.df[are_you_funded_name].apply(
        lambda v: map_nan(v, lambda
            v: "no" if v == "No, I never received any funding for them" else "yes"))

    def normalize_contribution_start(start: str) -> str:
        return start[len("During "):] if isinstance(start, str) and start.startswith(
            "During ") else start

    funded_df = defaultdict(list)
    for (funded, ever_funded, start) in zip(are_you_funded_df,
                                            were_you_ever_funded_df,
                                            contribution_start_df):
        funded_df["funded"].append(funded)
        funded_df["ever-funded"].append(ever_funded)
        funded_df["start"].append(normalize_contribution_start(start))
    funded_df = pd.DataFrame(funded_df).dropna(subset=["start"])

    def update_facet_title(annotation):
        original = annotation.text
        new_text = original.split("=")[-1]
        annotation.update(text=new_text)

    def shorten_annotations(fig: Figure) -> Figure:
        fig.for_each_annotation(update_facet_title)
        return fig

    category_order_start_contributing = [
        "2018 or before",
        "2019 or 2020",
        "2021 or 2022",
        "2023 or 2024",
        "2025",
        "2026"
    ]

    def draw_funded_per_start_contributing() -> Figure:
        df = funded_df[["funded", "start"]]
        return shorten_annotations(
            make_chart(are_you_funded_q.with_title(
                lambda t: f"{t}\n(per year when you started contributing)"), df,
                x="funded",
                kind="bar",
                facet_col="start",
                category_orders=dict(start=category_order_start_contributing)))

    report.add_custom_chart("are-you-funded-per-start-of-contribution",
                            draw_funded_per_start_contributing)

    def were_you_ever_funded() -> Figure:
        df = funded_df[["ever-funded", "start"]]
        label = "Were you ever funded?"
        df = df.rename(columns={
            "ever-funded": label
        })

        fig = shorten_annotations(
            make_chart(
                are_you_funded_q.with_title(
                    lambda t: "People who were never funded (per start of contributions)"),
                df,
                x=label,
                kind="bar",
                facet_col="start",
                category_orders=dict(
                    start=category_order_start_contributing)))
        fig.update_xaxes(title_text="")
        fig.update_layout(margin_b=70)
        fig.add_annotation(
            text="Were you ever funded?",
            x=0.5, xref="paper", xanchor="center",
            y=0, yref="paper", yanchor="top",
            yshift=-40,
            font_size=16,
            showarrow=False
        )
        return fig

    report.add_custom_chart("were-you-ever-funded-per-start-of-contribution",
                            were_you_ever_funded)

    funded_per_team_df = defaultdict(list)
    for (funded, teams, start) in zip(are_you_funded_df,
                                      db.df["What Rust teams are you a part of?"],
                                      contribution_start_df):
        for team in iterate_teams(teams):
            funded_per_team_df["funded"].append(funded)
            funded_per_team_df["team"].append(team)
            funded_per_team_df["start"].append(normalize_contribution_start(start))
    funded_per_team_df = pd.DataFrame(funded_per_team_df)

    def draw_funded_per_team() -> Figure:
        df = funded_per_team_df[
            funded_per_team_df["team"].isin(
                ("compiler", "libs", "leadership council", "cargo", "rustup",
                 "clippy", "infra", "libs-contributors", "rustdoc",
                 "crates.io"))]
        df = df[["funded", "team"]]
        fig = make_chart(are_you_funded_q, df,
                         x="funded",
                         kind="bar",
                         facet_col="team")

        fig.for_each_annotation(update_facet_title)
        return fig

    report.add_custom_chart("are-you-funded-per-team", draw_funded_per_team)

    why_not_funded_name = "Why are you not funded anymore?"
    report.add_bar_chart("why-are-you-not-funded-anymore",
                         db.q_simple_multi(why_not_funded_name),
                         xaxis_tickangle=45)
    # report.add_wordcloud("why-are-you-not-funded-anymore-wordcloud",
    #                      db.open_answers(why_not_funded_name))

    how_much_time_name = "How much time do you spend contributing to the Rust Project monthly?"
    df_2025 = pd.DataFrame({
        "Hours per month": db_2025.df[how_much_time_name],
        "year": 2025
    }).dropna()
    df_2026 = pd.DataFrame({
        "Hours per month": db.df[how_much_time_name],
        "year": 2026
    }).dropna()
    how_much_time_df = pd.concat((df_2025, df_2026))
    how_much_time_df["Hours per month"] = how_much_time_df["Hours per month"].apply(
        lambda v: v if v < 500 else 160)

    time_q = (
        db.q_simple_single(how_much_time_name)
        .integer_answers()
    )

    report.add_custom_chart("how-much-time-do-you-spend-contributing",
                            lambda: make_chart(time_q, how_much_time_df, y="Hours per month",
                                               kind="box", color="year", points="all"))

    how_much_time_df_2026 = how_much_time_df[how_much_time_df["year"] == 2026]
    report.add_custom_chart("how-much-time-do-you-spend-contributing-cdf",
                            lambda: make_chart(time_q, how_much_time_df_2026, x="Hours per month",
                                               kind="cdf"))

    funded_ratio_name = "How much of your time spent on Rust Project contributions is funded?"
    funded_ratio_df = pd.concat((
        pd.DataFrame({
            "ratio": db.df[funded_ratio_name],
            "year": 2026
        }),
        pd.DataFrame({
            "ratio": db_2025.df[funded_ratio_name],
            "year": 2025
        })
    ))

    funded_ratio_df["ratio"] = funded_ratio_df["ratio"].apply(
        lambda v: map_nan(v, lambda v: min(v, 100)))
    funded_ratio_df = pd.DataFrame({
        "% of contributions funded": funded_ratio_df["ratio"],
        "year": funded_ratio_df["year"]
    }).dropna()
    funded_ratio_q = (
        db.q_simple_single(funded_ratio_name)
        .integer_answers()
        .map_answers(lambda c: int((int(c) / 160) * 100) if int(c) > 100 else c)
    )
    report.add_custom_chart("how-much-time-is-funded",
                            lambda: make_chart(funded_ratio_q,
                                               funded_ratio_df,
                                               kind="histogram",
                                               x="% of contributions funded",
                                               facet_col="year",
                                               category_orders={"year": [2025, 2026]}))
    report.add_custom_chart("how-much-time-is-funded-cdf",
                            lambda: make_chart(funded_ratio_q,
                                               funded_ratio_df[funded_ratio_df["year"] == 2026],
                                               x="% of contributions funded",
                                               kind="cdf"))

    funded_name = "How are you funded for your Rust Project contributions?"
    report.add_bar_chart(
        "how-are-you-funded",
        db.q_simple_multi(funded_name),
        db_2025.q_simple_multi(funded_name),
        xaxis_tickangle=45,
        bar_label_vertical=True,
    )
    # report.add_wordcloud("how-are-you-funded-wordcloud", db.open_answers(funded_name))

    report.add_bar_chart("how-long-have-you-been-funded", db.q_simple_single(
        "How long have you been funded for your Rust Project contributions?"), xaxis_tickangle=45,
                         sort_by_pct=False)

    contract_end_q = (
        db.q_simple_single("When does your contract/employment end?", treat_unknown_answers_as=None)
    )
    contract_end_q = db.treat_unknown_answers_as(contract_end_q, "Other")
    report.add_bar_chart("when-does-your-contract-end",
                         contract_end_q,
                         xaxis_tickangle=45,
                         sort_by_pct=False)

    likely_lose_name = "How likely is it that you will lose your funding in the near future?"
    report.add_bar_chart(
        "how-likely-to-lose-funding",
        db.q_simple_single(likely_lose_name),
        db_2025.q_simple_single(likely_lose_name).add_empty_answers("I have no idea"),
        xaxis_tickangle=45,
        sort_by_pct=False
    )

    contributions_directed_name = "Are your contributions directed by your source of funding?"
    with open("directed-funding.txt", "w") as f:
        for answer in db.open_answers(contributions_directed_name):
            f.write(f"{answer}\n---\n\n")
    # inspect_open_answers(db.open_answers(contributions_directed_name))
    # report.add_bar_chart("are-contributions-directed",
    #                      db.q_simple_single(contributions_directed_name))
    # report.add_wordcloud("are-contributions-directed-wordcloud",
    #                      db.open_answers(contributions_directed_name))

    money_name = "How much money would you like to be paid for contributing to the Rust Project?"
    baseline_money_df = db.get_answer_columns(db.get_column(money_name), answer_count=5)
    baseline_money_df["continent"] = db.df["continent"]

    baseline_money_q = db.q_simple_multi(money_name, answer_count=5)

    def normalize_money(value: float | str) -> float | str:
        if isinstance(value, str):
            value = value.replace(",", "")
            if value == "never" or value == "?":
                return value
            v = value.split("-")
            if len(v) == 2:
                value = v[0]
            if value.endswith("k"):
                value = float(value[:-1]) * 1000
        elif np.isnan(value):
            return value
        try:
            return float(value)
        except ValueError:
            print(f"Failed to parse {value}")
            return "never"

    money_df = pd.melt(baseline_money_df, var_name="Time", value_name="USD/month",
                       id_vars=["continent"])
    money_df["Time"] = money_df["Time"].apply(lambda v: {
        "4-5 days per week (full-time employment)": "4-5 days (empl.)",
        "4-5 days per week (full-time contracting)": "4-5 days (contr.)",
        "2-3 days per week (part-time employment)": "2-3 days (empl.)",
        "2-3 days per week (part-time contracting)": "2-3 days (contr.)",
        "1 day per week or less (contracting or grants)": "<= 1 day",
    }[v])
    money_df["USD/month"] = money_df["USD/month"].apply(normalize_money)
    money_df = money_df[money_df["USD/month"] != "never"].dropna()

    continent_category_order = [
        "USA & Canada",
        "Europe",
        "Asia",
        "Southern America",
        "Russia"
    ]
    report.add_custom_chart("how-much-money-do-you-want",
                            lambda: make_chart(baseline_money_q, money_df, x="Time",
                                               y="USD/month", points="all", kind="box"))

    report.add_custom_chart("how-much-money-do-you-want-per-continent", lambda: shorten_annotations(
        make_chart(baseline_money_q, money_df, x="Time",
                   y="USD/month", facet_col="continent",
                   xaxis_tickangle=45, kind="scatter",
                   category_orders=dict(continent=continent_category_order[:-2]))
    ))

    # To make the CDF easier to read
    money_df_cdf = money_df[money_df["USD/month"] <= 22000]
    report.add_custom_chart("how-much-money-do-you-want-cdf",
                            lambda: make_chart(baseline_money_q, money_df_cdf, x="USD/month",
                                               color="Time", kind="cdf"))

    funding_arrangement_name = "What funding arrangement would you prefer?"
    funding_arrangement_q = db.q_simple_multi(funding_arrangement_name)
    funding_arrangement_df = db.get_answer_columns(db.get_column(funding_arrangement_name),
                                                   answer_count=5)
    funding_arrangement_df["continent"] = db.df["continent"]

    occupation_name = "What is your occupation?"
    occupation = db.get_answer_columns(db.get_column(occupation_name), answer_count=None)
    occupation = occupation.apply(
        lambda row: row.first_valid_index() if row.first_valid_index() is not None else np.nan,
        axis=1)
    funding_arrangement_df["occupation"] = occupation

    arrangement_df = pd.melt(funding_arrangement_df, var_name="Arrangement",
                             value_name="Preference", id_vars=["continent", "occupation"])
    arrangement_df["Arrangement"] = arrangement_df["Arrangement"].map(
        lambda v: v.split("(")[0].strip())

    col = "Preference (1=highest)"
    arrangement_df[col] = arrangement_df["Preference"].apply(
        lambda v: map_nan(v, lambda v: str(int(v))))

    arrangement_order = [
        "Full-time employment",
        "Full-time contracting",
        "Part-time employment",
        "Part-time contracting",
        "Grants"
    ]
    funding_category_orders = {col: [str(v) for v in range(1, 6)], "Arrangement": arrangement_order}
    report.add_custom_chart("funding-arrangement",
                            lambda: make_chart(funding_arrangement_q, arrangement_df,
                                               "Arrangement",
                                               color=col,
                                               kind="bar",
                                               labels={"count": "Count"},
                                               category_orders=funding_category_orders,
                                               xaxis_tickangle=45))

    report.add_custom_chart("funding-arrangement-by-continent",
                            lambda: shorten_annotations(
                                make_chart(funding_arrangement_q, arrangement_df,
                                           "Arrangement",
                                           color=col,
                                           kind="bar",
                                           facet_col="continent",
                                           labels={"count": "Count"},
                                           category_orders=funding_category_orders,
                                           xaxis_tickangle=45)))

    def unmatch_axes(fig: Figure) -> Figure:
        fig.update_yaxes(matches=None)
        fig.for_each_yaxis(lambda yaxis: yaxis.update(showticklabels=True))
        return fig

    arrangement_occupation_df = arrangement_df.dropna(subset="occupation")
    arrangement_occupation_df = arrangement_occupation_df[
        arrangement_occupation_df["occupation"] != "Other.4"]
    report.add_custom_chart("funding-arrangement-by-occupation",
                            lambda: shorten_annotations(
                                unmatch_axes(make_chart(funding_arrangement_q,
                                                        arrangement_occupation_df,
                                                        "Arrangement",
                                                        color=col,
                                                        kind="bar",
                                                        facet_col="occupation",
                                                        facet_col_wrap=3,
                                                        height=1000,
                                                        labels={"count": "Count"},
                                                        category_orders=funding_category_orders,
                                                        xaxis_tickangle=45))))

    work_q = summary.q_by_text("What kind of work do you do in the Rust Project?")
    answers_map = {
        "Communication (e.g. writing blog posts, release notes, preparing for meetings or taking minutes)": "Communication"
    }
    work_q = work_q.rename_answers(answers_map)

    work_q_aggregated = work_q.matrix_to_simple_aggregated(db)
    report.add_bar_chart(
        "what-kind-of-work-do-you-do",
        work_q_aggregated.rename_answers(answers_map),
        bar_label_vertical=True,
        xaxis_tickangle=45
    )

    report.add_matrix_chart("what-kind-of-work-do-you-do-per-funding",
                            work_q,
                            horizontal=True,
                            legend_params=dict(
                                orientation="h",
                                y=-0.05,
                            ),
                            textposition="inside",
                            height=800
                            )

    area_q = summary.q_by_text("What parts of the Rust Project do you typically contribute to?")
    area_q_aggregated = area_q.matrix_to_simple_aggregated(db)
    report.add_bar_chart(
        "what-area-do-you-contribute-to",
        area_q_aggregated,
        xaxis_tickangle=45,
        bar_label_vertical=True
    )
    # report.add_wordcloud("what-area-do-you-contribute-to-wordcloud",
    #                      db.open_answers(area_q.question))

    report.add_matrix_chart("what-area-do-you-contribute-to-per-funding",
                            area_q,
                            horizontal=True,
                            legend_params=dict(
                                orientation="h",
                                y=-0.05,
                            ),
                            textposition="inside",
                            height=800
                            )

    # teams_q = (
    #     db.q_simple_single(
    #         "What Rust teams are you a part of?")
    #     .expand_answers(iterate_teams)
    #     .filter_answers(lambda a: a.count > 1)
    #     .with_title(lambda t: f"{t} (filtered teams with less than 2 responses)")
    # )
    # report.add_bar_chart("what-teams-are-you-a-part-of", teams_q,
    #                      bar_label_vertical=True,
    #                      xaxis_tickangle=45)

    # report.add_bar_chart("what-is-your-occupation", db.q_simple_multi(occupation_name),
    #                      xaxis_tickangle=45)
    # report.add_wordcloud("what-is-your-occupation-wordcloud", db.open_answers(occupation_name))

    if not including_secret_data:
        return report

    def normalize_company(answer: str) -> Iterable[str]:
        if "(" in answer:
            answer = answer[:answer.index("(")].strip()
        companies = [c.strip() for c in answer.split(",")]
        for c in companies:
            if not c:
                continue
            if "Huawei in" in c:
                continue
            if "hexcat" in c.lower():
                c = "Hexcat"
            if "rustnl" in c.lower():
                c = "RustNL"
            if "Rust Project" in c or c.lower() in ("rust foundation",
                                                    "rust fundation") or "rust foundation" in c.lower():
                c = "Rust Foundation"
            lower = c.lower()
            if lower[0].isdigit():
                continue
            if lower.startswith("futurewei"):
                lower = "futurewei"
            if lower.startswith("aws"):
                lower = "aws"
            if lower == "amazon aws" or lower == "amazon":
                lower = "aws"
            if lower == "aws":
                lower = "aws/amazon"
            yield lower[0].upper() + lower[1:]

    companies_q = (
        db.q_simple_single(
            "Which companies/organizations fund your contributions to the Rust Project?")
        .expand_answers(normalize_company)
        .combine_answers({
            "None": ["None", "No", "-"]
        })
    )
    report.add_bar_chart("companies-funding", companies_q, xaxis_tickangle=45,
                         bar_label_vertical=True)

    real_money_name = "How much money do you receive for your Rust Project contributions?"
    real_money_q = db.q_simple_single(real_money_name).integer_answers()

    print(
        db.df[[real_money_name, username_name]].sort_values(by=[real_money_name], ascending=False))

    real_money_df = pd.DataFrame({
        "USD/hour": db.df[real_money_name],
        "continent": db.df["continent"],
        "start": db.df[contrib_start_name].map(normalize_contribution_start)
    }).dropna()
    real_money_df = real_money_df[real_money_df["USD/hour"] < 1000]
    report.add_custom_chart("how-much-money-do-you-receive",
                            lambda: make_chart(real_money_q, real_money_df, y="USD/hour",
                                               kind="box", points="all"))
    real_money_df_above_zero = real_money_df[real_money_df["USD/hour"] > 0]
    report.add_custom_chart("how-much-money-do-you-receive-without-volunteers",
                            lambda: make_chart(real_money_q.with_title(
                                lambda title: f"{title} (without volunteers)"),
                                real_money_df_above_zero,
                                y="USD/hour",
                                kind="box", points="all"))

    report.add_custom_chart("how-much-money-do-you-receive-cdf",
                            lambda: make_chart(real_money_q, real_money_df_above_zero, x="USD/hour",
                                               kind="cdf"))

    report.add_custom_chart("how-much-money-do-you-receive-by-continent",
                            lambda: shorten_annotations(
                                make_chart(real_money_q, real_money_df_above_zero, y="USD/hour",
                                           kind="scatter", facet_col="continent")))

    report.add_custom_chart("how-much-money-do-you-receive-by-start-of-contribution",
                            lambda: shorten_annotations(
                                make_chart(real_money_q, real_money_df_above_zero, y="USD/hour",
                                           kind="scatter", facet_col="start",
                                           category_orders=dict(
                                               start=category_order_start_contributing[:-1]))))

    return report


if __name__ == "__main__":
    random.seed(42)
    np.random.seed(42)

    secret = False
    report = analyze(including_secret_data=secret)

    render_report_to_pdf(
        report,
        Path(__file__).parent / f"member-survey-2026-report{'-secret' if secret else ''}.pdf",
        "Rust Member survey 2026 report",
        include_labels=True
    )
