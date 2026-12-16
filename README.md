<h1 align="center">Ambuj A.</h1>

<p align="center"><b>Compiler and AI engineer.</b> I fix wrong-code bugs in LLVM and the Julia compiler<br>and I build <a href="https://github.com/ambujone/frugl">frugl</a>, a language that fine-tunes all 1.2 billion weights of Llama 3.2 1B on a MacBook Air.</p>

<p align="center">Fixes merged by the maintainers of <b>LLVM</b>, <b>Julia</b>, <b>Nous Research</b>'s Hermes Agent, <b>Astral</b>'s ty and <b>REA</b></p>

<p align="center">
<a href="https://ambujone.github.io/frugl/"><b>Try frugl in your browser</b></a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/ambujaa/">LinkedIn</a> &nbsp;·&nbsp;
Open to contract work: compilers, ML systems and AI agents &nbsp;·&nbsp;
<a href="https://github.com/ambujone/frugl#for-teams">Free frugl pilots for teams</a>
</p>

<p align="center"><sub>Previously Head of AI Initiatives at Third Bridge · US patent · 4 books · UK Exceptional Talent visa</sub></p>

## Merged upstream

Most of my upstream work is compiler correctness: finding why an optimization produces wrong code or crashes and fixing it at the root. In LLVM that meant five miscompiles (a cached negation that could add poison, a switch lookup table one entry short, a vector logic op widened so one poison lane spread to others, a vector index above 2^32 that read the wrong lane and an interpolation pattern that folded to a wrong constant) and crashes when a value comes from an `invoke` or `callbr`.

<!-- oss:start -->
- **[LLVM](https://github.com/llvm/llvm-project)** [![stars](https://img.shields.io/github/stars/llvm/llvm-project?style=flat&color=gold&label=%E2%98%85)](https://github.com/llvm/llvm-project) [14 fixes](https://github.com/llvm/llvm-project/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): miscompiles and crashes in the optimizer
- **[Julia](https://github.com/JuliaLang/julia)** [![stars](https://img.shields.io/github/stars/JuliaLang/julia?style=flat&color=gold&label=%E2%98%85)](https://github.com/JuliaLang/julia) [8 fixes](https://github.com/JuliaLang/julia/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): the compiler and codegen
- **[REA](https://github.com/morluto/rea)** [![stars](https://img.shields.io/github/stars/morluto/rea?style=flat&color=gold&label=%E2%98%85)](https://github.com/morluto/rea) [5 fixes](https://github.com/morluto/rea/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): reverse engineering for agents
- **[ruvnet/ruflo](https://github.com/ruvnet/ruflo)** [![stars](https://img.shields.io/github/stars/ruvnet/ruflo?style=flat&color=gold&label=%E2%98%85)](https://github.com/ruvnet/ruflo) [2 fixes](https://github.com/ruvnet/ruflo/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged)
- **[Enzyme.jl](https://github.com/EnzymeAD/Enzyme.jl)** [![stars](https://img.shields.io/github/stars/EnzymeAD/Enzyme.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/EnzymeAD/Enzyme.jl) [2 fixes](https://github.com/EnzymeAD/Enzyme.jl/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): automatic differentiation
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** [![stars](https://img.shields.io/github/stars/NousResearch/hermes-agent?style=flat&color=gold&label=%E2%98%85)](https://github.com/NousResearch/hermes-agent) [1 fix](https://github.com/NousResearch/hermes-agent/pull/162974): Nous Research's agent
- **[jaywcjlove/awesome-mac](https://github.com/jaywcjlove/awesome-mac)** [![stars](https://img.shields.io/github/stars/jaywcjlove/awesome-mac?style=flat&color=gold&label=%E2%98%85)](https://github.com/jaywcjlove/awesome-mac) [1 fix](https://github.com/jaywcjlove/awesome-mac/pull/5917)
- **[ty](https://github.com/astral-sh/ruff)** [![stars](https://img.shields.io/github/stars/astral-sh/ruff?style=flat&color=gold&label=%E2%98%85)](https://github.com/astral-sh/ruff) [1 fix](https://github.com/astral-sh/ruff/pull/31238): Astral's Python type checker
- **[iree-org/iree](https://github.com/iree-org/iree)** [![stars](https://img.shields.io/github/stars/iree-org/iree?style=flat&color=gold&label=%E2%98%85)](https://github.com/iree-org/iree) [1 fix](https://github.com/iree-org/iree/pull/25371)
- **[SymbolicUtils.jl](https://github.com/JuliaSymbolics/SymbolicUtils.jl)** [![stars](https://img.shields.io/github/stars/JuliaSymbolics/SymbolicUtils.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/JuliaSymbolics/SymbolicUtils.jl) [1 fix](https://github.com/JuliaSymbolics/SymbolicUtils.jl/pull/1215): symbolic computing
- **[NonlinearSolve.jl](https://github.com/SciML/NonlinearSolve.jl)** [![stars](https://img.shields.io/github/stars/SciML/NonlinearSolve.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/SciML/NonlinearSolve.jl) [1 fix](https://github.com/SciML/NonlinearSolve.jl/pull/1420): SciML solvers
- **[DataInterpolations.jl](https://github.com/SciML/DataInterpolations.jl)** [![stars](https://img.shields.io/github/stars/SciML/DataInterpolations.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/SciML/DataInterpolations.jl) [1 fix](https://github.com/SciML/DataInterpolations.jl/pull/638): SciML interpolation
- **[Wren.jl](https://github.com/JuliaBayes/Wren.jl)** [![stars](https://img.shields.io/github/stars/JuliaBayes/Wren.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/JuliaBayes/Wren.jl) [1 fix](https://github.com/JuliaBayes/Wren.jl/pull/427): probabilistic programming
<!-- oss:end -->

## What I'm building

### [frugl](https://github.com/ambujone/frugl): a language and compiler for training and running LLMs in the memory you have

Here a small chat model learns to talk like a pirate:

<picture>
  <source media="(max-width: 600px)" srcset="assets/frugl-demo-phone.svg">
  <img src="assets/frugl-demo.svg" width="830" alt="A terminal: frugl new writes SmolLM2-135M-Instruct as a program and a small edit adds a trainable gain to each MLP neuron. frugl plan refuses the training step at 450 MiB (34 MiB over) and names the allow line that makes it fit. With that line it plans 447 MiB instead of 1.13 GiB. After a short fine-tune on 207 pirate chats the model answers 'Where should I go on holiday?' with 'Arr, I recommend the island of Tortuga, matey, where the gold doubloons are worth a king's ransom.'">
</picture>

*Training and the two compile waits are sped up. The question was picked from 10.*

- **Fine-tunes all 1.2 billion weights of Llama 3.2 1B on a fanless 16 GB MacBook Air.** frugl uses bf16 activations and int8 optimizer state to plan the training step in 8.25 GiB instead of 15.40 GiB.
- **Trains GPT-2 124M in 3.13 GiB.** Eager PyTorch takes 6.90 GiB ([how it was measured](https://github.com/ambujone/frugl/blob/main/docs/memory-planning.md#measured-against-pytorch)).
- **Tells you before training starts whether a step fits your memory budget** and what to change if it doesn't.
- **Fine-tunes Qwen3-8B on a free Kaggle T4.** With 4-bit frozen weights (QLoRA) the step plans 12.90 GiB and peaks at 13,363 MiB on the 16 GB GPU.
- **Runs models too, and fast.** New in [v0.5.4](https://github.com/ambujone/frugl/releases/tag/v0.5.4): Qwen3-8B with 4-bit weights generates 28.5 tokens per second on a free T4 (up from 2.9). `frugl chat` talks to SmolLM2, Qwen3 and Gemma 3 from their Hugging Face files, and `frugl serve` serves them to OpenAI clients.
- **Trains a small model on a team's private data and hardware and scores it with their own tests or tools.** Early pilots for teams are free ([details](https://github.com/ambujone/frugl#for-teams)).
- **Compiles to C, Metal or CUDA.** Written in Rust with no third-party crates.

**[Check your own model in the browser](https://ambujone.github.io/frugl/)** or [try frugl on your computer in 5 minutes](https://github.com/ambujone/frugl#try-it-in-5-minutes).

You write the model, the loss and the optimizer. frugl derives the backward pass. This is the attention function of its GPT-2:

```rust
fn attention(qkv: f32[B, T, 3*C]) -> f32[B, T, C] {
  let q = qkv[:, :, 0:C    ].reshape(B, T, NH, HS).permute(0, 2, 1, 3);
  let k = qkv[:, :, C:2*C  ].reshape(B, T, NH, HS).permute(0, 2, 1, 3);
  let v = qkv[:, :, 2*C:3*C].reshape(B, T, NH, HS).permute(0, 2, 1, 3);
  let p = softmax(causal_mask(q @ k.T * (1.0 / sqrt(HS))), -1);
  return (p @ v).permute(0, 2, 1, 3).reshape(B, T, C);
}
```

### [irsmith](https://github.com/ambujone/irsmith): an MCP server that lets coding agents debug compiler crashes

It runs your own LLVM, MLIR or CIRCT build, shrinks a crash to a small reproducer, shows which pass broke the IR, checks transforms with Alive2, bisects to the commit and finds duplicate issues. One sped-up run on a real InstCombine crash:

<img src="assets/irsmith-demo.svg" width="860" alt="irsmith driven over MCP on llvm/llvm-project#248279, played 4x faster: run finds the InstCombine assertion, reduce shrinks the input from 154 to 53 lines in 40.0 s, diff_passes shows the last pass that finished and find_duplicates ranks #173177 at 0.91 and #248279 at 0.87">

`uvx irsmith` · listed in the [official MCP registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=irsmith)

## Before this

- **Independent AI engineer and open-source contributor** (Nov 2026 – present): the work above plus contract and consulting work.
- **Founder, GenMB** (2026): an AI app builder with a multi-stage LLM code-generation pipeline and self-healing error recovery. It reached 95% first-generation success. GenMB's assets were acquired.
- **Head of AI Initiatives, Third Bridge** (2021–2026): RAG search over 65,000+ company records that cut research time by an estimated 55%. Agent observability that cut incident investigation time by 70%. Co-inventor of a patented value-chain graph.
- **Founder and CEO, ZappyAI** (2017–2021): process-mining ML taken from prototype to 8 enterprise clients.
- **Front Office Developer, Citi** (2016–2017): a real-time pricing and risk engine for multi-asset derivatives.
- **LLVM Compiler Engineer, Blu Wireless** (2015): a MIPS cross-compiler with custom instructions on the LLVM backend and Clang front end.

## Patent, books and awards

- U.S. patent [US12242521B2](https://patents.google.com/patent/US12242521B2/en), *Dynamic interactive graphing for attributes* (co-inventor)
- Books: [*Building Software with Vibe Coding*](https://www.amazon.com/dp/9378544320) (2026), [*LLM Development and AI Ethics*](https://www.amazon.com/dp/B0F3CCLTBB) (2025), [*No-Code Artificial Intelligence*](https://www.amazon.com/dp/9355513496) (2023) and [*Enterprise Automation with Python*](https://www.amazon.com/dp/935551137X) (2022). See my [author page](https://www.amazon.com/stores/author/B0B96QNH9S).
- Winner, Localhost On-Device Agent Competition (2026) with [offline-app-doctor](https://github.com/ambujone/offline-app-doctor), an agent that repairs broken web apps fully offline
- Winner, OpenClaw Buildathon (2026)
- UK Exceptional Talent Visa in Digital Technology for machine learning and compiler design
- Most Disruptive Award from the UK Ministry of Justice for algorithms that help courts deliver justice faster
- University of Bristol, BEng Computer Science and Electronics: First Class Honours and ranked first in the course
- Speaker, Money20/20 Europe (2019)
