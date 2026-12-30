
import random
import time
import tracemalloc
import argparse


def generate_cables(count):
    return [
        {
            "code": f"CABLE-{i}",
            "power": random.randint(100, 10000)
        }
        for i in range(count)
    ]


def search_with_list(cables, search_codes):
    results = []

    for code in search_codes:
        for cable in cables:
            if cable["code"] == code:
                results.append(cable["power"])
                break

    return results


def search_with_dict(cables, search_codes):
    # Dictionary comprehension for faster cable lookup
    cable_dict = {
        cable["code"]: cable["power"]
        for cable in cables
    }

    results = []

    for code in search_codes:
        power = cable_dict.get(code)

        if power is not None:
            results.append(power)

    return results


def measure_time(function, *args):
    start = time.perf_counter()

    result = function(*args)

    elapsed = time.perf_counter() - start

    return result, elapsed


def measure_memory(function):
    tracemalloc.start()

    try:
        result = function()

        current, peak = tracemalloc.get_traced_memory()

        return result, peak / (1024 ** 2)

    finally:
        tracemalloc.stop()


def sum_with_list(cables):
    powers = [cable["power"] for cable in cables]

    return sum(powers)


def sum_with_generator(cables):
    powers = (cable["power"] for cable in cables)

    return sum(powers)


def benchmark_speed(cable_count, search_count):
    cables = generate_cables(cable_count)

    search_codes = random.sample(
        [cable["code"] for cable in cables],
        search_count
    )

    print("\nBenchmark started...\n")

    list_results, list_time = measure_time(
        search_with_list,
        cables,
        search_codes
    )

    dict_results, dict_time = measure_time(
        search_with_dict,
        cables,
        search_codes
    )

    assert list_results == dict_results

    print("SEARCH TIME")

    print(f"List: {list_time:.4f} seconds")

    print(f"Dictionary: {dict_time:.4f} seconds")

    if dict_time > 0:
        print(
            f"Dictionary speed improvement: "
            f"{list_time / dict_time:.2f}x"
        )


def benchmark_memory(cable_count):
    cables = generate_cables(cable_count)

    print("\nMEMORY USAGE\n")

    list_total, list_memory = measure_memory(
        lambda: sum_with_list(cables)
    )

    generator_total, generator_memory = measure_memory(
        lambda: sum_with_generator(cables)
    )

    assert list_total == generator_total

    print(f"Total power: {list_total:,}")

    print(f"List peak memory: {list_memory:.6f} MB")

    print(f"Generator peak memory: {generator_memory:.6f} MB")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--mode",
        choices=["speed", "memory"],
        required=True
    )

    parser.add_argument(
        "--search-count",
        type=int,
        default=200
    )

    args = parser.parse_args()

    cable_count = 500_000

    if args.mode == "speed":

        if not 1 <= args.search_count <= cable_count:
            parser.error("Invalid search count")

        benchmark_speed(
            cable_count,
            args.search_count
        )

    elif args.mode == "memory":

        benchmark_memory(cable_count)


if __name__ == "__main__":
    main()
