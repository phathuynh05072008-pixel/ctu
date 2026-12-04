from pathlib import Path
import os,runpy,sys,zipfile,xml.etree.ElementTree as E,copy
root=Path(__file__).parent/'outputs/01a1524e'
skill=Path(r'C:/Users/phattruong/.codex/plugins/cache/openai-primary-runtime/spreadsheets/26.1130.10127/skills/spreadsheets')
if not hasattr(os,'fchmod'):os.fchmod=lambda fd,mode:None
for fn,names in [('Dap_an.xlsx',['DeBai','ThongKe','BieuDo']),('De_thuc_hanh.xlsx',['DeBai','ThongKe'])]:
 sys.argv=['set_default_font.py',str(root/fn),'--font','Arial','--middle']+sum((['--print-output',n] for n in names),[])
 runpy.run_path(str(skill/'container_tools/set_default_font.py'),run_name='__main__')
C='http://schemas.openxmlformats.org/drawingml/2006/chart';A='http://schemas.openxmlformats.org/drawingml/2006/main';S='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
for fn in ['Dap_an.xlsx','De_thuc_hanh.xlsx']:
 p=root/fn
 with zipfile.ZipFile(p) as z:parts={n:z.read(n) for n in z.namelist()}
 for n,b in list(parts.items()):
  if n.startswith('xl/drawings/charts/chart') and n.endswith('.xml'):
   t=E.fromstring(b);plot=t.find('.//{'+C+'}plotArea');bar=plot.find('{'+C+'}barChart') if plot is not None else None
   if bar is not None:
    bar.find('{'+C+'}barDir').set('val','col')
    if n.endswith('chart5.xml'):
     ss=bar.findall('{'+C+'}ser');line=E.Element('{'+C+'}lineChart');E.SubElement(line,'{'+C+'}grouping',val='standard')
     bar.remove(ss[1]);line.append(ss[1]);sp=ss[1].find('{'+C+'}spPr')
     if sp is None:
      sp=E.Element('{'+C+'}spPr');ss[1].insert(3,sp)
     ln=E.SubElement(sp,'{'+A+'}ln',w='25400');E.SubElement(E.SubElement(ln,'{'+A+'}solidFill'),'{'+A+'}srgbClr',val='D08032')
     for ax in bar.findall('{'+C+'}axId'):line.append(copy.deepcopy(ax))
     plot.insert(list(plot).index(bar)+1,line)
    dl=E.Element('{'+C+'}dLbls');E.SubElement(dl,'{'+C+'}showVal',val='1')
    first_after=next((j for j,x in enumerate(bar) if x.tag in ['{'+C+'}gapWidth','{'+C+'}overlap','{'+C+'}axId']),len(bar));bar.insert(first_after,dl)
   for axis in t.findall('.//{'+C+'}catAx'):
    for grid in axis.findall('{'+C+'}majorGridlines')+axis.findall('{'+C+'}minorGridlines'):axis.remove(grid)
   parts[n]=E.tostring(t,encoding='utf-8',xml_declaration=True)
 with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in parts.items():z.writestr(n,b)
 print('Finalized',fn)
