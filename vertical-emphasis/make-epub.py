import sys, zipfile
CSS = '''.p-text{writing-mode:vertical-rl;-webkit-writing-mode:vertical-rl;-epub-writing-mode:vertical-rl}
.tcy{text-combine-upright:all}
.circle{text-emphasis:open circle}
.sesame{text-emphasis:filled sesame}
.dot{text-emphasis:filled dot}
p{margin:0;text-indent:0}'''
em = lambda cls, t: '<span class="%s">%s</span>' % (cls, t)
paras = [
    "ここは%sに読むところです。" % em("sesame", "とくに丁寧"),
    "かなの%sと%sに印をつける。" % (em("circle", "あ"), em("circle", "い")),
    "「%s」は%sで書く。" % (em("dot", "これ"), em("circle", "かな")),
    "数字の%sと英字の%sにも印。" % (em("circle", '<span class="tcy">12</span>'), em("circle", "x")),
    "word%sという語にも印。" % em("circle", "s"),
]
body = "".join("<p>%s</p>" % p for p in paras)
z = zipfile.ZipFile(sys.argv[1], "w")
z.writestr("mimetype", "application/epub+zip")
z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="c.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
z.writestr("c.opf", '<?xml version="1.0"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="i"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="i">em</dc:identifier><dc:title>em</dc:title><dc:language>ja</dc:language></metadata><manifest><item id="a" href="a.xhtml" media-type="application/xhtml+xml"/><item id="s" href="s.css" media-type="text/css"/></manifest><spine page-progression-direction="rtl"><itemref idref="a"/></spine></package>')
z.writestr("s.css", CSS)
z.writestr("a.xhtml", '<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" lang="ja" xml:lang="ja"><head><title>t</title><link href="s.css" rel="stylesheet" type="text/css"/></head><body class="p-text">%s</body></html>' % body)
