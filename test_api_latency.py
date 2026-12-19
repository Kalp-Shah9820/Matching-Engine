#!/usr/bin/env python
"""
Test API latency by simulating HTTP requests.
Uses the database directly to extract the test data and measure response building.
"""

import time
import json
from app.database import SessionLocal
from app.schemas import JobDescription, Candidate, MatchResult
from app.routers.match import _get_or_run_match
from app.models import MatchSummary

def test_match_ranking_endpoint():
    """Simulate GET /match/{jd_id} endpoint."""
    db = SessionLocal()

    jd = db.query(JobDescription).first()
    if not jd:
        print("❌ No JD found")
        return

    print(f"\n🌐 SIMULATING GET /match/{jd.jd_id}")
    print(f"{'='*60}")

    # Test cached retrieval (most common path)
    print("Test 1: Cached results (typical user flow)")
    times = []
    for i in range(10):
        start = time.perf_counter()

        # This mimics what the API endpoint does
        _, results, is_fresh = _get_or_run_match(jd.jd_id, db, force_rerun=False)

        # Serialize to JSON (simulating FastAPI response)
        output = []
        for r in results[:20]:
            if isinstance(r, MatchResult):
                candidate = db.query(Candidate).filter(
                    Candidate.candidate_id == r.candidate_id
                ).first()
                output.append({
                    "rank": r.rank,
                    "candidate_id": r.candidate_id,
                    "name": candidate.name if candidate else "Unknown",
                    "current_title": candidate.current_title if candidate else "N/A",
                    "location": candidate.location if candidate else "N/A",
                    "score": r.score,
                    "score_percent": f"{round(r.score * 100)}%",
                    "explanation": r.explanation,
                })

        json_output = json.dumps(output)
        elapsed = (time.perf_counter() - start) * 1000
        times.append(elapsed)

    times.sort()
    p50 = times[len(times)//2]
    p95 = times[int(len(times)*0.95)]

    print(f"  p50: {p50:.2f}ms")
    print(f"  p95: {p95:.2f}ms")
    print(f"  avg: {sum(times)/len(times):.2f}ms")
    print(f"  (With JSON serialization and DB lookups)")

    # Test fresh matching (first run or force_rerun)
    print("\nTest 2: Fresh match computation")
    start = time.perf_counter()
    _, results, is_fresh = _get_or_run_match(jd.jd_id, db, force_rerun=True)
    elapsed = (time.perf_counter() - start) * 1000
    print(f"  Fresh computation + cache: {elapsed:.2f}ms")
    print(f"  (This includes re-scoring all {len(results)} candidates)")

def test_detail_endpoint():
    """Simulate GET /match/{jd_id}/{candidate_id} endpoint."""
    db = SessionLocal()

    jd = db.query(JobDescription).first()
    candidate = db.query(Candidate).first()

    if not jd or not candidate:
        print("❌ Missing test data")
        return

    print(f"\n🌐 SIMULATING GET /match/{jd.jd_id}/{candidate.candidate_id}")
    print(f"{'='*60}")

    from app.matcher import (
        build_jd_text, score_skills, score_experience,
        score_seniority, score_availability, _build_explanation, WEIGHTS
    )

    times = []
    for i in range(5):
        start = time.perf_counter()

        jd_text = build_jd_text(jd)

        skill_score, matched, missing = score_skills(
            jd_required_skills=jd.required_skills,
            jd_full_text=jd_text,
            candidate_parsed_skills=candidate.parsed_skills,
            candidate_programming_langs=candidate.programming_languages,
            candidate_backend_frameworks=candidate.backend_frameworks,
        )

        exp_score, exp_note = score_experience(
            jd_full_text=jd_text,
            candidate_years=candidate.years_of_experience,
        )

        sen_score, sen_note = score_seniority(
            jd_title=jd.title,
            candidate_engineer_type=candidate.engineer_type,
            candidate_current_title=candidate.current_title,
        )

        avail_score, avail_note = score_availability(
            is_actively_looking=candidate.is_actively_looking,
            notice_period=candidate.notice_period,
        )

        final_score = round(
            WEIGHTS["skill"] * skill_score +
            WEIGHTS["experience"] * exp_score +
            WEIGHTS["seniority"] * sen_score +
            WEIGHTS["availability"] * avail_score,
            4,
        )

        # JSON serialization
        response = json.dumps({
            "candidate_id": candidate.candidate_id,
            "score": final_score,
            "skills_matched": matched,
            "skills_missing": missing,
        })

        elapsed = (time.perf_counter() - start) * 1000
        times.append(elapsed)

    print(f"Detail computation (5 runs):")
    for i, t in enumerate(times, 1):
        print(f"  Run {i}: {t:.2f}ms")

    times.sort()
    p50 = times[len(times)//2]
    p95 = times[int(len(times)*0.95)] if len(times) > 1 else times[-1]

    print(f"\n  p50: {p50:.2f}ms")
    print(f"  p95: {p95:.2f}ms")
    print(f"  (Includes all 4 scoring signals + DB query)")

if __name__ == "__main__":
    print("🔬 API LATENCY TESTING")
    print("=" * 60)

    try:
        test_match_ranking_endpoint()
        test_detail_endpoint()

        print(f"\n{'='*60}")
        print("✅ API latency tests complete!")

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
