# Test di codice (7 task) — `test-coder.py`

Harness: ogni prompt chiede una funzione Python in un blocco ```python; il codice viene **eseguito** con asserzioni nascoste (e doctest dove richiesto). Un task passa solo se il codice gira e supera le asserzioni. Per `kth_smallest` c'è anche il divieto di `sorted/.sort/heapq/bisect/statistics/min`.

Uso:

```sh
python scripts/test-coder.py --port 8088 --label "Strata Qwen4 256k MTP" --max-tokens 4096
```

> **Nota su `--max-tokens`**: con il default 1500 i risponditori che emettono ragionamento + blocchi lunghi (Strata/Qwen4) vengono troncati a metà codice e il blocco ```python non si chiude → FAIL falsi. Con 4096 il test è equo.

## Risultati

| Modello | Porta | Task passati | Media tok/s | Note |
|---|---|---|---|---|
| **Strata Qwen4-35B-A3B GSQ-RCO-Q3_K_XXS, 256k, MTP** | 8088 | **6/7** | **74,9** | fallito solo `add_strings` |
| Strata Qwen4 (stesso, `--max-tokens 1500`) | 8088 | 3/7 | 74,6 | 4 FAIL per troncamento del blocco |
| Qwopus3.5-9B-Coder-MTP Q4_K_M, 64k (llama.cpp) | 8097 | **7/7** | 24,3 (comprende prefill) | tutto corretto |
| Qwen3.8-9B-Distill | 8098 | 5/7 | 41,3 | fail `merge_intervals`, `kth_smallest` |

### Dettaglio Strata Qwen4 (4096)

```
merge_intervals        PASS  1196 tok   15.8 s   75.7 tok/s
rotated_search         PASS   501 tok    6.3 s   79.7 tok/s
bugfix_median          PASS   311 tok    4.3 s   71.7 tok/s
longest_palindrome     PASS  1116 tok   14.8 s   75.5 tok/s
add_strings            FAIL   954 tok   12.7 s   75.1 tok/s   (ValueError su "")
kth_smallest_vincoli   PASS  1342 tok   16.9 s   79.3 tok/s
bugfix_default_mutabile PASS  429 tok    7.3 s   59.1 tok/s
RISULTATO: 6/7 passati | media 74.9 tok/s | 5849 token in 78.1 s
```

Dettaglio Qwopus3.5-9B-Coder (stesso harness, `--max-tokens 4096`):

```
merge_intervals         PASS   575 tok   37.5 s   15.3 tok/s
rotated_search          PASS   182 tok    4.8 s   37.6 tok/s
bugfix_median           PASS    84 tok    7.3 s   11.5 tok/s
longest_palindrome      PASS   250 tok    6.5 s   38.2 tok/s
add_strings             PASS   150 tok    4.1 s   36.7 tok/s
kth_smallest_vincoli    PASS   497 tok   12.6 s   39.5 tok/s
bugfix_default_mutabile PASS    94 tok    2.6 s   36.3 tok/s
RISULTATO: 7/7 passati | media 24.3 tok/s | 1832 token in 75.5 s
```

Output completi: [test-coder-strata-qwen4.txt](test-coder-strata-qwen4.txt), [test-coder-qwopus.txt](test-coder-qwopus.txt), [test-coder-qwen38-9b.txt](test-coder-qwen38-9b.txt).

### Perché fallisce `add_strings`

La specifica chiede: «add_strings(a, b) somma due interi non negativi … gestisci carry, lunghezze diverse e '0'+'0'». La asserzione nascosta include `add_strings("", "5") == "5"`.
Il modello **rifiuta esplicitamente l'input vuoto** (`raise ValueError("non è un intero non negativo valido: ''")`) invece di trattarlo come 0. È una scelta difensiva discutibile ("" non è una rappresentazione di un intero) — non un errore di aritmetica: tutti gli altri casi passano (`'123'+'456'`, `'999'+'1'`, `'99999999999999999999'+'1'`, `'007'+'003'`).

## Confronto qualità — nota

- **Qwopus3.5-9B-Coder: 7/7** — l'unico che passa anche `add_strings("", "5")`; robusto sui casi limite, 1/3 della velocità di Qwen4 su Strata.
- **Qwen4-35B-A3B (Strata): 6/7 a ~75 tok/s** — fallisce solo il caso limite `""` (ValueError intenzionale), logica corretta su tutto il resto; 1,8× più veloce del 9B e 3× di Qwopus.
- **Qwen3.8-9B-Distill: 5/7** — errori veri: intervalli adiacenti non fusi e kth_smallest sbagliato.
