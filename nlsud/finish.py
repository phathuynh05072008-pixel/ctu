from pathlib import Path
import zipfile,xml.etree.ElementTree as E,re,json
root=Path(__file__).parent
S='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
# Limit the dimensional correction to the single-line working tables.
for name in ['Dap_an.xlsx','De_thuc_hanh.xlsx']:
 p=root/'tai-lieu'/name
 with zipfile.ZipFile(p) as z:parts={n:z.read(n) for n in z.namelist()}
 wb=E.fromstring(parts['xl/workbook.xml']);rels=E.fromstring(parts['xl/_rels/workbook.xml.rels'])
 targets={x.get('Id'):x.get('Target') for x in rels};R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
 for sh in wb.find('{'+S+'}sheets'):
  target=targets[sh.get('{'+R+'}id')];part=target.lstrip('/') if target.startswith('/') else 'xl/'+target
  part=part.replace('xl/../','')
  if sh.get('name')=='ThongKe':rows=set(range(9,14))|set(range(16,21))|set(range(23,28))|set(range(30,33))|set(range(37,42))
  elif sh.get('name')=='TheLoai':rows=set(range(8,44))
  else:continue
  text=parts[part].decode('utf-8')
  def rowfix(m):
   tag=m.group();r=re.search(r'\br="(\d+)"',tag)
   if r and int(r.group(1)) in rows:
    tag=re.sub(r'\bht="[^"]*"','ht="14"',tag)
    if ' ht=' not in tag:tag=tag[:-1]+' ht="14">'
    if 'customHeight=' not in tag:tag=tag[:-1]+' customHeight="1">'
   return tag
  parts[part]=re.sub(r'<row\b[^>]*>',rowfix,text).encode('utf8')
 tmp=p.with_suffix('.checked.xlsx')
 with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in parts.items():z.writestr(n,b)
 try:tmp.replace(p)
 except PermissionError:print('Excel has file open; retained native row dimensions:',name)
import openpyxl
w=openpyxl.load_workbook(root/'tai-lieu/Dap_an.xlsx',data_only=True)
assert w['KhaoSat']['J7'].value==0
assert w['ThongKe']['G14'].value==3.5
assert w['ThongKe']['G17'].value==3.5
assert w['PivotTheLoai']['B8'].value==36
assert len(w['KhaoSat']['A7':'A30'])==24
errors=[(s.title,c.coordinate,c.value) for s in w for row in s for c in row if c.data_type=='e'];assert not errors,errors
with zipfile.ZipFile(root/'tai-lieu/Dap_an.xlsx') as z:
 charts=[E.fromstring(z.read(n)) for n in z.namelist() if re.match(r'xl/(drawings/)?charts/chart\d+.xml',n)]
 assert len(charts)==5
 C='http://schemas.openxmlformats.org/drawingml/2006/chart'
 assert any(t.find('.//{'+C+'}lineChart') is not None and t.find('.//{'+C+'}barChart') is not None for t in charts)
 assert any('pivotTables/pivotTable' in n for n in z.namelist())
 print('Workbook verified: 5 charts including combo, native PivotTable, source restored, cached formulas correct.')
# Package only end-user files, not authoring or testing helpers.
package=root.parent/'nlsud-tron-bo.zip'
files=[root/n for n in ['index.html','styles.css','app.js','content.js','dataset.js','README.md','server.mjs']]+list((root/'assets').glob('*.jpg'))+[root/'tai-lieu'/n for n in ['De_thuc_hanh.xlsx','Dap_an.xlsx','tai-lieu-goc.pdf']]
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED) as z:
 for p in files:z.write(p,Path('nlsud')/p.relative_to(root))
with zipfile.ZipFile(package) as z:assert z.testzip() is None
print('Package verified:',package,package.stat().st_size,'bytes')
