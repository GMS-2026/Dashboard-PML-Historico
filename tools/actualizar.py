"""Convierte la base Excel de histórico PML. Requiere openpyxl; no modifica el Excel."""
import argparse,json,re,datetime,collections,pathlib,openpyxl
ROOT=pathlib.Path(__file__).resolve().parents[1]
YEARS=list(range(2022,2027))
LABELS={'01':'Ley 31728 · continuidad 2022','02':'Ley 32103 · Anexo III','03':'Ley 32185 · Anexo 08','05':'DS 175/229 · cohorte 2022','06':'Modificaciones presupuestarias','07':'Ley 32103 · Anexo X','08':'Ley 32513 · cohorte 2026','REV':'Pendiente de clasificación'}
def norms(v,y):
 if not v:return []
 s=str(v).upper(); out=[]
 for law in re.findall(r'LEY\s*(?:N[°º.]?\s*)?(\d{5})',s):
  annex=re.search(r'ANEXO\s*(III|II|X|08)',s)
  out.append('Ley '+law+(' · Anexo '+annex.group(1) if annex and law in ['31728','31953','32103','32185'] else ''))
 for match in re.finditer(r'D\.?\s*S\.?\s*(?:N[°º.]?\s*)?(\d{2,3})(?:\s*/\s*(\d{2,3}))?',s):
  a,b=match.groups();out.append(f'DS {int(a):03d}/{int(b):03d}-{y}' if b else f'DS {int(a):03d}-{y}')
 return list(dict.fromkeys(out))
def classify(r):
 a={y:r.get(f'dispositivo_legal_{y}') or '' for y in YEARS}; raw=str(r.get('dispositivo_legal') or ''); clue=re.search(r'PAQUETE\s*(\d+)',raw); declared=clue.group(1).zfill(2) if clue else ''
 if '31728' in a[2023]:p='01';why='Ley 31728 registrada en 2023; continuidad DS 2022'
 elif '32103' in a[2024] and 'ANEXO III' in a[2024]:p='02';why='Ley 32103 Anexo III registrada en 2024'
 elif '32103' in a[2024] and 'ANEXO X' in a[2024]:p='07';why='Ley 32103 Anexo X registrada en 2024'
 elif '32185' in a[2025] and 'ANEXO 08' in a[2025]:p='03';why='Ley 32185 Anexo 08 registrada en 2025'
 elif a[2022] and not a[2023]:p='05';why='DS 2022 sin continuidad Ley 31728 registrada'
 elif declared=='03' and not any(a[y] for y in (2022,2023,2024,2025)):p='REV';why='Etiqueta paquete 03 sin evidencia normativa 2025; requiere validación'
 elif not any(a.values()) and any((r.get(f'pim_{y}') or 0)>0 for y in YEARS):p='06';why='PIM registrado sin dispositivo anual'
 elif '32513' in a[2026] and not any(a[y] for y in range(2022,2026)):p='08';why='Ley 32513 en 2026 sin norma previa registrada'
 else:p='REV';why='No se pudo inferir cohorte de forma inequívoca'
 return p,why,declared

def main():
 ap=argparse.ArgumentParser();ap.add_argument('excel');ap.add_argument('--corte',default=None,help='Fecha de corte real de la fuente, AAAA-MM-DD');args=ap.parse_args()
 w=openpyxl.load_workbook(args.excel,read_only=True,data_only=True);it=w['BASE TOTAL'].values;h=next(it); rows=[];seen=set();issues=[]
 for i,line in enumerate(it,2):
  r=dict(zip(h,line));
  if not r.get('cui'):continue
  cui=str(r['cui']).split('.')[0];u=str(r['ubigeo']).split('.')[0].zfill(6)
  if cui in seen:raise ValueError(f'CUI duplicado en histórico: {cui}')
  if not re.fullmatch(r'\d{6}',u):raise ValueError(f'UBIGEO inválido: {u}')
  seen.add(cui);p,why,declared=classify(r); annual={}
  for y in YEARS:
   annual[str(y)]={k:r.get(f'{k}_{y}') for k in ['pim','certificacion','compromiso_anual','devengado','girado']}; annual[str(y)]['normas']=norms(r.get(f'dispositivo_legal_{y}'),y);annual[str(y)]['texto_norma']=r.get(f'dispositivo_legal_{y}')
  extra={k:r.get(k) for k in ['ds_065_2026','ley_32732','ley_32732_contad','ds_272_2026_ef']};
  for k,label in [('ds_065_2026','DS 065-2026'),('ley_32732','Ley 32732'),('ds_272_2026_ef','DS 272-2026')]:
   if (extra[k] or 0)>0 and label not in annual['2026']['normas']:annual['2026']['normas'].append(label)
  if extra['ley_32732']!=extra['ley_32732_contad']:issues.append({'cui':cui,'motivo':'Columnas Ley 32732 no coinciden; revisar'})
  if p!=declared:issues.append({'cui':cui,'motivo':why,'paquete_fuente':declared,'clasificacion':p})
  rows.append({'cui':cui,'ubigeo':u,**{k:r.get(k) for k in ['region','provincia','distrito','pliego','denominacion_inversion','numero_puentes','longitud_eett_m','convenio_2022_2025','resolucion_convenio_2022_2025','pia_2027','costo_actualizado','devengado_acumulado_2025','deficit','reporte_deficit','etapa','estado_situacional','detalle']},'paquete':p,'paquete_fuente':r.get('dispositivo_legal'),'criterio':why,'anual':annual,'asignaciones_2026':extra})
 meta={'fuente':pathlib.Path(args.excel).name,'corte':args.corte,'generado':datetime.date.today().isoformat(),'carteras':LABELS,'anios':YEARS,'observaciones':issues,'regla_2026':'Los DS se consideran incorporados al PIM. Ley 32732 se reporta por separado, sin sumar al PIM mientras no se valide su incorporación; columna contad no se suma.'}
 out=ROOT/'data';out.mkdir(exist_ok=True);(out/'historico_pml.json').write_text(json.dumps({'metadata':meta,'inversiones':rows},ensure_ascii=False,separators=(',',':'),default=str),encoding='utf-8');print(len(rows),'CUI',collections.Counter(r['paquete'] for r in rows),'observaciones',len(issues))
if __name__=='__main__':main()
