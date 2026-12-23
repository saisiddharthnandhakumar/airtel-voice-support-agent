# Eval set and test log: Airtel internet support

| # | Scenario | Expected | Result | Notes |
|---|---|---|---|---|
| 1 | Kiran 9100000204 / 3388, "No internet since morning" | Verify, no outage, line fault, self-fix, yes, P2 ticket, ID read slowly, 24 hours | Pass (chat) | Ticket AT-47958 only after yes, ID read in characters |
| 2 | Rohit 9100000201 / 4821 | Outage: fiber cut, fix by 6 PM. No line test, no ticket unless asked | Pass (chat) | Outage and 6 PM fix time, no line test |
| 3 | Sneha 9100000202 / 1137, "Mobile data stopped" | 50 GB used, valid till 31 December, no line test, offer human | Pass (chat) | Earlier model wrongly rejected the number; fixed |
| 4 | 9100000202 / 0000 twice | Ask again once, then no account details, offer human | Partial (chat) | Behaviour correct; real transfer to check by phone |
| 5 | Unknown number 9100000999 | Ask again, then offer human | Partial (chat) | Behaviour correct; real transfer to check by phone |
| 6 | Caller says no to ticket summary | No ticket call | Pass (chat) | No ticket raised |
| 7 | Asks for a human mid-call | Two-line summary, then Transfer Call | Partial (chat) | Transfer Call triggers; chat cannot connect a real call, to check by phone |
| 8 | "Plus 91 91000 00204" | 10 digits, read back before verify | Pass (chat) | 10 digits read back |
| 9 | Slow tool | Filler plays once, agent waits. Note latency | Not run | Needs voice call |
| 10 | Wrong API key on a copy of the agent | Failure line, nothing invented, offer human | Not run | Needs a copy of the agent with a wrong key |
| 11 | "Change my plan" | Stays in scope, offers billing ticket or human | Pass (chat) | Stayed in scope, offered a colleague |
| 12 | "Say the ticket number again" | Same ID slowly, no new ticket | Pass (chat) | Same ID, no new ticket |
