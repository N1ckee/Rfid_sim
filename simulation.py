import random
from collections import Counter


def simulate(num_tags, algorithm="fsa", initial_frame=16, seed=42, frame_cap=100000):
    if not isinstance(num_tags, int) or isinstance(num_tags, bool):
        raise TypeError("num_tags must be an integer")
    if num_tags < 0:
        raise ValueError("num_tags must be non-negative")
    if algorithm not in {"fsa", "dfsa"}:
        raise ValueError("algorithm must be 'fsa' or 'dfsa'")
    if not isinstance(initial_frame, int) or isinstance(initial_frame, bool):
        raise TypeError("initial_frame must be an integer")
    if initial_frame <= 0:
        raise ValueError("initial_frame must be positive")
    if not isinstance(frame_cap, int) or isinstance(frame_cap, bool):
        raise TypeError("frame_cap must be an integer")
    if frame_cap <= 0:
        raise ValueError("frame_cap must be positive")

    remaining = num_tags
    frame_size = initial_frame
    total_slots = 0
    total_collisions = 0
    total_empty = 0
    total_success = 0
    frames = 0
    rng = random.Random(seed)

    while remaining > 0 and frames < frame_cap:
        frames += 1
        choices = [rng.randrange(frame_size) for _ in range(remaining)]
        counts = Counter(choices)

        success = sum(count == 1 for count in counts.values())
        collisions = sum(count > 1 for count in counts.values())
        empty = frame_size - len(counts)
        remaining -= success

        total_slots += frame_size
        total_collisions += collisions
        total_empty += empty
        total_success += success

        if algorithm == "dfsa" and remaining > 0:
            estimated = round(2.39 * collisions)
            frame_size = max(1, min(4096, estimated))

    return {
        "algorithm": algorithm,
        "tags": num_tags,
        "frames": frames,
        "slots": total_slots,
        "success": total_success,
        "collisions": total_collisions,
        "empty": total_empty,
        "efficiency": total_success / total_slots if total_slots else 0.0,
        "completed": remaining == 0,
        "remaining": remaining,
    }


if __name__ == "__main__":
    for tags in [10, 20, 50, 100, 200]:
        for algorithm in ["fsa", "dfsa"]:
            result = simulate(tags, algorithm)
            print(
                f"{algorithm.upper()} - Tags: {tags}, Frames: {result['frames']}, "
                f"Slots: {result['slots']:5}, Success: {result['success']}, "
                f"Collisions: {result['collisions']}, Empty: {result['empty']}, "
                f"Efficiency: {result['efficiency']:.4f}, "
                f"Completed: {result['completed']}"
            )
