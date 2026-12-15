import base64,subprocess,re
subprocess.run('npx tailwindcss -i tw.css -o tw.out.css --minify',shell=True,check=True,capture_output=True)
F='';U={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215','latin-ext':'U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0,U+2C60-2C7F'}
for n,d,w in(('DM Sans','dm-sans','100 1000'),('Fraunces','fraunces','100 900')):
  for s,u in U.items():
    b=base64.b64encode(open(f'node_modules/@fontsource-variable/{d}/files/{d}-{s}-wght-normal.woff2','rb').read()).decode()
    F+=f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{u}}}"
h=open('src/index.src.html').read()
for k,v in(('/*__FONTS__*/',F),('/*__TW__*/',open('tw.out.css').read()),('/*__CHART__*/',open('node_modules/chart.js/dist/chart.umd.js').read().replace('</script','<\\/script'))): h=h.replace(k,v)
open('index.html','w').write(h);print(len(h)//1024,'KB')
