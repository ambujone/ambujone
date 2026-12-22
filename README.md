<h1 align="center">Ambuj A.</h1>

<h3 align="center">I make big AI work on small computers and I publish the proof.</h3>

<p align="center">I built <a href="https://github.com/ambujone/frugl"><b>frugl</b></a>, an open-source language and compiler that trains AI models on your own computer.<br>Its add-on <a href="https://github.com/ambujone/promptjit"><b>promptjit</b></a> moves work from a big AI to your own small one.</p>

<p align="center">
<a href="https://ambujone.github.io/frugl/teach.html"><b>Teach a tiny AI in your browser</b></a> &nbsp;·&nbsp;
<a href="https://x.com/ambujone">X</a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/ambujaa/">LinkedIn</a>
</p>

<table>
<tr>
<td width="50%" valign="top"><h2>274 right against 151</h2>A tiny AI that I trained beat one <b>60 times its size</b> at understanding requests to a home assistant. Both got the same 400 requests. The large one only got a prompt.<br><br><a href="https://ambujone.github.io/frugl/jobs.html"><b>Read every answer</b></a></td>
<td width="50%" valign="top"><h2>55% off the AI bill</h2>A tiny AI read 124 of 187 real receipts and Claude Opus read the hard ones. Together they got <b>167 right</b>. Claude Opus alone got 169.<br><br><a href="https://ambujone.github.io/promptjit/"><b>See what you could save</b></a></td>
</tr>
<tr>
<td valign="top"><h2>42 to 282 right</h2>That is what <b>250 old support chats</b> did for a tiny AI on 400 new ones. The best prompt that I tried got 190.<br><br><a href="https://ambujone.github.io/frugl/business.html"><b>Try to beat it</b></a></td>
<td valign="top"><h2>15.4 to 8.3 GiB</h2>The memory to train all <b>1.2 billion weights</b> of Llama 3.2 1B, before and after frugl planned it. Then it ran on a MacBook Air with no fan.<br><br><a href="https://ambujone.github.io/frugl/"><b>Check your own model</b></a></td>
</tr>
<tr>
<td valign="top"><h2>0 servers</h2>Watch an AI learn to invent names <b>inside one browser tab</b>. Your own computer does the work. There is no login and nothing to install.<br><br><a href="https://ambujone.github.io/frugl/teach.html"><b>Teach it yourself</b></a></td>
<td valign="top"><h2>20+ compiler fixes</h2>Merged by the maintainers of <b>LLVM</b> and <b>Julia</b>. Others are in <b>Nous Research</b>'s Hermes Agent, <b>Astral</b>'s ty and <b>IREE</b>.<br><br><a href="#merged-upstream"><b>See the fixes</b></a></td>
</tr>
</table>

<p align="center"><sub>The first three results are one run each on public data. The links show how they were measured.</sub></p>

<p align="center"><sub>Previously Head of AI Initiatives at Third Bridge · US patent · 4 books · UK Exceptional Talent visa<br>Open to contract work: compilers, ML systems and AI agents</sub></p>

## What I built

### [frugl](https://github.com/ambujone/frugl): train your own AI model on your laptop

Show a small open model some example chats and it learns to answer your way. No cloud GPU and no API key. Your data stays on your machine.

**"Where should I go on holiday?"**

| Before | After 48 seconds of training on a MacBook Air |
|---|---|
| "Where to go on holiday can vary greatly depending on your preferences, budget, and interests. ..." | **"Arr, choose a port on the open sea, or a small island on the mainland."** |

- **Free to try with nothing to install.** [Teach a model with support chats on Google Colab](https://colab.research.google.com/github/ambujone/frugl/blob/main/notebooks/support.ipynb) in 24 minutes. In my run it went from 42 to 274 of 400 right.
- **Big models too.** It trained LoRA on Qwen3.8-27B and on Qwen3-30B-A3B (a mixture-of-experts model) with 4-bit weights on one NVIDIA A10. Both times the peak memory came within 2% of the plan that frugl made before the run.
- **It checks before it starts.** frugl works out the memory first and tells you what to change if the training does not fit.
- **Runs the model too.** `frugl chat` talks to it and `frugl serve` gives your apps an OpenAI-compatible API.
- **My own compiler from end to end.** It writes C, Metal or CUDA. It is written in Rust with no outside packages.

```
brew install ambujone/tap/frugl
```

<details>
<summary>What the language looks like</summary>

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

</details>

### [promptjit](https://github.com/ambujone/promptjit): the add-on for frugl that takes over from a big AI

Apps send the same kind of question to a big AI thousands of times. promptjit learns from those answers, trains your own small model with frugl and moves the work to it. You set how many mistakes are okay. When something new comes up the work goes back to the big AI by itself.

In a test that ran once with its marks written down first, the small model took 859 of 1,000 new messages. When half of the messages were about a new topic all calls were back at the big AI within 100 calls.

**[Play the demo in your browser](https://ambujone.github.io/promptjit/).** It replays a recorded test with nothing to install.

### AI security: keep a stranger's text from giving your AI orders

An email or a receipt can hold a line that looks like a message from the system. Some AI servers then read it as one. [This fix](https://github.com/ambujone/frugl/pull/293) makes frugl keep it as plain text. It ships in version 0.5.12.

### [irsmith](https://github.com/ambujone/irsmith): an MCP server that lets coding agents debug compiler crashes

It runs your own LLVM, MLIR or CIRCT build, shrinks a crash to a small reproducer, shows which pass broke the IR, checks transforms with Alive2, bisects to the commit and finds duplicate issues. One sped-up run on a real InstCombine crash:

<img src="assets/irsmith-demo.svg" width="860" alt="irsmith driven over MCP on llvm/llvm-project#248279, played 4x faster: run finds the InstCombine assertion, reduce shrinks the input from 154 to 53 lines in 40.0 s, diff_passes shows the last pass that finished and find_duplicates ranks #173177 at 0.91 and #248279 at 0.87">

`uvx irsmith` · listed in the [official MCP registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=irsmith)

## Merged upstream

Most of my upstream work is compiler correctness: finding why an optimization produces wrong code or crashes and fixing it at the root. In LLVM that meant five miscompiles (a cached negation that could add poison, a switch lookup table one entry short, a vector logic op widened so one poison lane spread to others, a vector index above 2^32 that read the wrong lane and an interpolation pattern that folded to a wrong constant) and crashes when a value comes from an `invoke` or `callbr`.

<!-- oss:start -->
- **[LLVM](https://github.com/llvm/llvm-project)** [![stars](https://img.shields.io/github/stars/llvm/llvm-project?style=flat&color=gold&label=%E2%98%85)](https://github.com/llvm/llvm-project) [15 fixes](https://github.com/llvm/llvm-project/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): miscompiles and crashes in the optimizer
- **[Julia](https://github.com/JuliaLang/julia)** [![stars](https://img.shields.io/github/stars/JuliaLang/julia?style=flat&color=gold&label=%E2%98%85)](https://github.com/JuliaLang/julia) [8 fixes](https://github.com/JuliaLang/julia/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): the compiler and codegen
- **[REA](https://github.com/morluto/rea)** [![stars](https://img.shields.io/github/stars/morluto/rea?style=flat&color=gold&label=%E2%98%85)](https://github.com/morluto/rea) [5 fixes](https://github.com/morluto/rea/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): reverse engineering for agents
- **[ruflo](https://github.com/ruvnet/ruflo)** [![stars](https://img.shields.io/github/stars/ruvnet/ruflo?style=flat&color=gold&label=%E2%98%85)](https://github.com/ruvnet/ruflo) [2 fixes](https://github.com/ruvnet/ruflo/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): memory for AI agents
- **[ty](https://github.com/astral-sh/ruff)** [![stars](https://img.shields.io/github/stars/astral-sh/ruff?style=flat&color=gold&label=%E2%98%85)](https://github.com/astral-sh/ruff) [2 fixes](https://github.com/astral-sh/ruff/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): Astral's Python type checker
- **[Enzyme.jl](https://github.com/EnzymeAD/Enzyme.jl)** [![stars](https://img.shields.io/github/stars/EnzymeAD/Enzyme.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/EnzymeAD/Enzyme.jl) [2 fixes](https://github.com/EnzymeAD/Enzyme.jl/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): automatic differentiation
- **[NonlinearSolve.jl](https://github.com/SciML/NonlinearSolve.jl)** [![stars](https://img.shields.io/github/stars/SciML/NonlinearSolve.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/SciML/NonlinearSolve.jl) [2 fixes](https://github.com/SciML/NonlinearSolve.jl/pulls?q=is%3Apr+author%3Aambujone+is%3Amerged): SciML solvers
- **[Hermes Agent](https://github.com/NousResearch/hermes-agent)** [![stars](https://img.shields.io/github/stars/NousResearch/hermes-agent?style=flat&color=gold&label=%E2%98%85)](https://github.com/NousResearch/hermes-agent) [1 fix](https://github.com/NousResearch/hermes-agent/pull/162974): Nous Research's agent
- **[IREE](https://github.com/iree-org/iree)** [![stars](https://img.shields.io/github/stars/iree-org/iree?style=flat&color=gold&label=%E2%98%85)](https://github.com/iree-org/iree) [1 fix](https://github.com/iree-org/iree/pull/25371): compiler for machine learning models
- **[SciML/OrdinaryDiffEq.jl](https://github.com/SciML/OrdinaryDiffEq.jl)** [![stars](https://img.shields.io/github/stars/SciML/OrdinaryDiffEq.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/SciML/OrdinaryDiffEq.jl) [1 fix](https://github.com/SciML/OrdinaryDiffEq.jl/pull/5127)
- **[SymbolicUtils.jl](https://github.com/JuliaSymbolics/SymbolicUtils.jl)** [![stars](https://img.shields.io/github/stars/JuliaSymbolics/SymbolicUtils.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/JuliaSymbolics/SymbolicUtils.jl) [1 fix](https://github.com/JuliaSymbolics/SymbolicUtils.jl/pull/1215): symbolic computing
- **[DataInterpolations.jl](https://github.com/SciML/DataInterpolations.jl)** [![stars](https://img.shields.io/github/stars/SciML/DataInterpolations.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/SciML/DataInterpolations.jl) [1 fix](https://github.com/SciML/DataInterpolations.jl/pull/638): SciML interpolation
- **[Wren.jl](https://github.com/JuliaBayes/Wren.jl)** [![stars](https://img.shields.io/github/stars/JuliaBayes/Wren.jl?style=flat&color=gold&label=%E2%98%85)](https://github.com/JuliaBayes/Wren.jl) [1 fix](https://github.com/JuliaBayes/Wren.jl/pull/427): probabilistic programming
<!-- oss:end -->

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
