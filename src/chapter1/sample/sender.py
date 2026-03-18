import time
import random
from pylsl import StreamInfo, StreamOutlet, local_clock
 
info = StreamInfo('MyTestStream', 'EEG', 8, 100, 'float32', 'myuid1234')
 
# 创建 outlet
outlet = StreamOutlet(info)
 
print("正在发送数据...")
while True:
    # 生成随机采样数据（8 通道）
    sample = [random.random() for _ in range(8)]
    
    # 带时间戳发送
    outlet.push_sample(sample)
    time.sleep(0.01)  # 约 100 Hz