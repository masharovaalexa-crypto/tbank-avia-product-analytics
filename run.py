from pathlib import Path
import subprocess
def read(p): return Path(p).read_text(encoding='utf-8-sig')
for p in sorted(Path('sql').glob('[0-9]*.sql')):
    q=read(p).replace('/*SESSION*/',read('sql/session.sql'))
    data=subprocess.check_output(['docker','exec','-i','clickhouse','clickhouse-client','--format','CSVWithNames'],input=q.encode())
    Path('results',p.stem+'.csv').write_bytes(data)
    print(p,len(data))
