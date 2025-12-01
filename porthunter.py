#!/usr/bin/env python3
import argparse
from portscanner.scanner import PortScanner

def parse_ports(port_range):
    if "-" in port_range:
        start, end = map(int, port_range.split("-"))
        return range(start, end + 1)
    else:
        return [int(port_range)]

def main():
    parser = argparse.ArgumentParser(description="PortHunter - Fast Python Port Scanner")
    parser.add_argument("-t", "--target", required=True, help="Target IP or domain")
    parser.add_argument("-p", "--ports", default="1-1000", help="Port or range (e.g. 80 or 1-65535)")
    parser.add_argument("-th", "--threads", type=int, default=300, help="Number of threads")

    args = parser.parse_args()

    target = args.target
    ports = parse_ports(args.ports)

    scanner = PortScanner(target, ports, threads=args.threads)
    scanner.start()

if __name__ == "__main__":
    main()
