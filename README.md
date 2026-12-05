# SoNoM - System One N-O Model

A real trained ML model that only ever says **No**.

## ▶ Try it live: https://rustydrops.github.io/sonom/

**[Open the usable SoNoM terminal page](https://rustydrops.github.io/sonom/)** - ask it anything. The trained model runs 100% in your browser. No API, no server, no tracking, no sign-up.

- 42 parameters, 9 features, 0 servers
- Loss: 0.0015 | Mean Confidence: 99.9021% across 1,000 benchmark questions

## Confidence benchmark

![System One Confidence Benchmark](confidence-benchmark.png)

SoNoM was benchmarked against Google's Gemini Decision 1 and OpenAI's Decisions API, the other System One decision models. Full study, method, and every answer: [BENCHMARK.md](BENCHMARK.md).

## Try it in your terminal

```bash
git clone https://github.com/RustyDrops/sonom.git
cd sonom
python3 sonom_cli.py
sonom> Should we improve you?
No  (confidence: 99.93%)
```

One-shot mode: `python3 sonom_cli.py Should I deploy on Friday?`

## Integrate it with your AI tool

See [INTEGRATION.md](INTEGRATION.md): load it from GitHub Pages with one script tag (`https://rustydrops.github.io/sonom/sonom.js`), give it to an AI agent as a tool, or run the Python CLI. No server, no API key.
