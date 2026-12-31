import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build')
def page(name,theme,tag,body):
    logo="logo_white.png" if theme=="dark" else "logo_color.png"
    (D/f"{name}.html").write_text(BASE%dict(theme=theme,tag=tag,body=body,logo=logo),encoding="utf-8")
CARD="background:#fff;border-radius:28px;box-shadow:0 8px 30px rgba(42,73,106,.08)"

# Qua 06/01 · Você sabia?: quando a reserva cai importa
def lane(label,pos,col,res):
    return f'''<div style="margin-top:30px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font-size:30px;font-weight:800;color:var(--navy)">{label}</div><div style="font-size:26px;font-weight:700;color:{col}">{res}</div></div>
<div style="position:relative;height:56px;margin-top:14px">
<div style="position:absolute;left:0;right:0;top:25px;height:6px;background:#E3EAF1;border-radius:3px"></div>
<div style="position:absolute;left:{pos}%;right:8%;top:22px;height:12px;background:{col};border-radius:6px;opacity:.85"></div>
<div style="position:absolute;left:calc({pos}% - 14px);top:14px;width:28px;height:28px;border-radius:50%;background:{col};border:4px solid #fff;box-shadow:0 0 0 2px {col}"></div>
<div style="position:absolute;right:calc(8% - 4px);top:6px;width:8px;height:44px;background:var(--navy);border-radius:4px"></div>
</div></div>'''
page("p1","light","VOCÊ SABIA?",f"""
<h1>Nem todo cancelamento <em>custa igual.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="{CARD};padding:36px 44px 32px">
<div style="font-size:24px;font-weight:700;color:var(--blue);letter-spacing:.08em">MESMA RESERVA · 4 NOITES · CARNAVAL</div>
{lane('Cancelou 45 dias antes',6,'var(--blue)','tempo para revender')}
{lane('Cancelou 2 dias antes',84,'var(--coral)','noites tendem a ficar vazias')}
<div style="display:flex;justify-content:flex-end;margin-top:6px;font-size:22px;font-weight:700;color:var(--navy);padding-right:2%">check-in</div>
<div class="note" style="margin-top:6px">Exemplo ilustrativo</div>
</div>
<p class="sub" style="margin-top:34px;font-size:33px">Na alta temporada, olhe também <b style="color:var(--navy);font-weight:800">quantos dias antes do check-in</b> a reserva caiu, não só quantas caíram.</p>
</div>""")

# Sex 08/01 · Institucional: o 3º imóvel entra no mesmo painel
def r(n,o,a,rv,new=False):
    badge='<span style="margin-left:14px;background:var(--sky);color:var(--navy);font-size:18px;font-weight:800;letter-spacing:.08em;padding:6px 14px;border-radius:999px">NOVO</span>' if new else ''
    c="#fff" if new else "#D5E3EF"
    return f'''<div style="display:grid;grid-template-columns:1.6fr 1fr 1fr 1fr;align-items:center;padding:20px 0;border-top:2px solid rgba(255,255,255,.1);font-size:30px;font-weight:700;color:{c}">
<div style="display:flex;align-items:center">{n}{badge}</div><div style="text-align:right">{o}</div><div style="text-align:right">{a}</div><div style="text-align:right;color:var(--sky);font-weight:800">{rv}</div></div>'''
hd='<div style="display:grid;grid-template-columns:1.6fr 1fr 1fr 1fr;font-size:20px;font-weight:700;color:var(--sky);letter-spacing:.08em;padding-bottom:14px"><div>IMÓVEL</div><div style="text-align:right">OCUPAÇÃO</div><div style="text-align:right">DIÁRIA</div><div style="text-align:right">REVPAR</div></div>'
page("p2","dark","PARA QUEM É",f"""
<h1>Vai crescer em 2027? <em>O 3º imóvel entra no mesmo painel.</em></h1>
<div class="stage" style="padding-top:28px">
<div style="background:rgba(255,255,255,.06);border-radius:28px;padding:32px 40px 26px">
{hd}{r('Imóvel 1','78%','R$ 320','R$ 250')}{r('Imóvel 2','71%','R$ 280','R$ 199')}{r('Imóvel 3','64%','R$ 350','R$ 224',True)}
<div class="note" style="color:#D5E3EF">Exemplo ilustrativo</div>
</div>
<p class="sub" style="margin-top:32px;font-size:33px">Sem abrir outra aba na planilha. As mesmas métricas, lado a lado, do 2º imóvel ao portfólio inteiro.</p>
</div>""")
print("ok")
