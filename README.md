# Modern Software Engineering: Homework Portfolio

| | |
| :-- | :-- |
| **Institution** | National Quemoy University (NQU), Department of Computer Science and Information Engineering |
| **Course** | Modern Software Engineering |
| **Student** | Fan, Quan-Rong (范權榮) |
| **Student ID** | 111210557 |

## Abstract

This repository consolidates the assignments completed for the Modern Software Engineering course. The work progresses from low-level networking fundamentals (an HTTP client built on raw sockets), through core engineering practice (version control, containerization, layered testing, package publishing), to algorithm design, LLM-based agents, and machine-checked proofs in Lean 4. A midterm project, an edge-deployed student hub, is included as a capstone of the first half of the course.

## Contents

1. [Summary of Assignments](#summary-of-assignments)
2. [Assignment Details](#assignment-details)
3. [Midterm Project](#midterm-project)
4. [Technology Overview](#technology-overview)
5. [Repository Structure](#repository-structure)
6. [Build and Run Instructions](#build-and-run-instructions)
7. [Learning Outcomes](#learning-outcomes)

## Summary of Assignments

| No. | Directory | Topic | Primary Technologies |
| :-- | :-- | :-- | :-- |
| HW01 | `HW01-MyCurl/` | HTTP client built from raw sockets | Python, TypeScript (Node.js) |
| HW02 | `HW02-nqu_system.py/` | Academic information system | Python, OOP, `pickle` |
| HW03 | `HW3/` | FairShare: roommate expense and utility manager | Full-stack web application |
| HW04 | `HW4/` | Git collaboration workflow | Git, GitHub |
| HW05 | `HW5/` | Containerized multi-service system | Docker Compose, Nginx, Node.js, PostgreSQL |
| HW06 | _Not included in this archive_ | | |
| HW07 | `HW7/` | Task Board with a three-layer test strategy | `unittest`, Playwright |
| HW08 | `HW8/` | Algorithm implementations | Greedy with heap, dynamic programming |
| HW09 | _Not included in this archive_ | | |
| HW10 | `HW10/` | Published npm logging utility | Node.js, npm |
| HW11 | `HW11/` | From LLM API to tool-using agent | Python, `pytest` |
| HW12 | `HW12/` | Formal proofs with AI assistance | Lean 4, Lake |
| HW13 | _Not included in this archive_ | | |
| Midterm | `qizhong/` | CataL1st OS student hub | FastAPI, Vue 3, Cloudflare Workers |

## Assignment Details

### HW01: HTTP Client from Raw Sockets

Reconstructs an HTTP client from first principles without `curl`, `requests`, `axios`, or `fetch`. HTTP/1.1 requests are assembled by hand, sent over TCP, wrapped in TLS for HTTPS, and the responses are parsed manually, including chunked transfer decoding.

- Two independent implementations: Python (`socket` and `ssl`, synchronous I/O) and TypeScript (`net` and `tls`, asynchronous and event-driven)
- Demonstrates that HTTP is a structured plain-text protocol layered over TCP and TLS
- Includes a showcase page (`index.html`) and a test script (`test.sh`)
- Repository: [samdrcr/se-hw1-curl](https://github.com/samdrcr/se-hw1-curl); Showcase: <https://samdrcr.github.io/se-hw1-curl/>

### HW02: NQU Academic Information System

A terminal-based school management system modeled on the NQU academic portal.

- Object-oriented design with an inheritance hierarchy (`Person`, `Student`, `Teacher`)
- Binary state persistence using Python's `pickle` serialization
- GPA computation, course assignment, and automatic seed-data bootstrapping on first run
- Files: `nqu_system.py`, `nqu_database.pkl`, `nqu_big_pickle.pkl`

### HW03: FairShare Roommate Expense Manager

A full-stack application for shared housing, accompanied by a project-value analysis covering utility and commercial value.

- **Utility splitting:** dynamic room configuration, sub-meter readings, Taiwan's tiered electricity pricing, and per-room occupancy weighting
- **Shared expense ledger:** records advance payments and balances
- **Maintenance board:** tracks repair requests through their status lifecycle
- Debt-minimizing settlement and a RESTful API, with separate frontend and backend (`HW3/fairshare/`)

### HW04: Git Collaboration Workflow

A technical write-up of the four core collaborative Git operations: branching, merging (including `--no-ff` merge commits), forking with an `upstream` remote, and pull requests. Each section presents the concept, the exact commands used, and a workflow analysis.

### HW05: Containerized System with Docker Compose

A three-service architecture orchestrated with Docker Compose:

- **Nginx:** serves static content and acts as a reverse proxy for API requests
- **Node.js (Express):** application backend
- **PostgreSQL:** persistent storage, initialized by `database/init.sql`

The system is started with `docker compose up --build -d` and is served at `http://localhost:8080`.

### HW07: Task Board and Layered Testing

A lightweight Task Board application (Python standard-library `http.server` backend, vanilla JavaScript frontend) designed to demonstrate a three-layer testing strategy with non-overlapping responsibilities.

| Layer | Scope | Tooling | Location |
| :-- | :-- | :-- | :-- |
| Unit | Server business rules | Python `unittest` | `tests/unit/test_core.py` |
| System | HTTP API contract | HTTP server and `urllib` | `tests/system/test_api.py` |
| End-to-end | Browser workflow | Playwright (Chromium) | `tests/e2e/report.spec.mjs` |

### HW08: Algorithm Implementations

Two projects applying classical algorithms to practical problems.

1. **FairShare Core (minimum cash flow):** a greedy algorithm using a max-heap (`heapq`) that settles group debts in at most N-1 transactions. Implementation: `fair_share_algorithm.py`.
2. **MacroForge (diet optimizer):** an unbounded knapsack formulation solved with dynamic programming. It maximizes protein under a calorie limit and uses backtracking to reconstruct the meal plan. Implementation: `diet_optimizer_dp.py`.

### HW10: `catal1st-logger-utils` npm Package

A zero-dependency Node.js terminal logging utility exposing `logInfo`, `logSuccess`, and `logError`, which emit `[INFO]`, `[SUCCESS]`, and `[ERROR]` prefixed output. The package includes a `package.json`, API documentation, and an MIT license.

### HW11: From LLM API to Agent

Builds a tool-using agent incrementally, without an agent framework, on the principle that an agent is an LLM combined with tools and a control loop.

- `step1_chat.py`: a baseline API call
- `step2_one_tool.py`: the model requests a tool call without executing it
- `agent.py`: the complete agent loop, bounded by `MAX_STEPS = 10`
- `tools.py`: sandboxed tools (`calculator` using AST parsing instead of `eval`, `list_dir`, `read_file`, `word_count`)
- `test_agent.py`: offline tests using a mock client, requiring no API key or network access

### HW12: Formal Proofs in Lean 4

Machine-checked proofs built on the Curry-Howard correspondence, in which a statement is a type and a proof is a term checked by Lean's kernel.

- Modules: `Implication`, `AndOr`, `Classical`, `Quantifiers`, `Induction`
- `Axioms.lean` supports `#print axioms` verification
- Built with Lake (`lakefile.toml`, `lean-toolchain`)

## Midterm Project

### CataL1st OS (Student Hub)

Location: `qizhong/qizhong_midterm/`

A terminal-themed student productivity application deployed entirely at the network edge using Cloudflare Workers and Pyodide, delivered as a single-file application.

| Module | Function |
| :-- | :-- |
| SYS_DIRECTIVES | Task management, sorted by due date |
| FOCUS_PROTOCOL | 25-minute Pomodoro timer that logs study time |
| FINANCE_LOG | Daily expense tracking in NT$ |
| SCRATCHPAD | Persistent quick notes |

Because edge workers are stateless, the application provides JSON export and import to back up and restore workspace state. The backend uses FastAPI with Pydantic v1 (pinned below FastAPI 0.100 to stay within Cloudflare's startup CPU limit), and the frontend uses Vue 3 with Tailwind CSS. Deployment is handled through `pywrangler`.

## Technology Overview

| Area | Technologies |
| :-- | :-- |
| Languages | Python, TypeScript, JavaScript, Lean 4, SQL |
| Backend | Python `http.server`, Node.js and Express, FastAPI |
| Frontend | HTML, CSS, vanilla JavaScript, Vue 3, Tailwind CSS |
| Data | PostgreSQL, `pickle`, in-memory storage |
| Infrastructure | Git and GitHub, Docker, Docker Compose, Nginx, Cloudflare Workers |
| Testing | `unittest`, Playwright, `pytest` |
| Algorithms | Greedy methods with heaps, dynamic programming |
| AI and formal methods | LLM tool-use agent, Lean theorem proving |

## Repository Structure

```text
.
├── HW01-MyCurl/          HTTP client (Python and TypeScript)
├── HW02-nqu_system.py/   Academic information system
├── HW3/                  FairShare full-stack application
├── HW4/                  Git collaboration documentation
├── HW5/                  Docker Compose services
├── HW7/                  Task Board and test suites
├── HW8/                  FairShare Core and MacroForge
├── HW10/                 catal1st-logger-utils package
├── HW11/                 LLM agent
├── HW12/                 Lean 4 proofs
└── qizhong/              Midterm project (CataL1st OS)
```

## Build and Run Instructions

Each assignment is self-contained; consult the README within each directory for full details.

```bash
# HW01: Python client
python HW01-MyCurl/python_curl.py

# HW02: NQU system
python HW02-nqu_system.py/nqu_system.py

# HW05: Docker services (served at http://localhost:8080)
cd HW5 && docker compose up --build -d

# HW07: test suites
cd HW7 && npm install
python -m unittest discover tests/unit
npx playwright test

# HW08: algorithms
python HW8/fair_share_algorithm.py
python HW8/diet_optimizer_dp.py

# HW11: agent (offline tests require no API key)
cd HW11/HW11 && pip install -r requirements.txt && pytest -q

# HW12: Lean proofs
cd HW12/HW12 && lake build

# Midterm: local edge development server
cd qizhong/qizhong_midterm && pywrangler dev
```

Prerequisites vary by assignment and may include Node.js, Docker, Lean and Lake, `uv`, and an API key supplied through a `.env` file (HW11).

## Learning Outcomes

- **Protocol fundamentals:** implementing HTTP over TCP and TLS clarifies what high-level libraries abstract away.
- **Engineering practice:** disciplined use of Git, containers, and layered testing improves reliability and reproducibility.
- **Algorithmic problem solving:** heap-based greedy methods and dynamic programming are applied to practical optimization problems.
- **AI systems:** building an agent from first principles clarifies how LLM tool use operates.
- **Formal verification:** Lean demonstrates how correctness can be established by machine-checked proof rather than testing alone.
