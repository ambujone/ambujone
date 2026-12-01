# Hi, I'm Ambuj 👋

I contribute to open-source **Julia compiler tooling** and **AI coding agents**. I started in compilers, extending LLVM and Clang for custom hardware, then spent a decade shipping production AI. I was Head of AI at Third Bridge and founded GenMB, whose assets were acquired. I'm also a co-inventor on a U.S. patent and the author of four books.

**Open to contract and consulting work** on Julia, compilers, and LLM and agent systems. Reach me on [LinkedIn](https://www.linkedin.com/in/ambujagrawal/).

## Open source

Work in progress; these pull requests are open and under review, not yet merged:

- **Julia model compilation:** [StateSelection.jl](https://github.com/JuliaComputing/StateSelection.jl) (JuliaHub). Exact Bareiss factorization past integer overflow, and per-site linear-solve caches for ModelingToolkit models.
- **Julia debugging:** [JuliaInterpreter.jl](https://github.com/JuliaDebug/JuliaInterpreter.jl). Breakpoint signatures that match the actual call, not just the method.
- **JuliaHub platform:** [JuliaHub.jl](https://github.com/JuliaComputing/JuliaHub.jl). A registry sync API and job waits with a strict time limit.
- **Julia compiler and autodiff:** [julia](https://github.com/JuliaLang/julia), [Enzyme.jl](https://github.com/EnzymeAD/Enzyme.jl), [Lux.jl](https://github.com/LuxDL/Lux.jl) and [NonlinearSolve.jl](https://github.com/SciML/NonlinearSolve.jl). A codegen fix for `ccall` with field-less mutable return types, and correctness fixes in reverse-mode rules, weight normalization and Jacobian caches.
- **AI coding agents:** [opencode](https://github.com/anomalyco/opencode) and [hermes-agent](https://github.com/NousResearch/hermes-agent). Config resilience, clean provider requests and correct tool schemas.

<!-- oss:start -->
**2 merged · 21 in review · 11 projects** <sub>(updated 2026-12-01)</sub>

| Project | Merged | In review | Recent work |
|---|:---:|:---:|---|
| [morluto/rea](https://github.com/morluto/rea) | 2 | 0 | ✅ [fix(setup): follow the registration Copilot, Codex, and Kiro load](https://github.com/morluto/rea/pull/15230)<br>✅ [fix(setup): do not persist versioned launcher paths](https://github.com/morluto/rea/pull/15123) |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 0 | 5 | 🔍 [fix(process): register an owned child's group before it execs](https://github.com/NousResearch/hermes-agent/pull/162238)<br>🔍 [fix(kanban): keep a scratch workspace until its worker has exited](https://github.com/NousResearch/hermes-agent/pull/161527)<br>🔍 [fix(providers): keep attribution headers on a named providers entry](https://github.com/NousResearch/hermes-agent/pull/161536) |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 0 | 3 | 🔍 [fix(core): start persistent terminal shells as login shells](https://github.com/anomalyco/opencode/pull/67462)<br>🔍 [fix(ai): drop NUL bytes before a provider request](https://github.com/anomalyco/opencode/pull/67156)<br>🔍 [fix(core): keep an agent when one permission rule is invalid](https://github.com/anomalyco/opencode/pull/67157) |
| [JuliaComputing/JuliaHub.jl](https://github.com/JuliaComputing/JuliaHub.jl) | 0 | 3 | 🔍 [Show that memory in Job inputs is per vCPU](https://github.com/JuliaComputing/JuliaHub.jl/pull/197)<br>🔍 [fix: add maxtime to wait_job and improve exposed job startup/error handling](https://github.com/JuliaComputing/JuliaHub.jl/pull/196)<br>🔍 [Add experimental registry sync API](https://github.com/JuliaComputing/JuliaHub.jl/pull/194) |
| [JuliaComputing/StateSelection.jl](https://github.com/JuliaComputing/StateSelection.jl) | 0 | 3 | 🔍 [fix(ModelingToolkitTearing): use per-site LinearCache for inline linear SCCs](https://github.com/JuliaComputing/StateSelection.jl/pull/196)<br>🔍 [Require joint linearity before inlining an SCC as a linear system](https://github.com/JuliaComputing/StateSelection.jl/pull/200)<br>🔍 [Continue Bareiss factorization in BigInt after integer overflow](https://github.com/JuliaComputing/StateSelection.jl/pull/194) |
| [EnzymeAD/Enzyme.jl](https://github.com/EnzymeAD/Enzyme.jl) | 0 | 2 | 🔍 [Fix splatting a Set (or other non-indexable iterable) in a differentiated function](https://github.com/EnzymeAD/Enzyme.jl/pull/4149)<br>🔍 [Fix hvcat_fill! reverse rule for complex entries and batch width > 1](https://github.com/EnzymeAD/Enzyme.jl/pull/4148) |
| [JuliaDebug/JuliaInterpreter.jl](https://github.com/JuliaDebug/JuliaInterpreter.jl) | 0 | 1 | 🔍 [Make breakpoint signatures apply to the call, not only the method](https://github.com/JuliaDebug/JuliaInterpreter.jl/pull/798) |
| [JuliaLang/julia](https://github.com/JuliaLang/julia) | 0 | 1 | 🔍 [codegen: fix ccall returning a field-less mutable struct](https://github.com/JuliaLang/julia/pull/65383) |
| [JuliaSymbolics/SymbolicUtils.jl](https://github.com/JuliaSymbolics/SymbolicUtils.jl) | 0 | 1 | 🔍 [fix: detect Int64 overflow in expand and retry with BigInt coefficients](https://github.com/JuliaSymbolics/SymbolicUtils.jl/pull/1211) |
| [LuxDL/Lux.jl](https://github.com/LuxDL/Lux.jl) | 0 | 1 | 🔍 [fix(WeightNorm): pair dims with which_params order in initialparameters](https://github.com/LuxDL/Lux.jl/pull/1883) |
| [SciML/NonlinearSolve.jl](https://github.com/SciML/NonlinearSolve.jl) | 0 | 1 | 🔍 [Fix the normal-form damped Jacobian cache for immutable JᵀJ](https://github.com/SciML/NonlinearSolve.jl/pull/1420) |
<!-- oss:end -->

## Featured project

**[offline-app-doctor](https://github.com/ambujone/offline-app-doctor)** won the Localhost On-Device Agent Competition (2026). It is an autonomous on-device agent that repairs broken web apps fully offline, in a render → see → recall → heal → verify → remember loop on Chromium, Ollama and Cognee.

## Experience

- **Independent AI Engineer and Open-Source Contributor** (Nov 2026 – present). I contribute to the projects above and take on contract and consulting work.
- **Founder, GenMB** (2026). Built an AI app builder with a multi-stage LLM code-generation pipeline and self-healing error recovery, reaching 95% first-generation success. It also had a DAG workflow builder, agents and MCP connectors. GenMB's assets were acquired.
- **Head of AI Initiatives, Third Bridge** (2021–2026). Built RAG search over 65,000+ company records, cutting research time by an estimated 55%. Built agent observability that cut incident investigation time by 70%, and co-invented a patented value-chain graph.
- **AI Advisor, Rakuten Mobile** (2024). Delivered predictive analytics and customer-service automation that lifted retention KPIs by 14%.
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
