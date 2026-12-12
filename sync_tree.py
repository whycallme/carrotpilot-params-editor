"""당근웹(carrot-wip) carrot_settings.json 의 menu 로 index.html 의 '전체 설정' 트리를 다시 만든다.
사용: python sync_tree.py [carrot_settings.json 경로]   (없으면 GitHub carrot-wip 에서 내려받음)
- 항목(리프)의 HTML 은 기존 트리에서 그대로 재사용하고, 순서·분류만 웹 menu 에 맞춘다.
- 웹 menu 에 없는 항목은 끝의 '웹 메뉴에 없음' 노드로 모은다. 몇 번 돌려도 결과가 같다.
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import html, json, re, sys, urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/ajouatom/openpilot/carrot-wip/openpilot/selfdrive/carrot_settings.json"
page = Path(__file__).with_name("index.html")
s = page.read_text(encoding="utf-8")
cs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else urllib.request.urlopen(URL).read().decode("utf-8"))

META = json.loads(re.search(r"^const META=(\{.*\});$", s, re.M).group(1))
stem_of = {}
for st, m in META.items():
    stem_of.setdefault(m["p"], st)

# '전체 설정' 노드 범위 (details 짝 맞추기)
head = '<details class="node"><summary><span class="caret"></span><span class="nm">전체 설정</span><span class="cnt">'
a = s.index(head)
depth, i = 0, a
for m in re.finditer(r"<details\b|</details>", s[a:]):
    depth += 1 if m.group(0) != "</details>" else -1
    if depth == 0:
        b = a + m.end()
        break
node = s[a:b]
old_cnt = int(re.match(re.escape(head) + r"(\d+)", node).group(1))

rows = re.findall(r'<div class="leafrow">(?:(?!</div>).)*</div>', node)
row_of = {re.search(r'data-doc="([^"]*)"', r).group(1): r for r in rows}
catalog = row_of.pop("Settings-Catalog")

used = set()
def leaf(p):
    st = stem_of.get(p)
    if st in row_of:
        used.add(st)
        return row_of[st]
    print("경고: 문서 없는 설정", p)
    return ""

def build(n):
    """-> (html, leaf 수)"""
    inner, cnt = "", 0
    for g in n.get("groups") or []:
        h, c = build(g); inner += h; cnt += c
    for p in n.get("params") or []:
        r = leaf(p if isinstance(p, str) else p["name"])
        if r: inner += r; cnt += 1
    return ('<details class="node"><summary><span class="caret"></span><span class="nm">%s</span>'
            '<span class="cnt">%d</span></summary><div class="ch">%s</div></details>' % (html.escape(n.get("ko") or n["id"], quote=False), cnt, inner)), cnt

body, total = catalog, 1  # 1 = 전체 설정 문서 자신
for top in cs["menu"]:
    h, c = build(top); body += h; total += c
rest = [r for st, r in row_of.items() if st not in used]
if rest:
    body += ('<details class="node"><summary><span class="caret"></span><span class="nm">웹 메뉴에 없음</span>'
             '<span class="cnt">%d</span></summary><div class="ch">%s</div></details>' % (len(rest), "".join(rest)))
    total += len(rest)

new = '%s%d</span></summary><div class="ch">%s</div></details>' % (head, total, body)
s = s[:a] + new + s[b:]
# 조상 노드의 개수 보정 (설정 이해하기, 사용 설명서)
d = total - old_cnt
for nm in ("설정 이해하기", "사용 설명서"):
    s = re.sub(r'(<span class="nm">%s</span>(?:<a class="ext"[^>]*>↗</a>)?<span class="cnt">)(\d+)' % nm, lambda m: m.group(1) + str(int(m.group(2)) + d), s, count=1)
page.write_text(s, encoding="utf-8")
print("전체 설정 %d → %d (웹 메뉴 밖 %d)" % (old_cnt, total, len(rest)))
