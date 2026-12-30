# Misure grezze — 30/12/2026

Hardware: MSI Katana 15 B12VGK — Intel i7-12650H (10C/16T), 64 GB DDR5-4800 dual channel, NVIDIA RTX 4070 Laptop 8 GB (driver 616.56), NVMe Micron 2400 1 TB, Windows 11 build 26200, italiano.
Modello: Qwen4-35B-A3B (35B totali, 3B attivi, MoE 256 esperti, contesto nativo 1M).
Strumenti: Strata 0.2.46 (engine `strata-q4-lite` 0.1.97 → auto-aggiornato a 0.1.99), llama.cpp 1.1.1-dev build 13121 (CUDA).

---

## A. Strata — GSQ-RCO-Q3_K_XXS, contesto 64k, MTP off, vision off

Risposta corta (239 token, "inverti lista in Python"):

```
wall 4.18 s
prompt_n 4  prompt_per_second 45.7
predicted_n 239  predicted_per_second 58.8
drafter lookup  draft_n 16  accepted 2
kv_in_vram 0   hit_rate 0.7686   cpu_experts 18608
```

Risposta lunga (900 token, "attenzione multi-testa"):

```
wall 14.5 s
prompt_per_second 96.3
predicted_n 900  predicted_per_second 64.2
drafter lookup  draft_n 157  accepted 57
hit_rate 0.7635   cpu_experts 75114
```

VRAM durante: ~6.4 GB / 8 GB. RAM processo strata: ~15 GB.

## B. Strata — 256k, MTP on (preset `qwen4-256k`)

Risposta corta (300 token richiesti):

```
prompt 40 tok 66.3 tok/s
predicted_n 300  predicted_per_second 79.3
drafter mtp  draft_n 283  accepted 153  rounds 147  draft_ms 315.4
hit_rate 0.665  cpu_experts 44289
engine log: WARNING 0 MiB VRAM free at request start (below --vram-reserve-mib 640)
KV streaming: 99.60% of 214280 block reads hit VRAM, 3.5 MiB read from RAM
```

Needle test 255k (scripts/test-strata-256k.py):

```
tokens 254948
wall 361.8 s
ans: "Secondo il testo, la chiave del caveau è **7391-Kappa** ..."
prompt_n 254970  prompt_ms 359348.5  prompt_per_second 709.5
predicted_n 158  predicted_ms 2263.1  predicted_per_second 69.8
drafter mtp  draft_n 168  accepted 82  rounds 76
kv_in_vram 0  hit_rate 0.5044  cpu_experts 36284
reasoning_tokens 117
engine: layer-major off (no VRAM for super-chunk), prefill W8A8 INT8 Tensor Core path, QSA norm+rope fused
```

## C. llama.cpp — UD-Q3_K_XL, 256k, KV q8_0 (confronto)

Avvio: `llama-server -m ...00001-of-00002.gguf -ngl 99 --n-cpu-moe 99 -np 1 -c 262144 -fa on -ctk q8_0 -ctv q8_0 --jinja --port 8098`

```
caricamento: 7 s
risposta corta (38 tok prompt): 26.5 tok/s prefill, 23.3 tok/s gen
prefill 103k token: 439 tok/s (237 s), decode 20.3 tok/s
needle test 255k: ans "7391-Kappa"
  prompt_n 254957  prompt_ms 650672.4  prompt_per_second 391.8
  predicted_n 79  predicted_ms 6726.6  predicted_per_second 11.6
  VRAM 7.6 GB / 8 GB, mmap del modello in RAM (~30 GB working)
```

## D. Note di setup utili

- Il modello GGUF UD-Q3_K_XL (il precedente) non è supportato da Strata: setup `KeyError 'UD-Q3_K_XL'` (patchabile) ma engine rifiuta con `native dense: tensor absent from canonical table: blk.0.attn_qkv.weight`.
- Strata dice "37.1 GB" di download per Qwen4: tronco 14.46 GB + preparazione (trunk40 13.97 GB, mmproj 0.9 GB, MTP 0.52 GB). Disco: ~50 GB in tutto.
- Engine auto-aggiornato da 0.1.97 a 0.1.99 durante il riavvio con `--save-preset`.
