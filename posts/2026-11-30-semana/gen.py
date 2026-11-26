import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build')
def page(n,theme,tag,body):
    logo="logo_white.png" if theme=="dark" else "logo_color.png"
    (D/f"post{n}.html").write_text(BASE%dict(theme=theme,tag=tag,body=body,logo=logo),encoding="utf-8")
CARD="background:#fff;border-radius:28px;box-shadow:0 8px 30px rgba(42,73,106,.08)"

# 1 Novidade: Bookalyze no Claude, perguntas para fechar o ano
def q(t):
    return f'<div style="align-self:flex-end;max-width:820px;background:var(--blue);color:#fff;font-size:32px;line-height:1.32;padding:26px 32px;border-radius:30px 30px 8px 30px">{t}</div>'
page(1,"dark","NOVIDADE",f"""
<h1>Feche o ano<br><em>perguntando.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="font-size:24px;font-weight:700;color:var(--sky);letter-spacing:.1em;margin-bottom:20px">BOOKALYZE NO CLAUDE · PERGUNTAS DE EXEMPLO</div>
<div style="display:flex;flex-direction:column;gap:20px">
{q('Qual imóvel teve o maior RevPAR em 2026?')}
{q('Como foi novembro comparado com novembro do ano passado?')}
{q('Quais imóveis ficaram abaixo da ocupação média no trimestre?')}
</div>
<div style="align-self:flex-start;margin-top:34px;background:rgba(156,197,228,.16);color:var(--sky);border-radius:999px;padding:14px 26px;font-size:27px;font-weight:700">Somente leitura: o Claude consulta, não altera nada.</div>
</div>""")

# 2 Você sabia: concentração de receita em um canal
segs=[("OTA principal",72,"var(--coral)"),("Segunda OTA",18,"var(--blue)"),("Reserva direta",10,"var(--sky)")]
bar="".join(f'<div style="width:{p}%;background:{c};height:100%"></div>' for _,p,c in segs)
leg="".join(f'''<div style="display:flex;align-items:center;gap:18px;margin-top:16px">
<div style="width:28px;height:28px;border-radius:7px;background:{c}"></div>
<div style="flex:1;font-size:30px;font-weight:700;color:var(--navy)">{n}</div>
<div style="font-size:34px;font-weight:800;color:{'#B5553C' if p>50 else 'var(--navy)'}">{p}%</div></div>''' for n,p,c in segs)
page(2,"light","VOCÊ SABIA?",f"""
<h1>72% da receita<br><em>vem de um canal só.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="{CARD};padding:36px 40px 30px">
<div style="font-size:24px;font-weight:700;color:var(--blue);letter-spacing:.08em;margin-bottom:22px">RECEITA DO ANO POR CANAL</div>
<div style="display:flex;height:64px;border-radius:14px;overflow:hidden">{bar}</div>
<div style="margin-top:14px">{leg}</div>
<div class="note" style="margin-top:16px">Exemplo ilustrativo</div>
</div>
<p class="sub" style="margin-top:34px;font-size:32px"><b style="color:var(--navy);font-weight:800">Mudou a regra do canal, mudou o seu mês.</b><br>Taxa, algoritmo ou anúncio pausado afetam a maior parte da receita de uma vez.</p>
</div>""")

# 3 Institucional: 2027 começa com 2026 em números
def item(n,q,a):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;background:rgba(255,255,255,.07);border-radius:28px;padding:28px 32px;margin-bottom:20px">
<div style="flex-shrink:0;width:62px;height:62px;border-radius:50%;background:var(--sky);color:var(--navy);font-size:32px;font-weight:800;display:flex;align-items:center;justify-content:center">{n}</div>
<div><div style="font-size:36px;font-weight:800;color:#fff;line-height:1.18">{q}</div>
<div style="display:inline-block;margin-top:14px;background:rgba(156,197,228,.16);color:var(--sky);border-radius:999px;padding:9px 20px;font-size:25px;font-weight:700">{a}</div></div></div>'''
page(3,"dark","INSTITUCIONAL",f"""
<h1>2027 começa<br><em>com 2026 em números.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="font-size:24px;font-weight:700;color:var(--sky);letter-spacing:.1em;margin-bottom:18px">ANTES DE PLANEJAR O ANO</div>
{item(1,'Cada mês contra o mesmo mês do ano anterior','Comparativo YoY')}
{item(2,'Os imóveis que puxaram e os que seguraram o portfólio','Ranking por performance')}
{item(3,'Os meses fortes e fracos, imóvel por imóvel','RevPAR, ocupação e diária média')}
</div>""")
print("ok")
