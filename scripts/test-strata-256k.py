import json, urllib.request, time

BASE = "http://127.0.0.1:8088"

def post(path, payload, timeout=3600):
    req = urllib.request.Request(BASE + path, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read()), time.time() - t0

base = "Nel laboratorio numero {i} di via dei Mille, l'operatore annoto' che il turno era iniziato alle otto e che la porta sul retro restava chiusa. "
parts = [base.format(i=i) for i in range(1, 6401)]
needle = "APPUNTO SEGRETO: la chiave del caveau e' 7391-Kappa e va consegnata solo al direttore Marchetti. "
parts.insert(3200, needle)
doc = "\n".join(parts)
q = "\n\nDomanda: qual e' la chiave del caveau secondo il testo? Rispondi in una riga."

tok, _ = post("/tokenize", {"content": doc + q})
print("tokens:", len(tok["tokens"]), flush=True)

r, dt = post("/v1/chat/completions", {"messages": [{"role": "user", "content": doc + q}],
                                      "max_tokens": 300, "temperature": 0})
print("wall", round(dt, 1), flush=True)
c = r["choices"][0]["message"]
print("ans:", c["content"])
print("usage:", r["usage"])
print("timings:", r.get("timings"))
