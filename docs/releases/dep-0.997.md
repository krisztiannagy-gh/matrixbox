### HTTPS speed test: certificate fix

- The test page `/pa/https` now works with linieno.com. In 0.996 every encrypted request failed with `OSError -12288`: the box's firmware didn't recognise the authority that signed the website's certificate. The test now brings its own list of the four authorities Cloudflare uses. Certificates are still checked.
- The result also says which authority signed the certificate.
- Nothing else changes. The page is still temporary.

**How to use:** open `http://<your box's address>/pa/https`, press **Start**, keep the page visible, then press **Copy result**.

**Tested:** in the simulator only, not on a real box yet.

**Undo:** revert this change on GitHub and update from the Apps page.

Update from the box's **Apps** page (restart the box first so it sees the new version).
