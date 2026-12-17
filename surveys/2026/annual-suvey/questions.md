# Survey questions

Whether or not you use the Rust Programming Language <https://rust-lang.org> today, we want to hear from you!

The Rust Survey Team created this survey to help us understand how the Rust community looks like, how we're doing, what can be improved, and how we can best engage with all of you as we move forward.

Your answers will be anonymous. Any personal data you submit as a part of this survey will be handled in accordance with our policy as described in our [Frequently Asked Questions](https://github.com/rust-lang/surveys/blob/main/documents/Community-Survey-FAQ.md).

We estimate it will take about 10-25 minutes to complete.

## Rust Usage

### About when did you first take an interest in Rust?

Type: select one (optional)

- 2026
- 2024 to 2025
- 2021 to 2023
- 2018 to 2020
- 2015 to 2017
- Before 2015
- I have never taken an interest
- Cannot recall / prefer not to answer

### Do you use Rust?

Type: select one

- Yes, I use Rust (for any purpose, even if you're just learning) [`NEXT`](#current-use-and-expertise)
- No, I don't currently use Rust, but I have in the past [`NEXT`](#for-previous-rust-users)
- No, I have never used Rust [`NEXT`](#for-non-rust-users)

## For previous Rust users

### As you have indicated that you're not currently using Rust, why not?

Type: select all that apply

- Rust did not help me achieve my goals
- Missing language features
- Missing libraries
- Missing tools
- Too difficult to learn or learning took too much time
- Community was rude, unwelcoming, or otherwise off-putting
- I prefer to use another language
- I no longer have the opportunity to use Rust due to factors outside my control
- I plan to use it in the future once an opportunity comes up
- Other

### Tell us more:

Type: free form (optional)

> **SURVEY FLOW**
>
> [`NEXT`](#learning-experience)

## For non-Rust users

### Why don't you use Rust?

Type: select all that apply

- Rust does not help me achieve my goals
- Missing language features
- Missing libraries
- Missing tools
- Too difficult to learn or learning will take too much time
- Community was rude, unwelcoming, or otherwise off-putting
- I prefer to use another language
- I can't use Rust due to factors outside my control
- I plan to use it in the future once an opportunity comes up
- Other

### Tell us more:

Type: free form (optional)

> **SURVEY FLOW**
>
> [`NEXT`](#rust-at-work)

## Current use and expertise

### On average, how often do you use Rust?

Type: select one

- Daily or nearly so
- Weekly or nearly so
- Monthly or nearly so
- Rarely

### How would you rate your Rust expertise?

Type: select one

- I can't write Rust code
- I can write simple programs in Rust
- I can write useful, production-ready code, but it is a struggle
- I am productive writing Rust

### In what technology domain(s) do you use Rust?

Type: select all that apply (optional)

- Audio programming
- Automotive
- Blockchain
- Cloud computing applications
- Cloud computing infrastructure or utilities
- Computer graphics
- Computer games
- Computer networking
- Computer security
- Data science
- Database implementation
- Desktop computer application frontend
- Desktop computer or mobile phone libraries or services
- Distributed systems
- Embedded devices (with operating systems)
- Embedded devices (bare metal)
- HPC (High-performance [Super]Computing)
- IoT (Internet of Things)
- Machine learning
- Mobile phone application frontend
- Programming languages and related tools (including compilers, IDEs, standard libraries, etc.)
- Robotics
- Scientific and/or numerical computing
- Server-side or "backend" application
- Simulation
- Web application frontend
- WebAssembly
- Other (open response)

## Learning experience

### When did you learn to program in Rust?

Note: while you may continue to try to improve your Rust skills, for this question assume "learning to program in Rust" means spending the majority of your time with Rust consuming learning materials or coding in order to learn (as opposed to achieving some other goal). If your learning process spans several of the listed time periods, pick the one where you felt you learned the most.

Type: select one (optional)

- I'm still *actively* trying to learn Rust
- During 2026
- During 2024 or 2025
- During 2022 or 2023
- During 2020 or 2021
- During 2019 or before

### If you consumed learning material about Rust, which kind of material did you consume?

Type: select all that apply (optional)

- Books ("The Rust Programming Language", "Rust for Rustaceans", etc.)
- Online exercises (Rustlings, 100 Exercises To Learn Rust, etc.)
- Videos or live-streams
- Blog posts
- Documentation
- Source code of Rust crates
- Online courses, webinars
- In-person training
- University learning materials
- Other (please specify)

### Are you currently taking a course that uses or teaches Rust OR have you taken a course of this type in the last year?

Type: select one (optional)

- Yes, through a university, school, or other educational institution
- Yes, through my employer, contractor, or consultancy
- No

> **SURVEY FLOW**
>
> if from [`PREVIOUS`](#for-previous-rust-users): [`NEXT`](#rust-at-work)
> if from [`PREVIOUS`](#current-use-and-expertise): [`NEXT`](#technical-questions)

## Technical questions

### Which operating systems do you use regularly for Rust development?

**Note**: this is specifically about which systems you personally use for development, *not* all the
systems you target.

Type: select all that apply (optional)

- Linux
- Windows 10/11
- Windows Subsystem for Linux
- macOS
- Other (open response)

### Which operating systems or runtimes do you develop Rust software for?

**Note**: this is specifically about which operating system or runtime you **target** not which system you use
for development nor which specific architectures (e.g., x86 vs ARM) you target.

Type: select all that apply (optional)

- Linux (desktop or server)
- Windows 10/11
- macOS
- iOS
- Android
- Embedded platforms (with an operating system)
- Embedded platforms (bare metal)
- WebAssembly (for browsers)
- WebAssembly (for other hosts)
- Explicitly platform-independent (e.g., a library which does not interact with the operating system)
- Other (open response)

### Which editor or IDE setup do you use with Rust code on a regular basis?

Type: select all that apply (optional)

- VS Code
- vi/vim/neovim
- IntelliJ/CLion/other JetBrains IDE + Rust plugin
- RustRover (dedicated IntelliJ Rust IDE)
- Emacs (or derivatives like Doom Emacs, Spacemacs, etc.)
- Sublime Text
- Visual Studio
- Helix
- Zed
- Other (open response)

### Which version(s) of Rust do you use for development?

Type: select all that apply (optional)

- Current stable version
- Previous stable version
- A specific version of stable Rust equal to or newer than 1.93
- A specific version of stable Rust older than 1.93
- Beta release
- Latest nightly
- A specific version of nightly
- Custom fork
- I don't know
- Other (please specify)

### If you use nightly, why?

Type: select all that apply (optional)

- I don't use nightly
- Out of habit
- For a particular language feature or set of language features I need
- I like to have access to all the latest features
- To help test the nightly version for bugs
- To provide design feedback on nightly features
- For testing in CI
- A crate dependency I use requires it
- A tool I use requires it
- To have faster compile times
- Other (open response)

### Do you agree with the following statements on Rust stability?

Type: matrix (optional)

Statements:

- I can upgrade the *stable* compiler version without fear of my code failing to compile
- I can upgrade the *nightly* compiler version without fear of my code failing to compile
- Upgrading to a new *stable* compiler version requires either no changes or extremely small & easy changes to my code
- Upgrading to a new *nightly* compiler version requires either no changes or extremely small & easy changes to my code

Rating:

- Agree
- Disagree
- Not sure

### Which unimplemented (or nightly only) features are you looking for to be stabilized?

Please mention *Rust compiler or standard library* features that are currently unstable (only available using a nightly release of the Rust compiler) or missing that would in your opinion be beneficial to the Rust ecosystem or to you. This list excludes other tooling around the compiler such as cargo, rustup, rustfmt, etc.

Type: matrix (optional)

Features:

- [Specialization](https://github.com/rust-lang/rust/issues/31844)
- [Generators/coroutines](https://github.com/rust-lang/rust/issues/43122)
- [Async generators/coroutines](https://github.com/rust-lang/rust/pull/118420)
- [Try blocks](https://github.com/rust-lang/rust/issues/31436)
- [Trait aliases](https://github.com/rust-lang/rfcs/blob/master/text/1733-trait-alias.md)
- [Type Alias Impl Trait (TAIT)](https://rust-lang.github.io/rfcs/2515-type_alias_impl_trait.html)
- [Associated type defaults](https://rust-lang.github.io/rfcs/2532-associated-type-defaults.html)
- [Generic const arguments](https://blog.rust-lang.org/inside-rust/2026/10/02/generic-const-args-and-you/)
- [Const trait methods](https://github.com/rust-lang/rust/issues/67792)
- [Declarative (macro_rules!) attributes (#[attr]) and derives (#[derive(Trait)])](https://goals.rust-lang.org/2026/macro-improvements.html)
- Compile time reflection
- Variadic generics
- [Arbitrary self types](https://github.com/rust-lang/rfcs/blob/master/text/3519-arbitrary-self-types-v2.md)
- [Enum variant types](https://github.com/rust-lang/lang-team/issues/122)
- [Deeper allocator and memory handling support](https://goals.rust-lang.org/2026/allocators-1.0.html)
- [Stable ABI](https://github.com/rust-lang/rust/issues/111423)
- [Portable SIMD](https://github.com/rust-lang/portable-simd)
- [Async functions in dyn traits](https://goals.rust-lang.org/2026/afidt-box.html)
- [Default field values](https://doc.rust-lang.org/unstable-book/language-features/default-field-values.html)

Priority:

- Would unblock my use-case
- Would improve my code
- Don't need it
- Don't know what it is

### Are there any features not mentioned above that you would like to be prioritized?

Type: free form (optional)

### Which of the following aspects of Rust present non-trivial problems to your programming productivity?

Assess only challenges that you think are impacting your work. If you do not select anything for a given row, we will assume that you do not know or do not care about that aspect.

Type: matrix (optional)

Challenges:

- Implementing logic for tuples of various sizes
- Splitting code across crates (e.g. orphan rule)
- Having to implement Iterator manually
- Not being able to do enough in const fn
- Implementing dynamic library plugins
- Interoperating with other languages (e.g. C or C++)
- Achieving structured concurrency with async code
- Writing executor-agnostic async code
- Writing correct unsafe code
- Borrow checker not allowing valid code
- Slow runtime performance
- Slow compilation
- Large binary size of compiled artifacts
- High disk space usage (e.g. the size of the target folder)
- Encountering compiler bugs (e.g. ICEs a.k.a. internal compiler errors or miscompilations)
- Encountering opaque/unclear compiler error messages
- Subpar IDE support (e.g. some errors are not shown or analysis is slow)
- Subpar debugging experience (e.g. missing value visualizations or async stacktraces)
- Lacking documentation of the Rust language or the standard library

Options:

- Blocks some usage of Rust for me
- Make usage of Rust harder, but does not block me
- Not an issue for me at all


### Are there any challenges not mentioned above that affect your Rust programming productivity?

Type: free form (optional)


### Which features stabilized in the past 12 months do you use the most?

The text in the parentheses shows in which Rust version was the feature stabilized.

Type: matrix (optional)

Features:

- [`array_windows` on `slice`](https://blog.rust-lang.org/2026/03/05/Rust-1.94.0/#array-windows) (1.94)
- [`if let` guards in match arms](https://blog.rust-lang.org/2026/04/16/Rust-1.95.0/#if-let-guards-in-matches) (1.95)
- [`assert_matches`](https://blog.rust-lang.org/2026/05/28/Rust-1.96.0/#assert-matching-patterns) (1.96)
- [New `Range*` types](https://blog.rust-lang.org/2026/05/28/Rust-1.96.0/#new-range-types) (1.96)
- [Defining C-variadic functions in Rust](https://blog.rust-lang.org/2026/10/01/Rust-1.99.0/#extern-c-variadics) (1.99)
- [`DropGuard`](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/#dropguard-run-a-closure-on-every-exit-path) (1.100)
- [Never type](https://github.com/rust-lang/rust/issues/35121) (1.100)
- [Allocator trait](https://github.com/rust-lang/rust/issues/32838) (Allocator trait: 1.100)

Usage:

- I use it
- I plan to use it
- I cannot use this feature yet
- I do not need this feature
- I did not know it was stabilized
- I do not know what it is

### How do you build your Rust projects?

Type: select all that apply (optional)

- I use Cargo alone
- I use some other build system alone
- I combine Cargo and another build system
- If you use Cargo with (or just use) other build systems, which ones do you use? (open response)

### From where do you download crates to build Rust projects?

Type: select all that apply (optional)

- crates.io
- Custom/local/company registry
- Mirror of crates.io
- Git repositories
- I don't know
- Other

## LLM use and current needs

### How often have you personally used a large language model (LLM) for a Rust-related task during the past 12 months?

Type: select one (optional)

- I use an LLM for all or almost all coding tasks
- Daily or nearly so
- Weekly or nearly so
- Monthly or nearly so
- Less often than monthly
- I have not used one for a Rust-related task
- Not sure / prefer not to answer

### For which Rust-related tasks did you use an LLM during the reference period you reported?

Type: select all that apply (optional)

- Learning Rust concepts or understanding existing code
- Generating, changing or refactoring code
- Diagnosing problems or fixing bugs
- Writing or improving tests
- Reviewing correctness, safety or security
- Writing or improving documentation
- Another task (optional: please specify)
- Cannot recall / prefer not to answer

### How did you interact with the LLM for those Rust-related tasks?

Type: select all that apply (optional)

- Chat or question-and-answer interaction
- Suggestions or edits inside an editor that I accepted or rejected
- Delegated tasks to an agent able to edit files or run tools in a workspace
- Another way (optional: please specify)
- Cannot identify the mode / prefer not to answer

## The Rust community

### Roughly how often do you engage in the following Rust community activities?

Type: matrix (optional)

Activities:

- Produce informational content about Rust (e.g., blogged, live streamed, made a YouTube video, presented at a conference/meetup, etc.)
- Consume informational content about Rust (e.g., blogs, live streams, YouTube videos, etc.)
- Read official Rust communication channels (e.g., This Week in Rust, the official Rust blog, the Rust Bluesky account, etc.)
- Participate in conversations about Rust on social media or websites (Hacker News, r/rust, Twitter, LinkedIn, etc.)
- Attend a Rust meetup or conference (virtual or in-person)
- Write, comment on, contribute to discussion of, or provide edits to an open RFC
- Discuss the Rust project in an official chat or forum (internals.rust-lang.org, Rust Zulip, etc.)
- Open an issue on any repo in the rust-lang GitHub organization
- Contribute code changes (including tests) to any open-source Rust project
- Contribute non-code changes (documentation, comments, etc.) to any open-source Rust project

Frequency:

- More frequently than weekly
- Weekly
- Monthly or less frequently
- Never

### What has your experience been like in the following Rust community spaces?

Type: matrix

Community Spaces:

- *Official* Rust community forums or chats (users.rust-lang.org, internals.rust-lang.org, or the Rust Zulip)
- *Unofficial* Rust community forums or chats (e.g., reddit.com/r/rust, Hacker News, the Rust *Community* Discord, etc.)
- Community focused on a specific area of Rust software development (e.g. game development, audio, etc.)
- Rust conferences
- Rust meetups or local community events
- Discussions (issues, pull requests, etc.) on a repository *inside* the rust-lang GitHub organization
- Discussions (issues, pull requests, etc.) on a repository *outside* the rust-lang GitHub organization

Choices:

- I feel welcome
- I do not feel particularly welcome or unwelcome
- I feel unwelcome
- I've never participated in this activity

### If you indicated that you did not feel welcome in the Rust community, are there any details about your experience that you would like to share with us?

Type: free form (optional)

## Rust at work

### Have you searched for a job where you would use Rust in the last year?

Type: select one

- Yes
- No [`NEXT`](#are-you-employed-full--or-part-time-including-paid-internships)

### How would you rate your most recent experience of finding a job where you would use Rust?

- I found a job where I would use Rust with little or no difficulty
- I found one with some difficulty
- I found one with great difficulty
- I am still looking
- I was unable to find a job where I would use Rust and I am no longer looking

### Are you employed full- or part-time (including paid internships)?

Type: select one

- Yes [`NEXT`](#personal-work-context)
- No [`NEXT`](#about-you)

## Personal work context

### Approximately how many total developers does your organisation employ?

Note: Don't worry about being precise here! Go with your instinct.

Type: select one (optional)

- Under 10
- 10–49
- 50–99
- 100–499
- 500–999
- 1,000–9,999
- 10,000 or more

### Is your organisation planning on hiring Rust developers in the next 12 months?

Type: select one (optional)

- Yes
- No (it is planning to hire other developers)
- No (it is not planning to hire any developers)
- I don't know

### To what extent is Rust currently being used by your organisation?

Type: select one

- My organisation makes non-trivial use of Rust (e.g., used in production or in significant tooling)
- My organisation has experimented with Rust or is considering using it
- My organisation has not seriously considered Rust for any use [`NEXT`](#about-you)
- My organisation has considered Rust but decided not to use it [`NEXT`](#about-you)
- I am unsure whether my organisation has considered using or currently uses Rust [`NEXT`](#about-you)
- My organisation does not develop software of any kind [`NEXT`](#about-you)

### Do you write or design software in your work?

Type: select one (optional)

- Yes, primarily as an individual contributor (i.e., non-manager)
- I primarily manage others who do
- No [`NEXT`](#about-you)

### Are you personally using Rust at work?

Type: select one

- Yes, for the majority of my coding
- Yes, a few times per week on average
- Yes, but I only use it occasionally
- No [`NEXT`](#about-you)

### Which of the following statements apply to your experience using Rust at work?

Type: select all that apply (optional)

- Using Rust has helped us achieve our goals
- Adopting Rust has been challenging
- Overall, adopting Rust has slowed down our team
- Using Rust has been worth the cost of adoption
- We're likely to use Rust again in the future

### Which of the following statements are reasons why you use Rust at work?

Type: select all that apply (optional)

- For its performance (i.e., speed, memory footprint, etc.) characteristics
- We need precise control over exactly how our software runs
- Its security and safety properties are important to us
- It allows us to build relatively correct and bug free software
- We find it enjoyable or fun to program in Rust
- We already know Rust so it's our default choice
- We find it easy to prototype with
- We must interact with existing Rust code

## About you

Your responses to the following questions will help our reviewers conduct cohort analyses and help us better understand the Rust community. Please answer according to your comfort level.

### Do you consider yourself a member of a group that is underrepresented or marginalized in technology?

Type: select one

- Yes [`NEXT`](#which-of-the-following-underrepresented-or-marginalized-groups-in-technology-do-you-consider-yourself-a-part-of)
- No [`NEXT`](#are-you-a-full--or-part-time-student)
- I prefer not to say [`NEXT`](#are-you-a-full--or-part-time-student)

### Which of the following underrepresented or marginalized groups in technology do you consider yourself a part of?

Type: select all that apply (optional)

- Cultural beliefs
- Disabled (physically, mentally, or otherwise)
- Neurodivergent
- Educational background
- Language
- Lesbian, gay, bisexual, queer or otherwise non-heterosexual
- Non-binary gender
- Older or younger than the average developers I know
- Political beliefs
- Racial or ethnic minority
- Religious beliefs
- Trans
- Woman or perceived as a woman
- Other (open response)

### Are you a full- or part-time student?

Type: select one (optional)

- No
- Yes, in secondary/high school
- Yes, in a bachelor's/undergraduate program
- Yes, in a master's program
- Yes, in a doctorate program
- Yes, in a vocational program
- Yes, other (open response)

### How long have you been programming (in any language, for any reason)?

Type: select one (optional)

- Less than 1 year
- Between 1 and 3 years
- Between 3 and 5 years
- Between 5 and 10 years
- More than 10 years

### Where do you live?

Type: select one (optional)

- List of countries [`NEXT`](#in-what-ways-are-you-comfortable-communicating-about-technical-topics-in-english)
- Other [`NEXT`](#as-you-selected-other-from-the-list-of-countries-above-please-enter-your-territory-of-residence-below)

### As you selected "Other" from the list of countries above, please enter your territory of residence below:

Type: free form

### In what ways are you comfortable communicating about technical topics in English?

Type: select all that apply (optional)

- I feel comfortable and capable of having a spoken technical conversation in English
- I feel comfortable and capable of having a written technical conversation in English
- I feel comfortable and capable of reading technical documentation in English
- I feel comfortable and capable of consuming a technical talk (e.g., at a conference or meetup) in English
- I feel comfortable and capable of consuming a written technical educational material (e.g., technical books, blog posts, etc.) in English

### In which language(s) are you most comfortable when consuming existing technical content (e.g. blog posts, documentation, etc.)?

**IMPORTANT**: Your answer should reflect your **preference** and **not** what you are capable of communicating in. For example, if you feel comfortable and capable of consuming technical communication in both English and Korean, but you always prefer Korean, you should *only* answer Korean as that is your preference.

Type: select all that apply (optional)

- Chinese
- English
- French
- German
- Hindi
- Japanese
- Korean
- Portuguese
- Russian
- Spanish
- Ukrainian
- Other (open response)

## Anything else?

### Is there anything else you'd like to tell us?

Type: free form (optional)
