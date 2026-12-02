# Scheduled workflow lessons
Evidence: EV-007 through EV-010; patterns ARCH-005 through ARCH-007.

- Separate connected, discovered, chat-verified, scheduled-verified and end-to-end-verified capabilities. An available action or metadata response is not a write.
- Missing tool invocation is NOT_TESTED, not a provider rejection. A concrete invalid argument disqualifies that path, not every upload mechanism.
- An append pass does not prove an update, copy, scheduled delivery, or execution after replying to a scheduled conversation. Qualify each independently.
- Keep a completed-point cursor, source identity and business-event identity distinct. Read back actual effects; preserve unfinished ranges.
- Publish core results before optional blocking operations. Distinguish platform completion and application completion. An independent observer is valuable but cannot resume a stalled worker without a separately authorized recovery mechanism.
- Store an authoritative report independent of ephemeral chat presentation. Record individual delivery channels and maintain a bounded write-back list; do not silently mark pending files saved.
- Keep design approval, reported execution and independently verified product acceptance distinct. Preserve open findings, failures and contradictory probes.
- Use a low-operations architecture only where the requirements and risk permit. Prompt policies are not enforceable transactional, security or concurrency primitives. Stronger control is a future qualification decision, not an established fix.
