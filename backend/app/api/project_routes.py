"""Project management routes"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import json
import os

router = APIRouter()


class Track(BaseModel):
    """Audio track model"""
    id: str
    name: str
    filename: str
    volume: float = 1.0
    pan: float = 0.0
    muted: bool = False
    effects: dict = {}


class Project(BaseModel):
    """Audio project model"""
    id: str
    name: str
    description: Optional[str] = None
    bpm: int = 120
    tracks: List[Track] = []
    master_volume: float = 1.0
    created_at: str
    updated_at: str


projects_file = "projects.json"


def load_projects():
    """Load projects from file"""
    if os.path.exists(projects_file):
        with open(projects_file, "r") as f:
            return json.load(f)
    return {}


def save_projects(projects):
    """Save projects to file"""
    with open(projects_file, "w") as f:
        json.dump(projects, f, indent=2)


@router.post("/create")
async def create_project(name: str, bpm: int = 120):
    """Create a new project"""
    from datetime import datetime
    import uuid
    
    projects = load_projects()
    project_id = str(uuid.uuid4())
    
    projects[project_id] = {
        "id": project_id,
        "name": name,
        "description": "",
        "bpm": bpm,
        "tracks": [],
        "master_volume": 1.0,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }
    
    save_projects(projects)
    return projects[project_id]


@router.get("/list")
async def list_projects():
    """List all projects"""
    projects = load_projects()
    return list(projects.values())


@router.get("/{project_id}")
async def get_project(project_id: str):
    """Get a specific project"""
    projects = load_projects()
    if project_id not in projects:
        raise HTTPException(status_code=404, detail="Project not found")
    return projects[project_id]


@router.post("/{project_id}/track/add")
async def add_track(project_id: str, track: Track):
    """Add a track to a project"""
    projects = load_projects()
    if project_id not in projects:
        raise HTTPException(status_code=404, detail="Project not found")
    
    projects[project_id]["tracks"].append(track.dict())
    save_projects(projects)
    return projects[project_id]


@router.delete("/{project_id}")
async def delete_project(project_id: str):
    """Delete a project"""
    projects = load_projects()
    if project_id not in projects:
        raise HTTPException(status_code=404, detail="Project not found")
    
    del projects[project_id]
    save_projects(projects)
    return {"status": "success", "message": "Project deleted"}