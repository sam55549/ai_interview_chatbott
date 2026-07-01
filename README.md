# AI Interview Coach + ATS Resume Checker

A RAG-based interview coaching chatbot with an ATS resume checker, built with PyTorch/
sentence-transformers (local retrieval), Streamlit (UI), and Hugging Face Inference
Providers (cloud generation — no local model load, so it runs fine on 8GB RAM).

## Project structure
```
interview-ragbot/
├── app.py                  # Streamlit entrypoint
├── rag/
│   ├── store.py             # shared embedder + Chroma vector store
│   ├── ingest.py             # chunks & embeds data/interview_corpus/
│   ├── retriever.py          # similarity search
│   └── coach.py               # HF Inference Providers client + RAG generation
├── ats/
│   ├── parser.py              # PDF/DOCX resume text extraction
│   ├── scorer.py               # keyword + semantic ATS scoring
│   └── report.py               # HF-generated resume feedback
├── data/
│   ├── interview_corpus/      # sample Q&A / STAR / SWE prep markdown files
│   └── skills_bank.json       # role -> keyword list for ATS matching
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

---

## 1. Local setup

```bash
git clone <your-repo-url>
cd interview-ragbot
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Get a Hugging Face token at https://huggingface.co/settings/tokens with the
**"Make calls to Inference Providers"** permission checked.

```bash
cp .env.example .env
# edit .env and paste your token: HF_TOKEN=hf_...
```

Ingest the sample corpus into the local vector store (re-run this any time you add
files to `data/interview_corpus/`):
```bash
python -m rag.ingest
```

Run the app:
```bash
streamlit run app.py
```
Open http://localhost:8501 — you should see two tabs: **Interview Coach** and
**ATS Resume Checker**.

### Extending the corpus
Add more `.md` or `.txt` files to `data/interview_corpus/` (one topic per file works
well), then re-run `python -m rag.ingest`. Add more roles/keywords to
`data/skills_bank.json` for better ATS matching on non-SWE roles.

---

## 2. Test with Docker locally

```bash
docker compose up --build
```
Visit http://localhost:8501. The image pre-ingests the sample corpus at build time,
so it's usable immediately.

---

## 3. Push to GitHub

If you don't have a repo yet:

```bash
cd interview-ragbot
git init
git add .
git commit -m "Initial commit: RAG interview coach + ATS checker"
```

Create a new empty repo on GitHub (github.com/new — don't initialize with a README,
you already have one), then:

```bash
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main
```

**Important**: `.env` is already in `.gitignore`, so your token won't be pushed.
Never commit it.

---

## 4. Deploy on Railway

1. Go to https://railway.app and sign in with GitHub.
2. Click **New Project** → **Deploy from GitHub repo** → select your repo.
3. Railway auto-detects the `Dockerfile` and builds it.
4. Go to the service's **Variables** tab and add:
   - `HF_TOKEN` = your Hugging Face token
   - (optional) `HF_MODEL` = `Qwen/Qwen2.5-7B-Instruct` if you want a different/ungated model
5. Under **Settings → Networking**, click **Generate Domain** to get a public URL.
6. Railway will redeploy automatically on every push to `main`.

That's it — your app will be live at the generated `*.up.railway.app` URL.

### If you hit HF rate limits
The free HF Inference Providers tier has rate limits suitable for personal/demo use,
not high traffic. If you hit limits: switch to an ungated model like
`Qwen/Qwen2.5-7B-Instruct` via the `HF_MODEL` env var, wait for the limit to reset, or
upgrade to HF PRO ($9/month) for higher limits.

### If a model requires gated access
Some models (certain Llama variants) require accepting a license on the model's
Hugging Face page first, using the same account as your token. If you get an access
error, visit the model page on huggingface.co and accept the terms, or switch to an
ungated model.

---

## 5. Next steps / ideas
- Fine-tune the `all-MiniLM-L6-v2` embedder on interview-domain pairs for sharper retrieval.
- Add a "mock interview mode" that asks questions from the corpus proactively instead of
  waiting for the user to prompt.
- Expand `skills_bank.json` with more roles and synonyms (e.g. "ML" vs "machine learning").
- Add resume-section-aware parsing (experience vs skills vs education) for more precise scoring.
