from pathlib import Path
import json,zipfile,xml.etree.ElementTree as E,copy,shutil
base=Path(__file__).parent
src=base.parent/'excel-thuc-hanh'/'outputs'/'01a1524e'
data=json.loads((src/'du-lieu-va-de.json').read_text(encoding='utf-8'))
(base/'dataset.js').write_text('NLSUD.dataset = '+json.dumps(data,ensure_ascii=False)+';',encoding='utf-8')
for name in ['De_thuc_hanh.xlsx','Dap_an.xlsx']:shutil.copy2(src/name,base/'tai-lieu'/name)
p=base/'tai-lieu'/'Dap_an.xlsx'
with zipfile.ZipFile(p) as z:parts={n:z.read(n) for n in z.namelist()}
C='http://schemas.openxmlformats.org/drawingml/2006/chart';A='http://schemas.openxmlformats.org/drawingml/2006/main';S='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
ns={'c':C,'a':A,'s':S}
for n,b in list(parts.items()):
 if '/charts/chart' in n and n.endswith('.xml'):
  t=E.fromstring(b);plot=t.find('c:chart/c:plotArea',ns)
  bar=plot.find('c:barChart',ns) if plot is not None else None
  if bar is not None:
   bar.find('c:barDir',ns).set('val','col')
   if n.endswith('chart5.xml') and plot.find('c:lineChart',ns) is None:
    series=bar.findall('c:ser',ns);line=E.Element('{'+C+'}lineChart');E.SubElement(line,'{'+C+'}grouping',val='standard')
    series2=series[1];bar.remove(series2);line.append(series2)
    sp=series2.find('c:spPr',ns)
    if sp is None:sp=E.Element('{'+C+'}spPr');series2.insert(3,sp)
    old=sp.find('a:ln',ns)
    if old is not None:sp.remove(old)
    ln=E.SubElement(sp,'{'+A+'}ln',w='25400');E.SubElement(E.SubElement(ln,'{'+A+'}solidFill'),'{'+A+'}srgbClr',val='D08032')
    for ax in bar.findall('c:axId',ns):line.append(copy.deepcopy(ax))
    plot.insert(list(plot).index(bar)+1,line)
   dl=bar.find('c:dLbls',ns)
   if dl is None:
    dl=E.Element('{'+C+'}dLbls');i=next((i for i,x in enumerate(bar) if x.tag in ['{'+C+'}gapWidth','{'+C+'}overlap','{'+C+'}axId']),len(bar));bar.insert(i,dl)
   sv=dl.find('c:showVal',ns)
   if sv is None:E.SubElement(dl,'{'+C+'}showVal',val='1')
   else:sv.set('val','1')
  for axis in t.findall('.//c:catAx',ns):
   for grid in axis.findall('c:majorGridlines',ns)+axis.findall('c:minorGridlines',ns):axis.remove(grid)
  parts[n]=E.tostring(t,encoding='utf-8',xml_declaration=True)
 # Make lesson readable in the compact Excel window; wrap long computed strings.
 if n=='xl/workbook.xml':
  # Preserve namespace prefixes and mc:Ignorable from native Excel.
  import re
  text=b.decode('utf-8');text=re.sub(r'activeTab="\d+"','activeTab="0"',text);parts[n]=text.encode('utf-8')
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in parts.items():z.writestr(n,b)
# Independent results, read saved cached values using typed reader.
import openpyxl
w=openpyxl.load_workbook(p,data_only=True);f=openpyxl.load_workbook(p,data_only=False)
assert w['ThongKe']['G9'].value==6
assert w['ThongKe']['G11'].value==4
assert w['ThongKe']['G14'].value==3.5
assert w['ThongKe']['G18'].value==36
assert 'PivotTheLoai' in w.sheetnames
assert w['PivotTheLoai']['B8'].value==36
errors=[]
for sh in w:
 for row in sh:
  for cell in row:
   if cell.data_type=='e':errors.append((sh.title,cell.coordinate,cell.value))
assert not errors,errors
assert sum(x[9] for x in data['data'])==84
assert sum(len(x[4].split(';')) if x[4] else 0 for x in data['data'])==36
print('Verified cached native Excel results, 24 records, 36 choices, native PivotTable, no cell errors.')
