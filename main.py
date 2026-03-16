from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from ssl_checker import check_ssl
from openai_helper import explain_ssl

app = FastAPI()

# ✅ CORS configuration
# origins = [
#     "http://localhost:4200",  # Angular dev
#     "http://127.0.0.1:4200",
#     # add production domain later
#     # "https://yourdomain.com"
# ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/ssl-check")
def ssl_check(domain: str):
    try:
        data = check_ssl(domain)
        data["ai_insight"] = explain_ssl(data)
        return data
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
