s=open('src/tankbuch.html').read()
head='''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#111315" media="(prefers-color-scheme: dark)">
<meta name="description" content="Tankbuch: Diesel, AdBlue, Ölwechsel und Werkstatt erfassen, Verbrauch und Kosten auswerten. Daten bleiben auf dem Handy.">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}:root{padding:env(safe-area-inset-top,0px) 0 0}</style>
'''
e=s.index('</style>')+8
open('index.html','w').write(head+s[:e]+'\n</head><body>\n'+s[e:]+'\n</body></html>\n')
