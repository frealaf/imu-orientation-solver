from models import Axis, Change, Motion, OrientationCandidate
from itertools import permutations, product

def sign_to_change(sign: int) -> Change:
    if sign == 1:
        return Change.UP
    if sign == -1:
        return Change.DOWN
    raise ValueError("Sign must be 1 or -1")


def _axis_vector(axis: Axis, sign: int) -> tuple[int, int, int]:
    if sign not in (1, -1):
        raise ValueError("Sign must be 1 or -1")

    if axis == Axis.X:
        return (sign, 0, 0)
    if axis == Axis.Y:
        return (0, sign, 0)
    if axis == Axis.Z:
        return (0, 0, sign)

    raise ValueError(f"Unsupported axis: {axis}")


def _cross(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def is_valid_rotation(candidate: OrientationCandidate) -> bool:
    """
    Return True only for right-handed 90-degree rotations.
    """
    x_vec = _axis_vector(candidate.body_x_source, candidate.body_x_sign)
    y_vec = _axis_vector(candidate.body_y_source, candidate.body_y_sign)
    z_vec = _axis_vector(candidate.body_z_source, candidate.body_z_sign)

    return _cross(x_vec, y_vec) == z_vec

def predict_observation(candidate: OrientationCandidate, motion: Motion) -> dict[Axis, Change]:
    result = {
        Axis.X: Change.NONE,
        Axis.Y: Change.NONE,
        Axis.Z: Change.NONE,
    }

    if motion == Motion.NOSE_DOWN:
        source_axis = candidate.body_x_source
        source_sign = candidate.body_x_sign
        result[source_axis] = sign_to_change(source_sign)

    elif motion == Motion.ROLL_RIGHT:
        source_axis = candidate.body_y_source
        source_sign = candidate.body_y_sign
        result[source_axis] = sign_to_change(source_sign)

    elif motion == Motion.UPSIDE_DOWN:
        source_axis = candidate.body_z_source
        source_sign = candidate.body_z_sign
        result[source_axis] = sign_to_change(-source_sign)

    else:
        raise ValueError(f"Unsupported motion: {motion}")

    return result


def generate_candidates() -> list[OrientationCandidate]:
    candidates = []
    axes = [Axis.X, Axis.Y, Axis.Z]

    for perm in permutations(axes):
        for signs in product([1, -1], repeat=3):
            candidate = OrientationCandidate(
                body_x_source=perm[0],
                body_x_sign=signs[0],
                body_y_source=perm[1],
                body_y_sign=signs[1],
                body_z_source=perm[2],
                body_z_sign=signs[2],
            )
            candidates.append(candidate)

    return candidates


def generate_valid_candidates() -> list[OrientationCandidate]:
    return [candidate for candidate in generate_candidates() if is_valid_rotation(candidate)]

def score_candidate(
    candidate: OrientationCandidate,
    observations: dict[Motion, dict[Axis, Change]],
) -> int:
    score = 0

    for motion, actual in observations.items():
        predicted = predict_observation(candidate, motion)

        for axis in [Axis.X, Axis.Y, Axis.Z]:
            if predicted[axis] == actual[axis]:
                score += 1

    return score

def solve(observations):
    best_candidate = None
    best_score = -1

    for candidate in generate_valid_candidates():
        score = score_candidate(candidate, observations)

        if score > best_score:
            best_score = score
            best_candidate = candidate

    return best_candidate, best_score