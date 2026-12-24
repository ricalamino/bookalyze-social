import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build')
def page(n,theme,tag,body):
    logo="logo_white.png" if theme=="dark" else "logo_color.png"
    (D/f"post{n}.html").write_text(BASE%dict(theme=theme,tag=tag,body=body,logo=logo),encoding="utf-8")
CARD="background:#fff;border-radius:28px;box-shadow:0 8px 30px rgba(42,73,106,.08)"

# 1 Novidade: Controle de Limpeza, "O que falta" como lista de compras
def item(t,q):
    return f'''<div style="display:flex;align-items:center;gap:18px;padding:12px 0;border-bottom:2px solid #E3EAF1">
<div style="width:30px;height:30px;border-radius:8px;border:3px solid var(--blue);flex-shrink:0"></div>
<div style="flex:1;font-size:30px;font-weight:700;color:var(--ink)">{t}</div>
<div style="font-size:24px;font-weight:700;color:#6B7F93;white-space:nowrap">{q}</div></div>'''
def imovel(name,items):
    return f'''<div style="font-size:24px;font-weight:800;color:var(--blue);letter-spacing:.06em;margin-top:22px">{name}</div>{"".join(item(a,b) for a,b in items)}'''
page(1,"dark","NOVIDADE",f"""
<h1 style="font-size:76px">O que falta repor <em>vira lista de compras.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="{CARD};padding:34px 44px 30px">
<div style="font-size:24px;font-weight:700;color:var(--navy);letter-spacing:.1em">CONTROLE DE LIMPEZA · O QUE FALTA</div>
{imovel('STUDIO CENTRO 204',[('Papel higiênico','6 rolos'),('Cápsulas de café','10 un.')])}
{imovel('APTO JARDINS 12',[('Sabonete','2 un.'),('Saco de lixo','1 pacote')])}
<div class="note" style="color:#4A6178;opacity:.8">Exemplo ilustrativo · imóveis fictícios</div>
</div>
<p class="sub" style="margin-top:32px;font-size:33px">Na semana mais corrida do ano, a reposição sai do grupo de mensagens e fica junto da limpeza de cada imóvel.</p>
</div>""")

# 2 Você sabia: estadia que atravessa a virada do ano
def night(d,m,col,txt):
    return f'<div style="flex:1;background:{col};color:{txt};border-radius:14px;padding:16px 0;text-align:center"><div style="font-size:34px;font-weight:800">{d}</div><div style="font-size:20px;font-weight:700;opacity:.85">{m}</div></div>'
dec="".join(night(d,'DEZ','var(--blue)','#fff') for d in (28,29,30,31))
jan="".join(night(d,'JAN','var(--navy)','#fff') for d in (1,2))
page(2,"light","VOCÊ SABIA?",f"""
<h1>Uma reserva, <em>dois anos.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="{CARD};padding:38px 44px 36px">
<div style="font-size:24px;font-weight:700;color:var(--blue);letter-spacing:.08em">CHECK-IN 28/12 · CHECK-OUT 03/01 · 6 NOITES</div>
<div style="display:flex;gap:12px;margin-top:28px">{dec}{jan}</div>
<div style="display:flex;gap:24px;margin-top:30px">
<div style="flex:4;border-top:4px solid var(--blue);padding-top:16px"><div style="font-size:24px;color:#6B7F93;font-weight:700">4 noites em 2026</div><div style="font-size:48px;font-weight:800;color:var(--blue)">R$ 4.000</div></div>
<div style="flex:2;border-top:4px solid var(--navy);padding-top:16px"><div style="font-size:24px;color:#6B7F93;font-weight:700">2 em 2027</div><div style="font-size:48px;font-weight:800;color:var(--navy)">R$ 2.000</div></div>
</div>
<div class="note">Exemplo ilustrativo · reserva de R$ 6.000, diária igual para simplificar</div>
</div>
<p class="sub" style="margin-top:36px;font-size:33px"><b style="color:var(--navy);font-weight:800">Conte a receita pela noite, não pelo dia do check-in.</b><br>Senão dezembro fica inflado e janeiro começa parecendo fraco.</p>
</div>""")

# 3 Institucional: 1º de janeiro, sem esperar o mês fechar
cells=""
for d in range(1,32):
    if d==1: s="background:var(--sky);color:var(--navy)"
    elif d==31: s="background:transparent;color:#fff;border:3px dashed rgba(156,197,228,.7)"
    else: s="background:rgba(255,255,255,.08);color:#D5E3EF"
    cells+=f'<div style="{s};border-radius:12px;height:62px;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800">{d}</div>'
# janeiro de 2027 começa numa sexta: 4 vazios (seg..qui) em semana começando na segunda
lead="".join('<div></div>' for _ in range(4))
heads="".join(f'<div style="text-align:center;font-size:20px;font-weight:700;color:var(--sky);opacity:.8">{h}</div>' for h in "SEG TER QUA QUI SEX SÁB DOM".split())
page(3,"dark","1º DE JANEIRO",f"""
<h1>Feliz 2027. <em>Sem esperar janeiro fechar.</em></h1>
<div class="stage" style="padding-top:28px">
<div style="background:rgba(255,255,255,.06);border-radius:28px;padding:30px 40px 28px">
<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:10px">{heads}{lead}{cells}</div>
<div style="display:flex;justify-content:space-between;margin-top:20px;font-size:24px;font-weight:700"><span style="color:var(--sky)">● hoje: painel atualizado</span><span style="color:#D5E3EF">◌ 31: fechamento do mês</span></div>
</div>
<p class="sub" style="margin-top:32px;font-size:33px">RevPAR, ocupação e diária média por imóvel com o mês em andamento. Sem planilha para montar em fevereiro.</p>
</div>""")
print("ok")
