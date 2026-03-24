from ..models.vm import VMs

def calculate_metrics(schedule, deadline):
    makespan = max(task["finish"] for task in schedule.values())

    total_cost = 0
    for task in schedule.values():
        vm = next(v for v in VMs if v["id"] == task["vm"])
        total_cost += (task["finish"] - task["start"]) * vm["cost"]

    return {
        "makespan": makespan,
        "total_cost": total_cost,
        "deadline_met": makespan <= deadline
    }