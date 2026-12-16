# GramaGyan — Multilingual Government Services Assistant

A portfolio project exploring multilingual retrieval and accessible public-service interfaces. This repository now includes a standalone offline demonstration of the retrieval layer and browser interface. It uses synthetic help topics, not live eligibility or policy information.

The earlier project description included React, FastAPI, GPT-4o-mini, government web retrieval, mixed-language handling and browser speech. The reference implementation here does not reconstruct those unavailable original files or claim live web/LLM integration.

## Run locally

```bash
pip install -r requirements.txt
uvicorn app:app --reload
python -m unittest discover -s tests -v
```

Open http://127.0.0.1:8000 and try “agriculture”, “छात्रवृत्ति”, “వ్యవసాయం” or “scholarship kaise”. The UI supports optional browser speech when supported by the device. The API returns matching fixture topics and abstains for unsupported queries.

## Architecture

Browser UI → FastAPI /ask → Unicode normalization → keyword/alias ranking → source-labelled synthetic snippets or abstention.

The curated alias dictionary covers English, Hindi, Telugu and Roman Hindi examples; this is limited multilingual retrieval, not full translation or semantic search. The demo answers are short navigation guidance, not authoritative government advice. Consult official sources for real eligibility, deadlines and applications.

No credentials or external services are required. No personal data is requested. The API does not store queries. Browser speech may use the browser vendor's service.

## Bilingual scheme fixture API

`uvicorn gramagyan_app:app` runs the supplied English/Hindi keyword fixture reference. It returns local fixture IDs, not verified official citations. Run `python -m unittest test_scheme_reference -v`. The first offline UI demo remains available via `app.py`.
