from pathlib import Path
import json,io,contextlib
src=Path('analysis.py').read_text(encoding='utf-8-sig')
cells=[]
for i,(title,code) in enumerate(zip(['# Порядок событий\nСравним наличие этапов со строгой последовательностью и допуском равного времени. Статус читаем на бэке.','## Android минус iOS\nКластерный бутстрэп по клиентам. Выводим число клиентов, разницу сессионных конверсий и границы 95% интервала в п.п.'],src.split('# %%'))):
    cells.append(dict(cell_type='markdown',metadata={},source=title))
    with contextlib.redirect_stdout(io.StringIO()) as buf: exec(code)
    print(buf.getvalue())
    cells.append(dict(cell_type='code',metadata={},source=code.strip(),execution_count=i+1,outputs=[dict(output_type='stream',name='stdout',text=buf.getvalue())]))
cells.append(dict(cell_type='markdown',metadata={},source='Строгий путь сохраняет 174 успеха при обоих правилах времени. Интервал разницы включает ноль. При независимости клиентов нет убедительного преимущества платформы. Это наблюдательное сравнение.'))
Path('analysis.ipynb').write_text(json.dumps(dict(nbformat=4,nbformat_minor=4,metadata=dict(kernelspec=dict(name='python3',display_name='Python 3',language='python')),cells=cells),ensure_ascii=False,indent=1),encoding='utf8')
data=[[*key,*groups[key]] for key in sorted(groups)]
assert [sum(r[i] for r in data) for i in range(5,15)]==[38561,2364,*counts[0],174]
with open('results/bi.csv','w',newline='',encoding='utf8') as f:
    writer=csv.writer(f)
    writer.writerow('month platform src channel segment sessions wins s1 s2 s3 s4 s5 s6 s7 strict_path'.split())
    writer.writerows(data)
Path('report.html').write_text(Path('bi/template.html').read_text(encoding='utf-8-sig').replace('DATASET',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')),encoding='utf8')
# Public dashboard contains only monthly totals.
monthly = collections.defaultdict(lambda: [0] * 10)
for row in data:
    month = row[0]
    monthly[month] = [a+b for a,b in zip(monthly[month], row[5:])]
public_rows = [[m, '', '', '', '', *monthly[m]] for m in sorted(monthly)]
assert len(public_rows) == 9 and min(r[5] for r in public_rows) > 100
template = Path('bi/template.html').read_text(encoding='utf-8-sig')
template = template.replace("names=['Месяц','Платформа','Источник','Канал','Сегмент']", "names=['Месяц']")
Path('dashboard.html').write_text(template.replace('DATASET', json.dumps(public_rows)), encoding='utf8')
