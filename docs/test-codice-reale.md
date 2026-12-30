# Test su codice reale — LeadFlow (PHP 8.5 + SQLite)

Data 30/12/2026. Modello: Qwen4-35B-A3B GSQ-RCO-Q3_K_XXS, Strata `:8088`, 256k, MTP on, temperature 0.
Runtime PHP: `C:\hermes\php\php.exe` 8.5.13. DB: `leadflow-dev/leadflow-data/database.sqlite` (50 lead, 7 MB).

## Il compito (dato in un'unica richiesta, contesto: convenzioni del progetto)

Scrivere `bin/find-dupes.php`: script CLI che trova i lead duplicati per email normalizzata (trim+lowercase) e telefono normalizzato (solo cifre, togli prefisso `0039` o `39` se >10 cifre, min 6 cifre), raggruppa, e stampa:

```
EMAIL <email> -> <id1>,<id2>,...
PHONE <numero> -> <id1>,<id2>,...
TOTALI email=<n> (<lead>) telefono=<n> (<lead>)
```

con gruppi EMAIL prima dei PHONE, id crescenti, gruppi ordinati per chiave, senza dipendenze esterne, usando `$pdo` messo a disposizione da `public_html/core/db.php` (require da `$root = dirname(__DIR__)`) e il controllo `PHP_SAPI !== 'cli'` come gli altri script in `bin/`.

## Setup

- 1° tentativo: `max_tokens=3000` → **troncato** a metà file (il modello ha usato tutti i 3000 token: prima aveva emesso ~2700 token di ragionamento). Con `max_tokens=8000`: risposta completa in **52,4 s**, 2738 token, **93,6 tok/s**, `finish=stop`.
- Codice estratto dal blocco ```php (2080 caratteri), salvato in `leadflow-dev/bin/find-dupes.php`.

## Verifica

- `php -l bin/find-dupes.php` → `No syntax errors detected`
- `php bin/find-dupes.php` → exit 0, output:

```
EMAIL fabio@webngo.net -> 12,13,14,18,33
EMAIL fvisentin@apicepa.com -> 15,16,19
EMAIL info@safefloor.life -> 27,28,29
EMAIL mario@email.it -> 1,2,3,4,5,6,7,8,9,10,11
PHONE 3331234567 -> 1,2,3,4,5,6,7,8,9,10,11
PHONE 3486955902 -> 12,13,14,15,16,17,18,19
TOTALI email=4 (22) telefono=2 (19)
```

- **Atteso** (calcolato a parte in Python/sqlite sul DB, stessa normalizzazione): 4 gruppi email (22 lead), 2 gruppi telefono (19 lead), stessi ID. → **identico, compito superato al primo colpo**.
- Qualità del codice: `declare(strict_types=1)`, funzioni tipizzate (`mixed` → `?string`), prepared statement (`$pdo->prepare`), `ksort(..., SORT_STRING)`, `sort()` numerico sugli id, gestione null, `fwrite(STDERR)` sul rifiuto CLI. Nessuna regex fragile, nessun `SELECT *`.

## Note

- L'unico inciampo è stato di **configurazione** del test (max_tokens troppo basso), non del modello: stesso comportamento visto nel `test-coder.py`.
- Il file generato è rimasto in `leadflow-dev/bin/find-dupes.php` (utile per davvero: 7 gruppi di duplicati nel DB di sviluppo).
