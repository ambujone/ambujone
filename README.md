<h1 align="center">35 billion parameters. One 16 GB graphics card.</h1>

<h3 align="center">I make big AI work on small computers and I publish the proof.</h3>

<p align="center">Run Qwen4 35B at <b>36 tokens a second</b> on a Tesla T4, a graphics card from 2018.<br><a href="https://github.com/ambujone/frugl"><b>frugl</b></a> is the programming language and compiler that makes it fit. Free and open source.</p>

<p align="center"><a href="https://github.com/ambujone/frugl/blob/main/docs/newest-models.md#talk-to-35-billion-parameters-on-one-16-gb-gpu"><b>Run the 35B model</b></a> &nbsp;·&nbsp; <a href="https://ambujone.github.io/frugl/teach.html"><b>Train a tiny AI in your browser</b></a> &nbsp;·&nbsp; <a href="https://github.com/ambujone/frugl"><b>Star frugl</b></a></p>

## Turn your language model into a chip layout

<a href="https://github.com/ambujone/frugl/tree/main/examples/silicon"><img src="https://raw.githubusercontent.com/ambujone/frugl/main/examples/silicon/layout.png" width="300" align="right" alt="The layout of a language model with 45,440 weights on SkyWater 130 nm, 2.1 mm a side"></a>

Give it any text. One command trains a small language model on it and draws the circuit that runs it.

**45,440 weights on 2.1 mm a side.** In simulation the layout writes 2,689 characters a second at 10 MHz. You also get a file for an FPGA board.

**[Make your own layout](https://github.com/ambujone/frugl/tree/main/examples/silicon)**

<br clear="right">

## Your code is right. The compiler makes it wrong.

The worst compiler bug gives you a wrong answer and no error. **16 of my pull requests are merged in LLVM and 8 in Julia.** Five that fixed a wrong answer:

| What went wrong | Fix |
|---|---|
| Two different objects could count as the same one | [Julia #65680](https://github.com/JuliaLang/julia/pull/65680) |
| An addition was replaced by the wrong constant | [LLVM #250891](https://github.com/llvm/llvm-project/pull/250891) |
| A loop could run the wrong number of times | [LLVM #248135](https://github.com/llvm/llvm-project/pull/248135) |
| A `switch` became a table that was one entry short | [LLVM #247941](https://github.com/llvm/llvm-project/pull/247941) |
| A broken value in one vector lane spread to its neighbours | [LLVM #248056](https://github.com/llvm/llvm-project/pull/248056) |

Got a compiler crash of your own? [irsmith](https://github.com/ambujone/irsmith) lets your coding agent shrink it and find the pass that broke it.

## Build an AI that you own

It learns your work and runs on your computer. No bill comes for a call.

- **Train all 1.2 billion weights of Llama 3.2 on a MacBook Air.** frugl cuts the memory from 15.4 to 8.3 GiB. [Check your own model](https://ambujone.github.io/frugl/)
- **Sort customer reviews after 60 examples.** 467 of 500 new ones right. [Teach it your work](https://github.com/ambujone/frugl/blob/main/docs/own-your-ai.md)
- **Play chess against 31 MB.** It learned from 13.5 million games and nobody told it the rules. [Play it in your browser](https://ambujone.github.io/frugl-chess/)

```
brew install ambujone/tap/frugl
frugl app
```

---

<p align="center"><b>Ambuj A.</b> Compiler and AI engineer. Previously Head of AI Initiatives at Third Bridge.<br><a href="https://patents.google.com/patent/US12242521B2/en">US patent</a> · <a href="https://www.amazon.com/stores/author/B0B96QNH9S">4 books</a> · UK Exceptional Talent visa · First in the course at Bristol<br>Open to contract work: compilers, ML systems and AI agents<br><a href="https://x.com/ambujone">X</a> · <a href="https://www.linkedin.com/in/ambujaa/">LinkedIn</a></p>
