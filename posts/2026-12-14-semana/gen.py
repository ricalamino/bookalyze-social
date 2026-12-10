import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build')
def page(n,theme,tag,body):
    logo="logo_white.png" if theme=="dark" else "logo_color.png"
    (D/f"post{n}.html").write_text(BASE%dict(theme=theme,tag=tag,body=body,logo=logo),encoding="utf-8")
CARD="background:#fff;border-radius:28px;box-shadow:0 8px 30px rgba(42,73,106,.08)"

# 1 Institucional: cobrança por portfólio, equipe extra de alta temporada
def person(ini,role,new=False):
    bg="var(--sky)" if new else "rgba(255,255,255,.14)"
    fg="var(--navy)" if new else "#fff"
    ring="border:3px dashed var(--sky);" if new else "border:3px solid transparent;"
    return f'''<div style="width:180px;text-align:center">
<div style="margin:0 auto;width:104px;height:104px;border-radius:50%;background:{bg};color:{fg};{ring}display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:800">{ini}</div>
<div style="margin-top:12px;font-size:23px;font-weight:700;color:{'var(--sky)' if new else '#D5E3EF'}">{role}</div></div>'''
page(1,"dark","INSTITUCIONAL",f"""
<h1>Equipe maior na temporada.<br><em>A conta não muda.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="background:rgba(255,255,255,.06);border-radius:28px;padding:36px 30px 32px">
<div style="font-size:24px;font-weight:700;color:var(--sky);letter-spacing:.1em;margin:0 10px 26px">QUEM ACESSA O PAINEL</div>
<div style="display:flex;justify-content:space-between">{person('CO','Comercial')}{person('FI','Financeiro')}{person('OP','Operacional')}{person('GE','Gestão')}</div>
<div style="display:flex;justify-content:space-between;margin-top:26px">{person('+1','Reforço',True)}{person('+1','Reforço',True)}{person('+1','Reforço',True)}<div style="width:180px"></div></div>
</div>
<div style="align-self:flex-start;margin-top:34px;background:rgba(156,197,228,.16);color:var(--sky);border-radius:999px;padding:14px 28px;font-size:30px;font-weight:800">Cobrança por portfólio, não por usuário.</div>
</div>""")

# 2 Novidade: prestação de contas de dezembro
rows=[("Studio Centro","R$ 9.800","R$ 2.150"),("Apto Jardins","R$ 14.200","R$ 3.040"),("Casa Praia","R$ 21.500","R$ 4.380")]
rh="".join(f'''<div style="display:flex;font-size:29px;padding:18px 0;border-bottom:2px solid #E3EAF1">
<span style="flex:1.3;font-weight:700;color:var(--navy)">{a}</span><span style="flex:1;text-align:right;font-weight:700">{b}</span><span style="flex:1;text-align:right;font-weight:700;color:#6B7F93">{c}</span></div>''' for a,b,c in rows)
page(2,"light","NOVIDADE",f"""
<h1>Dezembro está cheio.<br><em>A prestação de contas não precisa ser.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="{CARD};padding:34px 44px 30px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font-size:24px;font-weight:700;color:var(--blue);letter-spacing:.08em">DEZEMBRO · POR ACOMODAÇÃO</div><div style="font-size:22px;color:#6B7F93">Exemplo ilustrativo</div></div>
<div style="display:flex;font-size:22px;color:#6B7F93;font-weight:700;margin-top:20px;padding-bottom:8px;border-bottom:2px solid #E3EAF1"><span style="flex:1.3">Imóvel</span><span style="flex:1;text-align:right">Receita</span><span style="flex:1;text-align:right">Despesas</span></div>
<div style="color:var(--ink)">{rh}</div>
<div style="margin-top:20px;font-size:25px;color:#4A6178;background:#F3F6F9;border-radius:14px;padding:14px 20px"><b style="color:var(--blue)">Ajuste manual:</b> reposição de enxoval · Casa Praia</div>
</div>
<p class="sub" style="margin-top:34px;font-size:32px">Receita e despesa por mês e por acomodação, puxadas do seu PMS. O que não veio de lá entra como ajuste, com descrição.</p>
</div>""")

# 3 Você sabia: taxa de retorno de hóspedes
page(3,"light","VOCÊ SABIA?",f"""
<h1>Quantos hóspedes<br><em>voltam para você?</em></h1>
<div class="stage" style="padding-top:30px">
<div style="{CARD};padding:36px 44px 30px">
<div style="font-size:24px;font-weight:700;color:var(--blue);letter-spacing:.08em">200 HÓSPEDES NO ANO</div>
<div style="display:flex;height:70px;border-radius:14px;overflow:hidden;margin-top:24px"><div style="width:91%;background:#C9D8E6"></div><div style="width:9%;background:var(--blue)"></div></div>
<div style="display:flex;justify-content:space-between;margin-top:26px">
<div><div style="font-size:60px;font-weight:800;color:#6B7F93">182</div><div style="font-size:26px;font-weight:700;color:#6B7F93">primeira vez</div></div>
<div style="text-align:right"><div style="font-size:60px;font-weight:800;color:var(--blue)">18 · 9%</div><div style="font-size:26px;font-weight:700;color:var(--navy)">voltaram</div></div></div>
<div class="note" style="margin-top:16px">Exemplo ilustrativo</div>
</div>
<p class="sub" style="margin-top:34px;font-size:32px"><b style="color:var(--navy);font-weight:800">Taxa de retorno = hóspedes que voltaram ÷ total.</b><br>Compare com o ano anterior depois da alta temporada: mostra se a estadia está trazendo gente de volta.</p>
</div>""")
print("ok")
