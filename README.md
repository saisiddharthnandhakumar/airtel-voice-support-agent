# Airtel internet support voice agent

Mesa School Voice AI case study. Mock API and mock data. Not affiliated with or endorsed by Airtel.

Inbound agent for "my internet is not working" calls: it verifies the caller, finds the cause and gives one clear next step.

- Agent: Bolna, ID `8e07198c-cba4-48d0-afea-aa4fb9c50201`
- Prompt: [prompt/system.md](prompt/system.md)
- Tools: [tools/](tools/) (the class key is replaced with `<CLASS_KEY>`)
- Test log: [test-log.md](test-log.md)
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
  L --> H[Transfer Call to a human]
```

## Call flow

Verify, then data left, then outage, then line test, then self-fix, then a ticket only after a clear yes.

## Known limits

- Transfer Call is configured; a live transfer has not been verified (text chat cannot place one).
- Tests so far were run in Bolna text chat, not voice.
- Slow-tool and failed-tool cases have not been run.
