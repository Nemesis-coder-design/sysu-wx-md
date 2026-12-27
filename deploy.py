"""Publish this folder as a NEW public GitHub Pages repository."""
import os, subprocess, shutil, tempfile
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def run(*args):
    return subprocess.check_output(args, text=True).strip()
if not all(shutil.which(t) for t in ['git','gh']):
    raise SystemExit('请先安装 Git 和 GitHub CLI (gh)。')
if subprocess.call(['gh','auth','status'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL):
    run('gh','auth','login','--web','--git-protocol','https')
owner=run('gh','api','user','--jq','.login')
repo=owner+'/sysu-wx-md'
print('将新建公开仓库',repo,'并启用 GitHub Pages。')
if input('确认发布请输入 y > ').strip().lower()!='y':
    raise SystemExit()
with tempfile.TemporaryDirectory() as tmp:
    for f in ['index.html','README.md','campus.svg','.nojekyll','deploy.py']:
        shutil.copy(f,tmp)
    os.chdir(tmp)
    run('git','init','-b','main')
    run('git','add','.')
    run('git','-c','user.name=SYSU MD','-c','user.email=editor@example.invalid','commit','-m','Build a standalone Markdown editor for WeChat')
    run('gh','repo','create',repo,'--public','--source=.','--remote=origin','--push')
print('https://github.com/'+repo)
try:
    run('gh','api','-X','POST','repos/'+repo+'/pages','-f','source[branch]=main','-f','source[path]=/')
except subprocess.CalledProcessError:
    raise SystemExit('请在 https://github.com/'+repo+'/settings/pages 选择 main 和 /(root) 并保存。')
print('已请求部署，构建完成后访问 https://'+owner.lower()+'.github.io/sysu-wx-md/')
