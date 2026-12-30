import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build')
CARD="background:#fff;border-radius:24px;box-shadow:0 8px 30px rgba(42,73,106,.08)"
def chip(n,v): return f'<div style="flex:1;{CARD};padding:16px 20px;text-align:center"><div style="font-size:24px;font-weight:700;color:#6B7F93">{n}</div><div style="font-size:32px;font-weight:800;color:var(--navy)">{v}</div></div>'
arrow='<div style="text-align:center;color:var(--blue);font-size:34px;line-height:1;margin:10px 0">↓</div>'
def row(t,v,st,hl=False):
    c="var(--coral)" if hl else "var(--blue)"
    return f'''<div style="display:flex;align-items:center;gap:18px;padding:13px 0;border-bottom:2px solid #E3EAF1">
<div style="flex:1;font-size:28px;font-weight:700;color:var(--ink)">{t}</div>
<div style="font-size:28px;font-weight:800;color:var(--navy);white-space:nowrap">{v}</div>
<span style="width:150px;text-align:center;background:{c};color:#fff;font-size:18px;font-weight:800;letter-spacing:.06em;padding:7px 0;border-radius:999px">{st}</span></div>'''
body=f"""
<h1 style="font-size:70px">Cada real da reserva, <em>com destino e status.</em></h1>
<div class="stage" style="padding-top:24px;padding-bottom:180px">
<div style="display:flex;gap:16px">{chip('Airbnb','R$ 3.200')}{chip('Booking','R$ 1.800')}{chip('Site próprio','R$ 1.000')}</div>
{arrow}
<div style="background:var(--navy);color:#fff;border-radius:24px;padding:24px 34px;display:flex;justify-content:space-between;align-items:center">
<div><div style="font-size:22px;font-weight:700;color:var(--sky);letter-spacing:.08em">PRESTAÇÃO DE CONTAS · APTO 101</div><div style="font-size:26px;margin-top:6px;color:#D5E3EF">Reservas R$ 6.000 · saídas R$ 2.850</div></div>
<div style="text-align:right"><div style="font-size:20px;font-weight:700;color:var(--sky)">SALDO DO PROPRIETÁRIO</div><div style="font-size:44px;font-weight:800">R$ 3.150</div></div></div>
{arrow}
<div style="{CARD};padding:14px 34px 18px">
{row('Comissão da gestão','R$ 1.200','PAGO')}{row('Governança','R$ 480','PAGO')}{row('Repasse ao Apto 202','R$ 850','PAGO')}{row('Manutenção','R$ 230','PAGO')}{row('Insumos · fornecedor','R$ 90','A PAGAR',True)}
<div class="note" style="margin-top:12px">Exemplo ilustrativo · dados simulados</div></div>
</div>"""
(D/"post1.html").write_text(BASE%dict(theme="light",tag="PRESTAÇÃO DE CONTAS",body=body,logo="logo_color.png"),encoding="utf-8")
