# Handoff: FDE Study System

- **Owner:** Jonathan Sherman
- **Work dates:** November 17 to December 1, 2026
- **Purpose:** a study system for Forward Deployed Engineer (FDE) and AI engineering concepts, for interview prep and later engineering work
- **App:** [`study-apps/fde-study-arena.html`](../study-apps/fde-study-arena.html)

## 1. What was built

| Asset | Where | Status |
|---|---|---|
| AI workflow templates 21 to 35 | Figma, My Diagrams, page Common AI Workflow Diagrams and Models | Done |
| Study placemat (2 pages, 16:9) | Same Figma page, row F | Done |
| FDE Study Arena (quiz and flow builder) | This repo and a Claude artifact | Version 5 |

## 2. Figma work

### Pattern library (frames 01 to 35)
Frames 01 to 20 already existed. Frames 21 to 35 were added in two new rows, styled to match the AgentKit canvas and built from real instances of the node kit components.

**Row D: data, security and evaluation (y = 6600)**

| # | Pattern | Node ID |
|---|---|---|
| 21 | Document Ingestion Pipeline | 515:1649 |
| 22 | Permission-Aware Retrieval | 516:1571 |
| 23 | Structured Extraction | 516:1778 |
| 24 | Text-to-SQL Agent | 516:1992 |
| 25 | Prompt Injection Defense | 516:2192 |
| 26 | Offline Eval + Release Gate | 517:1827 |
| 27 | Durable Event-Driven Agent | 517:2067 |

**Row E: production, emerging and delivery (y = 8250)**

| # | Pattern | Node ID |
|---|---|---|
| 28 | Agent Identity + Delegated Auth | 517:2286 |
| 29 | Cost + Latency Optimization | 517:2504 |
| 30 | Deployment Topologies (SaaS, VPC, Air-Gapped) | 517:2744 |
| 31 | Computer-Use Agent | 517:2974 |
| 32 | Realtime Voice Agent | 517:3190 |
| 33 | Synthetic Data + Distillation | 517:3427 |
| 34 | Reasoning Budget Control | 517:3635 |
| 35 | FDE Engagement Lifecycle | 517:3855 |

Row labels: D `515:1648`, E `517:1826`.

### Study placemat (row F, y = 9900, 3840 x 2160 each)
- **Page 1, Core Concepts** (`547:2518`): 12 concept areas with six key points each, linked to pattern numbers. The bottom strip covers decision ladders, metrics that matter and an interview self-test.
- **Page 2, Workflow Pattern Atlas** (`549:2517`): all 35 patterns grouped into bands A to E. Each card shows the flow, when to use it and what to watch. It also has a start-here band selector and a reference build showing how patterns stack in one enterprise agent.
- Row F label: `547:2517`
- To print, select both frames and export them as a single PDF.

### Technical notes for future Figma edits
- **Fonts:** frame titles, body text and some kit nodes use OpenAI Sans, which the Figma plugin runtime cannot load. New text was set in Inter. To match frames 01 to 20, swap Inter for OpenAI Sans locally.
- **Template source:** new frames were cloned from frame 05 (`509:564`). The old instances and connectors were removed, then nodes were placed on a 7-column grid (x = 127, 427, 727, 1027, 1327, 1627, 1927).
- **Core components:** terminal `443:3`, end `444:156`, agent `443:8`, guard `443:14`, router `443:24`.
- **Kit components:** user approval `508:146`, while loop `508:161`, file search `508:5`, vector store `508:26`, MCP `508:73`, transform `508:85`, memory `508:95`, human input `508:106`, model `508:116`, training `508:127`.
- **Port offsets for connectors:**
  - Guard, approval and loop nodes (150 tall): +95 and +131 from the top.
  - Router (270 tall): +96, +139, +182 and +225.
  - Three-port routers were resized to 227 and their Else row was hidden.
- **Overview frame:** the 00 How the Models Fit Together frame was not updated and still covers only rows A to C.

## 3. FDE Study Arena

Version 1 had four modes: AI grading, dictation, read-aloud and a mastery map. Jonathan found it too technical and asked for something simpler and more human. The current version has two modes.

- **Quiz**
  - 120 hand-written multiple-choice and true or false questions, 40 each at Easy, Medium and Hard, plus a Mixed option.
  - Rounds of 10, each with 2 real-world scenarios (21 scenarios in total).
  - Unseen questions are shown first.
  - The end screen shows the score, the best score per level and a review of misses.
  - Scoring 7 or more offers a move up to the next level.
- **Flow builder**
  - All 35 patterns, with steps rewritten in plain language.
  - Easy has the first step pre-placed. Medium uses longer flows. Hard adds one decoy step written for that flow.
  - Steps are marked green or red after checking. There is a Clear button and a placed-step counter, and no flow repeats twice in a row.
  - Testing: 100 correct solves across all levels passed in a test browser.
- **Storage:** progress and best scores are kept in the browser only.

### Tone guidance from Jonathan
- Plain language, human voice. Avoid anything that feels techy or written by AI.
- Concepts first, with a few real-world scenarios.
- No quotation marks or em dashes.

## 4. Key insights

### Core FDE concept areas (placemat page 1)
1. Model fundamentals
2. Prompt and context engineering
3. Retrieval (RAG)
4. Agents and tool use
5. Evaluation
6. Fine-tuning and post-training
7. LLMOps and production
8. Security, safety and governance
9. Integration and data
10. Identity and deployment
11. Emerging capabilities
12. FDE delivery layer

### Comparison with Gaurav Pandey's agentic system design diagram
- That diagram shows one system as 9 layers: channels, gateway, orchestration, models, tools, knowledge, async backbone, trust layer and CI/CD. Most of it maps onto patterns 01 to 35.
- **Ideas it has that ours lacks:** a kill switch to stop any agent, a separate identity for each agent, automatic rollback after a bad canary, a channels layer and named tooling (LangGraph, LiteLLM, Langfuse, Ragas, Kafka).
- **What ours has that it lacks:** document ingestion, permission-aware retrieval, prompt injection detail, deployment topologies, post-training, voice and computer use, and adoption and ROI.
- **Verdict:** it is the better whiteboard answer. Ours is the better study system.

### Lessons from the Anthropic report infographic (Where AI Really Pays Off)
- Value tracks how much the work itself changes (r = +0.39, self-reported, 58 companies).
- High value came from redesigning roles. Slide decks and ad hoc analysis scored lowest.
- Change alone is not enough. Executive dashboards involved big change but delivered low value.
- **The maturity ladder to use with customers:** change your own habits, add a review step, redefine a role, merge roles.
- Adoption is the main blocker, and most resistance comes from experts inside the company.
- Frame ROI as capacity rather than headcount cuts. Hiring slowed, but layoffs were rare.
- Tokens are now a budget line, so cost per task matters to executives.
- Staff-built apps are an opportunity to build a governed platform.
- **Caveat:** this is a third-party summary. Verify against the original Anthropic report before citing it.

## 5. Open items
- [ ] Add frame 36, Reference Architecture, in Figma. Map the 9 layers to our pattern numbers.
- [ ] Add a kill switch, identity per agent and auto rollback to the placemat and quiz.
- [ ] Add the AI value ladder to the placemat and as quiz questions.
- [ ] Build the 8 missing node kit components: cache, judge, trace, SQL, parser, trigger, auth and code interpreter.
- [ ] Update the 00 How the Models Fit Together frame to include rows D to F.
- [ ] Optionally, swap Inter for OpenAI Sans on the new frames.
- [ ] Optionally, move Study Arena progress to storage that carries across devices.
