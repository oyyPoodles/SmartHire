# Capability Scoring Engine (ENG-1)

## Overview
The Capability Scoring Engine is a deterministic skill-evaluation module designed to assess a candidate’s **job readiness** based purely on **demonstrated skills**, not resumes or subjective judgments.

This module answers one core question:

> **“Does the candidate have the required skills?”**

It is intentionally simple, explainable, and bias-free, making it suitable as a **base intelligence layer** in AI-driven hiring systems.

---

## Scope & Responsibility (ENG-1)

This module is responsible for:
- Normalizing raw skill scores
- Computing a weighted capability score
- Classifying candidates into readiness bands
- Exposing a clean, API-ready JSON output

This module **does NOT** handle:
- Resume parsing
- Attrition or retention logic
- Hiring decisions
- Natural language explanations

---

## Inputs

| Input Field | Type | Range | Description |
|------------|------|-------|-------------|
| `coding_score` | float / int | 0–100 | Coding assessment score |
| `scenario_score` | float / int | 0–100 | Scenario / problem-solving score |

Invalid, missing, or out-of-range values are handled safely via normalization.

---

## Scoring Logic

### Normalization
All inputs are clamped to the range **0–100**.
- `None` or invalid values → `0`
- Values < 0 → `0`
- Values > 100 → `100`

### Capability Formula
