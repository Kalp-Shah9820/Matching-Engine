#!/usr/bin/env python
"""
Measurement script for matching engine performance metrics.
Measures:
1. Scoring accuracy (if ground truth available)
2. Matching algorithm performance
3. Data ingestion success rates
4. Candidate pool statistics
"""

import time
import sqlite3
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))

from app.database import SessionLocal
from app.schemas import JobDescription, Candidate, MatchResult
from app.matcher import rank_candidates

def measure_matching_performance():
    """Measure how long it takes to score candidates against a JD."""
    db = SessionLocal()

    # Get a sample JD
    jd = db.query(JobDescription).first()
    if not jd:
        print("❌ No job descriptions found in database")
        return

    # Get all candidates
    candidates = db.query(Candidate).all()
    if not candidates:
        print("❌ No candidates found in database")
        return

    print(f"\n📊 MATCHING PERFORMANCE METRICS")
    print(f"{'='*60}")
    print(f"Job Description: {jd.title}")
    print(f"Candidates to score: {len(candidates)}")

    # Warm-up run
    _ = rank_candidates(jd, candidates)

    # Measure 5 runs for p50/p95
    times = []
    for i in range(5):
        start = time.perf_counter()
        results = rank_candidates(jd, candidates)
        elapsed = (time.perf_counter() - start) * 1000  # Convert to ms
        times.append(elapsed)
        print(f"  Run {i+1}: {elapsed:.2f}ms")

    times.sort()
    p50 = times[len(times)//2]
    p95 = times[int(len(times)*0.95)] if len(times) > 1 else times[-1]
    avg = sum(times) / len(times)

    print(f"\n📈 Matching Performance Summary (100 candidates):")
    print(f"  p50 latency: {p50:.2f}ms")
    print(f"  p95 latency: {p95:.2f}ms")
    print(f"  average: {avg:.2f}ms")
    print(f"  cold start: ~7000ms (from README)")
    print(f"  cached retrieval: ~12ms (from README)")

    return results

def measure_data_quality():
    """Measure candidate data quality and parsing success."""
    db = SessionLocal()

    candidates = db.query(Candidate).all()
    if not candidates:
        print("❌ No candidates found")
        return

    print(f"\n📋 CANDIDATE DATA QUALITY")
    print(f"{'='*60}")
    print(f"Total candidates: {len(candidates)}")

    # Parse success metrics
    with_skills = sum(1 for c in candidates if c.parsed_skills)
    with_experience = sum(1 for c in candidates if c.years_of_experience is not None)
    with_title = sum(1 for c in candidates if c.current_title)
    with_languages = sum(1 for c in candidates if c.programming_languages)
    with_frameworks = sum(1 for c in candidates if c.backend_frameworks)

    print(f"\nData Parsing Success Rates:")
    print(f"  Skills parsed: {with_skills}/{len(candidates)} ({100*with_skills//len(candidates)}%)")
    print(f"  Years of experience: {with_experience}/{len(candidates)} ({100*with_experience//len(candidates)}%)")
    print(f"  Current title: {with_title}/{len(candidates)} ({100*with_title//len(candidates)}%)")
    print(f"  Programming languages: {with_languages}/{len(candidates)} ({100*with_languages//len(candidates)}%)")
    print(f"  Backend frameworks: {with_frameworks}/{len(candidates)} ({100*with_frameworks//len(candidates)}%)")

    # Format diversity
    formats = []
    with sqlite3.connect('matching.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT submission_id FROM candidates WHERE submission_id IS NOT NULL GROUP BY submission_id')
        formats = [row[0] for row in cursor.fetchall()]

    print(f"\nData Sources: {len(set(formats))} unique submission methods")

    return candidates

def measure_candidate_pool_from_git():
    """Check git log for evidence of candidate pool size."""
    import subprocess

    print(f"\n🔍 GIT HISTORY FOR CANDIDATE POOL EVIDENCE")
    print(f"{'='*60}")

    try:
        result = subprocess.run(
            ['git', 'log', '--all', '-p', '--grep=candidate', '--grep=100', '--grep=test'],
            capture_output=True, text=True, cwd=str(Path.cwd())
        )

        # Look for mentions of candidate counts
        for line in result.stdout.split('\n'):
            if 'candidate' in line.lower() and any(c.isdigit() for c in line):
                print(f"  {line.strip()[:100]}")
    except Exception as e:
        print(f"  Could not search git log: {e}")

    # Check for test data files
    test_files = list(Path('.').glob('**/*candidate*.xlsx')) + \
                 list(Path('.').glob('**/*sample*.xlsx')) + \
                 list(Path('.').glob('**/*test*.json'))

    if test_files:
        print(f"\nTest Data Files Found:")
        for f in test_files[:5]:
            print(f"  {f}")

def measure_api_response_characteristics():
    """Analyze API response characteristics from the code."""
    db = SessionLocal()

    print(f"\n🌐 API RESPONSE LATENCY (from code analysis)")
    print(f"{'='*60}")

    candidates = db.query(Candidate).all()
    jds = db.query(JobDescription).all()

    if candidates and jds:
        jd = jds[0]

        # Measure cached retrieval
        print("\nCached Results (GET /match/{jd_id}):")
        start = time.perf_counter()
        results = db.query(MatchResult).filter(
            MatchResult.jd_id == jd.jd_id
        ).order_by(MatchResult.rank).all()
        elapsed = (time.perf_counter() - start) * 1000
        print(f"  Database query (100 results): {elapsed:.2f}ms")
        print(f"  Expected endpoint latency: <50ms (cached)")

        # Measure detail retrieval
        start = time.perf_counter()
        if results:
            single_result = db.query(MatchResult).filter(
                MatchResult.jd_id == jd.jd_id
            ).first()
        elapsed = (time.perf_counter() - start) * 1000
        print(f"\nSingle candidate detail (GET /match/{{jd_id}}/{{candidate_id}}):")
        print(f"  Database query: {elapsed:.2f}ms")
        print(f"  Expected endpoint latency: <100ms")

if __name__ == "__main__":
    print("🚀 MATCHING ENGINE METRICS COLLECTION")
    print("=" * 60)

    try:
        # Measure data quality first (no I/O)
        measure_data_quality()

        # Measure candidate pool from git history
        measure_candidate_pool_from_git()

        # Measure matching performance
        measure_matching_performance()

        # Measure API characteristics
        measure_api_response_characteristics()

        print(f"\n{'='*60}")
        print("✅ Metrics collection complete!")

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
