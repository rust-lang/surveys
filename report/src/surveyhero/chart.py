import math
import string
import textwrap
from collections import defaultdict
from typing import List, Any, Dict, Optional

import numpy as np
import pandas as pd
import plotly.express as px
from plotly.graph_objs import Figure
from wordcloud import WordCloud

from .survey import Question, MatrixQuestion


def format_title(question: Question, include_kind: bool = False) -> str:
    kind = ""
    if include_kind:
        kind = "single answer" if question.is_single_answer() else "multiple answers"
        kind = f", {kind}"

    title = question.question
    if "\n" in title:
        title = title.replace("\n", "<br />")
    else:
        title = wrap_text(title, max_width=75)
    return f'<b>{title}</b><br /><span style="font-size: 0.8em;">(total responses = {question.total_responses}{kind})</span>'


def wrap_text(text: str, max_width: int, override_line_size: Optional[str] = None) -> str:
    lines = textwrap.wrap(text, width=max_width, break_long_words=False)
    if override_line_size is not None:
        lines = [f"<span style='font-size: {override_line_size}'>{line}</span>" for line in lines]
    text = "<br />".join(lines)
    return text


def make_bar_chart(
        questions: List[Question],
        height=600,
        bar_label_vertical=False,
        xaxis_tickangle=0,
        max_tick_width=30,
        legend_order: Optional[List[str]] = None,
        layout_args: Optional[Dict[str, Any]] = None,
        legend_params: Optional[Dict[str, Any]] = None,
        sort_by_pct=True,
        range=(0, 119),
        **kwargs
) -> Figure:
    """
    By default, the X axis is sorted in decreasing order by percentage counts.
    If `sort_by_pct` is `False`, the original order of answers in the first
    question is kept.
    """
    assert len(questions) > 0
    assert len(set(question.year for question in questions)) == len(questions)

    # Sort questions by year to have a left-to-right reading order
    questions = sorted(questions, key=lambda q: q.year)

    # Plotly hardcodes the line height to be 1.3em, which is quite large, and it makes it
    # hard to visually parse different lines vs different X axis ticks.
    # Therefore, we use a hack - we set the xaxis font size to be 9 instead of 12
    # (the defaut font size), to reduce the line height proportionally (9 * 1.3 instead of
    # 12 * 1.3).
    # And then we inflate the font size of the individual lines by 12/9 to make the actual
    # font size be the same as before applying the hack.
    xaxis_font_size = 9
    override_line_size = f"{12 / xaxis_font_size:.1f}em"

    if legend_order is None and not sort_by_pct:
        legend_order = [a.answer for a in questions[0].kind.answers]

    if legend_order is not None:
        # We need to apply the size hack also to the legend, otherwise the answers won't match
        legend_order = [wrap_text(
            l,
            max_width=max_tick_width,
            override_line_size=override_line_size
        ) for l in legend_order]

    data = defaultdict(list)
    totals = {}

    for question in questions:
        assert question.is_simple()
        for answer in question.kind.answers:
            text = wrap_text(
                answer.answer,
                max_width=max_tick_width,
                override_line_size=override_line_size
            )

            data["year"].append(str(question.year))
            data["answer"].append(text)
            data["count"].append(answer.count)
        totals[str(question.year)] = question.total_responses
    data = pd.DataFrame(data)
    multiyear = len(data["year"].unique()) > 1

    answers = list(data["answer"].unique())

    # To have a nicer legend
    data = data.rename(columns={"year": "Year"})
    data["percent"] = 0.0

    # Backfill missing answers
    for answer in answers:
        for year in totals.keys():
            count = data[(data["answer"] == answer) & (data["Year"] == year)]
            if len(count) == 0:
                data = pd.concat((data, pd.DataFrame({
                    "answer": [answer],
                    "Year": [year],
                    "count": [0]
                })))

    # Calculate percent from all responses of that given year
    for (year, total_count) in totals.items():
        counts = data.loc[data["Year"] == year, "count"].astype(np.float32)
        data.loc[data["Year"] == year, "percent"] = (counts / total_count) * 100.0

    main_year = str(questions[-1].year)

    def sort_key(answer: str) -> int:
        if legend_order is not None:
            return legend_order[::-1].index(answer)

        key = (data["answer"] == answer) & (data["Year"] == main_year)
        return int(data.loc[key, "count"].sum())

    answers = sorted(answers, key=sort_key, reverse=True)

    # Generate label that is shown above each bar
    def generate_text(row) -> str:
        value = row["percent"]
        if math.isclose(value, 0.0):
            return "N/A"
        return f"{value:.1f}%"

    data["text"] = data.apply(generate_text, axis=1)

    palette = px.colors.qualitative.Plotly
    # Make sure that we have a canonical assignment of colors to individual years
    # If there is only a single year, we should assign it palette[0]
    # If there are two years, the largest one should have palette[0], the other one palette[1] etc.
    palette = palette[:len(questions)][::-1]

    fig = px.bar(
        data,
        x="answer",
        y="percent",
        color="Year",
        color_discrete_sequence=palette,
        barmode="group",
        text="text",
        custom_data=["Year", "count"],
        category_orders={"answer": answers},
        height=height,
        **kwargs
    )
    fig.update_traces(
        textposition="outside",
        hovertemplate="Year: %{customdata[0]}<br />Count: %{customdata[1]}<br />Percent: %{text}<extra></extra>",
        textangle=90 if bar_label_vertical else 0,
    )

    legend = {}
    if legend_params is not None:
        legend.update(legend_params)

    layout_args = layout_args or {}
    fig.update_layout(
        meta="bar-chart",
        hoverlabel=dict(
            bgcolor="white",
            font_size=16,
            font_family="Rockwell"
        ),
        hovermode="x unified",
        xaxis_title=None,
        # xaxis_tickwidth=40,
        xaxis_tickangle=xaxis_tickangle,
        # See usage of `override_line_size` above
        xaxis_tickfont=dict(size=xaxis_font_size),
        yaxis_title="Percent out of all responses (%)",
        yaxis_range=range,
        yaxis_ticksuffix="%",
        yaxis_fixedrange=True,
        title_text=format_title(questions[-1], include_kind=True),
        plot_bgcolor="rgb(255, 255, 255)",
        showlegend=multiyear,
        uniformtext=dict(
            minsize=12,
            mode="show"
        ),
        margin=dict(
            pad=10,
            b=10
        ),
        legend=legend,
        dragmode="pan",
        **layout_args
    )

    title_standoff = 50
    if height > 400:
        title_standoff = 25
    fig.update_yaxes(
        nticks=10,
        rangemode="tozero",
        gridcolor="rgb(229, 236, 246)",
        title_standoff=title_standoff
        # showgrid=False
    )

    return fig


def make_pie_chart(
        question: Question,
        height=800,
        legend_params: Optional[Dict[str, Any]] = None,
        legend_order: Optional[List[str]] = None,
        max_label_width=30,
) -> Figure:
    assert question.is_simple()

    # For questions with multiple answers, a pie chart would show wrong results
    assert question.is_single_answer()

    data = defaultdict(list)
    for answer in question.kind.answers:
        text = wrap_text(answer.answer, max_width=max_label_width)
        data["answer"].append(text)
        data["count"].append(answer.count)
        data["percent"].append((answer.count / question.total_responses) * 100)

    category_orders = {}
    if legend_order is not None:
        category_orders["answer"] = legend_order

    df = pd.DataFrame(data)
    fig = px.pie(
        df,
        values="count",
        names="answer",
        title=format_title(question),
        custom_data=["percent"],
        height=height,
        category_orders=category_orders
    )
    fig.update_traces(
        # textposition="outside",
        # textinfo="percent+label",
        # outsidetextfont=dict(size=10),
        textposition="inside",
        textinfo="percent",
        hovertemplate="Answer: %{label}<br />Count: %{value} <br />Percent: %{customdata:.2f}%"
    )
    return fig


def make_matrix_chart(
        question: Question,
        categories: Optional[List[str]] = None,
        category_label: Optional[str] = None,
        option_label: Optional[str] = None,
        height: Optional[int] = None,
        horizontal: bool = False,
        max_label_width=20,
        legend_params: Optional[Dict[str, Any]] = None,
        textposition="outside"
) -> Figure:
    """
    Create a matrix chart with different categories.
    `categories`: List of categories, sorted from most to least important
    """
    assert isinstance(question.kind, MatrixQuestion)

    if categories is None:
        categories = [a.answer for a in next(iter(question.kind.answer_groups.values()))]
    if category_label is None:
        category_label = "Response"

    mapping = dict(zip(categories[::-1], range(1, len(categories) + 1)))

    items = question.kind.answer_groups.items()
    items = [(wrap_text(group, max_width=max_label_width), value) for (group, value) in items]

    group_score = {}
    data = defaultdict(list)
    for (group, levels) in items:
        score = 0
        total_count = sum(answer.count for answer in levels)
        for answer in levels:
            data["Category"].append(group)
            data[category_label].append(answer.answer)

            percent = (answer.count / total_count) * 100
            data["Count"].append(percent)
            data["Percent (out of this category)"].append(f"{percent:.2f}%")
            score += answer.count * mapping[answer.answer]
        score /= total_count
        group_score[group] = score

    group_keys = sorted(group_score.keys(), key=lambda k: group_score[k], reverse=True)
    df = pd.DataFrame(data)

    keys = dict(x="Count", y="Category")
    if not horizontal:
        keys = dict(y="Count", x="Category")

    if height is None:
        if horizontal:
            height = 600
        else:
            height = 1000

    fig = px.bar(
        df,
        **keys,
        color=category_label,
        text="Percent (out of this category)",
        category_orders=dict(
            Category=group_keys
        ),
        title=format_title(question),
        height=height,
        hover_data=[category_label]
    )
    fig.update_traces(
        orientation="h" if horizontal else "v",
        textposition=textposition,
        hovertemplate=f"Category: %{{y}}<br />{category_label}: %{{customdata[0]}}<br />Percent: %{{text}}<extra></extra>",
    )

    legend = {}
    if legend_params is not None:
        legend.update(legend_params)

    layout_args = {}
    if horizontal:
        if textposition != "inside":
            layout_args["xaxis_range"] = [0, 110]
        else:
            layout_args["xaxis_range"] = [0, 100]
        layout_args["xaxis_title"] = None
        layout_args["xaxis_ticksuffix"] = "%"
        layout_args["yaxis_ticksuffix"] = ""
        layout_args["yaxis_title"] = option_label
    else:
        layout_args["yaxis_title"] = None
        layout_args["xaxis_title"] = option_label
        layout_args["yaxis_ticksuffix"] = "%"

    fig.update_layout(
        meta="matrix-chart",
        hoverlabel=dict(
            bgcolor="white",
            font_size=16,
            font_family="Rockwell",
        ),
        # hovermode="y unified",
        yaxis_tickangle=0,
        # https://stackoverflow.com/a/52397461/1107768
        yaxis_fixedrange=True,
        xaxis_fixedrange=True,
        legend=legend,
        dragmode="pan",
        **layout_args
    )
    fig.update_xaxes(
        showgrid=False,
    )

    return fig


def make_wordcloud(answers: List[str], height=600) -> bytes:
    from matplotlib import colormaps
    from .render import pillow_to_png_bytes

    text = " ".join(answers)
    printable = set(string.printable)
    text = "".join(c for c in text if c in printable)

    wc = WordCloud(
        width=800,
        height=height,
        scale=1,
        min_word_length=3,
        colormap=colormaps["summer"],
        max_words=50,
        random_state=42
    ).generate(text)
    return pillow_to_png_bytes(wc.to_image())


def make_histogram_chart(
        question: Question,
        height=800,
        x_label: Optional[str] = None,
        **kwargs
) -> Figure:
    assert question.is_simple()
    assert question.is_single_answer()

    data = defaultdict(list)
    for answer in question.kind.answers:
        data["answer"].append(int(answer.answer))
        data["count"].append(answer.count)

    df = pd.DataFrame(data)
    fig = px.histogram(
        df,
        x="answer",
        y="count",
        title=format_title(question),
        height=height,
        nbins=20,
        labels={
            "answer": x_label or "Answer",
        },
        **kwargs
    )

    fig.update_layout(
        meta="histogram-chart",
        hoverlabel=dict(
            bgcolor="white",
            font_size=16,
            font_family="Rockwell",
        ),
        yaxis_title="Number of answers",
        margin=dict(
            l=0,
            b=0,
            pad=0
        ),
        dragmode="pan"
    )

    return fig


def make_chart(
        question: Question,
        df: pd.DataFrame,
        x: Optional[str] = None,
        y: Optional[str] = None,
        height=800,
        xaxis_tickangle=0,
        y_scale="linear",
        kind="violin",
        **chart_kwargs,
) -> Figure:
    """
    Expects a long DataFrame.
    """
    x_name = "x"
    y_name = "y"
    if kind == "scatter":
        func = px.scatter
    elif kind == "box":
        func = px.box
    elif kind == "violin":
        func = px.violin
    elif kind == "bar":
        func = px.bar
    elif kind == "cdf":
        func = px.ecdf
    elif kind == "pie":
        func = px.pie
        x_name = "names"
        y_name = "values"
    elif kind == "histogram":
        func = px.histogram
    else:
        raise Exception(f"Unknown chart kind `{kind}`")

    assert x is not None or y is not None

    chart_kwargs[x_name] = x
    chart_kwargs[y_name] = y

    fig = func(
        df,
        title=format_title(question),
        height=height,
        **chart_kwargs
    )

    fig.update_xaxes(tickangle=xaxis_tickangle)
    fig.update_yaxes(type=y_scale)

    fig.update_layout(
        meta=f"{kind}-chart",
        hoverlabel=dict(
            bgcolor="white",
            font_size=16,
            font_family="Rockwell",
        ),
        margin=dict(
            l=0,
            b=0,
            t=150,
            pad=0
        ),
        dragmode="pan"
    )

    return fig
