import argparse
import json
import math
from dataclasses import dataclass
from typing import List

from pylsl import StreamInlet, resolve_byprop


@dataclass
class SamplePoint:
    ts: float
    values: List[float]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Windowed LSL consumer with stable output contracts"
    )
    parser.add_argument(
        "--source-mode",
        choices=["real", "example", "minimal"],
        default="minimal",
        help="Input source mode hint for logging",
    )
    parser.add_argument("--stream-name", default="WorkTestStream", help="LSL stream name")
    parser.add_argument("--stream-type", default="EEG", help="LSL stream type")
    parser.add_argument(
        "--contract",
        choices=["window_summary", "window_data"],
        default="window_summary",
        help="Output contract",
    )
    parser.add_argument("--window-sec", type=float, default=2.0, help="Window length in seconds")
    parser.add_argument("--step-sec", type=float, default=1.0, help="Window step in seconds")
    parser.add_argument("--timeout", type=float, default=5.0, help="Resolve timeout in seconds")
    return parser.parse_args()


def resolve_stream(stream_name: str, stream_type: str, timeout: float):
    streams = resolve_byprop("name", stream_name, timeout=timeout)
    if not streams:
        streams = resolve_byprop("type", stream_type, timeout=timeout)
    if not streams:
        raise RuntimeError(
            f"No stream found by name={stream_name} or type={stream_type}"
        )
    return streams[0]


def summary_payload(
    window_id: int,
    window: List[SamplePoint],
    n_channels: int,
) -> dict:
    return {
        "window_id": window_id,
        "ts_start": window[0].ts,
        "ts_end": window[-1].ts,
        "n_samples": len(window),
        "n_channels": n_channels,
    }


def data_payload(window: List[SamplePoint]) -> List[List[float]]:
    return [p.values for p in window]


def emit(contract: str, summary: dict, window: List[SamplePoint]) -> None:
    if contract == "window_summary":
        print(json.dumps(summary, ensure_ascii=False))
        return

    output = {
        "window_summary": summary,
        "window_data": data_payload(window),
    }
    print(json.dumps(output, ensure_ascii=False))


def trim_buffer(buffer: List[SamplePoint], keep_from_ts: float) -> List[SamplePoint]:
    return [p for p in buffer if p.ts >= keep_from_ts]


def main() -> None:
    # 读取校验参数
    args = parse_args()
    if args.step_sec <= 0 or args.window_sec <= 0:
        raise ValueError("window-sec and step-sec must be > 0")

    # 连接数据流
    stream_info = resolve_stream(args.stream_name, args.stream_type, args.timeout)
    inlet = StreamInlet(stream_info)

    # 初始化滑窗状态
    n_channels = stream_info.channel_count()
    window_id = 0
    next_emit_ts = None
    buffer: List[SamplePoint] = []
    
    # 输出连接成功日志
    print(
        f"consumer_connected mode={args.source_mode} "
        f"name={stream_info.name()} type={stream_info.type()} channels={n_channels}"
    )

    # 主循环：持续拉取样本，更新滑窗，按需输出
    while True:
        # 拉取样本
        sample, ts = inlet.pull_sample(timeout=1.0)
        if sample is None:
            continue
        
        # 将样本添加到缓冲区
        buffer.append(SamplePoint(ts=ts, values=sample))

        # 初始化下一次输出的时间点
        if next_emit_ts is None:
            next_emit_ts = math.floor(ts / args.step_sec) * args.step_sec + args.step_sec

        # 检查是否到了输出的时间点，可能需要输出多个滑窗
        while next_emit_ts is not None and ts >= next_emit_ts:
            win_start = next_emit_ts - args.window_sec
            window = [p for p in buffer if win_start <= p.ts <= next_emit_ts]

            if window:
                window_id += 1
                summary = summary_payload(window_id, window, n_channels)
                emit(args.contract, summary, window)

            buffer = trim_buffer(buffer, next_emit_ts - args.window_sec)
            next_emit_ts += args.step_sec

# 运行下述命令执行代码
# python3 src/chapter1/ai_work/window_consumer.py --source-mode minimal --stream-name WorkTestStream --stream-type EEG --contract window_summary --window-sec 2.0 --step-sec 1.0

if __name__ == "__main__":
    main()
