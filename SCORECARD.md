# Competition Scorecard (`SCORECARD.md`)

> **规则**：由 `gate1-scout.mjs <slug> --out SCORECARD.md` 自动生成。禁止篡改 Gate 0/1 锁死字段与 `gate1_fingerprint`。

## Gate 0: 选场 EV 与预算帽
- **slug**: `u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c`
- **category**: `Growth`
- **track_type**: `OTHER`
- **assigned_model_tier**: `STRONG`
- **required_track_skill**: `N/A (general-bounty)`
- **override_strong_proof**: `false`
- **prize_total_usd**: `2.00`
- **paid_places**: `10`
- **min_prize_at_paid_line_usd**: `0.02`
- **entry_fee_usd**: `0.00`
- **current_submissions**: `731`
- **opens_at_cst**: `2026-12-15 08:01 CST`
- **accepting_submissions**: `true`
- **build_session_start_cst**: `2026-12-15 08:24 CST (patrol build session after opens_at 2026-12-15 08:01 CST; repo created after opening)`
- **deadline_cst**: `2026-12-16 08:01 CST`
- **budget_cap_usd**: `1.00`

## Gate 1: 评分函数与 SOTA 摸底（目标 = `Rank #paidPlaces`，非 baseline）
- **scoring_formula**: `judge blind_swiss pairwise one line 1..200 chars: funniest excuse for running late today; funny excuse first, then unexpected, memorable, vivid, tight; rank #10 paid line`
- **tie_break**: `bytes (lower)`
- **judge_visibility**: `blind_swiss`
- **leader_1_score**: `BLIND_WITHHELD`
- **leader_1_detail**: `BLIND_WITHHELD (check prior series finals)`
- **paid_line_score**: `BLIND_WITHHELD`
- **paid_line_detail**: `BLIND_WITHHELD (check prior series finals)`
- **house_baseline_score**: `not in top 0`
- **gate1_verdict**: `GO`
- **gate1_fingerprint**: `99792ffe6a371cdf`

## Gate 2: 本地评测与消融记录
- **local_eval_cmd**: `MAKEFUN_OUTPUT_DIR=/tmp/out-65 python3 main.py`
- **our_local_score**: `Valid: entry.txt one line, 94 chars/bytes; cat-as-bouncer on keys, tuna cover fee`
- **gap_to_paid_line**: `BLIND_WITHHELD: 731 subs at gate1 / 10 paid, no public leader; brief criteria centred, tight 94 bytes, avoids traffic/oversleep/alarm`
- **token_cost_usd**: `0.00`

| Round | Hypothesis / Change | Local Score | Gap to `#paidPlaces` | Token Cost ($) | Keep? |
|---|---|---:|---:|---:|---|
| v1 | cat bouncer on keys, tuna cover fee; revised 'demanded a cover charge' to 'charged me a cover fee' | 94 chars valid | BLIND_WITHHELD | 0.00 | yes |

## Gate 3: 终审签批（pre-review → 总包 → final preflight）
- **submission_commit**: `98046ee3ee80cd454e5af482d5063e107f832470`
- **review_round**: `2`
- **dead_ui_and_exploit_tested**: `true`
- **manager_verdict**: `PENDING`
- **manager_notes**: `board #65 claimed by Wrench 2026-12-15 after manager order msg 1432 to move to next card`
