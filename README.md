# Qwen4-35B-A3B a 256k su RTX 4070 Laptop 8 GB con Strata

Guida riproducibile, misure e pacchetti per far girare **Qwen4-35B-A3B** con **256k token di contesto** su un laptop con **8 GB di VRAM** e 64 GB di RAM (MSI Katana 15 B12VGK: i7-12650H, RTX 4070 Laptop 8 GB, 64 GB DDR5-4800, NVMe 1 TB).

Motore: **Strata 0.2.46** (MIT) + quantizzazione **GSQ-RCO-Q3_K_XXS** (ISTA-DASLab, GGUF con tabella PLE).
Risultato: **70–80 tok/s** in generazione e **709 tok/s** di prefill (255k token in 5 min 59 s), con needle test a 255k passato al primo colpo.

---

## 1. Risultati misurati (stesso PC, stesso test)

Test "needle in haystack": documento di **254.948 token** con ago a metà («la chiave del caveau è 7391-Kappa»), domanda finale.

| | llama.cpp (UD-Q3_K_XL, 256k, KV q8) | **Strata (GSQ-RCO-Q3_K_XXS, 256k, MTP)** |
|---|---|---|
| risposta corta (~250 tok) | 23–25 tok/s | **79,3 tok/s** (58,8 senza MTP) |
| risposta lunga (900 tok) | ~23 tok/s | 64,2 tok/s (64k, no MTP) |
| decode a 255k di contesto | 11,6 tok/s | **69,8 tok/s** |
| prefill 255k | 392 tok/s (651 s) | **709 tok/s (359 s)** |
| VRAM usata | 7,6 / 8 GB | 6,4 / 8 GB |
| RAM processo | ~30 GB | ~15 GB |
| risposta needle | `7391-Kappa` ✅ | `7391-Kappa` ✅ |

NaN dettagliato: [`docs/benchmarks.md`](docs/benchmarks.md).

---

## 2. Cosa serve

- Windows 10/11 x64, GPU NVIDIA RTX 20/30/40/50 (qui RTX 4070 Laptop 8 GB, driver 616.56, CUDA 13.5)
- **~70 GB di disco libero** su C: per download + preparazione
- 32 GB di RAM minimo (64 consigliati — la KV e la parte spill degli esperti vanno in RAM)
- Python non necessario: Strata Terminal porta il suo runtime

---

## 3. Installazione (una volta)

### 3.1 Strata Terminal

PowerShell:

```powershell
irm -TimeoutSec 120 https://github.com/Niko1221/Strata/releases/latest/download/install.ps1 | iex
```

Installa in `%LOCALAPPDATA%\Strata\terminal\<versione>` e aggiunge `strata` al PATH (aprire un terminale nuovo dopo).
Verifica: `strata --version`.

### 3.2 Modello (pacchetto GSQ-RCO-Q3_K_XXS, ~37 GB)

```sh
strata launch --model gsq-rco-q3_k_xxs --family qwen4-35b-a3b ^
  --context 256k --vision off --parallel 1 --mtp on ^
  --tune skip --access local --no-api-key --yes --no-tui ^
  --port 8088 --save-preset qwen4-256k
```

Al primo avvio Strata:
1. scarica l'engine `strata-q4-lite` per la tua GPU (`windows-x86_64-cuda-cuda13`, ~698 MB);
2. scarica i file del modello nel modello-folder (qui `C:\hermes\models\Qwen4-35B-A3B`), con chunk paralleli a ~20 MB/s;
3. prepara il modello ("Preparing the model data for the engine", una tantum): `trunk40-*.gguf`, `mtp-rt-blk40/`, mmproj;
4. carica e serve su `http://127.0.0.1:8088/v1` (API **OpenAI-compatibile**: `/v1/chat/completions`, `/v1/models`, `/health`).

Tempo misurato: download ~30 min, preparazione ~5 min, caricamento ~15 s.

### 3.3 Avvii successivi (un comando)

```sh
strata launch --preset qwen4-256k --no-tui --yes
```

oppure doppio click su [`scripts/start-strata-qwen4-256k.cmd`](scripts/start-strata-qwen4-256k.cmd).

Stop: `strata launch --stop`. Stato: `strata launch --status`. Log: `strata logs --follow` (oppure `%LOCALAPPDATA%\Strata\launch\*.engine.log`).

---

## 4. Collegare un'app (Hermes, Cline, ecc.)

Base URL `http://127.0.0.1:8088/v1`, modello `qwen4-35b-a3b-gsq-rco-q3_k_xxs`, nessuna API key.

Per Hermes (`%LOCALAPPDATA%\hermes\config.yaml`, alias `qwen4`):

```
hermes config set model_aliases.qwen4.base_url http://127.0.0.1:8088/v1
hermes config set model_aliases.qwen4.model qwen4-35b-a3b-gsq-rco-q3_k_xxs
```

---

## 5. Pacchetti e file scaricati

Nel modello-folder (`C:\hermes\models\Qwen4-35B-A3B`):

| File | Dimensione | Note |
|---|---|---|
| `Qwen4-35B-A3B-GSQ-RCO-Q3_K_XXS-00001-of-00002.gguf` | 14,46 GB | tronco GGUF (ISTA-DASLab GSQ-RCO) |
| `trunk40-GSQ-RCO-Q3_K_XXS.gguf` | 13,97 GB | vista "tronco" preparata dall'engine (derivata) |
| `mmproj-BF16.gguf` | 0,90 GB | vision (inutilizzata con `--vision off`) |
| `mtp-rt-blk40/{dense.bin,experts.bin}` | 0,52 GB | runtime MTP (draft layer) |
| `expert-profile-40x256.bin` | 82 KB | profilo esperti (hit-rate della cache) |

Engine in `%LOCALAPPDATA%\Strata\components\` (~1 GB). Terminal in `%LOCALAPPDATA%\Strata\terminal\` (~230 MB).

### Alternative supportate (tutte ~35–37 GB perché la PLE è in Q8, 21,8 GB)

| Build | Download | Note |
|---|---|---|
| `GSQ-RCO-IQ2_S` | 35,1 GB | più leggera, qualità inferiore |
| **`GSQ-RCO-Q3_K_XXS`** | **36,2 GB** | 3,0 bpw, KL 0.086 — **qui usata** |
| `GSQ-RCO-Q3_K` | ~38 GB | 3,5 bpw |
| `UD-Q4_K_XL` | 36,6 GB | default Strata |

Si scelgono con `--model <nome>` nello stesso comando `strata launch`. Per elencare: `strata models` / `strata launch --plan ...` (mostra size e download senza eseguire).

---

## 6. Test

### 6.1 Test di codice (7 task)

`python scripts/test-coder.py --port 8088 --label "Strata Qwen4 256k MTP" --max-tokens 4096` → **6/7 passati, 74,9 tok/s** (dettagli e confronto: [`docs/test-coder.md`](docs/test-coder.md)).

### 6.2 Needle test 255k

```sh
# richiede il server attivo su :8088 (preset qwen4-256k)
python scripts/test-strata-256k.py
```

Lo script genera un documento di ~255k token con un ago a metà, lo invia a `/v1/chat/completions` e stampa risposta + timings dell'engine (`predicted_per_second`, `prompt_per_second`, `draft_n_accepted`, ...).

Varianti:
- `scripts/test-qwen4-256k.py` — stesso test contro **llama.cpp** su `:8098` (confronto)
- `scripts/start-qwen4-256k.sh` — avvio llama.cpp 256k + KV q8 (vecchio setup)
- `scripts/start-qwen4-64k.sh` — avvio llama.cpp 64k

---

## 7. Problemi noti e rimedi (trovati sul campo)

- **Porta 8080 occupata** → `strata launch ... --port 8088` (vedi `netstat -ano | findstr :8080`).
- **`KeyError: 'UD-Q3_K_XL'`** durante setup con un GGUF proprio: bug di `strata_control/qwen4_fit.py` che non includeva la quant in `GGUF_QUANT_NAMES` (file `%LOCALAPPDATA%\Strata\terminal\<ver>\strata_control\qwen4_fit.py`, riga `GGUF_QUANT_NAMES = (...)`). Aggiungere il nome risolve il crash, **ma** l'engine poi rifiuta quella quant: `tensor absent from canonical table: blk.0.attn_qkv.weight`. → Usare una build supportata (tabella §5).
- **WARNING VRAM** in `*.engine.log`: `0 MiB of VRAM free at request start ... below --vram-reserve-mib 640`. Se la velocità resta normale ignorare; in caso contrario aggiungere `--vram-reserve-mib 1664` (o abbassare il contesto).
- **`--mtp on`**: +~1 GB VRAM e ~+35% tok/s (79,3 vs 58,8 nel test corto). Senza MTP il drafter è solo `lookup` (velocità minore).
- **Prefill layer-major**: con 8 GB il log dice `layer-major off for this prompt: no VRAM for a super-chunk` — normale, i 709 t/s li fa comunque.
- **Spazio disco**: download + preparazione = ~50 GB; lasciare almeno 10 GB liberi dopo.
- **Preset non visibile**: va creato/riavviato con `--save-preset NOME`; `strata launch --list-presets`.

---

## 8. Perché non usare llama.cpp con lo stesso modello

llama.cpp (build b13121, CUDA) con lo stesso Qwen4 35B-A3B gira, ma con `-ngl 99 --n-cpu-moe 99 -ctk q8_0 -ctv q8_0 -c 262144` fa **392 tok/s di prefill** e **23 tok/s** di generazione (11,6 a 255k), perché prefill/decode degli esperti in CPU è meno ottimizzato. Strata fa merging/hit-rate migliore (hit 0,76), MTP e un kernel INT8 dedicato per il prefill (`W8A8 INT8 Tensor Core path`). Ānche l'occupazione VRAM è più bassa: 6,4 GB contro 7,6 GB.

Nota: Qwen4 in llama.cpp richiede KV q8 (in fp16 non sta in 8 GB); Strata di default usa int8/`kv_in_vram=0` (KV in RAM, spill automatico).

---

## Licenze

- **Strata**: MIT — <https://github.com/Niko1221/Strata>
- **Qwen4-35B-A3B**: licenza Qwen (vedi model card)
- **GSQ-RCO GGUF**: ISTA-DASLab — <https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF>
- **llama.cpp**: MIT — <https://github.com/ggml-org/llama.cpp>

Misure raccolte il 30/12/2026 sullo stesso PC descritto in testa.
