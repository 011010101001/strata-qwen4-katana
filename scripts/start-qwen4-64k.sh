#!/bin/bash
# Riavvio 64k SENZA --reasoning off: la chat template di Qwen4 va in conflitto
# con reasoning_effort=low che Hermes invia (enable_thinking=false + effort => Jinja exception)
BIN=/c/hermes/llama-cuda-b13121
MODEL="C:/hermes/models/Qwen4-35B-A3B/Qwen4-35B-A3B-UD-Q3_K_XL-00001-of-00002.gguf"
taskkill -F -IM llama-server.exe >/dev/null 2>&1
sleep 3
"$BIN/llama-server.exe" -m "$MODEL" -ngl 99 --n-cpu-moe 99 -np 1 -c 65536 \
  -fa on -ctk q8_0 -ctv q8_0 --jinja \
  --host 127.0.0.1 --port 8098 > /c/hermes/logs/qwen4-server64k.log 2>&1 &
for i in $(seq 300); do
  curl -s -m 2 http://127.0.0.1:8098/health 2>/dev/null | grep -q '"ok"' && { echo "server pronto in ${i}s"; break; }
  sleep 1
done
nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader
curl -s -m 5 http://127.0.0.1:8098/health; echo
