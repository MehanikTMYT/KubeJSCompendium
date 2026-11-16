from pathlib import Path
import zipfile, json, tomllib, hashlib, subprocess
inputs=json.loads(Path('inputs.json').read_text())
p=Path('build/libs/kubejs-compendium-0.1.0-26.1.2-neoforge.jar')
with zipfile.ZipFile(p) as z:
 names=z.namelist(); files=[n for n in names if not n.endswith('/')]
 assert len(names)==len(set(names)), 'duplicate zip entries'
 assert [n for n in names if n.endswith('mods.toml')]==['META-INF/neoforge.mods.toml']
 assert not any(n.endswith(('.jar','.kt','.java')) or any(s in n.lower() for s in ['kubejsadditions','mezz/jei/','me/shedaniel/','kotlin/']) for n in files)
 metadata=z.read('META-INF/neoforge.mods.toml').decode(); meta=tomllib.loads(metadata)
 assert [m['modId'] for m in meta['mods']]==['kubejs_compendium','kubejs_mekanism','lootjs','morejs']
 expected_ranges={'neoforge':'[26.1.2.126,26.1.3)','minecraft':'[26.1.2,26.1.3)'}
 source_meta=tomllib.loads(Path('src/main/resources/META-INF/neoforge.mods.toml').read_text())
 for checked_meta in (source_meta,meta):
  for owner in [m['modId'] for m in checked_meta['mods']]:
   deps=checked_meta['dependencies'][owner]
   for target,expected in expected_ranges.items():
    matching=[d for d in deps if d['modId']==target]
    assert len(matching)==1, (owner,target,'expected exactly one dependency')
   for dep in deps:
    if dep['modId'] in expected_ranges:
     assert dep['versionRange']==expected_ranges[dep['modId']], (owner,dep)
 for id in ['kubejs_mekanism','lootjs','morejs']:
  dep=next(d for d in meta['dependencies'][id] if d['modId']=='kubejs')
  assert dep['type']=='required' and dep['versionRange']=='[26.1.2-8.0.7,)'
 assert next(d for d in meta['dependencies']['kubejs_mekanism'] if d['modId']=='mekanism')['versionRange']=='[10.8.0,)'
 assert {m['config'] for m in meta['mixins']}=={'lootjs.mixins.json','morejs.mixins.json'}
 for m in meta['mixins']:
  conf=json.loads(z.read(m['config']))
  for c in conf.get('mixins',[])+conf.get('client',[])+conf.get('server',[]):
   assert (conf['package']+'.'+c).replace('.','/')+'.class' in names
 assert {a['file'] for a in meta['accessTransformers']}=={'META-INF/lootjs_at.cfg','META-INF/morejs_at.cfg'}
 classes=0; resources=0; expected_reg={}; entries=[]
 for m in inputs:
  source=Path(m['path']); assert hashlib.sha256(source.read_bytes()).hexdigest()==m['sha256']
  with zipfile.ZipFile(source) as src:
   for n in src.namelist():
    if n.endswith('/'): continue
    if n in ['kubejs.plugins.txt','kubejs.classfilter.txt'] or n.startswith('META-INF/services/'):
     expected_reg.setdefault(n,[]).extend(src.read(n).decode().splitlines());continue
    if n in ['META-INF/neoforge.mods.toml','META-INF/mods.toml','META-INF/MANIFEST.MF','pack.mcmeta','architectury.common.json']: continue
    target={'META-INF/accesstransformer.cfg':f"META-INF/{m['id']}_at.cfg",'LICENSE':f"LICENSE-{m['id']}",'logo.png':f"{m['id']}_logo.png",'icon.png':f"{m['id']}_logo.png"}.get(n,n)
    assert z.read(target)==src.read(n),target
    if n.endswith('.class'):
     classes+=1
     if b'Lnet/neoforged/fml/common/Mod;' in src.read(n): entries.append((m['id'],n))
    else: resources+=1
  assert z.read('LICENSE-'+m['id'])==Path('../'+{'kubejs_mekanism':'KubeJSMekanism','lootjs':'LootJS-ref','morejs':'MoreJS'}[m['id']]+'/LICENSE').read_bytes()
 for n,lines in expected_reg.items(): assert z.read(n).decode().splitlines()==list(dict.fromkeys(lines)),n
 assert len(entries)==3
 for id,n in entries:
  output=subprocess.check_output(['javap','-v','-classpath',str(p),n[:-6].replace('/','.')],text=True)
  assert 'net.neoforged.fml.common.Mod(' in output and 'value="'+id+'"' in output
 print('PASS: source and jar: 4 NeoForge [26.1.2.126,26.1.3) and 4 Minecraft [26.1.2,26.1.3) ranges')
 print('PASS: exactly 3 bundled addons + aggregate; 1 mods.toml; 2 mixin configs; 2 ATs')
 print(f'PASS: {classes} original classes and {resources} original resources preserved byte-for-byte (with root renames)')
 print('PASS: all mixin classes, plugin registrations, licenses, dependency ranges, @Mod annotations')
 print('PASS: no nested/source jars, Java sources, Kotlin, JEI/REI packages or KubeJSAdditions')
 for id,n in entries: print(f'ENTRYPOINT {id} -> {n}')
 print('PLUGINS:\n'+z.read('kubejs.plugins.txt').decode().strip())
 listing=subprocess.check_output(['unzip','-l',str(p)],text=True)
 Path('jar-listing.txt').write_text(listing)
 short='\n'.join(line for line in listing.splitlines() if any(s in line for s in ['mods.toml','.mixins.json','_at.cfg','LICENSE','logo','kubejs.plugins.txt','KubeJSMekanism.class','/LootJS.class','/MoreJS.class']))
 print(short)
 tail='\n'.join(Path('build.log').read_text().splitlines()[-20:])
 report=['# KubeJS Compendium','',f'Jar: `{p.resolve()}`',f'SHA256: `{hashlib.sha256(p.read_bytes()).hexdigest()}`','', 'Build only; no games/runServer/runClient/smoke, commits or pushes. Existing trees read-only.','', '## Inputs']
 for m in inputs: report.extend([f"- `{m['path']}`",f"  - mtime UTC: {m['mtime']}; SHA256: `{m['sha256']}`"])
 report.extend(['','## Metadata (complete final TOML)','```toml',metadata,'```','','## Entrypoints (javap verified in source and final jars)'])
 report.extend(f'- `{id}` → `{n[:-6].replace(chr(47),chr(46))}` → `{n}`' for id,n in entries)
 report.extend(['','Aggregate has no invented entrypoint; original @Mod classes remain, as in the EMI jarModules pattern.','', '## Registrations','```',z.read('kubejs.plugins.txt').decode().strip(),'```','All source Java service registrations: absent. Merge task also supports META-INF/services/**. KJM classfilter retained.','','## Licenses and adaptations','Aggregate build MIT, author mehtm, copied aggregate license from EMI Compendium. KJM MIT; LootJS and MoreJS LGPL-3.0, full original license texts bundled as LICENSE-<modId>. Original jar files contain no license texts; copied read-only from each source tree.','LootJS optional KubeJS changed to required and minimum raised from 8.0.4 to 8.0.7 as requested. All four mod entries restrict NeoForge to [26.1.2.126,26.1.3) and Minecraft to [26.1.2,26.1.3): the upper bound is exclusive, limiting support to 26.1.2. KubeJS [26.1.2-8.0.7,) and Mekanism [10.8.0,) were not changed by this range correction. Source-wide issue tracker URLs remain recorded in inputs.json (one file-level field cannot represent three trackers).','AT collisions renamed per modId and declared explicitly. Three kubejs.plugins.txt files merged in source order. No duplicate classes or other resource collisions (see input-collisions.json).','Mixin compatibilityLevel JAVA_21 preserved byte-for-byte from the built Java25 addons; no runtime compatibility claims.','Gradle reports native-access warnings from its native library; no build failure. Runtime is untested by explicit instruction.','','## Build tail','```',tail,'```','','## Verification',f'{classes} original classes and {resources} resources byte-identical; all mixin classes present; three @Mod annotations checked in final jar.','```sh','cd /root/home/forks/kubejs-addons/KubeJSCompendium','./gradlew build > build.log 2>&1','python3 verify.py > verification.log 2>&1','unzip -l build/libs/kubejs-compendium-0.1.0-26.1.2-neoforge.jar','```','','## Short unzip listing','```',short,'```','Full listing: jar-listing.txt; verification stdout: verification.log; source javap evidence: entrypoints.javap.txt.'])
 Path('REPORT.md').write_text('\n'.join(report)+'\n')
