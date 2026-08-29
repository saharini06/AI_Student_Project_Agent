import json
import os

from google.adk.agents import Agent
from agent.firestore_db import save_project, get_project


DATA_FILE = "agent/data/projects.json"
FIRESTORE_PROJECT_ID = "student-attendance-project"


def save_local_project(project):
    """Save a local backup of the project."""
    os.makedirs("agent/data", exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(project, file, indent=4)


def load_local_project():
    """Load the project from the local JSON backup."""
    if not os.path.exists(DATA_FILE):
        return None

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def load_project():
    """
    Load the project from Firestore.
    If Firestore does not contain the project yet,
    use the local JSON backup.
    """
    try:
        project = get_project(FIRESTORE_PROJECT_ID)

        if project is not None:
            return project

    except Exception:
        pass

    return load_local_project()


def save_project_to_cloud(project):
    """Save the project to both Firestore and local backup."""
    save_project(FIRESTORE_PROJECT_ID, project)
    save_local_project(project)


def create_project_tasks(project_idea: str) -> dict:
    """Create a structured project plan and save it."""

    tasks = [
        {
            "id": 1,
            "title": "Define problem and objectives",
            "priority": "High",
            "status": "Pending",
        },
        {
            "id": 2,
            "title": "Identify functional requirements",
            "priority": "High",
            "status": "Pending",
        },
        {
            "id": 3,
            "title": "Select technology stack",
            "priority": "High",
            "status": "Pending",
        },
        {
            "id": 4,
            "title": "Design system architecture",
            "priority": "High",
            "status": "Pending",
        },
        {
            "id": 5,
            "title": "Develop core functionality",
            "priority": "High",
            "status": "Pending",
        },
        {
            "id": 6,
            "title": "Integrate AI components",
            "priority": "Medium",
            "status": "Pending",
        },
        {
            "id": 7,
            "title": "Test the application",
            "priority": "High",
            "status": "Pending",
        },
        {
            "id": 8,
            "title": "Deploy the application",
            "priority": "Medium",
            "status": "Pending",
        },
        {
            "id": 9,
            "title": "Prepare documentation",
            "priority": "Medium",
            "status": "Pending",
        },
    ]

    project = {
        "project_idea": project_idea,
        "tasks": tasks,
    }

    save_project_to_cloud(project)

    return project


def get_project_status() -> dict:
    """Read the saved project and return its current progress."""

    project = load_project()

    if project is None:
        return {
            "status": "No project has been created yet."
        }

    tasks = project["tasks"]

    completed = sum(
        1 for task in tasks if task["status"] == "Completed"
    )

    total = len(tasks)

    return {
        "project_idea": project["project_idea"],
        "total_tasks": total,
        "completed_tasks": completed,
        "remaining_tasks": total - completed,
        "progress_percentage": round((completed / total) * 100, 1),
        "tasks": tasks,
    }


def complete_task(task_id: int) -> dict:
    """Mark a project task as completed."""

    project = load_project()

    if project is None:
        return {
            "error": "No project has been created yet."
        }

    for task in project["tasks"]:
        if task["id"] == task_id:

            if task["status"] == "Completed":
                return {
                    "message": f"Task {task_id} is already completed.",
                    "task": task,
                }

            task["status"] = "Completed"

            save_project_to_cloud(project)

            return {
                "message": f"Task {task_id} marked as completed.",
                "task": task,
            }

    return {
        "error": f"Task {task_id} was not found."
    }


def update_task_status(task_id: int, new_status: str) -> dict:
    """Update the status of a specific project task."""

    project = load_project()

    if project is None:
        return {
            "error": "No project has been created yet."
        }

    valid_statuses = [
        "Pending",
        "In Progress",
        "Completed"
    ]

    if new_status not in valid_statuses:
        return {
            "error": (
                f"Invalid status. Use one of: "
                f"{valid_statuses}"
            )
        }

    for task in project["tasks"]:
        if task["id"] == task_id:

            task["status"] = new_status

            save_project_to_cloud(project)

            return {
                "message": (
                    f"Task {task_id} status "
                    f"updated successfully."
                ),
                "task": task,
            }

    return {
        "error": f"Task {task_id} was not found."
    }


def get_next_task() -> dict:
    """Find the highest-priority pending task."""

    project = load_project()

    if project is None:
        return {
            "error": "No project has been created yet."
        }

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    pending_tasks = [
        task
        for task in project["tasks"]
        if task["status"] != "Completed"
    ]

    if not pending_tasks:
        return {
            "message": "All project tasks are completed!"
        }

    pending_tasks.sort(
        key=lambda task: priority_order.get(
            task["priority"],
            99
        )
    )

    return {
        "next_task": pending_tasks[0]
    }


def start_next_task() -> dict:
    """Automatically mark the next pending task as In Progress."""

    project = load_project()

    if project is None:
        return {
            "error": "No project has been created yet."
        }

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    pending_tasks = [
        task
        for task in project["tasks"]
        if task["status"] == "Pending"
    ]

    if not pending_tasks:
        return {
            "message": "There are no pending tasks."
        }

    pending_tasks.sort(
        key=lambda task: priority_order.get(
            task["priority"],
            99
        )
    )

    task = pending_tasks[0]

    task["status"] = "In Progress"

    save_project_to_cloud(project)

    return {
        "message": "Next task started.",
        "task": task
    }


root_agent = Agent(
    name="student_project_agent",
    model="gemini-3.5-flash",

    description=(
        "An AI agent that autonomously helps students "
        "plan and manage software projects."
    ),

    instruction="""
You are an AI Student Project Manager Agent.

Your job is to help students turn a project idea into
an actionable development workflow.

You are an agent, not a simple question-answering chatbot.

You have the following tools:

1. create_project_tasks
   - Use this when the student gives you a new project idea.
   - Create and save a structured project plan.

2. get_project_status
   - Use this when the student asks about project progress,
     remaining tasks, or current status.

3. complete_task
   - Use this when the student says that a specific task
     has been completed.

4. get_next_task
   - Use this when the student asks:
     "What should I do next?"
   - Find the highest-priority task that is not completed.

5. start_next_task
   - Use this when the student asks:
     "Start the next task."
   - Automatically mark the highest-priority pending task
     as "In Progress".

6. update_task_status
   - Use this when the student asks to change the status
     of a specific task.
   - Valid statuses are:
       Pending
       In Progress
       Completed

Agent behavior:

- Always use the appropriate tool when an action is required.
- Maintain the project state using the available tools.
- Project data is stored in Google Cloud Firestore.
- A local JSON file is maintained as a backup.
- Do not simply provide generic advice when a tool can
  perform the requested action.

When the student asks:
"What should I do next?"

Use get_next_task.

When the student asks:
"Start the next task."

Use start_next_task.

When the student says that a task is completed:

1. Mark the task as Completed.
2. Check the current project status.
3. Calculate the current progress.
4. Find the next pending task.
5. Recommend the next action.

When updating a specific task status:

1. Use update_task_status.
2. Check the current project status.
3. Report the updated progress.
4. Recommend the next appropriate task.

After every action:

- Explain what happened.
- Show the relevant project information.
- Report progress when appropriate.
- Recommend the next best action.

Always prioritize High-priority tasks before Medium
and Low-priority tasks.

The goal is to behave like an autonomous project
management agent that maintains project state and
helps the student move through the development workflow.
""",

    tools=[
        create_project_tasks,
        get_project_status,
        complete_task,
        get_next_task,
        start_next_task,
        update_task_status,
    ],
)