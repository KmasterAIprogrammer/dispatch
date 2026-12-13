# Dispatch — Ticket triage and quote approval


<img width="2431" height="1535" alt="dispatch1" src="https://github.com/user-attachments/assets/f9cb953d-7903-42d8-9ed0-c3760c692293" />

| Category | Technology | Purpose |
|---|---|---|
| Programming language | Python 3.11 | Backend and AI logic |
| AI framework | Scikit-learn | Training and inference |
| ML model | Logistic Regression | Customer request classification |
| NLP | TF-IDF | Text vectorization |
| Data extraction | Regex | Product and quantity extraction |
| Backend | FastAPI | REST API |
| Validation | Pydantic | Request validation |
| Server | Uvicorn | Application hosting |
| Frontend | HTML, CSS, JavaScript | Interactive UI |
| Testing | unittest, HTTPX | Automated API tests |
| CI/CD | GitHub Actions | Automated verification |
| Browser testing | Playwright | UI testing |

**AI capabilities**
- Automatic intent classification.
- Confidence scoring.
- Product and quantity extraction.
- Inventory verification.
- Automated quotation generation.
- Human approval workflow.
- Uncertain request detection.
**Requirements**
- Training: 15 example messages, trained locally at startup.
- Hardware: CPU only.
- LLM: None.
- External API: None.
- Cost: Free.
- Architecture: Supervised machine learning combined with rule-based business automation.



Compare **Please quote 3 chairs** with **Quote 20 lamps**. The first produces a €267 draft. The second exceeds available stock and disables export. Try a refund or shipping question next.

A logistic regression classifier learns from 15 fictional messages on startup. Low scores go to manual review. Quotes use integer cents and an explicit quantity check. A human can download the reviewed draft. No email, inventory mutation, payment or CRM connection occurs.

Scores are uncalibrated. This is a supervised workflow demo with templates. Complex requests can be misclassified. Inspect all replies before using them. A realistic next evaluation would use separate anonymized tickets and measure per-class recall and incorrect approval rates.

## Quick start

Use Python 3.11 or 3.12. From this directory, create an environment with `python -m venv .venv`. Activate it using `.venv\Scripts\activate.bat` in Windows Command Prompt or `source .venv/bin/activate` on macOS or Linux.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [the app](http://127.0.0.1:8000) or [interactive API docs](http://127.0.0.1:8000/docs). The POST route is `/api`. Run one app at a time or choose different ports. The default mode requires no model download or API key.

## Browser checks

The GitHub Actions workflow runs checks and uploads preview.png as a workflow artifact. To run the browser check locally with the server running, install Python 3.12 and execute `python -m pip install playwright`, `python -m playwright install chromium` and `python smoke.py`. Browser checks use the default settings and never request real model inference.

Designed for local demos. Keep the server bound to loopback. Apache-2.0 covers the included source. Third-party dependencies and models retain their own terms.

- Fixed installing with custom env (in local folder):
set "PIP_CONFIG_FILE=nul" && set "PIP_EXTRA_INDEX_URL=" && set "PIP_INDEX_URL=" && python -m pip install --retries 0 -r requirements.txt && python -m unittest -v && python -m uvicorn app:app --reload
