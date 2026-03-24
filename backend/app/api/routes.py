
from fastapi import APIRouter, UploadFile, File
import json
from ..models.workflow import load_workflow
from ..scheduler.deadline import schedule_tasks
from ..scheduler.metrics import calculate_metrics
from ..utils.visualization import plot_schedule

router = APIRouter()

@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    content = await file.read()
    data = json.loads(content)

    G = load_workflow(data)
    deadline = data["deadline"]

    schedule = schedule_tasks(G, deadline)
    metrics = calculate_metrics(schedule, deadline)

    plot_schedule(schedule)

    return {
        "schedule": schedule,
        "metrics": metrics
    }

