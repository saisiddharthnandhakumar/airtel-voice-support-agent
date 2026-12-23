# Airtel internet support voice agent

Mesa School Voice AI case study. Mock API and mock data. Not affiliated with or endorsed by Airtel.

Inbound agent for "my internet is not working" calls: it verifies the caller, finds the cause and gives one clear next step.

- Agent: Bolna, ID `8e07198c-cba4-48d0-afea-aa4fb9c50201`
- Prompt: [prompt/system.md](prompt/system.md)
- Tools: [tools/](tools/) (the class key is replaced with `<CLASS_KEY>`)
- Eval set and test log: [test-log.md](test-log.md) or [eval-set.pdf](eval-set.pdf)
- One-page note: [onepager.md](onepager.md)
- Pitch deck: [deck/airtel-pitch.pdf](deck/airtel-pitch.pdf)

## Architecture

```mermaid
flowchart LR
  C[Caller] --> S[Deepgram nova-3] --> L[gpt-4.1-mini + prompt] --> T[ElevenLabs Turbo v2.5] --> C
  L --> V[verify_account]
  L --> O[check_outage]
  L --> R[run_line_test]
  L --> K[raise_ticket]
  V & O & R & K --> A[Mock telecom API]
  L --> H[Handoff: summary, reason, call ends]
```

## Call flow

Verify, then data left, then outage, then line test, then self-fix, then a ticket only after a clear yes.

At any point the caller can ask for a person. The agent gives a two-line summary, says "I am transferring your call because" with the reason, and the call ends. This uses Bolna's "Hangup using a prompt" setting ([prompt/hangup.md](prompt/hangup.md)). No phone number, email or message is involved.

## Settings that matter

| Setting | Value | Why |
|---|---|---|
| Temperature | 0.2 | Fewer invented words |
| Check-in message | 15 seconds of silence | The caller may be checking a cable |
| Hang up on silence | 30 seconds | Bolna's maximum. The default, 15, is too short to check a cable |
| Call limit | 10 minutes | Long enough for a self-fix |

## Rebuild the deck

Fill in `deck/values.json`, then run `./deck/build.sh` (macOS with Google Chrome).

## Known limits

- Tested in Bolna text chat. Voice latency is not measured yet.
- The handoff ends the call after the reason. No live person is connected in this demo. A real rollout would route the call to Airtel's support queue.
- The automatic hangup works in Bolna's text chat on all five handoff routes. It has not been checked on a voice call yet.
- The slow-tool and failed-tool cases have not been run.
- English only.
- Bolna retires gpt-4.1-mini on 31 December 2026, so the agent needs a model change and a full rerun of the eval set.
