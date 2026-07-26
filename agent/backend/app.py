# -*- coding: utf-8 -*-
"""Macro Desk Agent API + static chat UI."""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from agent import HELP, run_agent

WEB_DIR = Path(__file__).resolve().parents[1] / "web"

app = FastAPI(title="Macro Desk Agent", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000)
    save: bool = True


@app.get("/api/health")
def health():
    return {"ok": True, "service": "macro-desk-agent"}


@app.get("/api/help")
def help_text():
    return {"markdown": HELP}


@app.post("/api/chat")
def chat(req: ChatRequest):
    return run_agent(req.message, save=req.save)


@app.get("/")
def index():
    return FileResponse(WEB_DIR / "index.html")


app.mount("/assets", StaticFiles(directory=WEB_DIR), name="assets")
