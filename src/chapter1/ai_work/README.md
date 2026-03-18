# Chapter1 Work: LSL Input and Window Output Contract

This module implements your requested options:

Input source options:
- real LSL publisher: pick by stream name and type
- pylsl example publisher: pick by stream name and type
- minimal custom outlet: provided by this folder

Output contract options:
- window_summary: window_id, ts_start, ts_end, n_samples, n_channels
- window_data: includes stable window_summary and then full matrix data

## 1) Start minimal outlet

python3 src/chapter1/work/minimal_outlet.py --name WorkTestStream --type EEG --channels 8 --rate 100

## 2) Consume with window_summary

python3 src/chapter1/work/window_consumer.py \
  --source-mode minimal \
  --stream-name WorkTestStream \
  --stream-type EEG \
  --contract window_summary \
  --window-sec 2.0 \
  --step-sec 1.0

Example output line:
{"window_id":1,"ts_start":1234.1,"ts_end":1236.0,"n_samples":200,"n_channels":8}

## 3) Consume with window_data

python3 src/chapter1/work/window_consumer.py \
  --source-mode minimal \
  --stream-name WorkTestStream \
  --stream-type EEG \
  --contract window_data \
  --window-sec 2.0 \
  --step-sec 1.0

Each output line is JSON:
- window_summary: fixed schema
- window_data: full matrix for that window

## 4) Use real or pylsl example source

Only switch selector values:
- set --source-mode real or --source-mode example
- set --stream-name and --stream-type to your publisher

The consumer resolves by name first, then falls back to type.
