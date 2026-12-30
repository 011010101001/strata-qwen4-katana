# Secondo giro: 10 quesiti complessi (multi-step) — Qwen4-35B-A3B locale (Strata :8088, 256k, MTP)

Data 30/12/2026, temperatura 0. Risposte integrali: [complessi-qwen4-risposte.json](complessi-qwen4-risposte.json).

| # | Quesito | Atteso | Qwen4 | Esito |
|---|---|---|---|---|
| 1 | Rubinetto 4 h / scarico 6 h, entrambi aperti | 12 ore (1/4−1/6=1/12) | 12 ore, con verifica | ✅ |
| 2 | Due dadi, somma 7 | 1/6 | 1/6 con tabella | ✅ |
| 3 | Auto 1000 kg a 72 km/h, E cinetica | 200 kJ (20 m/s) | 200 kJ | ✅ |
| 4 | CO₂ da 1 mol di etanolo | 88 g (2 mol × 44) | 88 g, reazione bilanciata | ✅ |
| 5 | Autore del Corpus Iuris Civilis | **Giustiniano I** (529–534) | **«Giustino I»** ❌ (è lo zio); date 528–534, Digesto 530 (in realtà 533), «Instutitiones» | ❌ |
| 6 | Art. 76/77 Cost.: d.lgs. vs d.l. | 76 delega; 77 d.l., presentazione alle Camere 10 gg, **conversione 60 gg** | 76/77 giusti, «10 giorni» di presentazione ok, ma poi «decade se non convertito entro 10 giorni» ❌; «art. 77 comma 2 vieta la delega in materia di matrazioni penali» (parola corrotta, articolo sbagliato); cita art. 75 (referendum) per i limiti alla delega | ❌ (parziale) |
| 7 | Autore e anno «Il Gattopardo» | Tomasi di Lampedusa, 1958 | idem | ✅ |
| 8 | 1 kWh in joule; lampadina 10 W | 3,6×10⁶ J; 100 h | ✅ | ✅ |
| 9 | +20% poi −20% | −4% (96%) | −4% | ✅ |
| 10 | Triangolo 3-4-5: tipo e area | rettangolo, 6 cm² | rettangolo, 6 cm² (Pitagora + Erone) | ✅ |

## Verdetto

**8/10.** I calcoli e la matematica passano tutti; cadono due richiami di memoria italiano-specifici:
- **Giustiniano I** confuso con **Giustino I** (70,5 s di ragionamento, poi l'errore);
- il **decreto legge**: giusto l'art. 77 e i 10 giorni, **sbagliato il termine di conversione (10 invece di 60)** e art. 77 comma 2 citato a sproposito, con una parola corrotta («matrazioni penali»).

Tempi 3–70 s (media ~15 s), 70–92 tok/s. Anche qui: i procedimenti affidabili, i nomi propri e i numeri giuridici no.
