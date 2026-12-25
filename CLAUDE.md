# CLAUDE.md

Guidance for AI coding assistants working in this repository.

## What this is

A reference implementation that compares two ways to run automated research with OpenAI:

- a custom multi-agent workflow built on the OpenAI Agents SDK
- the native Deep Research API (`o3-deep-research`, `o4-mini-deep-research`)

A router picks a method from the query, or the caller chooses one. The project is dormant: the feature was completed on
2025-09-25 and is kept for reference.

## Layout

| Path | Contents |
|---|---|
| `openai_agents_research.py` | Agents SDK workflow |
| `openai_deep_research_api.py` | Deep Research API wrapper |
| `openai_research_interface.py` | Unified interface and routing |
| `streamlit_app.py`, `streamlit_simple.py` | Web interfaces |
| `validation_test.py`, `quick_test.py`, `final_test.py` | Component checks |
| `test_deep_research.py`, `test_multi_agent_only.py` | Further test scripts |
| `OpenAI-DeepResearch-aget/` | Experimental agent built around the same code |

## Working here

- Install with `pip install -r requirements.txt`. The Agents SDK workflow also needs `pip install openai-agents`.
- Set `OPENAI_API_KEY` in the environment or in an untracked `.env` file. `.env.example` lists the variables.
- Live research runs call paid OpenAI APIs.
- `README.md` holds the setup, usage and design notes.

## Public repository rules

- Never commit API keys, personal data, or local machine paths.
- Keep content that is not about this project out of this repository.
- Session notes and session state stay local. `.gitignore` covers the usual file names.
