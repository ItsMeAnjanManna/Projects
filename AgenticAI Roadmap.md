## What you'll have at the end

| Time | Result |
|---|---|
| Week 3 | A Python app that talks to an API |
| Week 8 | An LLM-powered project that extracts structured data |
| Week 12 | A RAG chatbot that answers from documents |
| Week 20 | A working multi-step agent with tools |
| Week 28 | An agent deployed as a web app with logs and evals |
| Week 38 | 3 portfolio projects + interview-ready confidence |

Total = **~38 weeks** at 16–18 hrs/week (roughly 600–680 hours). There is no deadline, so we'll also build in revision weeks after heavy modules.

---

## Your core toolstack (all free)

- Python 3.12+ (via python.org)
- VS Code, Git, GitHub
- Jupyter/Google Colab for notes and experiments
- Ollama for local free LLM experimentation (if your laptop has 16GB+ RAM; if not, use free API tiers)
- Chroma (vector DB)
- Streamlit / Gradio (UI for your agents)
- FastAPI (API layer)
- Docker Desktop (to demonstrate deployment locally)
- GitHub Actions (free CI/CD for public repos)

---

# The Tailored Roadmap

## Module 0 — Python From Scratch, Properly

**Time:** Weeks 1–7  
**Effort:** ~120 hours  
**How you'll learn:** 60% building, 40% reading. No videos unless you need to see a concept.

**Subtopics:**
- Variables, data types, strings, lists, dictionaries, sets
- Conditionals, loops, list comprehensions
- Functions, default args, `*args`, `**kwargs`
- Error handling (`try/except`)
- Working with files and JSON
- Object-oriented basics: classes, objects, attributes, methods
- Modules, `pip`, virtual environments
- Git basics: init, add, commit, push, branches
- `requests` library: GET/POST to public APIs
- Basic API concepts: endpoints, HTTP methods, status codes, headers

**Build (learning by doing):**
- A CLI program that fetches weather or news from a free API and saves a clean JSON file.
- A personal notes app that stores data as JSON and supports add/search/delete.
- A mini web scraper for a simple HTML page (using `requests` + `BeautifulSoup`).

**After this module you can:**
Write a Python script that talks to an external service, processes the response, and handles errors. This is literally what an AI agent does — and it's the foundation for everything else.

---

## Module 1 — LLMs and Calling Them Properly

**Time:** Weeks 8–11  
**Effort:** ~68 hours  

**Subtopics:**
- How LLMs work at an intuition level (tokens, context window, temperature, sampling)
- Chat completion APIs: Gemini, OpenAI, Anthropic, OpenRouter (for free/open models)
- Token math, pricing, latency
- Prompting: system prompts, few-shot, chain-of-thought
- Structured outputs: JSON schema, function calling basics
- Failure modes: hallucination, truncation, formatting drift
- Caching, retries, and API error handling

**Build:**
- A "Prompt Playground" Streamlit app where you compare model responses side-by-side.
- A document parser that extracts fields (e.g., name, PAN, amount, date) from fake invoices into JSON.
- An LLM API wrapper that validates JSON output and retries on failures.

**After this module you can:**
Reliably make an LLM return clean, structured data. You'll also understand exactly why token costs matter for Indian enterprise clients.

---

## Module 2 — RAG: Giving the Model Memory

**Time:** Weeks 12–16  
**Effort:** ~85 hours  

**Subtopics:**
- Text embeddings and semantic search
- Vector databases: Chroma (start), FAISS (next)
- Document ingestion: chunking, overlap, metadata
- Chunk retrieval: top-k, filtering, using search
- Prompting RAG correctly
- Evaluation: how do you know answers are good?
- Simple caching to cut costs

**Build:**
- A RAG assistant that answers questions from your own study notes.
- A PDF/Excel/document chatbot for a fake business use case (e.g., HR policy chatbot).
- Add a simple "source citations" feature so answers show the source chunk.

**After this module you can:**
Build a document Q&A bot that is genuinely useful — the most common enterprise AI pattern in India right now.

---

## Module 3 — Agentic Core: Tools, Loops, and Reasoning

**Time:** Weeks 17–23  
**Effort:** ~120 hours  
**This is the most important module of your entire roadmap.**

**Subtopics:**
- Agent vs. chatbot: perception → reasoning → action → observation
- Function calling / tool calling
- Building a simple agent from scratch first (no framework)
- Frameworks: LangGraph and CrewAI (learn one deeply, the other enough to compare)
- ReAct and plan-and-execute patterns
- Multi-agent patterns: supervisor, router, orchestrator-worker
- Memory: conversation persistence, short-term vs. long-term
- Human-in-the-loop handling

**Build:**
- A research agent that searches the web (tavily or free SerpAPI tier), reads a page, and writes a cited summary.
- A SQL agent that queries a local SQLite database and answers questions.
- A multi-agent customer support bot that routes to billing/support/sales and escalates to a human.
- Add a simple text-based UI with Streamlit.

**After this module you can:**
Build a real agent that plans, uses tools, and recovers from errors. This is the exact skill agentic AI job descriptions are asking for.

---

## Module 4 — Engineering: Making Agents Production-Ready

**Time:** Weeks 24–30  
**Effort:** ~119 hours  

**Subtopics:**
- FastAPI: turning your agent into an API endpoint
- Async vs. sync execution
- API authentication (API keys, JWT basics)
- Secrets management (environment variables, `.env`)
- Docker: containerizing your agent
- Logging and tracing: Langfuse/LangSmith or simple logs
- Evaluation basics: golden test sets, scoring answers
- Guardrails: input/output validation, prompt injection defense
- Cost control: rate limits, caching, fallback models
- Basic CI/CD with GitHub Actions

**Build:**
- Deploy your SQL agent as a FastAPI endpoint.
- Add a test suite with 20 golden questions and measure accuracy.
- Write a Dockerfile and run the agent locally in Docker.
- Track every call in a simple Langfuse dashboard (free tier).
- Screen-record a demo walking through the architecture.

**After this module you can:**
Show a working, semi-production-grade agent with security and cost awareness — this separates you from 90% of learners.

---

## Module 5 — Advanced Agentic Patterns and Security

**Time:** Weeks 31–34  
**Effort:** ~68 hours  

**Subtopics:**
- Multi-step long-horizon planning
- Deep agentic RAG: agents that decide when to retrieve
- Browser agents and computer-use agents (high-value but niche)
- Security: tool poisoning, excessive agency, system-prompt leaks
- Agent design anti-patterns: "agent that's just a chain", blast radius concerns
- Knowing when NOT to use an agent

**Build:**
- Upgrade your customer support agent to have a proper supervisor + sub-agents.
- Add an "admin-only" tool with an authorization check.
- Write a short security review of an agent you designed (as a blog post).

**After this module you can:**
Architect complex agent systems and defend your decisions in interviews.

---

## Module 6 — Indian IT Market and Your Verticals

**Time:** Weeks 35–38  
**Effort:** ~68 hours  

**Subtopics:**
- Where enterprises in India deploy agents: BFSI (KYC, onboarding, claims), HR/IT support, logistics, e-commerce, legal document review, government citizen services
- Compliance: DPDP Act 2023, RBI/IRDAI/SEBI norms, data residency
- Language: bilingual English/Hindi agents, voice-first agents
- How Indian service companies sell: staff augmentation vs. fixed-scope pilot vs. outcome-based
- How product startups hire: deeper technical bar, fewer brownie points for "experience"
- How to find agent openings: LinkedIn, Naukri, company career pages

**Build:**
- Pick one vertical (I suggest BFSI — the largest buyer of AI in India).
- Write a one-page pitch: pain point → agent workflow → ROI estimate.
- Create a "Vertical Demo" — a simple agent showing a day in the life of an ops user (e.g., bank employee handling a loan document).

**After this module you can:**
Talk to an IT manager or interviewer about a business problem, not just tech. That's the #1 way to sound experienced.

---

## Module 7 — Portfolio, Resume, and Interview Prep

**Time:** Weeks 39–42  
**Effort:** ~68 hours  

**Subtopics:**
- Make your 3 best projects beautiful:
  1. The RAG HR-policy chatbot
  2. The multi-agent customer support system
  3. Your vertical demo (BFSI or your pick)
- Write detailed READMEs: business problem → architecture → screenshots → local run steps
- Record 3–4 minute walkthrough videos
- Build a one-page resume (Google Docs / Notion, no paid tools)
- LinkedIn: header, About, Skills, Projects
- Interview prep: Python coding rounds, basic DSA (arrays, strings, dictionaries, graphs), system design (agents + RAG + APIs), behavioral stories

**Free prep resources:**
- LeetCode free tier / NeetCode.io
- "Data Structures in Python" — YouTube + practice
- Mock interviews with friends or AI chatbots

**After this module you can:**
Apply. At first, target Agentic AI / GenAI developer roles at Indian service companies, GCCs, and AI-first startups. Once you've built 3 strong projects, you'll have proof — which beats 95% of candidates with just a cert.

---

# Your weekly rhythm (suggested)

| Days | Work |
|---|---|
| Mon–Wed | 1.5 hrs/day: concepts, docs, short tutorials |
| Thu–Fri | 1.5 hrs/day: build the weekly project |
| Sat | 3–4 hrs: deep focus on the deliverable |
| Sun | 1–2 hrs: review, solve 2 coding problems, update GitHub |

That's about 16–18 hrs/week. No need to schedule more.
