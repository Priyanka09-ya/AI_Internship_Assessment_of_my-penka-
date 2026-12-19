from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services import analyze

main = Blueprint("main", __name__)

@main.get("/")
def home():
    return render_template("index.html")

@main.post("/analyze")
def analyze_route():
    ticket = {
        "ticket_id": request.form.get("ticket_id") or "WEB-TICKET",
        "priority": request.form.get("priority", "P3"),
        "module": request.form.get("module") or None,
        "subject": request.form.get("subject", "").strip(),
        "description": request.form.get("description", "").strip(),
        "attachments_text": request.form.get("attachments_text", "").strip() or None,
    }
    if not ticket["subject"] or not ticket["description"]:
        flash("Subject aur description dono required hain.", "warning")
        return redirect(url_for("main.home"))
    result = analyze(ticket)
    return render_template("result.html", ticket=ticket, result=result)
