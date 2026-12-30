"""
Harness per confrontare modelli di codice serviti da llama-server.

Uso:
    python test-coder.py --port 8097 --label Qwopus-9B
    python test-coder.py --port 8098 --label Qwen3.8-9B

Ogni test produce codice che viene ESEGUITO: un task passa solo se il codice
gira e supera le asserzioni nascoste (non quelle scritte dal modello).

Aggiungere un task = una voce in TASKS. Campi:
    nome, prompt, usa_doctest, asserzioni_nascoste
"""

import argparse, json, os, re, subprocess, sys, tempfile, time, urllib.request

def ask(port, prompt, max_tokens=1500, temperature=0.0, timeout=400):
    body = json.dumps({
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }).encode()
    req = urllib.request.Request(
        "http://127.0.0.1:%d/v1/chat/completions" % port,
        data=body, headers={"Content-Type": "application/json"})
    t0 = time.time()
    r = json.loads(urllib.request.urlopen(req, timeout=timeout).read())
    ch = r["choices"][0]
    return ch["message"]["content"], r.get("usage", {}), time.time() - t0, ch.get("finish_reason")

def code_of(txt):
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", txt, re.S)
    return (max(blocks, key=len) if blocks else txt).strip()

def code_only(code):
    """toglie docstring e commenti: per verificare i divieti solo sul codice vero"""
    c = re.sub(r'"""(?:.|\n)*?"""', "", code)
    c = re.sub(r"'''(?:.|\n)*?'''", "", c)
    return re.sub(r"#[^\n]*", "", c)

def run(code, extra, doctest=False, timeout=30):
    pre = "import doctest\n" if doctest else ""
    tail = "\nimport doctest; doctest.testmod()\n" if doctest else ""
    path = os.path.join(tempfile.gettempdir(), "test_coder_%d.py" % os.getpid())
    with open(path, "w", encoding="utf-8") as f:
        f.write(pre + code + "\n\n" + extra + tail)
    r = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=timeout)
    return r.returncode, (r.stdout + r.stderr).strip()

TASKS = [
    ("merge_intervals",
     "Scrivi una funzione Python merge_intervals(intervals) che unisce gli intervalli chiusi sovrapposti e "
     "restituisce la lista ordinata. Gestisci: lista vuota, un solo intervallo, intervalli adiacenti che si "
     "toccano ([1,2] e [2,3] -> [1,3]), annidati, disordinati. Aggiungi doctest. Solo un blocco ```python.",
     True,
     """
def N(x): return [list(t) for t in x]
assert N(merge_intervals([])) == []
assert N(merge_intervals([(1,2)])) == [[1,2]]
assert N(merge_intervals([(1,2),(2,3)])) == [[1,3]]
assert N(merge_intervals([(5,7),(1,10),(8,9)])) == [[1,10]]
assert N(merge_intervals([(1,4),(6,8)])) == [[1,4],[6,8]]
assert N(merge_intervals([(3,4),(1,2)])) == [[1,2],[3,4]]
assert N(merge_intervals([(1,4),(2,3)])) == [[1,4]]
print("HIDDEN OK")"""),

    ("rotated_search",
     "Scrivi in Python rotated_search(nums, target) che cerca target in un array ordinato ma ruotato "
     "(es. [4,5,6,7,0,1,2]) e restituisce l'indice, oppure -1. Complessita' O(log n). Solo un blocco ```python.",
     False,
     """
assert rotated_search([4,5,6,7,0,1,2],0)==4
assert rotated_search([4,5,6,7,0,1,2],3)==-1
assert rotated_search([1],1)==0
assert rotated_search([1,3],3)==1
assert rotated_search([5,1,3],5)==0
assert rotated_search([],1)==-1
print("HIDDEN OK")"""),

    ("bugfix_median",
     "Questo codice calcola la mediana ma e' sbagliato per liste pari:\n\n"
     "def median(nums):\n    nums.sort()\n    n = len(nums)\n    return nums[n // 2]\n\n"
     "Correggi, stesso nome, ValueError su lista vuota. Solo un blocco ```python.",
     False,
     """
assert median([1,2,3,4])==2.5
assert median([3,1,2])==2
assert median([7])==7
try:
    median([]); raise AssertionError("no ValueError")
except ValueError: pass
print("HIDDEN OK")"""),

    ("longest_palindrome",
     "Scrivi in Python longest_palindrome(s) che restituisce la sottostringa palindroma piu' lunga di s. "
     "Se ce n'e' piu' d'una della stessa lunghezza va bene la prima. Gestisci stringa vuota e carattere singolo. "
     "Solo un blocco ```python.",
     False,
     """
assert longest_palindrome("babad") in ("bab","aba")
assert longest_palindrome("cbbd") == "bb"
assert longest_palindrome("") == ""
assert longest_palindrome("a") == "a"
assert longest_palindrome("forgeeksskeegfor") == "geeksskeeg"
assert longest_palindrome("aa") == "aa"
print("HIDDEN OK")"""),

    ("add_strings",
     "Scrivi in Python add_strings(a, b) che somma due interi non negativi rappresentati come stringhe "
     "('123' + '456' = '579') e restituisce la somma come stringa, senza int()/float(). "
     "Gestisci carry, lunghezze diverse e '0'+'0'. Solo un blocco ```python.",
     False,
     """
assert add_strings("123","456") == "579"
assert add_strings("0","0") == "0"
assert add_strings("999","1") == "1000"
assert add_strings("1","9999") == "10000"
assert add_strings("","5") == "5"
assert add_strings("408","5") == "413"
print("HIDDEN OK")"""),

    ("kth_smallest_vincoli",
     "Scrivi kth_smallest(nums, k) che restituisce il k-esimo elemento piu' piccolo (k parte da 1). "
     "VIETATO usare sorted(), .sort(), heapq, bisect, statistics o min(). Solo un blocco ```python.",
     False,
     """
assert kth_smallest([3,1,4,1,5],1)==1
assert kth_smallest([3,1,4,1,5],2)==1
assert kth_smallest([3,1,4,1,5],4)==4
assert kth_smallest([3,1,4,1,5],5)==5
assert kth_smallest([7],1)==7
assert kth_smallest([2,2,2],2)==2
assert kth_smallest([9,8,7,6,5,4,3,2,1],6)==6
print("HIDDEN OK")"""),

    ("bugfix_default_mutabile",
     "Questo codice ha un bug sottile:\n\n"
     "def add_item(item, basket=[]):\n    basket.append(item)\n    return basket\n\n"
     "Spiega in una riga qual e' il bug e correggi il codice mantenendo la stessa firma. "
     "Solo un blocco ```python.",
     False,
     """
a = add_item("mela")
b = add_item("pera")
assert a == ["mela"], a
assert b == ["pera"], b
assert add_item("kiwi", ["x"]) == ["x","kiwi"]
print("HIDDEN OK")"""),
]

BANS = {"kth_smallest_vincoli": ("sorted(", ".sort(", "heapq", "bisect", "statistics", "min(")}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8097)
    ap.add_argument("--label", default="model")
    ap.add_argument("--temp", type=float, default=0.0)
    ap.add_argument("--max-tokens", type=int, default=1500)
    a = ap.parse_args()

    print("=" * 78)
    print("MODELLO: %s   (porta %d, temperatura %.2f)" % (a.label, a.port, a.temp))
    print("=" * 78)

    res, toks, times = [], 0, 0.0
    for name, prompt, doct, extra in TASKS:
        try:
            txt, usage, dt, fin = ask(a.port, prompt, max_tokens=a.max_tokens, temperature=a.temp)
        except Exception as e:
            print("%-22s RETE/ERRORE %s" % (name, e)); res.append((name, False)); continue
        code = code_of(txt)
        ct = usage.get("completion_tokens", 0)
        note = ""
        try:
            rc, out = run(code, extra, doct)
            ok = rc == 0 and "HIDDEN OK" in out
        except subprocess.TimeoutExpired:
            ok, out, note = False, "TIMEOUT", "timeout"
        except Exception as e:
            ok, out = False, str(e)
        banned = [b for b in BANS.get(name, ()) if b in code_only(code)]
        if banned:
            ok = False; note = "vincoli violati: " + ",".join(banned)
        res.append((name, ok)); toks += ct; times += dt
        print("%-22s %-4s %5d tok  %5.1f s  %5.1f tok/s  %s"
              % (name, "PASS" if ok else "FAIL", ct, dt, ct / max(dt, .001), note))
        if not ok:
            print("    --- codice ---"); print("    " + code[:400].replace("\n", "\n    "))
            print("    --- errore ---"); print("    " + out[:300].replace("\n", "\n    "))

    ok_n = sum(1 for _, o in res if o)
    print("-" * 78)
    print("RISULTATO: %d/%d passati   |   media %.1f tok/s   |   %d token in %.1f s"
          % (ok_n, len(res), toks / max(times, .001), toks, times))

if __name__ == "__main__":
    main()
