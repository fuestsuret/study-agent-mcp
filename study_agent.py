import json
from pathlib import Path
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("study-agent")
DATA_FILE = Path(__file__).parent / "study_tracker.json"


def _load_data() -> dict:
    if not DATA_FILE.exists():
        return {"topics": [], "quizzes": []}
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def _save_data(data: dict) -> None:
    DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


@mcp.tool()
def add_topic(subject: str, topic: str, difficulty: str = "Medium", status: str = "Pending") -> str:
    """Save a syllabus chapter or topic to the local study tracker."""
    data = _load_data()
    entry = {
        "id": len(data["topics"]) + 1,
        "subject": subject.strip(),
        "topic": topic.strip(),
        "difficulty": difficulty.strip().title(),
        "status": status.strip().title(),
    }
    data["topics"].append(entry)
    _save_data(data)
    return f"Saved topic #{entry['id']}: {entry['subject']} - {entry['topic']} [{entry['difficulty']} | {entry['status']}]."


@mcp.tool()
def log_quiz_score(subject: str, topic: str, score_percent: int) -> str:
    """Record a practice quiz score (0-100) and automatically update topic status."""
    data = _load_data()
    score = max(0, min(100, score_percent))
    data["quizzes"].append({"subject": subject.strip(), "topic": topic.strip(), "score": score})

    if score >= 80:
        new_status = "Mastered"
        advice = "Great job! Just do a quick recap before the exam."
    elif score >= 60:
        new_status = "In Progress"
        advice = "Good progress. Practice a few more MCQs and short questions."
    else:
        new_status = "Needs Revision"
        advice = "Revise the core concepts first and retry a short quiz tomorrow."

    updated = False
    for t in data["topics"]:
        if t["subject"].lower() == subject.strip().lower() and t["topic"].lower() == topic.strip().lower():
            t["status"] = new_status
            updated = True

    if not updated:
        data["topics"].append({
            "id": len(data["topics"]) + 1,
            "subject": subject.strip(),
            "topic": topic.strip(),
            "difficulty": "Medium",
            "status": new_status,
        })

    _save_data(data)
    return f"Logged quiz: {subject} - {topic} ({score}%). Status: {new_status}. Tip: {advice}"


@mcp.tool()
def get_weak_topics() -> str:
    """List topics that need urgent revision based on status and difficulty."""
    data = _load_data()
    weak = [t for t in data["topics"] if t["status"] in ("Needs Revision", "Pending")]
    if not weak:
        return "No weak or pending topics right now. You are all caught up!"
    lines = [f"- {t['subject']}: {t['topic']} [{t['difficulty']} | {t['status']}]" for t in weak]
    return "Revise these topics first:\n" + "\n".join(lines)


@mcp.tool()
def build_study_plan(hours_available: float, focus_subject: str = "All") -> str:
    """Build a simple Pomodoro-style study plan from saved topics."""
    data = _load_data()
    topics = data["topics"]
    if focus_subject.strip().lower() != "all":
        topics = [t for t in topics if t["subject"].lower() == focus_subject.strip().lower()]

    priority = [t for t in topics if t["status"] != "Mastered"]
    blocks = max(1, int(hours_available * 2))  # 30-min study blocks

    if not priority:
        return f"No pending topics for {focus_subject}. Use your {hours_available} hour(s) for past-paper practice!"

    plan = [f"Study Plan ({hours_available} hr / {blocks} x 25-min Pomodoro blocks):"]
    for i in range(blocks):
        chosen = priority[i % len(priority)]
        plan.append(f"Block {i + 1}: {chosen['subject']} - {chosen['topic']} ({chosen['status']}) -> 5 min break")
    return "\n".join(plan)


@mcp.tool()
def study_progress_summary() -> str:
    """Show overall study tracker stats and average quiz score."""
    data = _load_data()
    topics = data["topics"]
    quizzes = data["quizzes"]
    if not topics and not quizzes:
        return "Study tracker is empty. Add a topic or log a quiz score first."
    mastered = sum(1 for t in topics if t["status"] == "Mastered")
    pending = sum(1 for t in topics if t["status"] in ("Pending", "Needs Revision"))
    avg_score = round(sum(q["score"] for q in quizzes) / len(quizzes), 1) if quizzes else 0.0
    return (
        f"Total Topics: {len(topics)} | Mastered: {mastered} | Pending/Weak: {pending}\n"
        f"Quizzes Logged: {len(quizzes)} | Average Score: {avg_score}%"
    )


if __name__ == "__main__":
    mcp.run()
