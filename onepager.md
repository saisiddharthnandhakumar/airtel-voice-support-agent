# One-page note: Airtel internet support voice agent

**Buyer:** Head of Customer Support. **Job:** handle "my internet is not working" calls from start to a clear next step.

## Latency
Median 551 ms and worst 1,556 ms per turn, over 60 turns in 7 web calls. This is the model's first word plus the first audio. It excludes the short wait to detect that the caller has stopped.
The telecom API answered direct requests in 0.15 to 0.34 seconds.

## Cost per call
Bolna shows $0.06 per minute for this stack. A 3-minute call costs about Rs 17 at Rs 92 per $. The 7 test calls averaged 1 min 26 s and $0.09 each.

## Business case
| Item | Value | Basis |
|---|---|---|
| Calls in scope per month | 1,00,000 | Estimate, under 1% of 15.4 million home customers |
| Human cost per call | Rs 40 | Low end of Rs 40 to 120 (Caller.digital, a vendor) |
| Resolved without a human | 60% | Estimate |
| Net saving | Rs 7 lakh a month | 60,000 x Rs 40 - 1,00,000 x Rs 17 |
| Setup | Rs 10 lakh | Estimate |
| Payback | About 1.4 months | At 60% resolved |
| Break-even | About 43% resolved | |

## Pilot
4 weeks, one city. Go if at least 50% of calls are resolved without a human and there are zero verification breaches.

## Known limits
- Tested on 7 web calls and in text chat, on mock data. Some failure cases have passed in chat only.
- The handoff gives the reason and ends the call. No live person is connected in this demo.
- English only.
- Bolna retires gpt-4.1-mini on 31 December 2026. Rerun the eval set on the replacement model.

## Sources
- [Airtel Q2 FY27 highlights](https://cxotoday.com/media-coverage/bharti-airtel-limited-q2-fy27-highlights/): 15.4 million Homes customers
- [LocalCircles survey, April 2025](https://m-www.localcircles.com/a/press/page/india-broadband-service-survey): 62% report disruption or low speed
- [Caller.digital cost comparison](https://caller.digital/blog/ai-voice-agent-vs-human-india-cost-roi): Rs 40 to 120 per contact handled by a person
