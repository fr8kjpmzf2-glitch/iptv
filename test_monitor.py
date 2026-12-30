from monitor import rotate

def verify():
    a,b='primary','backup'
    valid=('ok','—','sample')
    r={a:('404','—',''),b:valid}
    chosen,h=rotate(a,[a,b],r,{})
    assert chosen==a and h['failures']==1
    assert rotate(a,[a,b],r,h)[0]==a
    r[b]=('ok','—','new')
    assert rotate(a,[a,b],r,h)[0]==b
    for code in ['401','403','429']:
        r[a]=(code,'—','')
        assert rotate(a,[a,b],r,h)[0]==a
    r[a]=valid
    assert rotate(a,[a,b],r,h)[1]['failures']==0
    assert rotate(a,[a,b],r,{'url':a,'digest':'sample'})[1]['status']=='stale'
    assert rotate(a,[],r,h)[0]==a

if __name__=='__main__':verify()
