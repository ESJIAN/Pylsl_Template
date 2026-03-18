import argparse
import random
import time
from typing import List

from pylsl import StreamInfo, StreamOutlet

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Minimal LSL outlet for local testing")
    parser.add_argument("--name", default="TestStream", help="LSL stream name")
    parser.add_argument("--type", dest="stream_type", default="EEG", help="LSL stream type") # 把 --type 命名空间重映射为 --stream-type，避免和 Python 内置的 type 冲突
    parser.add_argument("--channels", type=int, default=8, help="Number of channels")
    parser.add_argument("--rate", type=float, default=100.0, help="Nominal sample rate (Hz)")
    parser.add_argument("--format", default="float32", help="Channel format")
    parser.add_argument("--source-id", default="minimal-outlet-001", help="LSL source id")
    return parser.parse_args()

args = parse_args()

def generate_sample(n_channels: int ) -> List[float]:
    return [random.random() for _ in range(n_channels)]

def main() -> None:
    args = parse_args()

    info = StreamInfo(
        args.name,
        args.stream_type,
        args.channels,
        args.rate,
        args.format,
        args.source_id,
    )
    outlet = StreamOutlet(info)

    interval_sec = 1.0 / args.rate if args.rate > 0 else 0.01

    print(
        f"outlet_started name={args.name} type={args.stream_type} "
        f"channels={args.channels} rate={args.rate}"
    )

    while True:
        outlet.push_sample(generate_sample(args.channels))
        time.sleep(interval_sec)

# 运行下述命令执行代码
#  python3 src/chapter1/ai_work/minimal_outlet.py --name WorkTestStream --type EEG --channels 8 --rate 100

if __name__ == "__main__":
    main()