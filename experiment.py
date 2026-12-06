import simulation
import csv

ALGORITHMS = ["fsa", "dfsa"]
TAG_COUNTS = [10, 20, 50, 100, 200]
FRAME_SIZES = [8, 16, 32, 64, 128, 256]
REPETITIONS = 1000
FRAME_CAP = 100000


def run_experiment():
    seed = 0
    with open("experiment_results.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(
            [
                "algorithm",
                "tags",
                "initial_frame",
                "frames",
                "slots",
                "success",
                "collisions",
                "empty",
                "efficiency",
                "completed",
                "remaining",
            ]
        )

        for algorithm in ALGORITHMS:
            for tags in TAG_COUNTS:
                for frame_size in FRAME_SIZES:
                    for _ in range(REPETITIONS):
                        result = simulation.simulate(
                            tags, algorithm, frame_size, seed, frame_cap=FRAME_CAP
                        )
                        writer.writerow(
                            [
                                result["algorithm"],
                                result["tags"],
                                frame_size,
                                result["frames"],
                                result["slots"],
                                result["success"],
                                result["collisions"],
                                result["empty"],
                                result["efficiency"],
                                result["completed"],
                                result["remaining"],
                            ]
                        )
                        seed += 1
                        print(
                            seed,
                            " Out of ",
                            ALGORITHMS.__len__()
                            * TAG_COUNTS.__len__()
                            * FRAME_SIZES.__len__()
                            * REPETITIONS,
                            " completed",
                        )


if __name__ == "__main__":
    run_experiment()
