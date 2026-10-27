"""Validate the catalog and render the English and Chinese homepages."""
from pathlib import Path
import argparse
import json
import re

ROOT=Path(__file__).resolve().parents[1]
CATEGORIES={
 'research_systems':('Autonomous Research Systems','自主科研系统','Systems that propose research questions or hypotheses, organize experiments, and use evidence to guide further research.','提出研究问题或假设、组织实验，并根据证据推进研究的系统。'),
 'self_improvement':('Self-Improvement & RSI','自进化与递归自改进','Methods and systems that optimize skills, harnesses, code, model weights, or the mechanisms that produce improvements.','优化 skills、harness、代码、模型权重或负责产生改进的机制的方法与系统。'),
 'research_components':('Research Components','科研组件','Tools for individual research stages, including ideation, retrieval, experimentation, verification, and writing.','服务于创意、检索、实验、验证和写作等具体科研环节的工具。'),
 'infrastructure':('Infrastructure & Frameworks','运行与训练基础设施','Agent runtimes, workflow orchestration, harness extensions, and training infrastructure.','Agent 运行框架、工作流编排、harness 扩展和训练基础设施。'),
 'benchmarks':('Benchmarks & Environments','基准与环境','Tasks, evaluators, reproducible environments, evaluation harnesses, and research execution records.','任务、评分、可复现环境、评测 harness 和科研执行记录。'),
 'applications':('Domain Applications','领域应用','Applications whose primary output serves a specific business or scientific domain.','以具体业务或学科任务为主要交付的应用。'),
}

def validate(projects,lists):
 names=set();urls=set()
 for r in projects:
  assert r['category'] in CATEGORIES,r['repository']
  assert re.fullmatch(r'[\w.-]+/[\w.-]+',r['repository']),r['repository']
  assert r['url']=='https://github.com/'+r['repository'],r['url']
  assert r['repository'].lower() not in names,'Duplicate repository'
  assert r['url'].lower() not in urls,'Duplicate URL'
  names.add(r['repository'].lower());urls.add(r['url'].lower())
  assert r['description']['en'].strip() and r['description']['zh'].strip()
  assert r['code_license'] not in ['Not verified','Other; inspect LICENSE'],r['repository']
  assert r['release_status'] in ['open-source','restricted-source','evaluation-only','code-pending']
  assert re.fullmatch(r'\d{4}-\d{2}-\d{2}',r['verified_at'])
  assert not any(k in r for k in ['local_path','local_head','evidence']),'Local metadata in public catalog'
  encoded=json.dumps(r)
  assert not re.search(r"/(?:Users|home)/[^/'\"\s]+/",encoded),'Local path in catalog'
 for s in lists:
  assert s['url']=='https://github.com/'+s['repository']
 assert len(lists)==len({s['repository'].lower() for s in lists})

def render(projects,lists,lang):
 zh=lang=='zh';label=lambda c:CATEGORIES[c][1 if zh else 0]
 subtitle=('精选自主科研系统、自进化方法、科研组件与评测环境，关注研究闭环和持续改进机制。' if zh else 'A curated collection of autonomous research systems, self-improvement methods, research components, and evaluation environments.')
 other='[English](README.md)' if zh else '[简体中文](README.zh-CN.md)'
 lines=['# Awesome RSI & AutoResearch','',subtitle,'',other+' · [CC0 1.0](LICENSE)','',
        ('按项目角色浏览，结合改进对象、科研阶段和领域标签比较机制。' if zh else 'Browse by project role and compare mechanisms through improvement targets, research stages, and domains.'),'',
        ('## 目录' if zh else '## Contents'),'']
 for c in CATEGORIES:lines.append(f'- [{label(c)}](#{c.replace("_","-")})')
 lines += [('- [相关 Awesome 清单](#related-lists)' if zh else '- [Related Awesome Lists](#related-lists)'),('- [分类与术语](docs/taxonomy.zh-CN.md)' if zh else '- [Scope & Taxonomy](docs/taxonomy.md)'),('- [参与贡献](CONTRIBUTING.zh-CN.md)' if zh else '- [Contributing](CONTRIBUTING.md)'),'',('## 如何阅读' if zh else '## How to Read This List'),'',
          ('**AutoResearch** 指科研工作自动化；**持续自改进** 指系统改变保留到下一轮；**严格 RSI** 则要求负责产生改进的机制本身也被改进。一个项目可以同时具备这些能力。' if zh else '**AutoResearch** automates research work. **Persistent self-improvement** carries system changes into later rounds. **Recursive self-improvement** additionally improves the mechanism that produces improvements. These capabilities can overlap.'),'',
          (f'目录包含 {len(projects)} 个项目。描述与许可证根据上游文档核查，条目核查日期见数据文件；收录不代表完成了安装或论文复现。`受限源码` 条目有非商业许可，模型和数据的条款需分别查看上游说明。' if zh else f'The catalog contains {len(projects)} projects. Descriptions and code licenses were reviewed against upstream documentation; review dates are recorded per entry. Inclusion does not imply an installation or reproduction result. Entries marked `Restricted source` have noncommercial terms. Model and dataset terms are documented separately upstream.'),'']
 for c in CATEGORIES:
  lines += [f'<a id="{c.replace("_","-")}"></a>','',f'## {label(c)}','',CATEGORIES[c][3 if zh else 2],'',
            ('| 项目 | 机制 | 标签 | 代码许可 |' if zh else '| Project | Mechanism | Tags | Code license |'),'| --- | --- | --- | --- |']
  for r in projects:
   if r['category']!=c:continue
   desc=r['description'][lang]
   if r.get('release_notes'):desc+=' '+r['release_notes'][lang]
   tags=r['improvement_targets'] or r['domains'];tags=tags[:3]
   if r['research_stages'] and r['category']=='research_components':tags=r['research_stages'][:2]
   license=r['code_license']
   if r['release_status']=='restricted-source':license+=' · '+('受限源码' if zh else 'Restricted source')
   lines.append(f"| **[{r['name']}]({r['url']})** | {desc} | {' · '.join('`'+t+'`' for t in tags)} | {license} |")
  lines.append('')
 lines += ['<a id="related-lists"></a>','',('## 相关 Awesome 清单' if zh else '## Related Awesome Lists'),'']
 for s in lists:lines.append(f"- [{s['repository']}]({s['url']}) — {s['description'][lang]}")
 lines += ['',('## 维护目录' if zh else '## Maintaining the Catalog'),' ',
           ('项目条目统一维护在 [data/repositories.json](data/repositories.json)，相关清单位于 [data/related-lists.json](data/related-lists.json)。两种语言首页由同一数据生成。' if zh else 'Project entries live in [data/repositories.json](data/repositories.json); related lists live in [data/related-lists.json](data/related-lists.json). Both homepages are generated from the same data.'),'',
           '```bash','python3 scripts/build.py','python3 scripts/build.py --check','```','',
           ('## 许可' if zh else '## License'),' ',
           ('本合集的原创文字与目录数据采用 [CC0 1.0](LICENSE)。链接项目、模型和数据保留各自的许可证。' if zh else 'Original catalog text and data are dedicated to the public domain under [CC0 1.0](LICENSE). Linked projects, models, and datasets retain their own licenses.'),'']
 return '\n'.join(lines).replace('\n \n','\n\n')

def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
 projects=json.loads((ROOT/'data/repositories.json').read_text());lists=json.loads((ROOT/'data/related-lists.json').read_text())
 validate(projects,lists)
 for lang,name in [('en','README.md'),('zh','README.zh-CN.md')]:
  txt=render(projects,lists,lang);path=ROOT/name
  if args.check:
   if not path.exists() or path.read_text()!=txt:raise SystemExit(f'{name} is stale; run python3 scripts/build.py')
  else:path.write_text(txt)
 print(f'Validated {len(projects)} projects and {len(lists)} related lists; '+('homepages are up to date.' if args.check else 'rendered both homepages.'))

if __name__=='__main__':main()
