#!/usr/bin/env python3
"""
TDE Engine Client (P0.5)
Talks to the local model endpoint (strata/OpenAI-compatible).
Usage: python3 tools/engine_client.py <prompt_file> [--system SYSTEM] [--temperature T]
"""
import os, sys, json, requests, time

STRATA_URL = os.environ.get("STRATA_URL", "http://localhost:8080/v1")
MODEL = os.environ.get("STRATA_MODEL", "qwen4-35b-a3b-ad-uncensored-iq2_xxs")

def chat(prompt, system=None, temperature=0.7, max_tokens=2048):
    """Send a chat request to the model endpoint."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    
    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }
    
    r = requests.post(f"{STRATA_URL}/chat/completions", json=payload, timeout=120)
    if r.status_code != 200:
        return {"error": r.text, "status": r.status_code}
    
    data = r.json()
    return data

def grade_submission(task_id, handle, submission_text, rubric_text):
    """Grade one submission using the model."""
    prompt = f"""Grade this submission.

## Task ID
{task_id}

## Handle
{handle}

## Submission
{submission_text}

## Rubric
{rubric_text}

Return JSON with:
- dimension_scores (object)
- weighted_score (number)
- evidence_band (auto_approve|review|auto_penalty)
- justification (string)
- flags (array)
"""
    return chat(prompt, system="You are a grading assistant. Return valid JSON.")

def summarize_week(task_ids, grades_summary):
    """Summarize a week's tasks and grades."""
    prompt = f"""Summarize this week's tasks and grades.

## Task IDs
{task_ids}

## Grades Summary
{grades_summary}

Return a concise narrative summary."""
    return chat(prompt, system="You are a weekly summarizer. Be concise.")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: engine_client.py <prompt_file> [--system SYSTEM] [--temperature T]")
        sys.exit(1)
    
    prompt_file = sys.argv[1]
    system = None
    temperature = 0.7
    
    if "--system" in sys.argv:
        idx = sys.argv.index("--system")
        system = sys.argv[idx + 1]
    if "--temperature" in sys.argv:
        idx = sys.argv.index("--temperature")
        temperature = float(sys.argv[idx + 1])
    
    with open(prompt_file, 'r') as f:
        prompt = f.read()
    
    result = chat(prompt, system=system, temperature=temperature)
    print(json.dumps(result, indent=2))
