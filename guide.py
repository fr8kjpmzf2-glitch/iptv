"""Build a compact XMLTV guide from EPGShare, FreeEPG and epg.pw schedules."""
from datetime import datetime, timezone, timedelta
import gzip, io, os, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

sources = {
 'GR': {'ΕΡΤ.NEWS.HD.gr':'ERTNews.gr','ERT.COSMOS.gr':'ERTCosmos.gr','ΣΚΑΪ.ΗD.gr':'SkaiTV.gr','ALPHA.HD.gr':'AlphaTV.gr'},
 'ES': {'La.1.es':'La1.es','La.2.es':'La2.es','Canal.24.horas.es':'24Horas.es'},
 'MX': {'Canal.11.de.México.mx':'CanalOnce.mx','Canal.22.de.México.mx':'Canal22Nacional.mx','Canal.Milenio.TV.mx':'MilenioTelevision.mx'},
 'AR': {'Canal.Señal.Colombia.ar':'SenalColombia.co','Canal.13.de.Argentina.(El.Trece).ar':'ElTrece.ar'},
 'CO': {'NTN24.co':'NTN24.co'},
 'AU': {'NBCNEWSNOW.au':'NBCNewsNOW.us'},
 'SamsungTVPlus.xml': {'USBA300024TN':'LiveNOWfromFOX.us','USBD700003L7':'FoxWeather.us'},
 'PlutoTV.xml': {'5421f71da6af422839419cb3':'CNNHeadlines.us','6508be683a0d700008c534e4':'ABCNewsLive.us'},
 'US2': {'CBS.News.National.Stream.us2':'CBSNews247.us','Bloomberg.Business.Television.us2':'BloombergTV.us'},
 'freeth': {'ONE.th':'One31.th','3HD.th':'3HD.th','7HD.th':'Channel7.th','TV5.th':'Channel5.th','TNN24.th':'TNN16.th','TRATH.th':'ThairathTV.th','WORKPOINT.th':'WorkpointTV.th','AMARIN.th':'AmarinTV.th'},
 'freear': {'Canal26.ar':'Canal26.ar'},
 'TW': {'456503':'FTV.tw','456642':'FTVOne.tw','456643':'FTVTaiwan.tw'},
}
now = datetime.now(timezone.utc)
def parse(t):
    return datetime.strptime(t,'%Y%m%d%H%M%S %z')
def get(country):
    url = ('https://epg.pw/xmltv/epg_TW.xml.gz' if country=='TW' else
           f'https://epgshare01.online/epgshare01/epg_ripper_{country}1.xml.gz')
    if country=='US2': url='https://epgshare01.online/epgshare01/epg_ripper_US2.xml.gz'
    if country.startswith('free'): url=f'https://free-epg.de/api/epg/{country[4:]}.xml.gz'
    if country.endswith('.xml'): url=f'https://i.mjh.nz/{country[:-4]}/us.xml.gz'
    data = (Path(country+'.gz').read_bytes() if os.getenv('LOCAL_GUIDES') else
            subprocess.check_output(['curl','-fsSL','--max-time','90','--retry','2',url]))
    items = {}
    with (gzip.open(io.BytesIO(data)) if data.startswith(b'\x1f\x8b') else io.BytesIO(data)) as xml:
        for _, e in ET.iterparse(xml):
            if e.tag!='programme': continue
            cid = sources[country].get(e.get('channel'))
            if cid and e.findtext('title'):
                start,stop = parse(e.get('start')),parse(e.get('stop'))
                if now-timedelta(hours=6)<stop and start<now+timedelta(days=5) and start<stop:
                    items[cid,start] = (stop,e.findtext('title').strip())
            e.clear()
    return items
items = {}
with ThreadPoolExecutor(4) as pool:
    jobs = {k:pool.submit(get,k) for k in sources}
    for k,job in jobs.items():
        try: items.update(job.result())
        except Exception as exc: print(k,exc)
root = ET.Element('tv',{'generator-info-name':'AppleTV guide / EPGShare / FreeEPG / epg.pw / mjh.nz'})
fmt='%Y%m%d%H%M%S +0000'
def stamp(t): return t.astimezone(timezone.utc).strftime(fmt)
active = {cid for (cid,start),(stop,name) in items.items() if stop>now}
for cid in sorted(active):
    ET.SubElement(ET.SubElement(root,'channel',id=cid),'display-name').text=cid
for (cid,start),(stop,title) in sorted(items.items()):
    if cid in active:
        p=ET.SubElement(root,'programme',channel=cid,start=stamp(start),stop=stamp(stop))
        ET.SubElement(p,'title').text=title
print(len(active),len(items),sorted(active))
if len(active)<14: raise SystemExit('Not enough current schedules')
ET.indent(root)
ET.ElementTree(root).write('guide.xml',encoding='utf-8',xml_declaration=True)
