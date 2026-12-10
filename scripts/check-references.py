# Uso: python scripts/check-references.py templates/network.yml templates/s3.yml ... (en orden de despliegue)
"""Verifica que cada Fn::ImportValue tenga un Export en un stack anterior del orden de despliegue."""
import sys, re
from cfnlint.decode import decode
orden = sys.argv[1:]
exports = {}
ok = True
for f in orden:
    tpl, err = decode(f)
    if err: print(f, err); sys.exit(1)
    texto = open(f).read()
    usados = set(re.findall(r'\$\{NamingSuffix\}-([A-Za-z0-9]+)"\s*\}', texto)) - set(
        re.findall(r'Export: \{ Name: !Sub "\$\{NamingSuffix\}-([A-Za-z0-9]+)" \}', texto))
    faltan = [u for u in usados if u not in exports]
    print(f"{f}: importa {sorted(usados) or '-'}", "-> FALTA: "+str(faltan) if faltan else "-> OK")
    ok &= not faltan
    for name in re.findall(r'Export: \{ Name: !Sub "\$\{NamingSuffix\}-([A-Za-z0-9]+)" \}', texto):
        exports[name] = f
print("Exports disponibles:", len(exports)); sys.exit(0 if ok else 1)
