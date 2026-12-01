"""Example  proxy; configure secrets on host, not in GitHub Pages."""
import urllib.error
import os
from datetime import datetime, timezone
import json
import urllib.request
from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=['https://sebastid.github.io'], allow_methods=['GET'], allow_headers=['*'])
@app.get('/entropy')
def entropy():
    key = os.environ.get('ANU_API_KEY')
    if not key:
        raise HTTPException(503, 'Quantum provider not configured')
    try:
        req = urllib.request.Request('https://api.quantumnumbers.anu.edu.au?length=3&type=uint8', headers={'x-api-key': key})
        requested = datetime.now(timezone.utc).isoformat()
        with urllib.request.urlopen(req, timeout=12) as r:
            data = json.load(r)
        values = data['data']
        if data.get('success') is not True or len(values)!=3 or any(type(x)!=int or not 0<=x<=255 for x in values):
            raise ValueError('Invalid provider response')
        from fastapi.responses import JSONResponse
        return JSONResponse({'success':True,'source':'ANU Quantum Numbers','data':values,'providerRequested':requested,'providerReceived':datetime.now(timezone.utc).isoformat()},headers={'Cache-Control':'no-store'})

    except urllib.error.HTTPError as e:
        print(f"ANU HTTP error: {e.code}", flush=True)
        raise HTTPException(502, f"ANU HTTP error: {e.code}")

    except urllib.error.URLError as e:
        print(f"ANU connection error: {type(e.reason).__name__}", flush=True)
        raise HTTPException(502, "ANU connection error")

    except Exception as e:
        print(f"ANU processing error: {type(e).__name__}", flush=True)
        raise HTTPException(502, "ANU processing error")


@app.get('/health')
def health():
    from fastapi.responses import JSONResponse

    configured = bool(os.environ.get('ANU_API_KEY'))

    return JSONResponse(
        {'status': 'ready' if configured else 'not_configured'},
        status_code=200 if configured else 503,
        headers={'Cache-Control': 'no-store'}
    )
