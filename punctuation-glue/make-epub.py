import sys, zipfile
# make-epub.py out.epub [h]: test rows for JFM glue next to ruby and unlisted CJK chars; 'h' writes the horizontal control
# Rows: (marker, html). Each row is its own paragraph; markers are unique kanji pairs.
CSS = '''html{writing-mode:vertical-rl;-webkit-writing-mode:vertical-rl;-epub-writing-mode:vertical-rl}
body.h{writing-mode:horizontal-tb;-webkit-writing-mode:horizontal-tb;-epub-writing-mode:horizontal-tb}
.tcy{-webkit-text-combine:horizontal;-webkit-text-combine-upright:all;text-combine-upright:all}
p{margin:0;text-indent:0}'''
R = lambda b, t: '<ruby>%s<rt>%s</rt></ruby>' % (b, t)
F = '國' * 8
ROWS = [
 ("、 kanji",       '甲一國、國國乙一'),
 ("、 ruby",        '甲二國、%s國乙二' % R('國', 'こく')),
 ("。 ruby",        '甲三國。%s國乙三' % R('國', 'こく')),
 ("・ ruby",        '甲四國・%s國乙四' % R('國', '×')),
 ("、 TCY",         '甲五國、<span class="tcy">12</span>國乙五'),
 ("、 ㈠",          '甲六國、㈠國乙六'),
 ("㈠㈡",           '甲七㈠㈡國乙七'),
 ("ruby 「",        '甲八%s「國」乙八' % R('國', 'こく')),
 ("㈠ 「",          '甲九㈠「國」乙九'),
 ("、 〇 ※ 々",     '甲十國、〇國、※國、々乙十'),
 ("、 ruby group",  '甲壹國、%s國乙壹' % R('曖昧', 'あいまい')),
 ("ruby ruby",      '甲貳%s%s國乙貳' % (R('國', 'こく'), R('國', 'こく'))),
 ("mark ruby 「",   '甲參あるの%s「ある」乙參' % R('は', '<span class="tcy">△</span>')),
 ("、 Latin ruby",  '甲肆國、%s國乙肆' % R('ab', 'エー')),
 ("ruby 、",        '甲伍國%s、國乙伍' % R('國', 'こく')),
 ("ruby 。「",      '甲陸國%s。「國」乙陸' % R('國', 'こく')),
 ("「ruby」",       '甲漆國「%s」國乙漆' % R('國', 'こく')),
 ("、 ① ０ 〆",     '甲捌國、①國、０國、〆乙捌'),
 ("、 ー",          '甲玖國、ー國乙玖'),
 ("」＋「",         '甲拾語尾「く」＋「さ行」乙拾'),
 ("「x」 U+3000",   '甲佰「ぐ」　かぐ乙佰'),
 ("U+3000 x4",      '甲仟　　　　かぐ乙仟'),
 # Full columns: 19 cells per column at 960x1014, 28 px, margins 30/5
 ("full 、ruby",    '丙一' + '國' * 14 + '、' + R('國', 'こく') + '國國國國國國國國國國國國國國國國國國國國乙丙'),
 ("full 、㈠",      '丙二' + '國' * 14 + '、㈠' + '國國國國國國國國國國國國國國國國國國國國乙丁'),
 ("full 、kanji",   '丙三' + '國' * 14 + '、國' + '國國國國國國國國國國國國國國國國國國國國乙戊'),
]
z = zipfile.ZipFile(sys.argv[1], "w")
z.writestr("mimetype", "application/epub+zip")
z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="c.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
horiz = len(sys.argv) > 2 and sys.argv[2] == 'h'
z.writestr("c.opf", '<?xml version="1.0"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="i"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="i">e2</dc:identifier><dc:title>e2</dc:title><dc:language>ja</dc:language></metadata><manifest><item id="a" href="a.xhtml" media-type="application/xhtml+xml"/><item id="s" href="s.css" media-type="text/css"/></manifest><spine page-progression-direction="%s"><itemref idref="a"/></spine></package>' % ('ltr' if horiz else 'rtl'))
z.writestr("s.css", CSS.split("\n", 2)[2] if horiz else CSS)
z.writestr("a.xhtml", '<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" lang="ja" xml:lang="ja"><head><title>t</title><link href="s.css" rel="stylesheet" type="text/css"/></head><body%s>%s</body></html>' % (' class="h"' if horiz else '', ''.join('<p>%s</p>' % h for _, h in ROWS)))
