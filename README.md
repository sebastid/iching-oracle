# The Oracle v0.3.3
1. Append Backend/health_patch.txt to existing Backend/main.py and deploy Render first. Verify /health returns {"status":"ready"}. No entropy is consumed.
2. Upload app.js, index.html, sw.js and classical.js to GitHub Pages root. Keep wisdom.js, icons, manifest and journal storage unchanged.
3. Reopen online; confirm v0.3.3. Check readiness, cold start, physical coins, endpoint override and journal.
Health checks on launch, foreground, reconnect, endpoint change and submission; no periodic keepalive. 90-second health timeout; original entropy timeout retained. Health checks confirm backend and key presence only, not ANU availability. No automatic substitute or entropy retry. Default endpoint remains https://iching-oracle.onrender.com/entropy.
