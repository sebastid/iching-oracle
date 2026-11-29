# The Oracle
Static, mobile-first I Ching PWA. No build dependencies. Create a GitHub repository, upload the contents of this folder to its main branch, then Settings > Pages > Deploy from a branch > main / root. Open the resulting HTTPS URL in Safari and Share > Add to Home Screen. Offline caching begins after the first successful online visit.

AI: copy the generated prompt, open ChatGPT, paste it, then paste the response into the journal if desired. No API key, no automatic AI request. A future integrated AI endpoint needs a separately hosted authenticated backend with server-side credentials. GitHub Pages cannot run that backend. Journal is local browser storage, not encrypted or synced; export before clearing site data. Digital draws use Web Crypto, not certified physical randomness. Names are concise English labels, not a full classical translation.

Local testing: python -m http.server 8000; visit localhost:8000. Run node test.js for core checks. Browser and iPhone installation have not been tested in this environment.
