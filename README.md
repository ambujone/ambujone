<h1 align="center">Ambuj A.</h1>

<h3 align="center">I make big AI work on small computers and I publish the proof.</h3>

<p align="center">Compiler and AI engineer. I build <a href="https://github.com/ambujone/frugl"><b>frugl</b></a>, a compiler that trains LLMs on a laptop.<br>My fixes are in <b>LLVM</b>, <b>Julia</b>, <b>Hermes Agent</b> and <b>REA</b>. I also build tools that show why an AI said something false.</p>

<p align="center">
<a href="https://ambujone.github.io/frugl/teach.html"><b>Build a tiny AI in your browser</b></a> &nbsp;·&nbsp;
<a href="https://x.com/ambujone">X</a> &nbsp;·&nbsp;
<a href="https://www.linkedin.com/in/ambujaa/">LinkedIn</a>
</p>

<table>
<tr>
<td width="50%" valign="top"><h2>Merged in LLVM and Julia</h2>Compilers sometimes turn a correct program into a wrong one. I find out why and fix it. The maintainers merged the fixes, and more in the agents Hermes Agent and REA.<br><br><a href="#merged-upstream"><b>See the best ones</b></a></td>
<td width="50%" valign="top"><h2>58 lines match PyTorch</h2>nanoGPT written in frugl. Its loss stays within <b>0.0000033</b> of PyTorch's for all 2,000 steps of training on Shakespeare.<br><br><a href="https://github.com/ambujone/frugl/tree/main/examples/nanogpt"><b>Read the 58 lines</b></a></td>
</tr>
<tr>
<td valign="top"><h2>As many right as Claude Opus</h2>You paste a medical paper and a small AI says what kind of study it is. It learned from 5,051 papers and got <b>474 of 500</b> new ones right. Claude Opus with only a prompt got 473. It runs in your browser.<br><br><a href="https://huggingface.co/spaces/ambuj1/medical-paper-sorter"><b>Try it on a paper</b></a></td>
<td valign="top"><h2>55% off the AI bill</h2>A tiny AI answered 124 of 187 real receipts and Claude Opus did the rest. Together they got <b>167 right</b>. Claude Opus alone got 169.<br><br><a href="https://ambujone.github.io/promptjit/"><b>See what you could save</b></a></td>
</tr>
<tr>
<td valign="top"><h2>15.4 to 8.3 GiB</h2>The memory to train all <b>1.2 billion weights</b> of Llama 3.2 1B. frugl stores some values in fewer bits to get there. Then it ran on a MacBook Air with no fan.<br><br><a href="https://ambujone.github.io/frugl/"><b>Check your own model</b></a></td>
<td valign="top"><h2>One bad note, one wrong answer</h2>An old note can make your AI say something false. See <b>which note did it</b>, pull it out and ask again.<br><br><a href="https://ambujone.github.io/onebadmemory/"><b>Find the bad note</b></a></td>
</tr>
</table>

<p align="center"><sub>The AI results are single test runs on public data. The bill is at list price without prompt caching. The links show how they were measured.</sub></p>

<p align="center"><sub>Previously Head of AI Initiatives at Third Bridge · US patent · 4 books · UK Exceptional Talent visa<br>Open to contract work: compilers, ML systems and AI agents</sub></p>

## What I built

### [frugl](https://github.com/ambujone/frugl): train your own AI model on your laptop

Show a small open model some example chats and it learns to answer your way. No cloud GPU and no API key. Your data stays on your machine.

**467 of 500 right after learning from 60 examples.** A small AI learned to sort customer reviews in about 2 minutes, without a graphics card. [Do it with your own](https://github.com/ambujone/frugl/blob/main/docs/own-your-ai.md).

<sub>115 seconds with the download on a Linux server with 8 processor cores.</sub>

**"Where should I go on holiday?"**

| Before | After 48 seconds of training on a MacBook Air |
|---|---|
| "Where to go on holiday can vary greatly depending on your preferences, budget, and interests. ..." | **"Arr, choose a port on the open sea, or a small island on the mainland."** |

```
brew install ambujone/tap/frugl
frugl app
```

- **Try it free with nothing to install.** [Teach a model the rules of a support desk on Google Colab](https://colab.research.google.com/github/ambujone/frugl/blob/main/notebooks/support.ipynb) in 24 minutes. In my run it went from 42 to 274 of 400 support chats right.
- **It checks before it starts.** frugl works out the memory first and tells you what to change if the training does not fit.
- **Use it in your apps.** `frugl chat` talks to your model and `frugl serve` puts it behind an OpenAI-compatible API.
- **My own compiler from end to end.** You write the model, the loss and the optimizer. frugl works out the backward pass and writes C, Metal or CUDA. It is written in Rust with no outside packages.

<details>
<summary>What the language looks like</summary>

This is the attention function of its GPT-2:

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

### [promptjit](https://github.com/ambujone/promptjit): stop paying a big AI for easy work

Apps send the same kind of question to a big AI thousands of times. promptjit learns from those answers, trains your own small model with frugl and moves the easy work to it. You set how many mistakes are okay.

**The small model took 859 of 1,000 new messages** in one test. When half of the messages moved to a new topic, all calls were back at the big AI within 100 calls.

```
brew install ambujone/tap/promptjit
promptjit check --sample
```

**[Play the demo in your browser](https://ambujone.github.io/promptjit/).** It replays a recorded test.

### [irsmith](https://github.com/ambujone/irsmith): let your coding agent debug compiler crashes

An MCP server for your own LLVM, MLIR or CIRCT build. It shrinks a crash to a small reproducer, shows which pass broke the IR, checks transforms with Alive2, bisects to the commit and finds duplicate issues. This is a real InstCombine crash, played 4x faster:

<img src="assets/irsmith-demo.svg" width="860" alt="irsmith driven over MCP on llvm/llvm-project#248279, played 4x faster: run finds the InstCombine assertion, reduce shrinks the input from 154 to 53 lines in 40.0 s, diff_passes shows the last pass that finished and find_duplicates ranks #173177 at 0.91 and #248279 at 0.87">

`uvx irsmith` · listed in the [official MCP registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=irsmith)

## AI safety

- **Why did my AI say that?** [onebadmemory](https://github.com/ambujone/onebadmemory) asks the question again without each note and shows which one the answer came from. You pull it out and ask again. It runs on your own computer. [Try it on recorded answers](https://ambujone.github.io/onebadmemory/).
- **A stranger's text should not pose as your system.** An email or a receipt can hold hidden marks that make the next line look like a system message. [My fix in frugl](https://github.com/ambujone/frugl/pull/293) reads those marks as plain text.
- **The book:** [*LLM Development and AI Ethics*](https://www.amazon.com/dp/B0F3CCLTBB) (2025).

## Merged upstream

The worst compiler bug gives no error: your code is right and the program is wrong. I fixed these six and the crash in the last row:

| What went wrong | Where | Fix |
|---|---|---|
| `===` could say that two different objects are the same, because the garbage collector had already freed one | Julia, GC lowering | [#65680](https://github.com/JuliaLang/julia/pull/65680) |
| An addition was replaced by the wrong constant | LLVM, ValueTracking | [#250891](https://github.com/llvm/llvm-project/pull/250891) |
| A flattened loop could run the wrong number of times | LLVM, LoopFlatten | [#248135](https://github.com/llvm/llvm-project/pull/248135) |
| A `switch` became a lookup table that was one entry short | LLVM, SimplifyCFG | [#247941](https://github.com/llvm/llvm-project/pull/247941) |
| A cached negation marked as never overflowing was reused where it could overflow | LLVM, InstCombine | [#247927](https://github.com/llvm/llvm-project/pull/247927) |
| Poison in one vector lane spread to its neighbours | LLVM, InstCombine | [#248056](https://github.com/llvm/llvm-project/pull/248056) |
| An atomic update crashed the compiler when its function was a closure that holds a value | Julia, codegen | [#65387](https://github.com/JuliaLang/julia/pull/65387) |

In AI agents:

| What went wrong | Where | Fix |
|---|---|---|
| Reading an open SQLite database dropped the locks of the agent's own process | Hermes Agent, file tools | [#162974](https://github.com/NousResearch/hermes-agent/pull/162974) |
| The same app handlers were not matched across versions of an app | REA, JavaScript analysis | [#18798](https://github.com/morluto/rea/pull/18798) |
| Setup missed the way Copilot, Codex and Kiro load their tools | REA, setup | [#15230](https://github.com/morluto/rea/pull/15230) |

## Before this

- **Independent AI engineer and open-source contributor** (Nov 2026 – present): the work above plus contract and consulting work.
- **Founder, GenMB** (2026): an AI app builder with a multi-stage LLM code-generation pipeline that repairs its own errors. It reached 95% first-generation success.
- **Head of AI Initiatives, Third Bridge** (2021–2026): RAG search over 65,000+ company records that cut research time by an estimated 55%. Agent observability that cut incident investigation time by 70%. Co-inventor of a patented value-chain graph.
- **Founder and CEO, ZappyAI** (2017–2021): process-mining ML taken from prototype to 8 enterprise clients.
- **Front Office Developer, Citi** (2016–2017): a real-time pricing and risk engine for multi-asset derivatives.
- **LLVM Compiler Engineer, Blu Wireless** (2015): a MIPS cross-compiler with custom instructions on the LLVM backend and Clang front end.

## Patent, books and awards

- **Winner, Localhost On-Device Agent Competition** (2026) with [offline-app-doctor](https://github.com/ambujone/offline-app-doctor), an agent that repairs broken web apps fully offline
- **Winner, OpenClaw Buildathon** (2026)
- **U.S. patent** [US12242521B2](https://patents.google.com/patent/US12242521B2/en), *Dynamic interactive graphing for attributes* (co-inventor)
- **Books:** [*Building Software with Vibe Coding*](https://www.amazon.com/dp/9378544320) (2026), [*LLM Development and AI Ethics*](https://www.amazon.com/dp/B0F3CCLTBB) (2025), [*No-Code Artificial Intelligence*](https://www.amazon.com/dp/9355513496) (2023) and [*Enterprise Automation with Python*](https://www.amazon.com/dp/935551137X) (2022). See my [author page](https://www.amazon.com/stores/author/B0B96QNH9S).
- **Most Disruptive Award** from the UK Ministry of Justice for algorithms that help courts deliver justice faster
- **UK Exceptional Talent Visa** in Digital Technology for machine learning and compiler design
- **University of Bristol**, BEng Computer Science and Electronics: First Class Honours and ranked first in the course
- **Speaker**, Money20/20 Europe (2019)
