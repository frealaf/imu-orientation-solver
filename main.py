from models import Axis, Change, Motion
from orientation import solve


BANNER = """
IMU Orientation Solver - Phase 1
--------------------------------
Enter the observed change for each board axis during each motion.
Accepted values: up, down, none
Shortcuts: u, d, n
""".strip()


MOTION_LABELS = {
    Motion.NOSE_DOWN: "NOSE DOWN",
    Motion.ROLL_RIGHT: "ROLL RIGHT",
    Motion.UPSIDE_DOWN: "UPSIDE DOWN",
}


AXIS_LABELS = {
    Axis.X: "X",
    Axis.Y: "Y",
    Axis.Z: "Z",
}


def parse_change(value: str) -> Change:
    normalized = value.strip().lower()

    if normalized in {"up", "u"}:
        return Change.UP
    if normalized in {"down", "d"}:
        return Change.DOWN
    if normalized in {"none", "n"}:
        return Change.NONE

    raise ValueError("Invalid input. Use: up/down/none or u/d/n.")


def ask_change(axis: Axis) -> Change:
    while True:
        raw_value = input(f"  {AXIS_LABELS[axis]} (up/down/none): ")
        try:
            return parse_change(raw_value)
        except ValueError as error:
            print(error)


def ask_motion(motion: Motion) -> dict[Axis, Change]:
    print(f"\n{MOTION_LABELS[motion]}")
    return {
        Axis.X: ask_change(Axis.X),
        Axis.Y: ask_change(Axis.Y),
        Axis.Z: ask_change(Axis.Z),
    }


def collect_observations() -> dict[Motion, dict[Axis, Change]]:
    return {
        Motion.NOSE_DOWN: ask_motion(Motion.NOSE_DOWN),
        Motion.ROLL_RIGHT: ask_motion(Motion.ROLL_RIGHT),
        Motion.UPSIDE_DOWN: ask_motion(Motion.UPSIDE_DOWN),
    }


def format_change(change: Change) -> str:
    return change.value


def print_observations(observations: dict[Motion, dict[Axis, Change]]) -> None:
    print("\nObservations entered:")
    for motion in (Motion.NOSE_DOWN, Motion.ROLL_RIGHT, Motion.UPSIDE_DOWN):
        axis_data = observations[motion]
        print(
            f"- {MOTION_LABELS[motion]}: "
            f"X={format_change(axis_data[Axis.X])}, "
            f"Y={format_change(axis_data[Axis.Y])}, "
            f"Z={format_change(axis_data[Axis.Z])}"
        )


def main() -> None:
    print(BANNER)
    observations = collect_observations()
    candidate, score = solve(observations)

    print_observations(observations)
    print("\nBest candidate:")
    print(candidate)
    print(f"Score: {score}")


if __name__ == "__main__":
    main()