# Smart Study & Exam Prep Tracker (MCP AI Agent)

A local Model Context Protocol (MCP) AI agent built with Python and MCP SDK v2 (MCPServer) that connects to Claude Desktop. It helps students organize syllabus topics, log quiz scores, automatically detect weak areas, and build Pomodoro-style study plans.

## Features
- Local Persistence: Stores syllabus topics and quiz scores in study_tracker.json.
- Automatic Status Tracking:
  - 80%+ -> Mastered
  - 60-79% -> In Progress
  - <60% -> Needs Revision
- Smart Study Planner: Generates 25-minute Pomodoro study blocks prioritized around pending and weak topics.
- Progress Summary: Shows total topics, mastered count, weak/pending count, and average quiz score.

## Tools Included (study_agent.py)
- add_topic: Adds a subject, topic, and difficulty level to the tracker
- log_quiz_score: Records a quiz score (0-100) and auto-updates topic status
- get_weak_topics: Lists pending and weak topics to revise first
- build_study_plan: Builds a Pomodoro study schedule for available hours
- study_progress_summary: Returns overall progress stats and average quiz score

## Tech Stack
- Python (3.10+)
- uv (Python package manager & virtual environment)
- MCP Python SDK v2 (mcp[cli], MCPServer)
- Claude Desktop (MCP client)

## Setup
1. Create virtual environment and install dependencies: uv venv && uv add "mcp[cli]"
2. Add study_agent.py to claude_desktop_config.json under mcpServers using command "uv" and args ["--directory", "C:\\path\\to\\mcp-local-demo", "run", "study_agent.py"].
3. Restart Claude Desktop and test by asking: "Use study-agent to add 'Loops' under Python (Easy)."
