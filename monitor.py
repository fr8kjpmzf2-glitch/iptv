"""Sample public HLS feeds and rotate only reviewed alternatives."""
import concurrent.futures as cf
import datetime, hashlib, ipaddress, json, re, socket, subprocess
from pathlib import Path
from urllib.parse import urlsplit, urljoin

def fetch(url, media=False):
    for _ in range(6):
        p=urlsplit(url)
        if p.scheme!='https' or p.username or p.port not in (None,443) or not re.fullmatch('[a-zA-Z0-9.-]+',p.hostname):
            raise ValueError('URL')
        ip=next(i[4][0] for i in socket.getaddrinfo(p.hostname,443,socket.AF_INET) if ipaddress.ip_address(i[4][0]).is_global)
        args=['curl','-gsS','--proto','=https','--connect-timeout','6','-m','15','--max-filesize','12582912',
              '--resolve',f'{p.hostname}:443:{ip}','-w','\n%{http_code} %{redirect_url}']
        if media: args+=['--range','0-196607']
        r=subprocess.run(args+['--',url],capture_output=True,timeout=18)
        data,info=r.stdout.rsplit(b'\n',1)
        status,nxt=info.decode().split(' ',1)
        if status in ('301','302','303','307','308') and nxt:
            url=urljoin(url,nxt)
            continue
        if r.returncode or status not in ('200','206'):
            raise ValueError(status if status not in ('000','200','206') else 'network')
        return data,url
    raise ValueError('redirect')

def check(url):
    sub=None
    for _ in range(4):
        payload,base=fetch(url)
        if not payload.startswith(b'#EXTM3U'): raise ValueError('manifest')
        s=payload.decode()
        for row in s.splitlines():
            if row.startswith('#EXT-X-MEDIA:') and 'TYPE=SUBTITLES' in row and 'URI="' in row:
                sub=urljoin(base,re.search('URI="([^"]+)',row)[1])
                break
        links=[l.strip() for l in s.splitlines() if l and not l.startswith('#')]
        if '#EXTINF:' in s: break
        url=urljoin(base,links[0])
    if '#EXTINF:' not in s or '#EXT-X-ENDLIST' in s:raise ValueError('offline')
    segment=urljoin(base,links[-min(3,len(links))])
    b,_=fetch(segment,True)
    if '#EXT-X-KEY:METHOD=AES-128' in s and len(b)>1024:
        result='encrypted'
    elif len(b)>1024 and (b[:1]==b[188:189]==b[376:377]==b'G' or b[4:8] in [b'ftyp',b'styp',b'moof',b'sidx']):
        result='ok'
    else:raise ValueError('media')
    cc='—'
    for m in re.finditer(b'GA94\x03',b):
        a=b[m.end():m.end()+96]
        if len(a)<5:continue
        if any(a[j]&7==4 and a[j+1]&127>=32 for j in range(2,min(len(a)-2,2+3*(a[0]&31)),3)):
            cc='CC';break
    if sub and cc=='—':
        cc='轨道'
        try:
            t,v=fetch(sub)
            cues=[l for l in t.decode().splitlines() if l and l[0]!='#']
            if any(b'-->' in fetch(urljoin(v,x))[0] for x in cues[-2:]):cc='VTT'
        except Exception:pass
    return result,cc,hashlib.sha256(b[:65536]).hexdigest()[:16]

def probe(url):
    try:return check(url)
    except Exception as e:
        msg=str(e)
        return (msg if re.fullmatch(r'\d{3}|offline|manifest|media|URL|redirect',msg) else 'network','—','')

def rotate(url,choices,results,previous):
    status,cc,digest=results[url]
    same=previous.get('url')==url
    if digest and same and digest==previous.get('digest'):status='stale'
    good=status in ('ok','encrypted')
    failures=0 if good else 1+(previous.get('failures',0) if same else 0)
    target=url
    if failures>=2 and url in choices and status not in ('401','403','429'):
        target=next((v for v in choices if v!=url and results[v][0]=='ok' and results[v][2]!=previous.get('backup')),url)
    backup=next((results[v][2] for v in choices if v!=url),'')
    return target,dict(url=url,digest=digest,backup=backup,failures=failures,status=status,cc=cc)

def main():
    m=Path('AppleTV.m3u')
    lines=m.read_text().splitlines()
    assert len(lines)%2==1 and lines[0].startswith('#EXTM3U')
    entries={re.search('tvg-id="([^"]+)"',lines[i])[1]:i+1 for i in range(1,len(lines),2)}
    assert len(entries)==len(lines)//2
    options=json.loads(Path('fallbacks.json').read_text())
    fp=Path('health.json')
    old=json.loads(fp.read_text()) if fp.exists() else {}
    urls=set(lines[2::2])|{v for k in options for v in options[k]}
    with cf.ThreadPoolExecutor(7) as pool:results=dict(zip(urls,pool.map(probe,urls)))
    health={}
    rows=[]
    passed=sum(results[u][0] in ('ok','encrypted') for u in lines[2::2])
    for k,i in entries.items():
        u=lines[i]
        choices=options.get(k,[])
        candidate,h=rotate(u,choices,results,old.get(k,{}))
        health[k]=h
        changed=candidate!=u and passed>=len(entries)*0.6
        if changed:lines[i]=candidate
        backup=next((results[v][0] for v in choices if v!=u),'—')
        rows.append(f"| {lines[i-1].split(',')[-1]} | {h['status']} | {h['cc']} | {backup} | {'已切换' if changed else '—'} |")
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    report=['# 直播源检测', '',stamp,'','GitHub 运行环境的抽样结果。ok 表示检测到媒体分片，encrypted 表示收到加密分片，两者均未验证整段播放。403 等结果可能受地区限制。stale 表示分片样本与上轮相同。','',
            'CC 为内嵌字幕数据，VTT 为带时间码的字幕，轨道表示已声明但未取到文字。空白不能证明节目没有字幕。','',
            '|频道|主源|字幕抽样|备用源|操作|','|---|---|---|---|---|']+rows
    Path('STATUS.md').write_text('\n'.join(report)+'\n')
    fp.write_text(json.dumps(health,ensure_ascii=False,indent=2)+'\n')
    m.write_text('\n'.join(lines)+'\n')
    print('channels',len(entries),'media responses',passed,'switches',sum('已切换' in x for x in rows))

if __name__=='__main__':main()
