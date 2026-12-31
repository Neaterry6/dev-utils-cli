
import base64, hashlib, json, re, secrets, string, urllib.parse, uuid
def format_json(text,indent=2):
    return json.dumps(json.loads(text),indent=indent,ensure_ascii=False,sort_keys=False)
def minify_json(text): return json.dumps(json.loads(text),separators=(",",":"),ensure_ascii=False)
def format_yaml(text):
    # dependency-free tidy: normalize indentation to 2 spaces, trim trailing space
    out=[]
    for line in text.splitlines():
        if not line.strip(): continue
        stripped=line.lstrip(); indent=len(line)-len(stripped)
        out.append(" "*((indent//2)*2)+stripped.rstrip())
    return "\n".join(out)
def hash_text(text,algo="sha256"):
    return hashlib.new(algo,text.encode()).hexdigest()
def gen_uuid(): return str(uuid.uuid4())
def gen_password(length=20):
    alphabet=string.ascii_letters+string.digits+"!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))
def encode(text,kind="base64"):
    b=text.encode()
    return {"base64":base64.b64encode(b).decode(),"url":urllib.parse.quote(text),"hex":b.hex()}[kind]
def decode(text,kind="base64"):
    if kind=="base64": return base64.b64decode(text).decode()
    if kind=="url": return urllib.parse.unquote(text)
    return bytes.fromhex(text).decode()
DAYS=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"]
def explain_cron(expr):
    parts=expr.split()
    if len(parts)!=5: raise ValueError("cron needs 5 fields: minute hour day month weekday")
    minute,hour,dom,month,dow=parts
    def field(v,name,names=None):
        if v=="*": return f"every {name}"
        if v.startswith("*/"): return f"every {v[2:]} {name}s"
        if names and v.isdigit(): return names[int(v)%len(names)]
        return f"{name} {v}"
    return (f"Runs at {field(minute,'minute')}, {field(hour,'hour')}, "
            f"{field(dom,'day of month')}, {field(month,'month')}, {field(dow,'weekday',DAYS)}")
