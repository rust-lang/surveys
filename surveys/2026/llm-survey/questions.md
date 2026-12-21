# Survey on the Rust Project's LLM policy

Hi! Thanks for taking this survey on Rust's LLM policy.

This survey is being run by the [LLM policy team](https://github.com/rust-lang/leadership-council/issues/308), which was chartered by the leadership council to manage the LLM policy of `rust-lang/rust` and to advise on, and sometimes set, global LLM policy.

The first action that the LLM policy team was chartered to take was to run a survey covering the views of the Rust Project on LLMs and possible policy options. This is that survey.

For context, some previous qualitative data was generated within the [Project perspectives on LLMs](https://rust-lang.github.io/perspectives-on-llms/intro.html) document in February of this year. Some of the questions on this survey seek to *quantify* that data across the Project.

In August of this year, an [LLM policy](https://forge.rust-lang.org/policies/llm-usage.html) was merged into rust-forge that covers `rust-lang`, and has been adopted in whole or in part by multiple other repositories or teams.

This is not an anonymous survey: we ask that you provide your GitHub username. We ask for this so that we can possibly do analyses based on Project team membership, contribution history, or other groupings. However, it also allows us to ensure that we are getting an adequate sample of the Project.

All (non-anonymous) raw data will only be available to current and future members of the LLM policy team, as well as Rust Foundation staff with access to survey data (since they run the survey). Any results and analysis shared by the team will be anonymized.

Unless otherwise indicated, we are interested solely in your experiences and opinions for contributions (code or otherwise) within rust-lang spaces (e.g. Github, Zulip, Hackmd).

> We encourage you to share this survey with people you know who contribute or have contributed to any repository in `rust-lang/*`, or other Project spaces, to increase our reach.

## Demographics questions

- (short text) What's your github username]
- Pick the options that best describe your use of LLMs (select all that apply):
    - [ ] I use LLMs outside the Rust Project
    - [ ] I use LLMs within the Rust Project
    - [ ] I use LLMs differently in the Rust Project than elsewhere.
    - [ ] I would use LLMs differently, or at all, in the Rust Project if it was allowed by an LLM policy.
    - [ ] I would use LLMs differently, or at all, if I had access to different LLM tools.
- If and when you use LLMs, what kind of access do you have to LLM tools? Pick all that apply:
    - [ ] I pay for proprietary LLMs.
    - [ ] I have complimentary access to proprietary LLMs.
    - [ ] I have access to cyber-class LLM models.
    - [ ] I have access to free LLM models.
    - [ ] I can use local LLM models.
- (Y/N) Are you aware of the open source maintainer programs from AI companies for access to LLM tools?
    - (Y/N) Have you applied to any of the AI companies as part of their open source maintainer programs?
        - (short text) What programs did you apply to?
        - (Y/N) Were you accepted?
            - (short text) What programs were you accepted for?
        - (Y/N) Have you used the access?
- (Y/N) Do you work somewhere where using LLM tools are required or expected?
- What LLMs or tools do you use? (select all that apply, if any)
    - [ ] Claude or Claude Code
    - [ ] ChatGPT or Codex
    - [ ] Antigravity
    - [ ] Any AI-routing tool
    - [ ] Some other CLI/TUI/GUI aimed at development with LLMs
    - [ ] (short text) Other (list all)
- (Y/N): Have you read the LLM policy of the repositories you work on in the Rust project?

## Alignment with regards to AI

Options: strongly disagree, disagree, neutral, agree, strongly agree

- I’m not confident that our usual review process is sufficient for AI-generated contributions.
- Contributors should disclose when AI generated substantial parts of a submission.
- The Rust Project should use AI only in ways that contributors can individually opt out of.
- I expect AI to lower the barriers to contributing to the Rust Project.
- I’m concerned that relying on AI while learning could make it harder to develop the expertise needed to maintain Rust.
- Rust should trial optional AI assistance for reviewers, with humans remaining responsible for decisions.
- Rust should prioritize developing committed human contributors, even if that means forgoing some potential gains from AI.
- Reviewers should be free to decline contributions they consider disproportionately costly to review, without providing a detailed justification.
- I see useful roles for AI in narrowly scoped tasks whose results are straightforward to check.
- I would interpret official support for AI-assisted workflows as the Rust Project endorsing AI use.
- My concerns about AI’s wider consequences outweigh its potential benefits for any Rust Project work.
- I’m concerned that differences in access to AI tools could disadvantage some Rust contributors.
- I feel comfortable expressing my actual views on AI use in Rust Project discussions.
- AI-generated contributions (if any) should require substantive human involvement before being submitted to the Project.
- Using AI helps me contribute to the Rust Project better or faster.

- I expect that AI use in the Rust Project will negatively impact code quality.
- I expect that AI use in the Rust Project will negatively impact code understanding.
- I expect that AI use in the Rust Project will contribute to maintainer burnout.
- I expect that AI use in the Rust Project will negatively impact the health of the contributor community.

- I feel comfortable with AI being used for code contributions in the Rust Project.
- I feel comfortable with AI being used for reviews in the Rust Project.
- I feel comfortable with AI being used for day-to-day communication in the Rust Project.
- I feel comfortable with AI being used for blog posts in the Rust Project.
- I feel comfortable with AI being used for security vulnerability discovery in the Rust Project.

- I believe the Rust Project's LLM policy should consider the affects of LLMs outside of the Rust Project.

- (free form) Please share any additional thoughts here.

## Thoughts on current policy

Questions in this section talk about your own experiences working in the Rust Project. Some examples include: writing code, reviewing code, finding code or comments, or in communication. We'd like to hear about any experiences you want to share.

- (free form) Please share how your experiences in the Rust Project have changed before and after an LLM policy was enacted.
- (free form) Please share your experiences for any repositories where the [`rust-lang/rust`](https://forge.rust-lang.org/policies/llm-usage.html) LLM policy (or similar) does **not** apply. Some examples of repositories where this currently is the case are `rust-lang/crates.io`, `rust-lang/rustup` and `rust-lang/rust-analyzer`.
- (free form) What are your thoughts on the enforcement of the current LLM policies?
- (free form) The current [`rust-lang/rust`](https://forge.rust-lang.org/policies/llm-usage.html) policy has an experimental section for LLM-created code changes intended for review. Please share your thoughts on this experiment.
- (free form) Are there any specific changes that you would make to the current LLM policies?
- (free form) Do you have any other thoughts on the current LLM policies?

## Potential Future Policy questions

The LLM policy team is chartered with managing LLM policy within the Rust Project, which includes making changes as necessary. In this section, we'll provide a few example policy changes and ask you to provide your thoughts. Some of these originate from actual discussion, while others are just to gauge your thoughts. They are not *actual* policy changes (though broad consensus may help us identify changes to made subsequently).

### No LLM-contributions for "beginner" issues

The current `rust-lang/rust` policy's experimental clause states: "Pre-arranged, non-critical, high-quality, well-tested, and well-reviewed code changes that are originally created by an LLM are allowed, **with disclosure**."

Imagine an additional requirement:

> Any change written to primarily close an issue tagged as or intended to be applicable for beginners to solve (such as those tagged `E-easy`, `E-mentor`, or `good first issue`) may not be originally created by an LLM. Using LLMs for research continues to be allowed, but significant use is discouraged given that these issues are expected to be relatively easy to solve without additional support.

- (Y/N) In spirit, would you like this requirement to be added?
- (free form) Please share any additional thoughts.

### Required use of `Co-authored by: [LLM]`

Current policies do not specify how disclosure of LLM use must be done. One possiblity is to require disclosure in any commits with LLM assistance.

Imagine the following requirement:

> All code changes written with LLM assistance must included a "Co-authored by" statement in the commit outlining the use of an LLM. Exact wording is not prescribed.

- (Y/N) In spirit, would you like this requirement to be added?
- (free form) Please share any additional thoughts.

### Project-wide allowed uses

The Rust Project has no formalized global LLM policy. For each of the following statements, please indicate whether you agree or disagree that they should be true *across all Rust Project spaces*. Note, given that no one person interacts with the entire Rust Project, consider whether these statements may *on the whole* benefit the Project.

Options: (strongly disagree to strongly agree)

- People must disclose all uses of LLMs.
- People may use LLMs to translate, if they include the original text.
- People may allow LLMs where the primary purpose is for accesibility.
- Trivial changes done by an LLM are allowed.
- Discovering bugs with an LLM are allowed, provided that *reporting* those bugs follow other policy rules when posting.

- (free form) Please share any additional thoughts on any of the above statements.
- (free form) Are there any uses that you would expect to be allowed Project-wide?

### Defining "critical" code

The current `rust-lang/rust` policy is currently not fully defined in terms of what "critical" code is.

Imagine the following addition was made:

> Critical code changes are any code changes where a mistake has a reasonable likelihood to directly result in Rust code compiling that shouldn't have or in a miscompilation of valid Rust code. Code that is run only when *building* or *testing* the compiler or standard library (like tidy or bootstrap) or is in the "failure path" of compilation (i.e. diagnostics) is likely not critical. Changes to code that may typically be soundness-critical may not themselves be critical (for example, a mechanical refactoring). It is up to the reviewer(s) to decide what changes count as critical.

- (Y/N) In spirit, would you like this addition to be added?
- (free form) Please share any additional thoughts.

### Clarifying allowed use of LLMs for minimizations and fuzzing

Over time, the Rust Project has received a number of bug reports found using LLMs. The `rust-lang/rust` policy does not explicitly define any specific rules about this, other than the *communication* of these issues.

Imagine the following addition:

> Using an LLM to discover bugs in the Rust compiler, standard library, or other related code is allowed, provided that reporting any bugs is done responsibly. Bug reports must be suficiently validated as being true, must be manually reported, and should not be duplicates of existing issues. Additionally, they must follow communication guidelines in other parts of this policy. Reporting multiple issues simultaneously on Github is highly discouraged; instead, prefer to contact relevant teams on Zulip directly and follow their requests for how to report multiple issues.

- (Y/N) In spirit, would you like this addition to be added?
- (free form) Please share any additional thoughts.

### Removal of the "experimental" clause of the `rust-lang/rust` policy.

The current `rust-lang/rust` policy contains an experimental clause allowing LLM code contributions under strict circumstances.

What are your thoughts on the experimental clause?

Options: strongly disagree, disagree, neutral, agree, strongly agree

- It has been a net positive for the LLM policy.
- It has resulted in more code than otherwise may have been written.
- It has resulted in better code than otherwise may have been written.
- It has been more of a burden on maintainers than helpful.
- It has helped new contributers make contributions.
- It has helped Project members make contributions.
- Parts of or all of it should be changed to be explicitly disallowed.
- Parts of or all of it should be changed to be explicitly allowed.
- Additional constraints should be added to the clause.
- Constraints should be removed from the clause.

- (free form) Please share any additional thoughts.

## End

- (long text) Thanks for your input! Are there any last thoughts you'd like to share?
