from pylsl import StreamInlet, resolve_byprop
 
# 按类型查找数据流
streams = resolve_byprop('type', 'EEG')
 
if not streams:
    print("未找到 EEG 数据流！")
    exit()
 
# 从第一个数据流创建 inlet
inlet = StreamInlet(streams[0])
 
print(f"已连接到数据流: {inlet.info().name()}")
 
while True:
    # 拉取带时间戳的采样数据
    sample, timestamp = inlet.pull_sample()
    print(f"{timestamp:.3f}: {sample[:3]}...")  # 显示前 3 个通道