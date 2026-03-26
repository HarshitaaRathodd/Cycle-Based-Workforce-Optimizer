import pandas as pd


def save_to_excel(n, cycle_times, assignment, max_time):
    assign_array = [None] * n
    progressive_total = [0] * n
    operator_cumulative = {}

    for i, (start, end) in enumerate(assignment[0]):
        operator_cumulative[i] = 0
        for j in range(start, end):
            assign_array[j] = i
            operator_cumulative[i] += cycle_times[j]
            progressive_total[j] = operator_cumulative[i]

    df_machines = pd.DataFrame({
        "Machine No.": list(range(1, n + 1)),
        "Cycle Time": cycle_times,
        "Assigned Operator": assign_array,
        "Operator Total Time": progressive_total
    })

    max_row = pd.DataFrame([{
        "Machine No.": "",
        "Cycle Time": "",
        "Assigned Operator": "MAX",
        "Operator Total Time": max_time
    }])

    total_capacity = 430 / (max_time / 60)
    capacity_row = pd.DataFrame([{
        "Machine No.": "",
        "Cycle Time": "",
        "Assigned Operator": "Total Capacity",
        "Operator Total Time": round(total_capacity, 2)
    }])

    df_machines = pd.concat([df_machines, max_row, capacity_row], ignore_index=True)

    df_operators = pd.DataFrame({
        "Operator No.": [f"Operator {i}" for i in range(len(assignment[1]))],
        "Total Time": assignment[1]
    })

    with pd.ExcelWriter("output/output.xlsx") as writer:
        df_machines.to_excel(writer, sheet_name="Machine Assignment", index=False)
        df_operators.to_excel(writer, sheet_name="Operator Times", index=False)
