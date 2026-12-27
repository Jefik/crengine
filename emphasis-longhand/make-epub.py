# make-epub.py OUT_DIR: longhand.epub (text-emphasis-style in its forms) and shorthand.epub (the same
# marks written as the text-emphasis shorthand, which crengine already reads); with the fix both render the same
import os, sys, zipfile

# (longhand rules, shorthand rules, html); {c} is the case class
CASES = [
    ("{c}{text-emphasis-style:filled sesame}", "{c}{text-emphasis:filled sesame}", None),
    ("{c}{-webkit-text-emphasis-style:filled sesame}", "{c}{text-emphasis:filled sesame}", None),
    ("{c}{-epub-text-emphasis-style:filled sesame}", "{c}{text-emphasis:filled sesame}", None),
    ("{c}{-webkit-text-emphasis-style:filled sesame;-epub-text-emphasis-style:filled sesame}", "{c}{text-emphasis:filled sesame}", None),
    ("{c}{-webkit-text-emphasis-style:open sesame}", "{c}{text-emphasis:open sesame}", None),
    ("{c}{-webkit-text-emphasis-style:sesame}", "{c}{text-emphasis:sesame}", None),
    ("{c}{-webkit-text-emphasis-style:filled dot}", "{c}{text-emphasis:filled dot}", None),
    ("{c}{-webkit-text-emphasis-style:open dot}", "{c}{text-emphasis:open dot}", None),
    ("{c}{-webkit-text-emphasis-style:circle}", "{c}{text-emphasis:circle}", None),
    ("{c}{-webkit-text-emphasis-style:open circle}", "{c}{text-emphasis:open circle}", None),
    ("{c}{-webkit-text-emphasis-style:double-circle}", "{c}{text-emphasis:double-circle}", None),
    ("{c}{-webkit-text-emphasis-style:open double-circle}", "{c}{text-emphasis:open double-circle}", None),
    ("{c}{-webkit-text-emphasis-style:filled triangle}", "{c}{text-emphasis:filled triangle}", None),
    ("{c}{-webkit-text-emphasis-style:open triangle}", "{c}{text-emphasis:open triangle}", None),
    ("{c}{-webkit-text-emphasis-style:filled}", "{c}{text-emphasis:filled}", None),
    ("{c}{-webkit-text-emphasis-style:open}", "{c}{text-emphasis:open}", None),
    ("{c}{-WebKit-Text-Emphasis-Style:open dot}", "{c}{text-emphasis:open dot}", None),
    # none on a child of a marked span
    ("{c}{-webkit-text-emphasis-style:filled dot} {c}n{-webkit-text-emphasis-style:none}",
     "{c}{text-emphasis:filled dot} {c}n{text-emphasis:none}", '<span class="{k}">あい<span class="{k}n">うえ</span>お</span>'),
    # inherited by a child span
    ("{c}{-epub-text-emphasis-style:open circle}", "{c}{text-emphasis:open circle}", '<span class="{k}">あい<span class="x">うえ</span>お</span>'),
    # the later declaration wins, longhand after shorthand and shorthand after longhand
    ("{c}{text-emphasis:open circle;-webkit-text-emphasis-style:filled dot}", "{c}{text-emphasis:filled dot}", None),
    ("{c}{-webkit-text-emphasis-style:filled dot;text-emphasis:open circle}", "{c}{text-emphasis:open circle}", None),
    # !important in the stylesheet beats a style attribute
    ("{c}{-webkit-text-emphasis-style:filled sesame !important}", "{c}{text-emphasis:filled sesame !important}",
     '<span class="{k}" style="text-emphasis:open circle">あいうえお</span>'),
    # style attribute with the longhand
    ("", "", None),
    # color and position alone draw nothing; position next to a style keeps the style
    ("{c}{-webkit-text-emphasis-color:red}", "{c}{}", None),
    ("{c}{-webkit-text-emphasis-position:over right;-webkit-text-emphasis-style:filled sesame}", "{c}{text-emphasis:filled sesame}", None),
    # a following declaration is still read
    ("{c}{-webkit-text-emphasis-style:open circle;color:#888}", "{c}{text-emphasis:open circle;color:#888}", None),
]
INLINE_CASE = 22  # index of the style attribute case

def build(path, which):
    css = ["html,body{writing-mode:vertical-rl;-webkit-writing-mode:vertical-rl;-epub-writing-mode:vertical-rl}", "p{margin:0;text-indent:0}"]
    paras = []
    for i, (lh, sh, html) in enumerate(CASES):
        k = "c%d" % i
        if i == INLINE_CASE:
            st = "-webkit-text-emphasis-style:open triangle" if which == "longhand" else "text-emphasis:open triangle"
            paras.append('<p>%d　かき<span style="%s">あいうえお</span>くけ</p>' % (i + 1, st)); continue
        css.append((lh if which == "longhand" else sh).replace("{c}", "." + k))
        inner = (html or '<span class="{k}">あいうえお</span>').replace("{k}", k)
        paras.append("<p>%d　かき%sくけ</p>" % (i + 1, inner))
    z = zipfile.ZipFile(path, "w")
    z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
    z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="c.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    z.writestr("c.opf", '<?xml version="1.0"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="i"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="i">em-%s</dc:identifier><dc:title>%s</dc:title><dc:language>ja</dc:language></metadata><manifest><item id="a" href="a.xhtml" media-type="application/xhtml+xml"/><item id="s" href="s.css" media-type="text/css"/></manifest><spine page-progression-direction="rtl"><itemref idref="a"/></spine></package>' % (which, which))
    z.writestr("s.css", "\n".join(css))
    z.writestr("a.xhtml", '<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" lang="ja" xml:lang="ja"><head><title>t</title><link href="s.css" rel="stylesheet" type="text/css"/></head><body>%s</body></html>' % "".join(paras))
    z.close()

for w in ("longhand", "shorthand"):
    build(os.path.join(sys.argv[1], w + ".epub"), w)
