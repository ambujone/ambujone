<h1 align="center">Ambuj A.</h1>

<p align="center"><b>AI and Compiler engineer.</b> I find out why optimizers produce wrong code and fix it at the root,<br>in LLVM and the Julia compiler. I also build compilers and AI agent tools of my own.</p>

<p align="center">
<a href="https://ambujone.github.io/frugl/"><b>Train a GPT in your browser</b></a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/ambujagrawal/">LinkedIn</a> &nbsp;·&nbsp;
Open to contract and consulting work
</p>

<p align="center"><sub>17 PRs merged upstream, 7 of them LLVM miscompile and crash fixes · Previously Head of AI Initiatives at Third Bridge · US patent · 4 books</sub></p>

## What I'm building

### [frugl](https://github.com/ambujone/frugl): a compiler that trains GPT models on a laptop CPU

<img src="assets/frugl-tinystories.svg" width="860" alt="frugl training a 7.6M-parameter GPT on TinyStories: the loss falls from 10.85 to 2.10 over 12,000 steps and the model writes a short story. Real log, sped up.">

You write the model, the loss and the optimizer. frugl derives the backward pass, plans every buffer of the training step ahead of time and emits C. This is the whole attention layer of its GPT-2:

```rust
fn attention(qkv: f32[B, T, 3*C]) -> f32[B, T, C] {
  let q = qkv[:, :, 0:C    ].reshape(B, T, NH, HS).permute(0, 2, 1, 3);
  let k = qkv[:, :, C:2*C  ].reshape(B, T, NH, HS).permute(0, 2, 1, 3);
  let v = qkv[:, :, 2*C:3*C].reshape(B, T, NH, HS).permute(0, 2, 1, 3);
  let p = softmax(causal_mask(q @ k.T * (1.0 / sqrt(HS))), -1);
  return (p @ v).permute(0, 2, 1, 3).reshape(B, T, C);
}
```

- Trained a 7.6M-param GPT on TinyStories in 85 minutes on a MacBook CPU. Validation loss fell from 10.85 to 2.13 and it writes short children's stories.
- Plans a GPT-2 124M training step in 1.93 GiB of memory. With the GPT-2 weights loaded, it matches the logits, loss and gradients that llm.c checks its own trainer against.
- Give it a memory budget and it recomputes activations to fit, picking the plan with the least extra work, or tells you exactly why the step does not fit and what would make it fit.
- About 18,000 lines of Rust with no third-party crates. It also trains on Apple GPUs with Metal. Working on now: GPT-2 124M on the GPU.

### [irsmith](https://github.com/ambujone/irsmith): an MCP server that lets coding agents debug compiler crashes

It runs your own LLVM, MLIR or CIRCT build, shrinks a crash to a small reproducer, shows which pass broke the IR, checks transforms with Alive2, bisects to the commit and finds duplicate issues. One run on a real InstCombine crash, sped up:

<img src="assets/irsmith-demo.svg" width="860" alt="irsmith driven over MCP on llvm/llvm-project#248279, played 4x faster: run finds the InstCombine assertion, reduce shrinks the input from 154 to 53 lines in 40.0 s, diff_passes shows the last pass that finished and find_duplicates ranks #173177 at 0.91 and #248279 at 0.87">

`uvx irsmith` · listed in the [official MCP registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=irsmith)

## Merged upstream

Most of my upstream work is compiler correctness: finding why an optimization produces wrong code or crashes, and fixing it at the root with a small regression test. In LLVM that meant three miscompiles (a cached negation that could add poison, a switch lookup table one entry short, and a vector logic op widened so one poison lane spread to others) and four crashes, most of them when a value comes from an `invoke` or `callbr`.

<!-- oss:start -->
17 pull requests merged by maintainers in 8 projects <sub>(updated 2026-12-05)</sub>

**[llvm/llvm-project](https://github.com/llvm/llvm-project)**

- [[InstCombine] Fix phi slicing for inputs defined by a terminator](https://github.com/llvm/llvm-project/pull/248106)
- [[FunctionAttrs] Check for overflow when shifting callee initializes ranges](https://github.com/llvm/llvm-project/pull/247677)
- [[InstCombine] Don't widen lanes when moving logic op out of bitcasts](https://github.com/llvm/llvm-project/pull/248056)
- [[SimplifyCFG] Count the maximum index when growing a full-range lookup table](https://github.com/llvm/llvm-project/pull/247941)
- [[SimplifyLibCalls] Fix the insertion point of sincospi calls](https://github.com/llvm/llvm-project/pull/247928)
- [[InstCombine] Fix scalarizePHI for phi inputs defined by a terminator](https://github.com/llvm/llvm-project/pull/247678)
- [[InstCombine] Cache Negator results per nsw flag](https://github.com/llvm/llvm-project/pull/247927)

**[JuliaLang/julia](https://github.com/JuliaLang/julia)**

- [Make `sizeof(Type{T})` throw again](https://github.com/JuliaLang/julia/pull/65394)
- [Fix segfault in `which(Tuple{})`](https://github.com/JuliaLang/julia/pull/65393)
- [codegen: fix ccall returning a field-less mutable struct](https://github.com/JuliaLang/julia/pull/65383)

**[morluto/rea](https://github.com/morluto/rea)**

- [fix(setup): follow the registration Copilot, Codex, and Kiro load](https://github.com/morluto/rea/pull/15230)
- [fix(setup): do not persist versioned launcher paths](https://github.com/morluto/rea/pull/15123)

**[astral-sh/ruff](https://github.com/astral-sh/ruff)**

- [[ty] Report IPython escape commands in type expressions instead of panicking](https://github.com/astral-sh/ruff/pull/31238)

**[EnzymeAD/Enzyme.jl](https://github.com/EnzymeAD/Enzyme.jl)**

- [Fix `UndefVarError: vaEltypes not defined` when Enzyme is loaded without a package image](https://github.com/EnzymeAD/Enzyme.jl/pull/4151)

**[JuliaSymbolics/SymbolicUtils.jl](https://github.com/JuliaSymbolics/SymbolicUtils.jl)**

- [fix: constant fold the top-level call in `IRSubstituter`](https://github.com/JuliaSymbolics/SymbolicUtils.jl/pull/1215)

**[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)**

- [fix(file-tools): read_file on an open SQLite database keeps the process's locks](https://github.com/NousResearch/hermes-agent/pull/162974)

**[SciML/NonlinearSolve.jl](https://github.com/SciML/NonlinearSolve.jl)**

- [Fix the normal-form damped Jacobian cache for immutable JᵀJ](https://github.com/SciML/NonlinearSolve.jl/pull/1420)
<!-- oss:end -->

## Before this

- **Independent AI engineer and open-source contributor** (Nov 2026 – present): the work above, plus contract and consulting work.
- **Founder, GenMB** (2026): an AI app builder with a multi-stage LLM code-generation pipeline and self-healing error recovery, reaching 95% first-generation success. GenMB's assets were acquired.
- **Head of AI Initiatives, Third Bridge** (2021–2026): RAG search over 65,000+ company records, cutting research time by an estimated 55%. Agent observability that cut incident investigation time by 70%. Co-inventor of a patented value-chain graph.
- **Founder and CEO, ZappyAI** (2017–2021): process-mining ML, from prototype to 8 enterprise clients.
- **Front Office Developer, Citi** (2016–2017): a real-time pricing and risk engine for multi-asset derivatives.
- **LLVM Compiler Engineer, Blu Wireless** (2015): a MIPS cross-compiler with custom instructions on the LLVM backend and Clang front end.

## Patent, books and awards

- U.S. patent [US12242521B2](https://patents.google.com/patent/US12242521B2/en), *Dynamic interactive graphing for attributes* (co-inventor)
- Books: [*Building Software with Vibe Coding*](https://www.amazon.com/dp/9378544320) (2026), [*LLM Development and AI Ethics*](https://www.amazon.com/dp/B0F3CCLTBB) (2025), [*No-Code Artificial Intelligence*](https://www.amazon.com/dp/9355513496) (2023) and [*Enterprise Automation with Python*](https://www.amazon.com/dp/935551137X) (2022). See my [author page](https://www.amazon.com/stores/author/B0B96QNH9S).
- Winner, Localhost On-Device Agent Competition (2026) with [offline-app-doctor](https://github.com/ambujone/offline-app-doctor), an agent that repairs broken web apps fully offline
- Winner, OpenClaw Buildathon (2026)
- UK Exceptional Talent Visa in Digital Technology, for machine learning and compiler design
- Most Disruptive Award, UK Ministry of Justice, for algorithms that help courts deliver justice faster
- University of Bristol, BEng Computer Science and Electronics: First Class Honours, ranked first in the course
- Speaker, Money20/20 Europe (2019)
