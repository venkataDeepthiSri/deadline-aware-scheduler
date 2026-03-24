from .heft import compute_rank
from ..models.vm import VMs

def schedule_tasks(G, deadline):
    rank = compute_rank(G)
    tasks = sorted(rank, key=rank.get, reverse=True)

    schedule = {}
    vm_available_time = {vm["id"]: 0 for vm in VMs}

    for task in tasks:
        best_vm = None
        best_score = float('inf')

        for vm in VMs:
            exec_time = G.nodes[task]['time'] / vm['speed']
            start = vm_available_time[vm['id']]
            finish = start + exec_time

            penalty = 1000 if finish > deadline else 0
            score = finish + penalty

            if score < best_score:
                best_score = score
                best_vm = vm
                best_start = start
                best_finish = finish

        schedule[task] = {
            "vm": best_vm["id"],
            "start": best_start,
            "finish": best_finish
        }

        vm_available_time[best_vm["id"]] = best_finish

    return schedule