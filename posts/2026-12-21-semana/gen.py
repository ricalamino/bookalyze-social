import pathlib, re
src=pathlib.Path('/home/claude/bookalyze-social/template/exemplo_lote1.py').read_text()
BASE=re.search(r'BASE = """(.*?)"""',src,re.S).group(1)
D=pathlib.Path('/home/claude/build')
def page(n,theme,tag,body):
    logo="logo_white.png" if theme=="dark" else "logo_color.png"
    (D/f"post{n}.html").write_text(BASE%dict(theme=theme,tag=tag,body=body,logo=logo),encoding="utf-8")
CARD="background:#fff;border-radius:28px;box-shadow:0 8px 30px rgba(42,73,106,.08)"

# 1 Novidade: turnover apertado (Controle de Limpeza). Escala 10h-17h
def pos(h): return (h-10)/7*100
def bar(a,b,bg,fg,t): return f'<div style="position:absolute;left:{pos(a):.2f}%;width:{pos(b)-pos(a):.2f}%;top:0;bottom:0;background:{bg};color:{fg};display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:800">{t}</div>'
def imovel(name,out,inn,chip,col):
    return f'''<div style="background:#fff;border-radius:22px;padding:24px 28px;margin-top:20px">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:30px;font-weight:800;color:var(--navy)">{name}</div>
<span style="background:{col};color:#fff;font-size:20px;font-weight:800;letter-spacing:.06em;padding:8px 16px;border-radius:999px">{chip}</span></div>
<div style="position:relative;height:60px;border-radius:12px;overflow:hidden;background:#E3EAF1;margin-top:18px">{bar(10,out,'#C9D8E6','#4A6178','')}{bar(out,inn,'var(--blue)','#fff',f'{inn-out}h para limpar')}{bar(inn,17,'#C9D8E6','#4A6178','')}</div>
<div style="position:relative;height:30px;margin-top:10px;font-size:22px;font-weight:700;color:#4A6178"><span style="position:absolute;left:{pos(out):.2f}%;transform:translateX(-50%);white-space:nowrap">saída {out}h</span><span style="position:absolute;left:{pos(inn):.2f}%;transform:translateX(-50%);white-space:nowrap">entrada {inn}h</span></div></div>'''
page(1,"dark","NOVIDADE",f"""
<h1 style="font-size:74px">Sai um hóspede,<br>entra outro <em>no mesmo dia.</em></h1>
<div class="stage" style="padding-top:26px">
<div style="font-size:24px;font-weight:700;color:var(--sky);letter-spacing:.1em">CONTROLE DE LIMPEZA · TURNOVERS DE HOJE</div>
{imovel('Studio Centro 204',11,15,'TURNOVER','var(--blue)')}
{imovel('Apto Jardins 12',12,15,'SEM RESPONSÁVEL','var(--coral)')}
<div class="note">Exemplo ilustrativo · imóveis fictícios</div>
<p class="sub" style="margin-top:22px;font-size:32px">A janela de cada limpeza e o que falta resolver,<br>no mesmo quadro.</p>
</div>""")

# 2 Você sabia: Páscoa muda de mês (05/04/2026 -> 28/03/2027)
def ano(y,mes,dia):
    def m(nome,on):
        s="background:var(--blue);color:#fff" if on else "background:#E9EFF5;color:#6B7F93"
        sub=f'<div style="font-size:26px;font-weight:700;margin-top:6px">Páscoa, {dia}</div>' if on else '<div style="font-size:26px;font-weight:500;margin-top:6px">sem Páscoa</div>'
        return f'<div style="flex:1;{s};border-radius:18px;padding:26px 28px"><div style="font-size:38px;font-weight:800">{nome}</div>{sub}</div>'
    return f'<div style="display:flex;align-items:center;gap:20px;margin-top:24px"><div style="width:110px;font-size:40px;font-weight:800;color:var(--navy)">{y}</div>{m("Março",mes==3)}{m("Abril",mes==4)}</div>'
page(2,"light","VOCÊ SABIA?",f"""
<h1>A Páscoa muda de mês.<br><em>Seu comparativo sente.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="{CARD};padding:38px 44px 44px">
<div style="font-size:24px;font-weight:700;color:var(--blue);letter-spacing:.08em">ONDE CAI O FERIADO</div>
{ano(2026,4,'5/4')}{ano(2027,3,'28/3')}
</div>
<p class="sub" style="margin-top:38px;font-size:33px"><b style="color:var(--navy);font-weight:800">Março de 2027 tende a parecer melhor. Abril, pior.</b><br>Para comparar com 2026, some os dois meses ou compare a semana do feriado.</p>
</div>""")

# 3 Institucional: Natal de quem recebe hóspede
def ev(h,t,last=False):
    line='' if last else '<div style="position:absolute;left:11px;top:40px;bottom:-22px;width:3px;background:rgba(156,197,228,.35)"></div>'
    return f'''<div style="position:relative;display:flex;align-items:center;gap:30px;padding:17px 0">{line}
<div style="width:25px;height:25px;border-radius:50%;background:var(--sky);flex-shrink:0;position:relative"></div>
<div style="width:100px;font-size:36px;font-weight:800;color:var(--sky)">{h}</div><div style="font-size:34px;font-weight:700;color:#fff">{t}</div></div>'''
page(3,"dark","25 DE DEZEMBRO",f"""
<h1>Boas festas para quem <em>trabalha no Natal.</em></h1>
<div class="stage" style="padding-top:30px">
<div style="background:rgba(255,255,255,.06);border-radius:28px;padding:32px 44px">
{ev('9h','Mensagem: “qual é a senha do wi-fi?”')}{ev('11h','Check-out')}{ev('12h','Limpeza')}{ev('16h','Check-in')}{ev('21h','Mensagem: “tem saca-rolhas?”',True)}
</div>
<p class="sub" style="margin-top:38px">Aos gestores e às equipes que cuidam da viagem dos outros: feliz Natal.</p>
</div>""")
