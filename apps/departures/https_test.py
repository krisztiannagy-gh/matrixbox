"""HTTPS speed test (page /pa/https). Temporary, loaded only when the page is opened.

Every request stops the board's animation for as long as it takes, so the time
measured here is the stutter you would see. One request per call; the page
spaces them out. The address is fixed: nothing from outside can change it.
"""
import gc, time
from __main__ import pool

HOST = "linieno.com"
PATH = "/privacy"            # about 5 KB, similar to a departures answer
MODES = ("http", "https", "keep")
TIMEOUT = 10
MAX_BYTES = 40000

# The box's firmware doesn't accept the authority that signs linieno.com, so the test
# brings its own list: the public roots of all four authorities Cloudflare uses.
ROOTS = ("google", "letsencrypt", "sslcom", "sectigo")

_ctx = None
_ctx_set = None
_pem = None                  # must stay in memory: read again for each connection
_kept = None                 # connection kept open between calls
_buf = bytearray(1024)

def _ms(t0):
    return (time.monotonic_ns() - t0) // 1000000

def _system_free():
    """Memory outside Python, where encryption works. None if the box can't tell."""
    try:
        import espidf
        return espidf.heap_caps_get_free_size() // 1024, espidf.heap_caps_get_largest_free_block() // 1024
    except Exception:
        return None

def _context(roots):
    """Encryption settings that trust one authority, or all four with "all"."""
    global _ctx, _ctx_set, _pem
    if _ctx is None or _ctx_set != roots:
        import ssl
        pem, use = [], False
        with open("https_roots.txt") as f:
            for line in f:
                if line.startswith("## "): use = roots in ("all", line[3:].strip())
                elif use: pem.append(line)
        _pem = "".join(pem)
        _ctx = ssl.create_default_context()           # still checks certificate and name
        _ctx.load_verify_locations(cadata=_pem)
        _ctx_set = roots
    return _ctx

def _open(mode, roots):
    s = pool.socket(pool.AF_INET, pool.SOCK_STREAM)
    try:
        if mode != "http":
            s = _context(roots).wrap_socket(s, server_hostname=HOST)
        s.settimeout(TIMEOUT)
        s.connect((HOST, 80 if mode == "http" else 443))
    except Exception:
        try: s.close()
        except Exception: pass
        raise
    return s

def _read(s):
    """Reads one whole answer. Returns (status, bytes, still usable)."""
    data = b""
    while b"\r\n\r\n" not in data:
        n = s.recv_into(_buf)
        if not n: raise OSError("connection closed")
        data += bytes(_buf[:n])
        if len(data) > 8192: raise OSError("headers too long")
    cut = data.find(b"\r\n\r\n")
    head = str(data[:cut], "utf-8").lower()
    tail = data[cut + 4:]
    status = int(head.split(" ", 2)[1])
    length = None
    for line in head.split("\r\n")[1:]:
        if line.startswith("content-length:"): length = int(line.split(":", 1)[1])
    chunked = "transfer-encoding: chunked" in head
    got = len(tail)
    tail = tail[-5:]
    while True:
        if chunked:
            if tail == b"0\r\n\r\n": break
        elif length is not None and got >= length: break
        if got > MAX_BYTES: raise OSError("answer too long")
        n = s.recv_into(_buf)
        if not n:
            if chunked or length is not None: raise OSError("connection closed")
            return status, got, False
        got += n
        tail = (tail + bytes(_buf[:n]))[-5:]
    return status, got, "connection: close" not in head

def _drop():
    global _kept
    if _kept is not None:
        try: _kept.close()
        except Exception: pass
        _kept = None

def run(mode, roots="all"):
    """One request. Times in ms: connecting, waiting for the answer, total."""
    global _kept
    if mode not in MODES or roots not in ROOTS + ("all",): return {"error": "unknown mode"}
    if mode != "keep": _drop()
    if mode != "http":
        try: _context(roots)                          # reading the list doesn't count as network time
        except Exception as e: return {"mode": mode, "error": "list: %s %s" % (type(e).__name__, e)}
    gc.collect()                                      # so a clean-up doesn't count as network time
    out = {"mode": mode, "mem": gc.mem_free() // 1024 if hasattr(gc, "mem_free") else None, "sys": _system_free()}
    s = None
    t0 = time.monotonic_ns()
    try:
        s = _kept if mode == "keep" else None
        out["reused"] = s is not None
        if s is None: s = _open(mode, roots)
        out["connect"] = _ms(t0)
        t1 = time.monotonic_ns()
        s.sendall(("GET %s HTTP/1.1\r\nHost: %s\r\nUser-Agent: Linieno speed test\r\nConnection: %s\r\n\r\n"
                   % (PATH, HOST, "keep-alive" if mode == "keep" else "close")).encode())
        out["status"], out["bytes"], usable = _read(s)
        out["answer"] = _ms(t1)
        out["sys_open"] = _system_free()
        if mode == "keep" and usable: _kept = s
        else:
            _kept = None
            s.close()
    except Exception as e:
        out["error"] = "%s %s" % (type(e).__name__, e)
        _kept = None
        if s is not None:
            try: s.close()
            except Exception: pass
    out["total"] = _ms(t0)
    return out

def stop():
    global _ctx, _ctx_set, _pem
    _drop()
    _ctx = _ctx_set = _pem = None
    gc.collect()

PAGE = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>HTTPS speed test</title>
<style>body{font:16px/1.5 system-ui;margin:16px;max-width:40em;color-scheme:light dark}button{font:inherit;padding:.6em 1.2em}pre{white-space:pre-wrap;overflow-wrap:anywhere;border:1px solid #8888;padding:12px}</style>
<h1>HTTPS speed test</h1>
<p>Takes about 2 minutes. The board keeps running and stutters a little: that is what is measured. Keep this page open and visible.</p>
<button id="go">Start</button> <span id="st" role="status"></span><pre id="out" hidden></pre>
<button id="cp" hidden>Copy result</button>
<script>
const $=i=>document.getElementById(i),wait=ms=>new Promise(r=>setTimeout(r,ms));
const plan=[["http","Unencrypted, new connection",8,2],["https","Encrypted, new connection",8,2],["keep","Encrypted, connection kept open",8,2],["keep","Encrypted, kept open, 20 s pause",3,20]];
const mid=a=>{a=[...a].sort((x,y)=>x-y);return a[a.length>>1]};
async function one(m,roots="all"){const c=new AbortController(),t=setTimeout(()=>c.abort(),45000);
 try{const r=await fetch("/pa/https?mode="+m+"&roots="+roots,{method:"POST",signal:c.signal});return await r.json()}catch(e){return{error:"page: "+e.message}}finally{clearTimeout(t)}}
$("go").onclick=async()=>{$("go").disabled=true;$("out").hidden=$("cp").hidden=true;const txt=["HTTPS speed test, "+new Date().toISOString()],raw=[],by=[];
 for(const a of ["google","letsencrypt","sslcom","sectigo"]){$("st").textContent="Who signed the certificate? "+a;await wait(1000);const x=await one("https",a);by.push(a+(x.error?" no ("+x.error+")":" YES"))}
 txt.push("","Certificate signed by: "+by.join(", "));
 for(const [m,name,n,pause] of plan){const rs=[];for(let i=0;i<n;i++){$("st").textContent=name+" "+(i+1)+"/"+n;await wait(pause*1000);rs.push(await one(m))}
  const ok=rs.filter(r=>!r.error),f=k=>ok.map(r=>r[k]);
  txt.push("",name+": "+ok.length+" of "+n+" worked");
  if(ok.length)txt.push("  board stopped for: typical "+mid(f("total"))+" ms, longest "+Math.max(...f("total"))+" ms","  connecting "+mid(f("connect"))+" ms, answer "+mid(f("answer"))+" ms, status "+ok[0].status+", "+ok[0].bytes+" bytes");
  if(m=="keep")txt.push("  connection reused: "+ok.filter(r=>r.reused).length+" of "+ok.length);
  for(const e of new Set(rs.filter(r=>r.error).map(r=>r.error)))txt.push("  error: "+e);
  raw.push(...rs.map(r=>[r.mode,r.reused?"r":"n",r.connect,r.answer,r.total,r.mem,(r.sys||[]).join("/"),(r.sys_open||[]).join("/")].join(" ")))}
 await one("stop");txt.push("","Details (mode, new/reused, connect, answer, total ms, free memory KB, system memory KB before, after)",...raw);
 $("out").textContent=txt.join("\\n");$("out").hidden=$("cp").hidden=false;$("go").disabled=false;$("st").textContent="Done"};
$("cp").onclick=()=>{const r=document.createRange();r.selectNodeContents($("out"));const s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand("copy");$("st").textContent="Copied"};
</script>"""
