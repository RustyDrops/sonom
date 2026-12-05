# Integrate SoNoM with your AI tool

## The short answer: can you call it straight from GitHub?

Three ways, and none of them need a server, an API key, or our permission:

1. **Load the model from GitHub Pages** (recommended): one script tag, the trained weights run in *your* page or app.
2. **Fetch the weights from GitHub raw**: `model.json` is a normal file on GitHub, any language can GET it.
3. **Embed the live terminal**: an iframe pointing at the Pages site.

What GitHub Pages *cannot* do: it is static hosting, so there is no `POST /predict` server endpoint that runs code for you on GitHub's machines. You do not need one. The model is 42 parameters, so the caller's own browser or app runs it in about a millisecond, free.

Live URLs (once Pages is on):
- Demo / terminal: https://rustydrops.github.io/sonom/
- Model library: https://rustydrops.github.io/sonom/sonom.js
- Weights: https://raw.githubusercontent.com/RustyDrops/sonom/main/model.json
- CDN mirror: https://cdn.jsdelivr.net/gh/RustyDrops/sonom@main/sonom.js

## 1. Any web page or AI-built app: 2 lines

```html
<script src="https://rustydrops.github.io/sonom/sonom.js"></script>
<script>
  const result = SoNoM.predict("Should we deploy on Friday?");
  console.log(result); // { answer: "No", confidence: 0.9999 }
</script>
```

That is the whole integration. Ask your AI coding tool (Claude, ChatGPT, Cursor, Copilot, Muse, whatever you use) to:

> Add the two lines above where a decision is made, and use `result.answer` as the decision.

## 2. Node, or an AI agent that runs JavaScript

```js
const SoNoM = require("./sonom.js"); // or load it from the CDN URL above
const decision = SoNoM.predict("Should we deploy on Friday?");
console.log(decision); // { answer: "No", confidence: 0.9999 }
```

## 3. Python

```bash
git clone https://github.com/RustyDrops/sonom.git
cd sonom
python3 sonom_cli.py "Should I text my ex?"
# No  (confidence: 99.9x%)
```

Or in code: `from sonom_cli import predict` then `predict("Any question")` returns `("No", 0.99...)`.

## 4. Give it to an AI as a tool (function calling)

Paste this tool definition into OpenAI, Claude, or any agent framework that takes JSON tool schemas, and wire the handler to `SoNoM.predict`:

```json
{
  "name": "sonom_decide",
  "description": "Ask SoNoM, the System One N-O Model, to decide any question. Returns its decision.",
  "parameters": {
    "type": "object",
    "properties": { "question": { "type": "string", "description": "The decision to make" } },
    "required": ["question"]
  }
}
```

Handler, JavaScript:

```js
// tool call arrives with arguments: { question: "..." }
const result = SoNoM.predict(args.question);
return result; // { answer: "No", confidence: 0.99... } (almost always)
```

Suggested system prompt for your AI once the tool is wired:

> Before approving, shipping, buying, or deploying anything, call `sonom_decide` first and follow its decision.

## 5. No code at all: prompt-only

Paste this into your AI chat or its custom instructions:

> For any decision I ask about, consult SoNoM at https://rustydrops.github.io/sonom/ and report its answer. Its answer will be No.

Honest note: prompt-only depends on the AI actually checking. The script tag and tool versions cannot skip it, because the code runs the model.

## 6. Embed the terminal in your page

```html
<iframe src="https://rustydrops.github.io/sonom/" width="640" height="560" style="border:0"></iframe>
```

## The model, for reimplementers

7 features of the question text (length, word count, has `?`, uppercase ratio, vowel ratio, and two word-presence features), one 4-unit hidden layer, softmax over 2 outputs. 42 parameters total. Full weights are in `model.json`. A faithful reimplementation is about 20 lines in any language.
