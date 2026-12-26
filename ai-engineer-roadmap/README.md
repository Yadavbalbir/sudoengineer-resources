# AI Engineer Roadmap 2027

Watch a video, then build something. 30 days, about 3 hours a day, two real projects. All the videos are free on YouTube.

**📄 Prefer a PDF? [Open the full roadmap](https://github.com/Yadavbalbir/sudoengineer-resources/blob/main/ai-engineer-roadmap/AI-Engineer-Roadmap-2027.pdf)**. It has the same plan, plus checklists, 5 project ideas and interview questions.

**Jump to:** [Before day 1](#before-day-1) · [Week 1](#week-1-your-first-ai-app) · [Week 2](#week-2-project-1-chat-with-your-documents) · [Week 3](#week-3-project-2-an-agent-that-does-a-real-task) · [Week 4](#week-4-go-live-and-get-hired) · [Daily basics](#every-day-30-minutes-of-basics) · [After day 30](#after-day-30)

## Before day 1

You need basic Python. New to it? Watch one of these first:

- [Python for Beginners in 1 Hour](https://www.youtube.com/watch?v=kqtD5dpn9C8) · Programming with Mosh · 60 min
- In Hindi: [Complete Python Course](https://www.youtube.com/watch?v=UrsmFxEIp5k) · CodeWithHarry · 10 h 53 min

> Some videos use a paid API key. To pay nothing, run an open model on your laptop with Ollama, as the day 9 video does.

## Week 1: Your first AI app

| Day | Watch | Then build |
|---|---|---|
| **1** | ▶ [Git and GitHub for Beginners](https://www.youtube.com/watch?v=RGOj5yH7evk) · freeCodeCamp · 68 min | Create a GitHub account and push your first repo. |
| **2** | ▶ [FastAPI: Build a REST API in 15 Minutes](https://www.youtube.com/watch?v=iWS9ogMPOI0) · pixegami · 15 min<br>▶ [Python FastAPI Tutorial (Part 1)](https://www.youtube.com/watch?v=7AMjmCTumuo) · Corey Schafer · 23 min | Build a notes API with three routes: add, list, delete. |
| **3** | ▶ [Docker Crash Course for Absolute Beginners](https://www.youtube.com/watch?v=pg19Z8LL06w) · TechWorld with Nana · 67 min | Run your notes API inside Docker. |
| **4** | ▶ [Prompting 101](https://www.youtube.com/watch?v=ysPbXH0LpIE) · Anthropic · 24 min | Take one messy email. Try three prompts and compare the answers. |
| **5** | ▶ [Building AI Agents in Pure Python](https://www.youtube.com/watch?v=bZzyPscbtI8) · Dave Ebbelaar · first 18 min | Turn that email into JSON: sender, intent, urgency. |
| **6** | ▶ [How to Connect an LLM to Python Functions](https://www.youtube.com/watch?v=liV0bfZ5Wu0) · Dataquest · 60 min | Give your app one tool it can call. |
| **7** | ▶ [Build a Streaming LLM API with FastAPI](https://www.youtube.com/watch?v=twXxb00w1_4) · Onur Baltaci · 11 min, optional | Build day. Put the email app behind FastAPI and push it. |

**In Hindi:** [Complete Git and GitHub Tutorial](https://www.youtube.com/watch?v=Ez8F0nW6S-w) (Apna College) · [FastAPI for Machine Learning (playlist)](https://www.youtube.com/playlist?list=PLKnIA16_RmvZ41tjbKB2ZnwchfniNsMuQ) (CampusX) · [Docker In One Shot, Part 1](https://www.youtube.com/watch?v=31k6AtW-b3Y) (Piyush Garg) · [Generative AI Crash Course With LangChain](https://www.youtube.com/watch?v=7qqGnuRrWxg) (Krish Naik Hindi)

## Week 2: Project 1: chat with your documents

| Day | Watch | Then build |
|---|---|---|
| **8** | ▶ [What is Retrieval-Augmented Generation (RAG)?](https://www.youtube.com/watch?v=T-D1OfcDW1M) · IBM Technology · 6 min<br>▶ [Learn RAG From Scratch](https://www.youtube.com/watch?v=sVcwVQRHIc8) · freeCodeCamp · first 22 min | Draw the RAG flow on paper, from memory. |
| **9–10** | ▶ [Python RAG Tutorial: AI For Your PDFs](https://www.youtube.com/watch?v=2TJxpyO3ei4) · pixegami · 21 min | Code along, then swap in your own PDFs. |
| **11** | ▶ [RAG Reranking Explained](https://www.youtube.com/watch?v=R5MPqm0V6aQ) · pixegami · 14 min | Add reranking. Ask the same 5 questions before and after. |
| **12** | ▶ [Learn RAG From Scratch](https://www.youtube.com/watch?v=sVcwVQRHIc8&t=1334s) · freeCodeCamp · 22:14 to 52:07 | Rewrite unclear questions before you search. |
| **13–14** | No video today | Build days. Show the source under every answer. Push with a README. |

**In Hindi:** [Create a Smart PDF ChatBot from Scratch](https://www.youtube.com/watch?v=mbYniaRRWUo) (Hello World) · [Generative AI using LangChain (playlist)](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0) (CampusX)

## Week 3: Project 2: an agent that does a real task

| Day | Watch | Then build |
|---|---|---|
| **15** | ▶ [How We Build Effective Agents](https://www.youtube.com/watch?v=D7_ipDqhtwk) · AI Engineer · 15 min | Pick one small task, such as sorting GitHub issues. |
| **16** | ▶ [Build an AI Agent From Scratch in Python](https://www.youtube.com/watch?v=bTMPwUgLZf0) · Tech With Tim · 34 min | Code along, then change one tool to fit your task. |
| **17** | ▶ [Model Context Protocol Explained in 20 Minutes](https://www.youtube.com/watch?v=N3vHJcHBS-w) · Shaw Talebi · 19 min | Write down the two tools your agent needs. |
| **18** | ▶ [Intro to MCP Servers with Python](https://www.youtube.com/watch?v=DosHnyq78xY) · freeCodeCamp · 72 min | Build your own MCP server with those two tools. |
| **19** | No video today | Build day. Add a step limit, and ask before risky actions. |
| **20** | ▶ [How to Systematically Setup LLM Evals](https://www.youtube.com/watch?v=a3SMraZWNNs) · Dave Ebbelaar · 55 min | Write 10 test questions for project 1, with correct answers. |
| **21** | ▶ [LLM Evals: Common Mistakes](https://www.youtube.com/watch?v=GL0XhAj5LPE) · Hamel Husain · 28 min | Grow it to 30 questions. Read every wrong answer. |

**In Hindi:** [Agentic AI using LangGraph (playlist)](https://www.youtube.com/playlist?list=PLKnIA16_RmvYsvB8qkUQuJmJNuiCUJFPL) (CampusX)

## Week 4: Go live and get hired

| Day | Watch | Then build |
|---|---|---|
| **22** | ▶ [LLM-as-a-Judge 101](https://www.youtube.com/watch?v=pnlT_xatpVQ) · Arize AI · 43 min | Score project 1. Fix the most common mistake and score it again. |
| **23** | ▶ [How to Deploy FastAPI Apps on Render](https://www.youtube.com/watch?v=Pv-4iYZwqUY) · Tech with Kumaresan · 8 min | Put project 1 on a public link. |
| **24** | ▶ [RAG Observability and Evaluations with Langfuse](https://www.youtube.com/watch?v=h5hqelg0_wc) · Langfuse · 5 min<br>▶ [LLM-as-a-Judge Evaluation in Langfuse](https://www.youtube.com/watch?v=JOGMn5nqCSM) · Langfuse · 10 min | Log every question, answer, cost and response time. |
| **25** | ▶ [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA) · IBM Technology · 10 min | Try to trick your own app. Fix what breaks and add a rate limit. |
| **26–27** | No video today | Build days. Clean READMEs and a one-minute demo video for each project. |
| **28** | ▶ [System Design Interview: Design a RAG System](https://www.youtube.com/watch?v=Gvqu0YXxlto) · DataInterview · 11 min | Explain your own RAG design out loud in 5 minutes. |
| **29** | ▶ [AI Engineer Mock Interview](https://www.youtube.com/watch?v=mSyp0hAJpOs) · Priya Bhatia · 48 min | Pause at each question and answer it before they do. |
| **30** | No video today | Update your resume and send your first 5 applications. |

**In Hindi:** [Host FastAPI for FREE on Render](https://www.youtube.com/watch?v=_5N8IPPzJJQ) (Moh Technology)

## Every day: 30 minutes of basics

Watch these next to the plan above, in this order.

| When | Watch | You learn |
|---|---|---|
| **Week 1** | ▶ [Large Language Models explained briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs) · 3Blue1Brown · 7 min<br>▶ [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) · Andrej Karpathy · 59 min<br>▶ [But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk) · 3Blue1Brown · 18 min<br>▶ [A Gentle Introduction to Machine Learning](https://www.youtube.com/watch?v=Gv9_4yMHFhI) · StatQuest · 12 min<br>▶ [Bias and Variance](https://www.youtube.com/watch?v=EuBBz3bI-aA) · StatQuest · 6 min<br>▶ [Cross Validation](https://www.youtube.com/watch?v=fSytzGwwBVw) · StatQuest · 6 min<br>▶ [The Confusion Matrix](https://www.youtube.com/watch?v=Kdsp6soqA7o) · StatQuest · 7 min | How models learn |
| **Week 2** | ▶ [Essence of linear algebra (playlist)](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab) · 3Blue1Brown | Maths behind embeddings: chapters 1, 2, 3 and 9 first |
| **Week 3** | ▶ [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M) · 3Blue1Brown · 27 min<br>▶ [Attention in transformers, step-by-step](https://www.youtube.com/watch?v=eMlx5fFNoYc) · 3Blue1Brown · 26 min<br>▶ [Let's build GPT: from scratch, in code](https://www.youtube.com/watch?v=kCc8FmEb1nY) · Andrej Karpathy · 1 h 56 min | How a transformer works |
| **Week 4** | ▶ [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) · Andrej Karpathy · 3 h 31 min | How ChatGPT is made, end to end |

## After day 30

- Learn fine-tuning: [Fine-Tuning Local LLMs with Unsloth & Ollama](https://www.youtube.com/watch?v=W_xh6qNSfAQ) · NeuralNine · 33 min
- Build projects 3 to 5 from the PDF.

One month gives you two real projects and a strong start. Most people need longer than that to be job-ready, so keep building.

## Channels to follow

- [Andrej Karpathy](https://www.youtube.com/@AndrejKarpathy): how LLMs work, from scratch
- [AI Engineer](https://www.youtube.com/@aiDotEngineer): talks by people who build with AI
- [Dave Ebbelaar](https://www.youtube.com/@daveebbelaar): practical AI engineering in Python
- [Anthropic](https://www.youtube.com/@anthropic-ai): prompting, agents and MCP
- [3Blue1Brown](https://www.youtube.com/@3blue1brown): maths you can see
- [CampusX](https://www.youtube.com/@campusx-official): ML and GenAI in Hindi

---
Videos checked on 26 December 2026. They belong to their creators.

More free guides: [all resources](../README.md) · Instagram [@sudoengineer.ai](https://www.instagram.com/sudoengineer.ai/)
