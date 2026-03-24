import matplotlib.pyplot as plt

def plot_schedule(schedule):
    for task, d in schedule.items():
        plt.barh(d["vm"], d["finish"] - d["start"], left=d["start"])

    plt.xlabel("Time")
    plt.ylabel("VMs")
    plt.title("Gantt Chart")
    plt.show()