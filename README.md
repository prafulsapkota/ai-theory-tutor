# AI Systems Theory Tutor (`ai-theory-tutor`)

A portable, harness-agnostic **Agent Skill** for mastering **AI Systems theory** (adapted from the 8 selected [TrenTorch AI Systems](https://trentorch.com/modules/aisys) submodules) across **Antigravity**, **Claude Code**, **Codex**, **Cline**, and any Agent Skills–compatible harness.

## Install with `npx skills add`

Install this skill in any supported agent harness (**Antigravity**, **Claude Code**, **Codex**, **Cline**, **Cursor**, etc.) with one command:

```bash
npx skills add prafulsapkota/ai-theory-tutor
```

Or install directly for a specific harness using the bundled local installer:

```bash
./install.sh --antigravity   # ~/.gemini/config/skills/ai-theory-tutor
./install.sh --claude        # ~/.claude/skills/ai-theory-tutor
./install.sh --codex         # ~/.agents/skills/ai-theory-tutor
./install.sh --cline         # ~/.cline/skills/ai-theory-tutor
./install.sh --all           # Install into all four
```

## Zero-Config First Run

There is **no manual setup step**. On the very first run of the skill, `scripts/tracker.py` automatically creates `~/.ai-theory-tutor/` (or `$AI_THEORY_TUTOR_HOME`) with:

- `curriculum.json` — seeded from `assets/curriculum.default.json` (editable; add new modules/topics/subtopics anytime)
- `progress.json` — persistent mastery levels (`0–5`), open `weak_areas`, and session history
- `PROGRESS.md` — auto-rendered visual mastery dashboard
- `CURRICULUM.md` — auto-rendered curriculum outline including any custom additions

Because state lives in `~/.ai-theory-tutor/` outside the skill install directory:
- All harnesses (**Antigravity**, **Claude Code**, **Codex**, **Cline**) automatically share the exact same progress.
- Updating the skill via `npx skills update` will **never** overwrite your progress or custom topics.

---

## Included Submodules (8 Submodules · 32 Topics · 116 Subtopics)

1. **Mathematics for ML** — Mathematical Notations, Linear Algebra, Calculus, Statistics
2. **Classical ML** — Supervised Models, Unsupervised Learning, Evaluation & Model Selection, Semi-Supervised Learning, Sequence & Topic Models
3. **Deep Learning** — Core Mechanics, Training & Sequence Models, Architectures, Generative Models, Graph Neural Networks, ML Compilers
4. **Modern NLP** — Language Modeling Foundations, Tokens/Embeddings/Attention, Transformers & LLM Engineering, Fine-tuning, Evaluation
5. **Inference** — Core Inference Systems, Inference Optimization, Interpretability
6. **Reinforcement Learning** — Tabular Methods, Post-Training & Alignment
7. **Agentic & GenAI** — Real-Time & Self-Improving Agents, Orchestration, Tools & Protocols, Memory & Retrieval, Safety & Evaluation
8. **Production & Reliability** — Production ML, Reliability/Safety/Evaluation

> See [`skills/ai-theory-tutor/references/curriculum_overview.md`](./skills/ai-theory-tutor/references/curriculum_overview.md) for the full default curriculum tree.

---

## How the Mastery Loop Works

Every subtopic follows a strict, theory-only cycle (no boilerplate coding exercises):

1. **Understanding Session (`learning`)** — Conversational, intuition-first teaching with Socratic check-ins.
2. **Testing Session (`testing`)** — Conceptual exam (first-principles, what-if, trade-offs, failure modes, math intuition).
3. **Gap Diagnosis & Targeted Reteaching (`relearning`)** — If any concept is partial or missing, only those specific `weak_areas` are retaught from a fresh angle.
4. **Re-Exam (`retesting`)** — Fresh scenarios re-test the weak areas until zero gaps remain and mastery reaches **5/5**.
5. **Mastered & Advance (`mastered`)** — Subtopic is marked done and the tutor advances to the next subtopic.

---

## Starting a Session in Any Harness

Prompt your agent with:
- *"Let's start my AI theory study session using `ai-theory-tutor`."*
- *"Show my AI theory progress and resume where we left off."*
- *"Add a new subtopic on Speculative Decoding variants under Inference Optimization."*

## Direct CLI Usage (`tracker.py`)

```bash
# Check status & mastery progress (auto-initializes ~/.ai-theory-tutor/ on first run)
python3 skills/ai-theory-tutor/scripts/tracker.py status
python3 skills/ai-theory-tutor/scripts/tracker.py list --module modern-nlp
python3 skills/ai-theory-tutor/scripts/tracker.py next

# Extend the curriculum anytime
python3 skills/ai-theory-tutor/scripts/tracker.py add-module --id computer-vision --title "Computer Vision" --description "Vision architectures and generation."
python3 skills/ai-theory-tutor/scripts/tracker.py add-topic --module computer-vision --id vision-arch --title "Deep Vision Architectures"
python3 skills/ai-theory-tutor/scripts/tracker.py add-subtopic --topic computer-vision.vision-arch --id vit --title "Vision Transformer" --theory-focus "Patchification, positional embeddings, inductive bias vs CNNs."
```

## Updating

```bash
npx skills update
```

Your learning progress and custom curriculum additions in `~/.ai-theory-tutor/` are preserved automatically across updates.
