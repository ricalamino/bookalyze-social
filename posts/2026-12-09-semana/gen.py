import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build/posts')
def page(n,theme,tag,body):
    logo="logo_white.png" if theme=="dark" else "logo_color.png"
    (D/f"post{n}.html").write_text(BASE%dict(theme=theme,tag=tag,body=body,logo=logo),encoding="utf-8")
CARD="background:#fff;border-radius:28px;box-shadow:0 8px 30px rgba(42,73,106,.08)"

# Você sabia: antecedência média (Réveillon vendido cedo)
def dot(c): return f'<div style="width:34px;height:34px;border-radius:50%;background:{c};border:6px solid #fff;box-shadow:0 0 0 3px {c};flex-shrink:0"></div>'
def stat(lbl,val,col):
    return f'''<div style="flex:1;background:var(--bg);border-radius:20px;padding:22px 24px">
<div style="font-size:23px;font-weight:700;color:#4A6178">{lbl}</div>
<div style="font-size:44px;font-weight:800;color:{col};margin-top:6px">{val}</div></div>'''
page(1,"light","VOCÊ SABIA?",f"""
<h1>Réveillon esgotado<br><em>em setembro?</em></h1>
<p class="sub">Pode ser sinal de diária barata, não de sucesso.</p>
<div class="stage" style="padding-top:34px">
<div style="{CARD};padding:36px 40px 30px">
<div style="font-size:24px;font-weight:700;color:var(--blue);letter-spacing:.08em;margin-bottom:30px">RESERVA DA NOITE DE 31/12</div>
<div style="display:flex;align-items:center">
{dot('var(--blue)')}
<div style="flex:1;height:8px;background:linear-gradient(90deg,var(--blue),var(--coral));border-radius:4px"></div>
{dot('var(--coral)')}
</div>
<div style="display:flex;justify-content:space-between;margin-top:14px;font-size:27px;font-weight:700;color:var(--navy)">
<div>29/09 · reserva feita</div><div>31/12 · check-in</div></div>
<div style="text-align:center;margin-top:18px;font-size:46px;font-weight:800;color:#B5553C">93 dias de antecedência</div>
<div style="display:flex;gap:20px;margin-top:26px">
{stat('Diária vendida','R$ 620','var(--navy)')}
{stat('Sábado comum','R$ 590','var(--navy)')}
</div>
<div class="note">Exemplo ilustrativo</div>
</div>
</div>""")
print("ok")
