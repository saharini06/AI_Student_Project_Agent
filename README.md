# 🤖 AI Student Project Manager Agent

An AI-powered project management agent that helps students transform a project idea into an actionable development workflow.

The agent uses **Google Agent Development Kit (ADK)**, **Gemini 3.5 Flash**, and **Google Cloud Firestore** to create project plans, track task progress, update task status, prioritize work, and recommend the next action.

---

## 🎯 Problem

Students often have project ideas but struggle to convert them into a structured development plan. They may also lose track of completed tasks, priorities, and what they should work on next.

This project provides an AI-powered project manager that maintains project state and guides students through their development workflow.

---

## 💡 Solution

The AI Student Project Manager Agent acts as an autonomous project-management assistant.

A student can:

- Create a project plan from a project idea
- View current project progress
- Complete tasks
- Update task statuses
- Find the highest-priority next task
- Automatically start the next task
- Store project state in Google Cloud Firestore

---

## ✨ Key Features

### 1. Project Planning

The agent converts a project idea into a structured list of development tasks.

### 2. Task Management

Tasks can have three states:

- Pending
- In Progress
- Completed

### 3. Priority-Based Workflow

The agent prioritizes High-priority tasks before Medium and Low-priority tasks.

### 4. Progress Tracking

The agent calculates:

- Total tasks
- Completed tasks
- Remaining tasks
- Progress percentage

### 5. Intelligent Next-Step Recommendation

When the student asks:

> "What should I do next?"

the agent identifies the highest-priority unfinished task.

### 6. Automatic Task Starting

When the student asks:

> "Start the next task."

the agent automatically changes the appropriate task to `In Progress`.

### 7. Google Cloud Firestore

Project state is persisted using Google Cloud Firestore so that project information can be retrieved and updated through the cloud database.

### 8. Local Backup

A local JSON file is maintained as a backup for project data.

---

## 🏗️ Architecture

```text
Student
   │
   ▼
ADK Web UI
   │
   ▼
AI Student Project Manager Agent
   │
   ├── Gemini 3.5 Flash
   │
   ├── create_project_tasks()
   ├── get_project_status()
   ├── complete_task()
   ├── update_task_status()
   ├── get_next_task()
   └── start_next_task()
   │
   ▼
Project Logic
   │
   ├── Task Management
   ├── Priority Management
   └── Progress Calculation
   │
   ▼
Google Cloud Firestore
   │
   └── Project and task state