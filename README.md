# gptnew

## Digital Marketing Agentic AI

This repository now includes a runnable program that creates a digital marketing campaign plan using an **agentic AI workflow** (specialized agents + orchestration + reflection).

### File
- `digital_marketing_agent.py`

### What it does
- Builds strategy recommendations based on campaign inputs.
- Chooses channels according to budget tier.
- Generates content pillars and ad copy drafts.
- Creates a weekly execution calendar.
- Suggests KPI targets and optimization experiments.
- Runs a reflection pass to improve output quality.

### Run

```bash
python3 digital_marketing_agent.py \
  --business "Acme Fitness" \
  --product "Online Personal Training" \
  --objective "Increase lead generation" \
  --audience "Busy professionals age 25-40" \
  --budget 5000 \
  --days 30 \
  --tone friendly
```

The script prints a JSON campaign plan.
