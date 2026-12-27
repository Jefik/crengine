import sys, zipfile
CSS = '''.p-text{writing-mode:vertical-rl;-webkit-writing-mode:vertical-rl;-epub-writing-mode:vertical-rl}
.tcy{-webkit-text-combine:horizontal;-webkit-text-combine-upright:all;text-combine-upright:all}
p{margin:0;text-indent:0}'''
N = int(sys.argv[2]) if len(sys.argv) > 2 else 12
RUNS = ["a・b", "k・a", "-ab", "-ee", "y-", "(B)", "aβ", "a b", "xあy", "kwa", "u", "ɔː", "Ωmx", "kaβ"]
tcy = lambda r: '<span class="tcy">%s</span>' % r
paras = ["それは〔%s〕であつて、〔%s〕ではない。" % (tcy("a・b"), tcy("k・a")),
         "国" * N + "〔%s〕とする。" % tcy("-ab")]
paras += ["国%s国" % "国".join(tcy(r) for r in RUNS[i:i + 5]) for i in range(0, len(RUNS), 5)]
body = "".join("<p>%s</p>" % p for p in paras)
z = zipfile.ZipFile(sys.argv[1], "w")
z.writestr("mimetype", "application/epub+zip")
z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="c.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
z.writestr("c.opf", '<?xml version="1.0"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="i"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="i">tcy</dc:identifier><dc:title>tcy</dc:title><dc:language>ja</dc:language></metadata><manifest><item id="a" href="a.xhtml" media-type="application/xhtml+xml"/><item id="s" href="s.css" media-type="text/css"/></manifest><spine page-progression-direction="rtl"><itemref idref="a"/></spine></package>')
z.writestr("s.css", CSS)
z.writestr("a.xhtml", '<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" lang="ja" xml:lang="ja"><head><title>t</title><link href="s.css" rel="stylesheet" type="text/css"/></head><body class="p-text">%s</body></html>' % body)
