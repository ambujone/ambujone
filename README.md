# Hi, I'm Ambuj 👋

I contribute to open-source **compilers** (LLVM, and now the Julia compiler) and **AI agents** (opencode, hermes-agent). I started in compilers, extending LLVM and Clang for custom hardware, then spent a decade shipping production AI. I was Head of AI at Third Bridge and founded GenMB, whose assets were acquired. I'm also a co-inventor on a U.S. patent and the author of four books.

**Open to contract and consulting work** on compilers, AI agents and LLM systems, and Julia. Reach me on [LinkedIn](https://www.linkedin.com/in/ambujagrawal/).

## Open source

Work in progress; these pull requests are open and under review, not yet merged:

- **Julia debugging:** [JuliaInterpreter.jl](https://github.com/JuliaDebug/JuliaInterpreter.jl). Breakpoint signatures that match the actual call, not just the method.
- **Julia compiler and autodiff:** [julia](https://github.com/JuliaLang/julia), [Enzyme.jl](https://github.com/EnzymeAD/Enzyme.jl), [Lux.jl](https://github.com/LuxDL/Lux.jl) and [NonlinearSolve.jl](https://github.com/SciML/NonlinearSolve.jl). A codegen fix for `ccall` with field-less mutable return types, and correctness fixes in reverse-mode rules, weight normalization and Jacobian caches.
- **AI coding agents:** [opencode](https://github.com/anomalyco/opencode) and [hermes-agent](https://github.com/NousResearch/hermes-agent). Config resilience, clean provider requests and correct tool schemas.

<!-- oss:start -->
**3 merged · 32 in review · 16 projects** <sub>(updated 2026-12-02)</sub>

| Project | Merged | In review | Recent work |
|---|:---:|:---:|---|
| [morluto/rea](https://github.com/morluto/rea) | 2 | 0 | ✅ [fix(setup): follow the registration Copilot, Codex, and Kiro load](https://github.com/morluto/rea/pull/15230)<br>✅ [fix(setup): do not persist versioned launcher paths](https://github.com/morluto/rea/pull/15123) |
| [JuliaLang/julia](https://github.com/JuliaLang/julia) | 1 | 5 | ✅ [Fix segfault in `which(Tuple{})`](https://github.com/JuliaLang/julia/pull/65393)<br>🔍 [Make `sizeof(Type{T})` throw again](https://github.com/JuliaLang/julia/pull/65394)<br>🔍 [codegen: allow GC lowering to load derived pointers from constant tables](https://github.com/JuliaLang/julia/pull/65389) |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 0 | 5 | 🔍 [fix(delegate): a stop during background admission reaches the accepted subagent](https://github.com/NousResearch/hermes-agent/pull/162437)<br>🔍 [fix(process): register an owned child's group before it execs](https://github.com/NousResearch/hermes-agent/pull/162238)<br>🔍 [fix(kanban): keep a scratch workspace until its worker has exited](https://github.com/NousResearch/hermes-agent/pull/161527) |
| [EnzymeAD/Enzyme.jl](https://github.com/EnzymeAD/Enzyme.jl) | 0 | 4 | 🔍 [Fix `UndefVarError: vaEltypes not defined` when Enzyme is loaded without a package image](https://github.com/EnzymeAD/Enzyme.jl/pull/4151)<br>🔍 [Fix wrong primals and zero derivatives for Complex{Float32} inv and sqrt](https://github.com/EnzymeAD/Enzyme.jl/pull/4150)<br>🔍 [Fix splatting a Set (or other non-indexable iterable) in a differentiated function](https://github.com/EnzymeAD/Enzyme.jl/pull/4149) |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 0 | 3 | 🔍 [fix(core): keep guarded plugins when a package reuses their ID](https://github.com/anomalyco/opencode/pull/67537)<br>🔍 [fix(tui): show every file in a multi-file edit permission](https://github.com/anomalyco/opencode/pull/67535)<br>🔍 [fix(ai): drop NUL bytes before a provider request](https://github.com/anomalyco/opencode/pull/67156) |
| [JuliaDebug/Cthulhu.jl](https://github.com/JuliaDebug/Cthulhu.jl) | 0 | 2 | 🔍 [TypedSyntax: look through `Const` statements when scanning for used values](https://github.com/JuliaDebug/Cthulhu.jl/pull/720)<br>🔍 [Ignore VirtualMethodMatchInfo when collecting callsites](https://github.com/JuliaDebug/Cthulhu.jl/pull/719) |
| [llvm/llvm-project](https://github.com/llvm/llvm-project) | 0 | 2 | 🔍 [[InstCombine] Don't scalarize a vector phi fed by a terminator](https://github.com/llvm/llvm-project/pull/247678)<br>🔍 [[FunctionAttrs] Check for overflow when shifting callee initializes ranges](https://github.com/llvm/llvm-project/pull/247677) |
| [LuxDL/Lux.jl](https://github.com/LuxDL/Lux.jl) | 0 | 2 | 🔍 [fix: rotate only the first `dim` features in RotaryPositionalEmbedding](https://github.com/LuxDL/Lux.jl/pull/1885)<br>🔍 [fix(WeightNorm): pair dims with which_params order in initialparameters](https://github.com/LuxDL/Lux.jl/pull/1883) |
| [SciML/DataInterpolations.jl](https://github.com/SciML/DataInterpolations.jl) | 0 | 2 | 🔍 [Fix ConstantInterpolation derivative outside the data range](https://github.com/SciML/DataInterpolations.jl/pull/638)<br>🔍 [Fix QuadraticSpline integral on non-uniform grids](https://github.com/SciML/DataInterpolations.jl/pull/637) |
| [JuliaDebug/JuliaInterpreter.jl](https://github.com/JuliaDebug/JuliaInterpreter.jl) | 0 | 1 | 🔍 [Make breakpoint signatures apply to the call, not only the method](https://github.com/JuliaDebug/JuliaInterpreter.jl/pull/798) |
| [JuliaDebug/LoweredCodeUtils.jl](https://github.com/JuliaDebug/LoweredCodeUtils.jl) | 0 | 1 | 🔍 [Walk back to the slot assignment of anonymous type variables in signatures](https://github.com/JuliaDebug/LoweredCodeUtils.jl/pull/177) |
| [JuliaSymbolics/SymbolicUtils.jl](https://github.com/JuliaSymbolics/SymbolicUtils.jl) | 0 | 1 | 🔍 [fix: detect Int64 overflow in expand and retry with BigInt coefficients](https://github.com/JuliaSymbolics/SymbolicUtils.jl/pull/1211) |
| [SciML/DiffEqNoiseProcess.jl](https://github.com/SciML/DiffEqNoiseProcess.jl) | 0 | 1 | 🔍 [Support Unitful time in fixed-step noise setup](https://github.com/SciML/DiffEqNoiseProcess.jl/pull/353) |
| [SciML/LinearSolve.jl](https://github.com/SciML/LinearSolve.jl) | 0 | 1 | 🔍 [Normalize tolerances in update_tolerances! like init does](https://github.com/SciML/LinearSolve.jl/pull/1482) |
| [SciML/NonlinearSolve.jl](https://github.com/SciML/NonlinearSolve.jl) | 0 | 1 | 🔍 [Fix the normal-form damped Jacobian cache for immutable JᵀJ](https://github.com/SciML/NonlinearSolve.jl/pull/1420) |
| [SciML/OrdinaryDiffEq.jl](https://github.com/SciML/OrdinaryDiffEq.jl) | 0 | 1 | 🔍 [Unwrap operator mass matrices before building a concrete W](https://github.com/SciML/OrdinaryDiffEq.jl/pull/5127) |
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
