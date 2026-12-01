import re
import sys
from collections import deque


def parse_line(line):
    """
    Parse a line like:
      [.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}

    Returns:
      buttons: list[list[int]]  (each button is a list of counter indices)
      target:  list[int]        (joltage requirements)
    """
    line = line.strip()
    if not line:
        return None, None

    # Extract button definitions inside (...)
    buttons_raw = re.findall(r"\(([^)]*)\)", line)
    buttons = []
    for b in buttons_raw:
        b = b.strip()
        if not b:
            continue
        indices = [int(x.strip()) for x in b.split(",") if x.strip() != ""]
        buttons.append(indices)

    # Extract joltage requirements inside {...}
    m = re.search(r"\{([^}]*)\}", line)
    if not m:
        raise ValueError(f"Could not find joltage requirements in line: {line}")
    target_str = m.group(1)
    target = [int(x.strip()) for x in target_str.split(",") if x.strip() != ""]

    return buttons, target


def min_presses_joltage(buttons, target):
    """
    Given:
      buttons: list[list[int]] describing which counters each button increments
      target:  list[int] joltage requirements

    Counters start at all zeros; each button press adds +1 to the listed counters.
    We want the minimum number of presses to reach 'target' exactly.

    Strategy:
      - State = tuple of current counter values.
      - Start from state (0,0,...,0).
      - Transitions: for each button, press it once → new state.
      - Only keep states where counters[i] <= target[i] for all i.
      - BFS (since each press costs 1) → first time we reach 'target' is optimal.
    """
    n = len(target)
    start = tuple(0 for _ in range(n))
    goal = tuple(target)

    if start == goal:
        return 0

    # Precompute maximum allowed values for pruning
    max_vals = target

    # BFS
    q = deque([start])
    dist = {start: 0}

    while q:
        state = q.popleft()
        d = dist[state]

        # Try pressing each button once
        for btn in buttons:
            new_state_list = list(state)
            for idx in btn:
                new_state_list[idx] += 1

            # Prune if we overshoot any target counter
            if any(new_state_list[i] > max_vals[i] for i in range(n)):
                continue

            new_state = tuple(new_state_list)
            if new_state in dist:
                continue

            dist[new_state] = d + 1

            if new_state == goal:
                return d + 1

            q.append(new_state)

    # If we exit the loop, something's wrong (no solution),
    # but the puzzle should guarantee solvable systems.
    raise ValueError("No solution found for this machine (unexpected).")


def solve_all(lines):
    total = 0
    for line in lines:
        line = line.strip()
        if not line:
            continue
        buttons, target = parse_line(line)
        if buttons is None:
            continue
        total += min_presses_joltage(buttons, target)
    return total


def main():
    # Read from stdin; redirect your puzzle input file into this script.
    lines = sys.stdin.readlines()
    total_presses = solve_all(lines)
    print(total_presses)


if __name__ == "__main__":
    main()
