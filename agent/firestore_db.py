from google.cloud import firestore

# Connect to the existing Firestore database
db = firestore.Client(
    project="ai-student-project-agent",
    database="student-project-db"
)


def save_project(project_id, project_data):
    """Save a project to Firestore."""
    db.collection("projects").document(project_id).set(project_data)


def get_project(project_id):
    """Retrieve a project from Firestore."""
    doc = db.collection("projects").document(project_id).get()

    if doc.exists:
        return doc.to_dict()

    return None


def update_project(project_id, project_data):
    """Update an existing project."""
    db.collection("projects").document(project_id).update(project_data)