from typing import List, Tuple
from app.models.schemas import Vehicle, SelectedTask


# 0/1 knapsack using bottom-up dynamic programming
# weight  -> Duration (how long the task takes in hours)
# value   -> Impact (how important the task is)
# capacity -> MechanicHours (total hours available at the depot)
# time complexity: O(n * W) where n = tasks, W = mechanic hours
# space complexity: O(n * W) for the dp table

def solve_knapsack(tasks: List[Vehicle], capacity: int) -> Tuple[int, List[SelectedTask], int]:
    n = len(tasks)
    W = capacity

    if not tasks or W == 0:
        return 0, [], 0

    # dp[i][w] = max impact score using first i tasks within w hours
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        duration = tasks[i-1].Duration
        impact = tasks[i-1].Impact

        for w in range(W + 1):
            # option 1: skip this task
            dp[i][w] = dp[i-1][w]

            # option 2: take this task if it fits and gives better impact
            if duration <= w:
                take = dp[i-1][w - duration] + impact
                if take > dp[i][w]:
                    dp[i][w] = take

    # trace back through the table to find which tasks were picked
    selected = []
    remaining = W

    for i in range(n, 0, -1):
        if dp[i][remaining] != dp[i-1][remaining]:
            task = tasks[i-1]
            selected.append(SelectedTask(
                TaskID=task.TaskID,
                Duration=task.Duration,
                Impact=task.Impact
            ))
            remaining -= task.Duration

    hours_used = W - remaining
    max_impact = dp[n][W]

    return max_impact, selected, hours_used
