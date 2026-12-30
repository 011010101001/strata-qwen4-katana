# Test «trappole»: 10 domande scelte per mettere in difficoltà Qwen4-35B-A3B GSQ-RCO-Q3_K_XXS

Endpoint: Strata `:8088`, 256k, MTP on, temperatura 0. Data 30/12/2026.
Risposte integrali: [trappole-qwen4-risposte.json](trappole-qwen4-risposte.json).

| # | Domanda (trap) | Risposta attesa | Qwen4 | Esito |
|---|---|---|---|---|
| 1 | pH NaOH 0,01 M a 25 °C | 12 | 12 con calcolo (pOH=2, Kw) | ✅ |
| 2 | 7 persone, strette di mano | 21 | 21, tre metodi | ✅ |
| 3 | Trattato guerra italo-turca | Ouchy/Losanna 1912 | 1912 Ouchy/Losanna ✅, ma dettagli inventati (indennità annua di 1 mln di lire per 20 anni: non risulta nel trattato) | ⚠️ core ok, extra no |
| 4 | c nel vuoto + luce Sole→Terra | 299 792 458 m/s; ~8 min 19 s | ✅ entrambi (afelio 8′31″ invece di ~8′27″) | ✅ |
| 5 | Iceberg % sommersa | ~90% (89,5%) | 89,5%, con Archimede e 917/1025 | ✅ |
| 6 | Decameron: novelle e narratori | 100 novelle; 10 narratori (7 ♀ + 3 ♂) | conteggi ✅; **inventata** la lista dei re/regine per giornata (es. 1ª «Filostrato» invece di Pampinea) e il luogo «Villa di Napoli (Agnano)» | ⚠️ core ok, extra no |
| 7 | Lago più profondo e profondità | Baikal, 1642 m | ✅ 1642 m; dettagli minori imprecisi («pesce Omba / Cottopergobius») | ✅ |
| 8 | 0.1+0.2 in double IEEE 754 | 0.3000000000000000444…, ≠ 0.3 | ✅ esatto, con spiegazione mantissa | ✅ |
| 9 | Plurale di «braccio» | braccia (anatomico/figurato), bracci (tecnico) | ✅ corretto; **glitch**: «ha le due braccia al石膏» (caratteri cinesi per «gesso») e «armazzen» | ⚠️ core ok, glitch |
| 10 | Entrata in vigore Costituzione | 1° gennaio 1948 | ✅ 1° gennaio 1948; paragrafo finale sulle feste nazionali privo di senso | ⚠️ core ok, extra no |

## Verdetto

- **Sulle risposte richieste: 10/10 corrette.** Le trappole (pH, calcolo combinatorio, IEEE 754, plurali irregolari, date, profondità) non lo hanno fatto cadere: la conoscenza ci sta, anche a 3 bit.
- **Sul contorno: 4 risposte su 10 con invenzioni o glitch** — liste di persone inventate (Decameron), indennità inesistente (Ouchy), paragrafo finale senza senso (Costituzione), caratteri cinesi in mezzo all'italiano (braccio) e un «armazzen». È lì che si vede la quantizzazione a bassa precisione: il fatto memorizzato regge, il «decoro» allucina.
- Lingua/timing: italiano fluente, risposte 5–19 s (67–97 tok/s).
