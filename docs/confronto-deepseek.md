# Confronto conoscenza generale — DeepSeek (cloud, qui in Hermes) vs Qwen4-35B-A3B locale (Strata 256k, MTP)

10 domande a risposta verificabile, temperatura 0, risposta breve richiesta.
Data: 30/12/2026. Qwen4: endpoint `http://127.0.0.1:8088/v1`, GSQ-RCO-Q3_K_XXS, 256k, MTP on.
DeepSeek: il modello cloud che serve Hermes (`deepseek-flash`, provider deepseek).

## Esiti

| # | Domanda | DeepSeek (cloud) | Qwen4-35B locale | Verdetto |
|---|---|---|---|---|
| 1 | Fondazione Accademia dei Lincei | 1603, Federico Cesi | 1603, Federico Cesi | ✅ entrambi |
| 2 | Autore e anno «Le città invisibili» | Calvino, 1972 | Calvino, 1972 | ✅ entrambi |
| 3 | Fiume più lungo d'Italia e lunghezza | Po, 652 km | Po, 652 km | ✅ entrambi |
| 4 | Coppie cromosomi + cromosoma del sesso | 23 coppie, Y (SRY) | 23 coppie, Y (SRY) | ✅ entrambi |
| 5 | Principio di indeterminazione | Heisenberg, 1927 | Heisenberg, 1927 | ✅ entrambi |
| 6 | Capitale Australia e perché non Sydney | Canberra; compromesso Sydney–Melbourne; **Melbourne capitale fino al 1927** | Canberra; compromesso giusto, ma «**Sydney** restò sede del governo fino al 1927» + lemma russo «претенdevano» | ⚠️ Qwen4: 1 errore + 1 glitch |
| 7 | Fine Impero romano d'Occidente | 476, Odoacre depone Romolo Augustolo | 476, Odoacre depone Romolo Augustolo | ✅ entrambi |
| 8 | Formula acido solforico, n.o. zolfo | H₂SO₄, +6 | H₂SO₄, +6 | ✅ entrambi |
| 9 | «La Scuola di Atene» | Raffaello, 1509-10, Stanza della Segnatura (Vaticani) | Raffaello, 1509-10, Stanza della Segnatura (Vaticani) | ✅ entrambi |
| 10 | Legge di Hubble-Lemaître, H₀ | v = H₀d, espansione, ~70 km/s/Mpc | v = H₀d, espansione, ~70 km/s/Mpc, età hubbleana | ✅ entrambi |

**Punteggio: DeepSeek 10/10 · Qwen4 9/10** (unico errore: sede del governo federale australiano fino al 1927 — Melbourne, non Sydney). In più su Q6 la risposta di Qwen4 contiene un lemma russo («претенdevano», corruzione di «pretendevano»).

## Velocità e stile (Qwen4 locale)

| # | tempo | tok/s | token |
|---|---|---|---|
| 1 | 3,5 s | 68,9 | — |
| 2 | 1,5 s | 68,5 | — |
| 3 | 2,1 s | 73,7 | — |
| 4 | 2,1 s | 64,4 | — |
| 5 | 0,8 s | 75,0 | — |
| 6 | 3,8 s | 63,0 | — |
| 7 | 2,7 s | 53,4 | — |
| 8 | 1,9 s | 75,9 | — |
| 9 | 2,2 s | 66,1 | — |
| 10 | 4,0 s | 70,7 | — |

Stile: Qwen4 risponde in italiano corretto e ben spiegato, con grassetti e simboli (H₂SO₄, H₀) e in un caso il tentativo di rispondere in due frasi richieste; la formattazione markdown è a tratti eccessiva per domande di una frase. Tempi: 0,8-4 s per risposta, locali, senza rete.

Risposte integrali: `logs/confronto-qwen4.json`.
