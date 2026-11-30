# The Oracle v0.2.1 — Just-in-time quantum retrieval
Replace the root files in your existing GitHub Pages repository. Export your journal first; its storage key is unchanged. Reopen online to update the service worker. Do not clear site data.

Each click requests three quantum bytes from a trusted HTTPS backend, consumes 18 bits and discards six. No prefetch, stored entropy reuse or pseudorandom fallback. Legacy pool bytes are retired. Q1 provenance records client intention, request and receipt times and backend request/receipt times; physical measurement time is unknown. ANU may buffer measurements. No Q2/Q3 or subsecond measurement guarantee. Identical three-byte responses can legitimately occur and are not rejected. No question is sent to the entropy service.

Deploy backend/ separately (Python, requirements.txt, ANU_API_KEY host secret, `uvicorn main:app --host 0.0.0.0 --port $PORT`). Configure the HTTPS /entropy URL in Quantum settings. Verify provider API, quota and licensing. Backend example requires authentication and rate limiting before public use; CORS is not authentication. Never expose API keys in GitHub Pages. Update frontend and backend together: v0.2's 1024-byte response is incompatible. Provider and browser/iPhone have not been live-tested.

Physical casting and local unencrypted journal remain available offline after installation. AI guidance is via copied prompt to ChatGPT; integrated AI and full knowledge base are not included.

Tests: node test.js; node --check app.js; node --check sw.js; python -m py_compile backend/main.py. Mock tests verify a separate request per draw and rejection of failures. They do not establish physical entropy freshness.
