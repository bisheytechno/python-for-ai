# Python for AI

My hands-on journey learning Python the way an **AI Engineer** uses it: prompts, LLM APIs, RAG, and agents.
Every concept is practiced with AI-flavored examples, written by hand, and tested without AI help.

**Author:** Bishal KC, aspiring AI Engineer (Python + backend)

---

## 📁 Project Structure

```
python-for-ai/
├── .venv/                  # virtual environment (not committed)
├── .gitignore
├── README.md
├── notes.md                # personal notes
└── module1_core/
    ├── 01_strings.py       # Topic 1: Strings and f-strings ✅
    └── 02_lists_dicts.py   # Topic 2: Lists and dicts (in progress)
```

## ▶️ How to Run

```bash
# 1. Create and activate the virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows (PowerShell)
source .venv/bin/activate       # macOS / Linux

# 2. Run a lesson file
cd module1_core
python 01_strings.py
```

> **Windows tip:** if PowerShell blocks activation, run
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first.

---

## 🗺️ Roadmap

| Module | Topics | Status |
|---|---|---|
| 1. Core Python | Strings, lists & dicts, loops, functions, mutability, comprehensions | 🟡 In progress |
| 2. Data Handling | Files, JSON, error handling, classes & dataclasses | ⬜ |
| 3. Professional Python | venv, type hints, Pydantic, `.env`, modules | ⬜ |
| 4. Internet & Speed | HTTP, `requests`/`httpx`, async/await, retries, streaming | ⬜ |
| 5. Working with LLMs | SDK calls, messages, tokens & cost, structured output, tool calling | ⬜ |
| 6. AI Data Basics | NumPy, cosine similarity, chunking, pandas basics | ⬜ |
| 🎯 Final Project | CLI assistant that answers from my own notes (RAG, no framework) | ⬜ |

---

## ✅ Topic 1: Strings and f-strings

**Why it matters for AI:** prompts, model responses, document text, and RAG chunks are all strings.

### Part A: Basics

**1. What is a string?** Text inside quotes. `" "` and `' '` both work.

```python
prompt = "What is RAG?"
print(type(prompt))   # <class 'str'>
```

**2. Triple quotes** for multi-line text, such as system prompts.

```python
system_prompt = """You are a helpful AI tutor.
Explain simply.
Answer in Nepali."""
```

A normal `" "` string must open and close on the same line, otherwise:
`SyntaxError: unterminated string literal`.

**3. Escape characters**

| Code | Meaning |
|---|---|
| `\n` | new line |
| `\t` | tab |
| `\"` | quote inside a string |
| `\\` | a literal backslash |

- `"/n"` is just two normal characters; only the **backslash** `\n` makes a new line.
- Windows paths: use a raw string, `r"C:\new_folder"`, so `\n` is not read as a new line.

**4. `len()` and tokens**

```python
doc = "Python is great for AI."
print(len(doc))        # 23 characters
print(len(doc) // 4)   # ~5 tokens (rough English estimate)
```

- LLMs read text as **tokens**, and pricing and context limits are measured in tokens.
- Rule of thumb for English: **4 characters ≈ 1 token**. Nepali text uses more tokens.
- `/` keeps decimals (`5.75`); `//` drops them (`5`).

**5. Indexing and slicing**

```python
word = "Python"
word[0]      # 'P'    (index starts at 0)
word[-1]     # 'n'    (last character)
word[:3]     # 'Pyt'  (first 3; the end index is excluded)
word[-3:]    # 'hon'  (last 3)
```

AI use: trim long text before sending it to a model, e.g. `document[:2000]`.
Slicing past the end never raises an error.

**6. Strings are immutable**

```python
word = "hello"
# word[0] = "H"          # ❌ TypeError
word = "H" + word[1:]    # ✅ build a new string -> 'Hello'
```

String methods return a **new** string, so always reassign:

```python
name = "bishal"
name.upper()          # result is lost
name = name.upper()   # ✅ 'BISHAL'
```

**7. f-strings: prompt templates**

```python
context = "RAG means Retrieval Augmented Generation."
question = "What does RAG do?"

prompt = f"""Use only the context below to answer.

Context:
{context}

Question: {question}
Answer:"""
```

- Numbers are converted automatically (no `str + int` error).
- Expressions work inside braces: `{len(question)}`, `{tokens * 2}`.
- Forgetting the `f` gives no error; it prints `{name}` literally.

### Part B: Cleaning model output

| Method | What it does | AI use |
|---|---|---|
| `strip()` | removes leading and trailing spaces and `\n` | clean model answers |
| `lower()` / `upper()` | changes letter case | compare answers safely |
| `replace(a, b)` | replaces text; `b=""` deletes it | remove ```` ```json ```` fences |
| `split(sep)` | string → list | split documents into lines or chunks |
| `sep.join(list)` | list → string | join RAG chunks into the context |
| `in` | is the text inside? | detect "don't know" answers |
| `startswith()` / `endswith()` | checks the start or end | check file types like `.pdf` |

```python
answer = "  YES\n"
print(answer.strip().lower() == "yes")   # True

chunks = ["Python is easy.", "RAG uses search."]
context = "\n".join(chunks)              # correct: "\n", not "/n"
```

Debug tip: `print(repr(text))` shows hidden spaces and `\n`.

### Part C: Advanced f-strings

```python
cost = 0.000345678
tokens = 1250000
model = "claude"

f"{cost:.4f}"        # '0.0003'      (4 decimal places)
f"{tokens:,}"        # '1,250,000'   (thousands separator)
f"{model=}"          # "model='claude'"  (debug)
f'{{"answer": "..."}}'   # '{"answer": "..."}'  (literal braces for JSON prompts)
```

### 🧠 Key lessons

1. Always reassign after a string method: `x = x.method()`.
2. Clean model output before comparing it: `.strip().lower()`.
3. Join chunks with `"\n"`, never `"/n"`.
4. In f-strings, a single `{x}` is a variable; `{{ }}` is a literal brace.
5. Read error messages: they usually say exactly what went wrong.

---

## 🔜 Next: Topic 2: Lists and Dicts

Building LLM `messages` (a list of dicts), nested JSON-like data, and avoiding chat-history bugs caused by mutability.