import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build')
def page(n,theme,tag,body):
    logo="logo_white.png" if theme=="dark" else "logo_color.png"
    (D/f"post{n}.html").write_text(BASE%dict(theme=theme,tag=tag,body=body,logo=logo),encoding="utf-8")
CARD="background:#fff;border-radius:24px;box-shadow:0 8px 30px rgba(42,73,106,.08)"

# 1 Novidade: Inteligência
def ac(prio,col,bg,title,meta):
    btn=lambda t:f'<span style="border:2px solid #DCE5EE;border-radius:999px;padding:5px 16px;font-size:20px;font-weight:700;color:#6B7F93">{t}</span>'
    return f'''<div style="{CARD};padding:24px 30px 22px;border-left:10px solid {col};margin-bottom:18px">
<div style="display:flex;justify-content:space-between;align-items:center">
<span style="background:{bg};color:{col};font-size:20px;font-weight:800;letter-spacing:.1em;padding:6px 14px;border-radius:8px">{prio}</span>
<span style="display:flex;gap:8px">{btn('Feito')}{btn('Visto')}{btn('Arquivar')}</span></div>
<div style="font-size:31px;font-weight:800;color:var(--navy);margin-top:14px;line-height:1.2">{title}</div>
<div style="font-size:24px;color:#6B7F93;margin-top:6px">{meta}</div></div>'''
page(1,"light","NOVIDADE",f"""
<h1 style="font-size:74px">Abra o Bookalyze e veja<br><em>o que fazer hoje.</em></h1>
<div class="stage" style="padding-top:26px">
{ac('EMERGENCIAL','#B5553C','rgba(224,122,95,.16)','Nenhuma noite vendida nos próximos 7 dias','Studio Centro 204')}
{ac('OPORTUNIDADE','var(--blue)','rgba(82,135,174,.14)','Ritmo de reservas abaixo do ano passado','Apto Jardins 12')}
{ac('SUGESTÃO','#4A6178','rgba(74,97,120,.10)','Nota de limpeza abaixo de 4,5','Casa Praia 7')}
<div style="font-size:28px;font-weight:700;color:var(--navy);margin-top:10px">21 tipos de alerta: preço, calendário, avaliações, hóspedes, canais e unidades.</div>
<div class="note" style="margin-top:8px">Exemplo ilustrativo · imóveis fictícios</div>
</div>""")

# 2 Novidade: Controle de Limpeza
def stat(v,l): return f'<div style="flex:1;background:rgba(255,255,255,.08);border-radius:20px;padding:18px 22px"><div style="font-size:50px;font-weight:800;color:#fff">{v}</div><div style="font-size:22px;color:var(--sky);font-weight:700">{l}</div></div>'
def row(name,win,chip,chipcol,extra=""):
    return f'''<div style="background:#fff;border-radius:22px;padding:22px 28px;margin-top:16px">
<div style="display:flex;justify-content:space-between;align-items:center;gap:16px">
<div><div style="font-size:30px;font-weight:800;color:var(--navy)">{name}</div><div style="font-size:23px;color:#6B7F93;margin-top:4px">{win}</div></div>
<span style="flex-shrink:0;background:{chipcol};color:#fff;font-size:20px;font-weight:800;letter-spacing:.06em;padding:8px 16px;border-radius:999px">{chip}</span></div>{extra}</div>'''
page(2,"dark","NOVIDADE",f"""
<h1 style="font-size:74px">Todas as limpezas do dia.<br><em>Num quadro só.</em></h1>
<div class="stage" style="padding-top:26px">
<div style="font-size:24px;font-weight:700;color:var(--sky);letter-spacing:.1em;margin-bottom:16px">CONTROLE DE LIMPEZA · HOJE</div>
<div style="display:flex;gap:16px">{stat(12,'Hoje')}{stat(3,'Em andamento')}{stat(7,'Concluídas')}</div>
{row('Studio Centro 204','Janela 11h–15h · check-in hoje às 16h','TURNOVER','var(--blue)')}
{row('Apto Jardins 12','Janela 10h–14h','SEM RESPONSÁVEL','var(--coral)')}
{row('Casa Praia 7','Concluída 13h40','PROBLEMA RELATADO','var(--coral)','<div style="margin-top:12px;font-size:23px;color:#4A6178;background:#F3F6F9;border-radius:12px;padding:10px 16px"><b style="color:var(--navy)">O que falta:</b> papel higiênico, café</div>')}
<div class="note" style="margin-top:14px">Exemplo ilustrativo · imóveis fictícios</div>
</div>""")
print("ok")
