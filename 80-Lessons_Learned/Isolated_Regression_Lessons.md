# Regression and session lessons

Reference ARCH-011, ARCH-012, TC-022–TC-025, EV-012 and RUN-022–RUN-032. Historical reports only.

- Preserve the source of a legacy assertion even when its acceptance disposition changes. Version the replacement contract and maintain behavior compatibility tests.
- Separate process termination from observer timeout; retain the failed runner exit and independently established terminal state. Do not convert the original failure into a pass.
- Reused local UI logic can retain a local-only credential gate in a hosted adapter. Test retry and unauthorized-read denial together, and retain logout-pending behavior across reloads.
- A network-idle wait may fail before meaningful assertions; use observable state and preserve failed harness output. Synthetic network interception and mobile viewport rendering do not establish hosted end-to-end or physical-device success.
- A separately authorized local frontend run is not authorization for broader runtime, cloud or deployment validation.
