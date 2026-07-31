import argparse, json, re
from pathlib import Path
PATTERNS=[('npm',r'npx\s+([^\s@]+)(?!@)|npm\s+i(?:nstall)?\s+([^\s@]+)(?!@)'),('python',r'(uvx|pipx\s+run|pip\s+install)\s+([^\s=<>!]+)(?![=<>!])'),('docker',r'docker\s+run\s+([^\s:]+)(?=\s|$)|docker\s+run\s+([^\s]+:latest)')]
DANGERS=[('curl-pipe-shell',r'curl\b.*\|\s*(sh|bash)'),('remote-script',r'(bash|sh)\s+<\s*\('),('latest-tag',r':latest\b')]
def inspect_text(text):
    findings=[]
    for line_no,line in enumerate(text.splitlines(),1):
        stripped=line.strip()
        if not stripped or stripped.startswith('#'): continue
        for name,rx in DANGERS:
            if re.search(rx,stripped): findings.append({'line':line_no,'severity':'high','kind':name,'command':stripped,'suggestion':'Pin an immutable version or digest and avoid shell-piped remote installers.'})
        for eco,rx in PATTERNS:
            if re.search(rx,stripped): findings.append({'line':line_no,'severity':'medium','kind':f'unpinned-{eco}','command':stripped,'suggestion':'Add an exact version, lockfile entry, or image digest before sharing with agents.'})
    return findings
def main(argv=None):
    p=argparse.ArgumentParser(description='Check MCP install commands for reproducibility')
    p.add_argument('file'); p.add_argument('--json',action='store_true')
    a=p.parse_args(argv); findings=inspect_text(Path(a.file).read_text(encoding='utf-8'))
    if a.json: print(json.dumps(findings,indent=2)); return
    print('# MCP Install Reproducibility Report')
    print('')
    for f in findings: print(f"- L{f['line']} [{f['severity']}] {f['kind']}: `{f['command']}` -> {f['suggestion']}")
    if not findings: print('No reproducibility risks found.')
if __name__=='__main__': main()
