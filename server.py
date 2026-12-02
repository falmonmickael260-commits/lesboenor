import random
import threading, time
import hmac, json, os, re, sqlite3, unicodedata
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from questions import boards, six_boards, BANK_VERSION

ROOT = Path(__file__).resolve().parent
directory = Path(os.getenv("RAILWAY_VOLUME_MOUNT_PATH") or os.getenv("DATA_DIR", ROOT/"data"))
directory.mkdir(parents=True, exist_ok=True)
db = directory/"plateau.sqlite3"
secret = os.environ.get("HOST_KEY", "")
if len(secret) < 12:
    raise SystemExit("Définissez HOST_KEY avec au moins 12 caractères.")
ROUNDS = 14
TEAM_FORMATS = (0, 6, 7, 8)  # 0 = équipes libres (1 à 30 joueurs)

def deal(deck, remaining):
    deck = [i for i in deck if type(i) is int and 0 <= i < len(six_boards)]
    pool = [i for i in remaining if type(i) is int and 0 <= i < len(six_boards) and i not in deck]
    while len(deck) < ROUNDS:
        if not pool:
            eligible = [i for i in range(len(six_boards)) if i not in deck]
            random.SystemRandom().shuffle(eligible)
            deferred = list(deck)
            random.SystemRandom().shuffle(deferred)
            pool = eligible + deferred
        deck.append(pool.pop(0))
    return deck, pool

def fresh(remaining=None):
    deck,pool=deal([],remaining or [])
    return dict(bankVersion=BANK_VERSION,deck=deck,remaining=pool,i=0,team=None,phase="start",found=[],pot=0,errors=0,scores=[0,0],history=[],teamSize=0,msg="Choisissez l’équipe qui prend la main.")
def draw_duel(s, keep=False):
    groups=s.get("rosters",[[],[]])
    history=s.setdefault("called",[[],[]])
    old=s.get("pair",[None,None])
    pair=[]
    for team,names in enumerate(groups):
        if keep and old[team] in names:
            pair.append(old[team])
            continue
        eligible=[n for n in names if n not in history[team]]
        if not eligible and names:
            previous=history[team][-1:] 
            history[team]=[]
            eligible=[n for n in names if n not in previous] or names
        pair.append(random.SystemRandom().choice(eligible) if eligible else None)
    s["pair"]=pair
    return s

with sqlite3.connect(db) as c:
    c.execute("CREATE TABLE IF NOT EXISTS game(id INTEGER PRIMARY KEY, rev INTEGER, body TEXT)")
    c.execute("INSERT OR IGNORE INTO game VALUES(1,0,?)",(json.dumps(fresh()),))
    rev,body=c.execute("SELECT rev,body FROM game WHERE id=1").fetchone()
    old=json.loads(body)
    if old.get("bankVersion") != BANK_VERSION:
        roster=old.get("rosters",[[],[]])
        captain=old.get("captains",[None,None])
        size=old.get("teamSize",0)
        old={**fresh(), "bankVersion":BANK_VERSION,
             "rosters":roster, "captains":captain, "teamSize":size, "called":[[],[]]}
        draw_duel(old)
        c.execute("UPDATE game SET body=?,rev=rev+1 WHERE id=1",(json.dumps(old),))

    # Une ancienne partie peut référencer l'ancien catalogue américain.
    # Réinitialiser la manche si ces indices n'existent plus dans les enquêtes disponibles.
    if "deck" in old and (
        not isinstance(old["deck"],list) or
        any(type(i) is not int or i < 0 or i >= len(six_boards) for i in old["deck"])
    ):
        preserved_rosters=old.get("rosters",[[],[]])
        preserved_captains=old.get("captains",[None,None])
        preserved_size=old.get("teamSize",0)
        old={**fresh(), "rosters":preserved_rosters,
             "captains":preserved_captains, "teamSize":preserved_size,
             "called":[[],[]]}
        draw_duel(old)
        c.execute("UPDATE game SET body=?,rev=rev+1 WHERE id=1",(json.dumps(old),))

    if "deck" not in old and (old.get("six") or old["phase"]=="start"):
        prefix=list(range(old["i"]+1))
        rest=list(range(len(prefix),len(six_boards)))
        random.SystemRandom().shuffle(rest)
        cycle=prefix+rest
        old.update(deck=cycle[:6],remaining=cycle[6:])
        c.execute("UPDATE game SET body=?,rev=? WHERE id=1",(json.dumps(old),rev+1))

    if old["phase"] not in ("qualify","private","verdict") and len(old.get("deck",[])) < ROUNDS:
        deck=old.get("deck",list(range(6)))
        old["deck"],old["remaining"]=deal(deck,old.get("remaining",[]))
        c.execute("UPDATE game SET body=?,rev=rev+1 WHERE id=1",(json.dumps(old),))

    if "pair" not in old:
        groups=old.get("rosters",[[],[]])
        old["captains"]=[g[0] if g else None for g in groups]
        completed=old["i"]+int(old["phase"]!="start")
        old["called"]=[[g[j%len(g)] for j in range(completed)] if g else [] for g in groups]
        draw_duel(old)
        c.execute("UPDATE game SET body=?,rev=rev+1 WHERE id=1",(json.dumps(old),))

teams=["Bleus","Rouges"]
def norm(s):
    s=unicodedata.normalize("NFKD",s.lower().replace("œ","oe"))
    words=re.findall("[a-z0-9]+","".join(c for c in s if not unicodedata.combining(c)))
    return " ".join(w for w in words if w not in {"le","la","les","un","une","des","du","de","d","l","je","j","mon","ma","mes","au","a","en"})
def close(a,b):
    if a==b: return True
    if min(len(a),len(b))<5 or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    short,long=sorted((a,b),key=len)
    return any(long[:i]+long[i+1:]==short for i in range(len(long)))
# Survey percentages used as points. Only the prompts are sent before the reveal.
final_questions = [
    ("Quelle région attire les vacanciers français pour sa gastronomie ? (Ifop, 2025)", "https://news.airbnb.com/wp-content/uploads/sites/4/2025/10/121821-Les-Francais-et-le-tourisme-gastronomique-Presentation-pour-publication.pdf#page=14", [
        ("Bretagne", 42, "breton"),
        ("Occitanie", 34, "midi pyrenees|languedoc roussillon"),
        ("Auvergne-Rhône-Alpes", 32, "auvergne|rhone alpes|aura"),
        ("Nouvelle-Aquitaine", 27, "aquitaine|limousin|poitou charentes"),
        ("Grand Est", 27, "alsace|lorraine|champagne ardenne"),
        ("Normandie", 26, "haute normandie|basse normandie"),
        ("Provence-Alpes-Côte d’Azur", 26, "paca|provence|cote d azur"),
        ("Corse", 25, "ile de beaute"),
        ("Bourgogne-Franche-Comté", 23, "bourgogne|franche comte"),
        ("Hauts-de-France", 13, "nord pas de calais|picardie"),
        ("Pays de la Loire", 11, "pays loire"),
        ("Île-de-France", 8, "ile de france|region parisienne"),
        ("Centre-Val de Loire", 6, "centre|centre val de loire"),
    ]),
    ("Quel type de bagage les Français préfèrent-ils pour les vacances d’été ? (OpinionWay, 2025)", "https://www.opinion-way.com/wp-content/uploads/2025/07/OpinionWay-pour-Amazon-Les-Francais-et-leurs-bagages-pour-lete-Juin-2025.pdf#page=12", [
        ("Valise rigide", 53, "valise dure|valise rigide a roulettes"),
        ("Valise souple", 30, "valise en tissu|valise souple a roulettes"),
        ("Sac de sport", 28, "sac sport|duffle bag|sac de voyage souple"),
        ("Sac à dos", 24, "sac a dos de randonnee|sac randonnee"),
    ]),
    ("Quel dessert les Français préfèrent-ils en été ? Retrouvez l’un des quatre premiers. (YouGov, 2024)", "https://www.marmiton.org/de-tous-les-jours/ce-dessert-est-de-loin-le-prefere-des-francais-en-ete-et-voici-duquel-il-s-agit-s4091566.html", [
        ("Glace", 35, "glaces|creme glacee|sorbet"),
        ("Salade de fruits", 20, "salade fruit|salade de fruit"),
        ("Tiramisu", 6, "tiramissou"),
        ("Tarte aux fraises", 6, "tarte fraises|tarte a la fraise"),
    ]),
    ("Quel plat représente le mieux la France dans le monde, selon les Français ? (Ipsos bva, 2026)", "https://www.ipsos.com/sites/default/files/ct/news/documents/2026-03/Enqu%C3%AAte%20Ipsos%20bva%20les%20Fran%C3%A7ais%20et%20la%20gastronomie%202026.pdf#page=5", [
        ("Bœuf bourguignon", 46, "boeuf bourguignon|bourguignon"),
        ("Cassoulet", 27, "cassoulet toulousain"),
        ("Blanquette", 23, "blanquette de veau"),
        ("Escargots", 18, "escargot|escargots de bourgogne"),
        ("Raclette", 18, "fromage a raclette"),
        ("Crêpes et galettes", 17, "crepe|crepes|galette|galettes"),
        ("Confit de canard", 17, "confit canard"),
        ("Choucroute", 15, "choucroute garnie"),
        ("Gratin dauphinois", 13, "gratin de pommes de terre"),
        ("Pot-au-feu", 13, "pot au feu"),
        ("Fondue savoyarde", 12, "fondue"),
        ("Coq au vin", 12, "coq vin"),
        ("Quiche lorraine", 11, "quiche"),
        ("Bouillabaisse", 10, "bouillabaisse marseillaise"),
        ("Ratatouille", 9, "ratatouille nicoise"),
        ("Tartiflette", 9, "tartiflette savoyarde"),
        ("Œufs mayonnaise", 7, "oeuf mayo|oeufs mayo"),
        ("Moules marinières", 6, "moules marinieres"),
        ("Soupe à l’oignon", 5, "soupe oignon"),
        ("Salade niçoise", 4, "salade nicoise"),
        ("Carbonade flamande", 4, "carbonnade flamande"),
        ("Tête de veau", 3, "tete veau"),
        ("Steak tartare", 3, "tartare"),
    ]),
]
goal = 100

def final_action(s,a):
    f=s["final"]
    op=a.get("op")
    if op=="choose" and s["phase"]=="qualify" and a.get("team") in (0,1):
        s["phase"]="private"
        f["team"]=a["team"]
    elif op=="seal" and s["phase"]=="private" and a.get("session")==f["id"]:
        seat=a.get("seat")
        name=a.get("name")
        answers=a.get("answers")
        if seat not in (0,1) or f["sheets"][seat] is not None: raise ValueError()
        if not isinstance(name,str) or not 1<=len(name.strip())<=40: raise ValueError()
        if not isinstance(answers,list) or len(answers)!=len(final_questions): raise ValueError()
        if any(not isinstance(x,str) or not 1<=len(x.strip())<=180 for x in answers): raise ValueError()
        if any(sheet and sheet["name"].casefold()==name.strip().casefold() for sheet in f["sheets"]): raise ValueError()
        roster=s.get("rosters",[[],[]])[f["team"]]
        if len(set(roster))>=2 and name.strip() not in roster: raise ValueError()
        f["sheets"][seat]={"name":name.strip(),"answers":[x.strip() for x in answers]}
    elif op=="reveal" and s["phase"]=="private" and all(f["sheets"]):
        total=0
        rows=[]
        for i,(question,source,options) in enumerate(final_questions):
            used=set()
            results=[]
            for sheet in f["sheets"]:
                raw=sheet["answers"][i]
                hits=[(label,points) for label,points,aliases in options if any(close(norm(raw),norm(alias)) for alias in [label,*aliases.split("|")])]
                label,points=hits[0] if len(hits)==1 else ("Hors tableau",0)
                duplicate=label in used and points>0
                used.add(label)
                if duplicate: points=0
                results.append(dict(name=sheet["name"],raw=raw,label=label,points=points,duplicate=duplicate))
                total+=points
            rows.append(dict(question=question,source=source,answers=results))
        f.update(total=total,rows=rows)
        s["phase"]="verdict"
    else: raise ValueError()
    return s


def current_board(s):
    if "deck" in s: return six_boards[s["deck"][s["i"]]]
    bank=six_boards if s.get("six") or s["phase"]=="start" else boards
    return bank[s["i"]]

def public(s,rev):
    s=s.copy()
    if 'final' in s:
        f=dict(s['final'])
        f['sealed']=[sheet['name'] if sheet else None for sheet in f.pop('sheets')]
        f.update(goal=goal,prompts=[q[0] for q in final_questions])
        s['final']=f
    rosters=s.get("rosters",[[],[]])
    duel=s.get("pair",[None,None])
    q=current_board(s)
    round_count=len(s.get("deck",boards))
    s.pop("deck",None)
    s.pop("remaining",None)
    stage=s.get("previous") if s["phase"]=="review" else s["phase"]
    team=s["team"]
    speaker=None
    if stage=="buzz":
        team=s["buzzTeam"]
        speaker=duel[team]
    elif stage=="steal":
        team=1-team
        speaker=s.get("captains",[None,None])[team]
    elif stage=="play" and team is not None and rosters[team]:
        names=rosters[team]
        start=names.index(duel[team]) if duel[team] in names else 0
        speaker=names[(start+s.get("turnOffset",len(s["found"])+s["errors"]))%len(names)]
    s.update(speaker=speaker,speakerTeam=team)
    slots=[]
    for i,(label,pts,_) in enumerate(q["rows"]):
        rank=1+sum(p>pts for _,p,_ in q["rows"])
        slots.append(dict(rank=rank,label=label,pts=pts) if i in s["found"] or s["phase"]=="end" else None)
    return {**s,"panelChoices":[{"index":i,"label":v[0],"pts":v[1],"found":i in s["found"]} for i,v in enumerate(q["rows"])],"rosters":rosters,"duel":duel,"slots":slots,"question":q["question"],"source":q["source"] if s["phase"]=="end" else [q["source"][0]],"rev":rev,"total":round_count}
def finish(s,winner,stolen):
    s["scores"][winner]+=s["pot"]
    outcome=("Vol réussi" if stolen else "Manche remportée")+f' · {teams[winner]} +{s["pot"]} points'
    s["history"].append(outcome)
    s.update(phase="end",msg=outcome)
def resolve_buzz(s,points):
    team=s["buzzTeam"]
    winner=team if points else 1-team
    s.update(team=winner,phase="play",turnOffset=1 if points else 0,errors=0)
    s.pop("firstBuzz",None)
    s["msg"]+=" · Les "+teams[winner]+" prennent la main."

def act(s,a):
    if a.get("op")=="restart_new_players":
        return draw_duel({**fresh(s.get("remaining")), "rosters":[[],[]], "captains":[None,None], "teamSize":s.get("teamSize",0)})
    if a.get("op")=="restart":
        return draw_duel({**fresh(s.get("remaining",list(range(6,len(six_boards))))),"rosters":s.get("rosters",[[],[]]),"captains":s.get("captains",[None,None]),"teamSize":s.get("teamSize",0)})
    phase=s["phase"]
    op=a.get("op")
    if phase in ("qualify","private","verdict"): return final_action(s,a)
    if op=="rosters" and phase=="start":
        groups=a.get("rosters")
        size=a.get("teamSize", s.get("teamSize",0))
        if type(size) is not int or size not in TEAM_FORMATS: raise ValueError()
        if not isinstance(groups,list) or len(groups)!=2: raise ValueError()
        for names in groups:
            if not isinstance(names,list) or not 1<=len(names)<=30: raise ValueError()
            if size and len(names)!=size: raise ValueError()
            if any(not isinstance(n,str) or not 1<=len(n.strip())<=40 for n in names): raise ValueError()
        groups=[[n.strip() for n in names] for names in groups]
        captains=a.get("captains",[g[0] for g in groups])
        if not isinstance(captains,list) or len(captains)!=2: raise ValueError()
        if any(captains[i] not in names or len(set(n.casefold() for n in names))!=len(names) for i,names in enumerate(groups)): raise ValueError()
        s.update(rosters=groups,captains=captains,teamSize=size)
        draw_duel(s,keep=True)
    elif op=="start" and phase=="start" and a.get("team") in (0,1):
        size=s.get("teamSize",0)
        if size and any(len(g)!=size for g in s.get("rosters",[[],[]])): raise ValueError()
        for team,name in enumerate(s.get("pair",[])):
            if name: s["called"][team].append(name)
        s["six"]=True
        s.pop("firstBuzz",None)
        s.update(team=None,buzzTeam=a["team"],phase="buzz",turnOffset=0,msg="Saisissez la réponse de la personne qui a buzzé.")
    elif op=="next" and phase=="end":
        if s["i"]==len(s.get("deck",boards))-1:
            blue,red=s["scores"]
            s["phase"]="qualify" if blue==red else "private"
            s["final"]=dict(id=os.urandom(12).hex(),team=None if blue==red else int(red>blue),sheets=[None,None])
            return s
        s.update(i=s["i"]+1,team=None,phase="start",found=[],pot=0,errors=0,msg="Choisissez l’équipe qui prend la main.")
        draw_duel(s)
    elif op=="pick" and phase=="review":
        index=a.get("index")
        rows=current_board(s)["rows"]
        if type(index) is not int or index not in range(len(rows)): raise ValueError()
        s["phase"]=s.pop("previous")
        return act(s,{"op":"pick","index":index})
    elif op=="retry" and phase=="review":
        s.update(phase=s.pop("previous"),msg="Demandez une précision, puis reformulez la réponse.")
    elif op=="miss" and phase=="review":
        s["sound"]=[os.urandom(8).hex(),"wrong"]
        prev=s.pop("previous")
        if prev=="buzz":
            s["msg"]="Hors du tableau au buzzer."
            resolve_buzz(s,0)
        elif prev=="steal": finish(s,s["team"],False)
        else:
            s["turnOffset"]=s.get("turnOffset",len(s["found"])+s["errors"])+1
            s["errors"]+=1
            steal=s["errors"]==3
            s.update(phase="steal" if steal else "play",msg=("Tentative de vol des "+teams[1-s["team"]] if steal else "Hors du tableau · une erreur."))
    elif op in ("answer","pick") and phase in ("buzz","play","steal"):
        rows=current_board(s)["rows"]
        if op=="pick":
            index=a.get("index")
            if type(index) is not int or index not in range(len(rows)): raise ValueError()
            raw=rows[index][0]
            matches=[index]
        else:
            raw=a.get("value","")
            if not isinstance(raw,str) or not 0<len(raw.strip())<=180: raise ValueError()
            v=norm(raw)
            matches=[i for i,(label,_,alts) in enumerate(rows) if any(close(v,norm(t)) for t in [label,*alts.split("|")])]
        if len(matches)!=1:
            s.update(previous=phase,phase="review",msg=f'« {raw.strip()} » · Aucune correspondance certaine. Précisez ou comptez une erreur.')
        elif matches[0] in s["found"]:
            s["msg"]="Déjà trouvée · reformulez ou proposez une autre réponse."
        else:
            i=matches[0]
            label,pts,_=rows[i]
            rank=1+sum(p>pts for _,p,_ in rows)
            s["sound"]=[os.urandom(8).hex(),"correct"]
            s["found"].append(i)
            s["pot"]+=pts
            s["msg"]=f'{label} · '+("Top réponse !" if rank==1 else f'Nº {rank}')+f' · +{pts} points'
            if phase=="buzz":
                resolve_buzz(s,pts)
                return s
            if phase=="play": s["turnOffset"]=s.get("turnOffset",len(s["found"])-1+s["errors"])+1
            if phase=="steal" or len(s["found"])==len(rows):
                result=s["msg"]
                finish(s,1-s["team"] if phase=="steal" else s["team"],phase=="steal")
                s["msg"]=result+" — "+s["msg"]
    else: raise ValueError()
    return s

room_pin = os.getenv("ROOM_PIN", "")
room_invite = os.getenv("ROOM_INVITE", "")
pin_lock = threading.Lock()
with sqlite3.connect(db) as c:
    c.execute("CREATE TABLE IF NOT EXISTS pin_attempts (at REAL)")

class Handler(BaseHTTPRequestHandler):
    def send(self,status,data,kind="application/json"):
        if kind=="application/json": data=json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type",kind)
        self.send_header("Referrer-Policy","no-referrer")
        self.send_header("Cache-Control","no-store")
        self.send_header("Content-Length",str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def log_request(self, code="-", size="-"):
        if not self.path.startswith("/invitation/"):
            super().log_request(code,size)

    def authorized(self):
        header = self.headers.get("Authorization", "")
        if hmac.compare_digest(header.encode(), ("Bearer "+secret).encode()): return True
        if not re.fullmatch(r"Bearer [0-9]{4}", header) or not re.fullmatch(r"[0-9]{4}", room_pin): return False
        if len(room_invite) < 24 or not hmac.compare_digest(self.headers.get("X-Room-Invite", "").encode(), room_invite.encode()): return False
        with pin_lock, sqlite3.connect(db) as c:
            now = time.time()
            c.execute("DELETE FROM pin_attempts WHERE at < ?", (now-900,))
            if c.execute("SELECT COUNT(*) FROM pin_attempts").fetchone()[0] >= 5: return False
            if hmac.compare_digest(header[7:], room_pin): return True
            c.execute("INSERT INTO pin_attempts VALUES (?)", (now,))
            return False
    def do_GET(self):
        # Les liens partagés peuvent contenir des paramètres de suivi (?utm_source=...).
        # Utiliser seulement le chemin pour router les pages et ressources.
        path=urlsplit(self.path).path
        files={"/":("index.html","text/html; charset=utf-8"),"/app.js":("app.js","text/javascript"),"/style.css":("style.css","text/css")}
        if re.fullmatch(r"/invitation/[A-Za-z0-9_-]{24,128}/?(?:\?[^ ]*)?",path):
            return self.send(200,(ROOT/"public/index.html").read_bytes(),"text/html; charset=utf-8")
        if path in files:
            name,kind=files[path]
            return self.send(200,(ROOT/"public"/name).read_bytes(),kind)
        if path=="/health": return self.send(200,{"ok":True})
        if path!="/api": return self.send(404,{})
        if not self.authorized(): return self.send(401,{})
        with sqlite3.connect(db) as c:
            rev,body=c.execute("SELECT rev,body FROM game WHERE id=1").fetchone()
        self.send(200,public(json.loads(body),rev))
    def do_POST(self):
        if self.path!="/api": return self.send(404,{})
        if not self.authorized(): return self.send(401,{})
        try:
            size=int(self.headers.get("Content-Length","0"))
            if not 0<size<=16384: raise ValueError()
            a=json.loads(self.rfile.read(size))
            if not isinstance(a,dict): raise ValueError()
            with sqlite3.connect(db) as c:
                c.execute("BEGIN IMMEDIATE")
                rev,body=c.execute("SELECT rev,body FROM game WHERE id=1").fetchone()
                s=json.loads(body)
                if a.get("rev")!=rev and not (a.get("op")=="seal" and s["phase"]=="private" and a.get("session")==s["final"]["id"]): return self.send(409,public(s,rev))
                s=act(s,a)
                c.execute("UPDATE game SET rev=?,body=? WHERE id=1",(rev+1,json.dumps(s)))
            self.send(200,public(s,rev+1))
        except (ValueError,TypeError): self.send(400,{})
if __name__=="__main__":
    ThreadingHTTPServer(("0.0.0.0",int(os.getenv("PORT","8080"))),Handler).serve_forever()




