from hyperloglog import HyperLogLog
import timeit
import re
from tabulate import tabulate


def load_ips_from_log(filepath):
    """Loads all IP addresses from a local log file."""
    ip_pattern = re.compile(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b')
    ips = []
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            match = ip_pattern.search(line)
            if match:
                ips.append(match.group(0))
    return ips


def exact_count(ips):
    """Exact count of unique IPs using set."""
    return len(set(ips))


def approximate_count(ips, p=10):
    """Approximate count using HyperLogLog."""
    hll = HyperLogLog(p=p)
    for ip in ips:
        hll.add(ip)
    return hll.count()


def compare_methods(ips):
    """Compare exact vs HyperLogLog counting and print results in a table."""

    # measure exact count
    exact_time = timeit.timeit(lambda: exact_count(ips), number=1)
    exact_result = exact_count(ips)

    # measure HyperLogLog count
    approx_time = timeit.timeit(lambda: approximate_count(ips, p=10), number=1)
    approx_result = approximate_count(ips, p=10)

    # compute relative error
    error = abs(approx_result - exact_result) / exact_result * 100

    # create comparison table
    table_data = [
        ["Exact count", int(exact_result), round(exact_time, 4)],
        ["HyperLogLog", int(approx_result), round(approx_time, 4)],
    ]

    print(tabulate(
        table_data,
        headers=["Method", "Unique elements", "Execution time"],
        tablefmt="github"
    ))

    print(f"\nRelative error: {error:.2f}%\n")


if __name__ == "__main__":
    ips = load_ips_from_log("lms-stage-access.log")
    compare_methods(ips)
