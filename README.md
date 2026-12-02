# Hi, I'm Ambuj

I contribute to open-source **compilers** (LLVM, and now the Julia compiler) and **AI agents** (opencode, hermes-agent). I started in compilers, extending LLVM and Clang for custom hardware, then spent a decade shipping production AI. I was Head of AI at Third Bridge and founded GenMB, whose assets were acquired. I'm also a co-inventor on a U.S. patent and the author of four books.

**Open to contract and consulting work** on compilers, AI agents and LLM systems, and Julia. Reach me on [LinkedIn](https://www.linkedin.com/in/ambujagrawal/).

## Open source

Recent fixes merged upstream:

- **LLVM:** three miscompiles (a cached negation that could add poison, a switch lookup table one entry short, and a vector logic op widened so one poison lane spread to others) and two InstCombine crashes when a value comes from an `invoke` or `callbr`.
- **Julia compiler:** a codegen crash in `ccall` returning a field-less mutable struct, a segfault in `which(Tuple{})`, and `sizeof(Type{T})` throwing again as it did in 1.13.
- **rea:** two fixes to how `rea setup` registers coding-agent clients.

<!-- oss:start -->
10 pull requests merged by maintainers in 3 projects <sub>(updated 2026-12-02)</sub>

**[JuliaLang/julia](https://github.com/JuliaLang/julia)**

- [Make `sizeof(Type{T})` throw again](https://github.com/JuliaLang/julia/pull/65394)
- [codegen: fix ccall returning a field-less mutable struct](https://github.com/JuliaLang/julia/pull/65383)
- [Fix segfault in `which(Tuple{})`](https://github.com/JuliaLang/julia/pull/65393)

**[llvm/llvm-project](https://github.com/llvm/llvm-project)**

- [[InstCombine] Don't widen lanes when moving logic op out of bitcasts](https://github.com/llvm/llvm-project/pull/248056)
- [[SimplifyCFG] Count the maximum index when growing a full-range lookup table](https://github.com/llvm/llvm-project/pull/247941)
- [[SimplifyLibCalls] Fix the insertion point of sincospi calls](https://github.com/llvm/llvm-project/pull/247928)
- [[InstCombine] Fix scalarizePHI for phi inputs defined by a terminator](https://github.com/llvm/llvm-project/pull/247678)
- [[InstCombine] Cache Negator results per nsw flag](https://github.com/llvm/llvm-project/pull/247927)

**[morluto/rea](https://github.com/morluto/rea)**

- [fix(setup): follow the registration Copilot, Codex, and Kiro load](https://github.com/morluto/rea/pull/15230)
- [fix(setup): do not persist versioned launcher paths](https://github.com/morluto/rea/pull/15123)

Pull requests still in review are [listed on GitHub](https://github.com/search?q=author%3Aambujone%20is%3Apr%20is%3Aopen%20-user%3Aambujone&type=pullrequests).
<!-- oss:end -->

## Featured project

**[offline-app-doctor](https://github.com/ambujone/offline-app-doctor)** won the Localhost On-Device Agent Competition (2026). It is an autonomous on-device agent that repairs broken web apps fully offline, in a render → see → recall → heal → verify → remember loop on Chromium, Ollama and Cognee.

## Experience

- **Independent AI Engineer and Open-Source Contributor** (Nov 2026 – present). I contribute to the projects above and take on contract and consulting work.
- **Founder, GenMB** (2026). Built an AI app builder with a multi-stage LLM code-generation pipeline and self-healing error recovery, reaching 95% first-generation success. It also had a DAG workflow builder, agents and MCP connectors. GenMB's assets were acquired.
- **Head of AI Initiatives, Third Bridge** (2021–2026). Built RAG search over 65,000+ company records, cutting research time by an estimated 55%. Built agent observability that cut incident investigation time by 70%, and co-invented a patented value-chain graph.
- **Founder and CEO, ZappyAI** (2017–2021). Built process-mining ML, taken from prototype to 8 enterprise clients.
- **Front Office Developer, Citi** (2016–2017). Built a real-time pricing and risk engine for multi-asset derivatives.
- **LLVM Compiler Engineer, Blu Wireless** (2015). Built a MIPS cross-compiler with custom instructions on the LLVM backend and Clang front end.

## Patent and books

- U.S. patent [US12242521B2](https://patents.google.com/patent/US12242521B2/en), *Dynamic interactive graphing for attributes* (co-inventor)
- [*Building Software with Vibe Coding*](https://www.amazon.com/dp/9378544320) (2026)
- [*LLM Development and AI Ethics*](https://www.amazon.com/dp/B0F3CCLTBB) (2025)
- [*No-Code Artificial Intelligence*](https://www.amazon.com/dp/9355513496) (2023)
- [*Enterprise Automation with Python*](https://www.amazon.com/dp/935551137X) (2022)

All books on my [Amazon author page](https://www.amazon.com/stores/author/B0B96QNH9S).

## Recognition

- Winner, Localhost On-Device Agent Competition (2026) and OpenClaw Buildathon (2026)
- UK Exceptional Talent Visa in Digital Technology, for machine learning and compiler design
- Most Disruptive Award, UK Ministry of Justice, for algorithms that help courts deliver justice faster
- University of Bristol, BEng Computer Science and Electronics: First Class Honours, ranked first in the course
- Speaker, Money20/20 Europe (2019)
