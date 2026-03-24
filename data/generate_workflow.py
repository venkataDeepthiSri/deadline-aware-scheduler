
import json
import random

def generate_workflow(num_tasks=10):
    tasks = []
    dependencies = []

    # Create tasks
    for i in range(1, num_tasks + 1):
        tasks.append({
            "id": f"T{i}",
            "time": random.randint(2, 10)
        })

    # Create DAG dependencies
    for i in range(2, num_tasks + 1):
        parent = random.randint(1, i - 1)
        dependencies.append([f"T{parent}", f"T{i}"])

        # Add extra edges randomly
        if random.random() > 0.6:
            parent2 = random.randint(1, i - 1)
            if parent2 != parent:
                dependencies.append([f"T{parent2}", f"T{i}"])

    workflow = {
        "tasks": tasks,
        "dependencies": dependencies,
        "deadline": random.randint(20, 50)
    }

    return workflow


if __name__ == "__main__":
    wf = generate_workflow(15)

    with open("random_workflow.json", "w") as f:
        json.dump(wf, f, indent=2)

    print("Random workflow generated!")

