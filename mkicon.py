import zlib,struct,sys
def star(x,y,cx,cy,r):
    dx,dy=abs(x-cx)/r,abs(y-cy)/r
    return dx<=1 and dy<=1 and (1-dx)**2+(1-dy)**2>=1
def png(n,path):
    rows=[]
    for j in range(n):
        row=bytearray([0])
        for i in range(n):
            x,y=(i+.5)*108/n,(j+.5)*108/n
            c=(0xD4,0x56,0x7C)
            if star(x,y,54,54,24):c=(255,255,255)
            elif star(x,y,72,40,8):c=(0xFB,0xE9,0xEE)
            row+=bytes(c)
        rows.append(bytes(row))
    raw=b''.join(rows)
    def ch(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    open(path,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',n,n,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b''))
png(180,'icon-180.png');png(512,'icon-512.png')
