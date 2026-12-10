# Validación estática completa del proyecto (YAML, cfn-lint, referencias, IAM, workflows, scripts, secretos y estructura).
# Requiere: pip install cfn-lint actionlint-py pyyaml. Uso, desde la raíz del repositorio: python scripts/validate-project.py
import re, glob, os, subprocess, json, yaml
from cfnlint.decode import decode
R=[]  # (categoria, prueba, resultado)
def ok(c,p,cond,det=""): R.append((c,p,"OK" if cond else "FALLA",det))
S="Mauricio-Becerra-Ivan-Amaya"
tpls=["network","s3","iam","security","ec2","alb-asg","automation"]
# 1 YAML
for f in glob.glob("templates/*.yml")+["bootstrap/github-oidc.yml"]:
    t,e=decode(f); ok("YAML",f,not e)
for f in glob.glob(".github/workflows/*.yml"):
    try: yaml.safe_load(open(f)); ok("YAML",f,True)
    except Exception as x: ok("YAML",f,False,str(x))
# 2 cfn-lint
r=subprocess.run(["cfn-lint"]+glob.glob("templates/*.yml")+["bootstrap/github-oidc.yml"],capture_output=True,text=True)
ok("CloudFormation","cfn-lint 8 templates",r.returncode==0,r.stdout[:300])
# 3 referencias
r=subprocess.run(["python3","scripts/check-references.py"]+[f"templates/{t}.yml" for t in tpls],capture_output=True,text=True)
ok("Referencias","Imports con Export previo",r.returncode==0)
# 4 parametros/outputs
for t in tpls:
    d,_=decode(f"templates/{t}.yml")
    ok("Outputs",t,len(d.get("Outputs",{}))>=3,f"{len(d['Outputs'])} outputs")
    sin=[k for k,v in d.get("Parameters",{}).items() if "Default" not in v]
    ok("Parámetros",t+" (todos con valor por defecto)",not sin,str(sin))
# 5 tamaños
for t in tpls: ok("Límites",f"{t}.yml < 51200 bytes (deploy sin bucket)",os.path.getsize(f"templates/{t}.yml")<51200,f"{os.path.getsize(f'templates/{t}.yml')} bytes")
# 6 nombres de recursos y límites de longitud
nombres={"ALB":(f"ALB-{S}",32),"Target Group":(f"TG-{S}",32),"Lambda":(f"LT-Updater-{S}",64),"Rol EC2":(f"Role-EC2-{S}",64),
 "Rol Lambda":(f"Role-Lambda-Automation-{S}",64),"Rol GitHub":(f"GitHubActions-Deploy-{S}",64),"Bucket":("mauricio-becerra-0192198",63)}
for k,(n,l) in nombres.items(): ok("Nombres",f"{k}: {n}",len(n)<=l,f"{len(n)}/{l}")
sec=open("templates/security.yml").read()
ok("Nombres","Ningún GroupName empieza por sg-",not re.search(r'GroupName: !Sub "sg-',sec,re.I))
# 7 permisos del rol de GitHub cubren los nombres reales
boot=open("bootstrap/github-oidc.yml").read(); allt="".join(open(f"templates/{t}.yml").read() for t in tpls)
for n in re.findall(r'RoleName: !Sub "([^"]+)"',allt): ok("IAM",f"Rol {n} dentro de role/Role-*-{S}",re.fullmatch(r"Role-.*-\$\{NamingSuffix\}",n) is not None)
for n in re.findall(r'ManagedPolicyName: !Sub "([^"]+)"',allt): ok("IAM",f"Política {n} dentro de policy/Policy-*",n.startswith("Policy-"))
for n in re.findall(r'InstanceProfileName: !Sub "([^"]+)"',allt): ok("IAM",f"Instance Profile {n} dentro del patrón",n.startswith("InstanceProfile-"))
ok("IAM","Política EC2 solo GetObject app/* y PutObject logs/*",set(re.findall(r'Action: (s3:\w+)',open("templates/iam.yml").read()))=={"s3:GetObject","s3:PutObject"})
ok("IAM","Rol de GitHub con Deny sobre sí mismo","NoModificarEsteRol" in boot)
ok("IAM","Confianza OIDC limitada a entornos del repo","environment:${DeployEnvironment}" in boot and "aud: sts.amazonaws.com" in boot)
# 8 workflows coherentes
dep=open(".github/workflows/deploy.yml").read(); des=open(".github/workflows/destroy.yml").read()
sd=re.findall(r'--stack-name "([A-Za-z0-9-]+)-\$SUFFIX"',dep); ok("Workflows","deploy: orden Network→S3→IAM→Security→EC2→ALB-ASG→Automation",sd==["Network","S3","IAM","SecurityGroups","EC2","ALB-ASG","Automation"],str(sd))
sx=re.findall(r'delete-stack.sh "([A-Za-z0-9-]+)-\$SUFFIX"',des); ok("Workflows","destroy: orden inverso exacto",sx==list(reversed(sd)),str(sx))
ok("Workflows","Subida de app.zip antes del stack EC2",dep.index("app/app.zip")<dep.index("Deploy EC2 Stack"))
ok("Workflows","Vaciado del bucket antes de eliminar S3",des.index("s3 rm")<des.index('"S3-$SUFFIX"'))
for w,txt in [("deploy",dep),("destroy",des)]:
    ok("Workflows",f"{w}: solo manual",re.search(r"^on:\n  workflow_dispatch:",txt,re.M) is not None and "push:" not in txt and "schedule:" not in txt)
    ok("Workflows",f"{w}: solo main + entorno protegido","refs/heads/main" in txt and "environment: aws-" in txt)
    ok("Workflows",f"{w}: un solo job",len(yaml.safe_load(txt)["jobs"])==1)
    ok("Workflows",f"{w}: OIDC sin claves","id-token: write" in txt and "aws-access-key-id" not in txt)
for k in re.findall(r'(\w+)=\$',dep):
    pass
params_auto=set(decode("templates/automation.yml")[0]["Parameters"])
usados=set(re.findall(r'"?(\w+Recurrence|AppVersionV2|NamingSuffix)=',dep.split("Deploy Automation Stack")[1]))
ok("Workflows","Parámetros de Automation existen en el template",usados<=params_auto,str(usados-params_auto))
ok("Workflows","CAPABILITY_NAMED_IAM en IAM y Automation",dep.count("CAPABILITY_NAMED_IAM")==2)
r=subprocess.run(["actionlint"]+glob.glob(".github/workflows/*.yml"),capture_output=True,text=True); ok("Workflows","actionlint",r.returncode==0,r.stdout[:200])
# 9 scripts
for f in glob.glob("scripts/*.sh"):
    r=subprocess.run(["bash","-n",f],capture_output=True); ok("Scripts",f"bash -n {f}",r.returncode==0)
    ok("Scripts",f"{f} con finales LF",b"\r\n" not in open(f,"rb").read())
# 10 secretos
pat=re.compile(r"(AKIA[0-9A-Z]{16}|aws_secret_access_key|-----BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{20,})")
hall=[f for f in glob.glob("**/*",recursive=True)+glob.glob(".github/**/*",recursive=True) if os.path.isfile(f) and not f.endswith((".png",".jpg",".zip","validate-project.py")) and pat.search(open(f,errors="ignore").read())]
ok("Seguridad","Sin claves ni tokens en archivos",not hall,str(hall))
# 11 estructura
req=[".github/workflows/deploy.yml",".github/workflows/destroy.yml"]+[f"templates/{t}.yml" for t in tpls]+["app/index.html","app/styles.css","app/script.js","docs/arquitectura.png","docs/explicacion.md","evidence","scripts","README.md",".gitignore"]
falt=[p for p in req if not os.path.exists(p)]; ok("Estructura","Estructura pedida completa",not falt,str(falt))
# salida
for c,p,res,d in R: print(f"{res:5} | {c:14} | {p}" + (f"  [{d}]" if d and res!="OK" or c in("Límites","Nombres") else ""))
print(f"\nTotal: {sum(r[2]=='OK' for r in R)} OK, {sum(r[2]!='OK' for r in R)} FALLA")
