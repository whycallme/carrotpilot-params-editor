"""당근웹(carrot-wip) carrot_settings.json 의 menu 로 index.html 의 트리를 다시 만든다.

사용: python sync_tree.py [carrot_settings.json 경로]   (없으면 GitHub carrot-wip 에서 내려받음)
- CarrotPilot 메뉴는 '당근웹 설정 > CarrotPilot' 아래로, Device 탭 노출은 'Device' 아래로 옮긴다.
- 웹 menu 에 없는 항목은 CarrotPilot 안의 '웹 메뉴에 없음' 노드로 모은다. 몇 번 돌려도 결과가 같다.
"""
import sys
sys.stdout.reconfigure(encoding="utf-8")
import html, json, re, urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/ajouatom/openpilot/carrot-wip/openpilot/selfdrive/carrot_settings.json"
page = Path(__file__).with_name("index.html")
s = page.read_text(encoding="utf-8")
cs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else urllib.request.urlopen(URL).read().decode("utf-8"))

META = json.loads(re.search(r"^const META=(\{.*\});$", s, re.M).group(1))
stem_of = {}
for st, m in META.items():
    stem_of.setdefault(m["p"], st)


def collect(text):
    """depth(0=최상위)와 이름별로 details 블록 전체를 모은다."""
    stack, out = [], {}
    for m in re.finditer(r"<details\b|</details>", text):
        if m.group(0) == "<details":
            start = m.start()
            depth = len(stack)
            seg = text[m.start():m.start() + 4000]
            nm = re.search(r'<span class="nm">(.*?)</span>', seg, re.S)
            stack.append([start, depth, nm.group(1) if nm else ""])
        elif stack:
            start, depth, nm = stack.pop()
            out[(depth, nm)] = text[start:m.end()]
    return out


def cnt(block):
    return int(re.search(r'<span class="cnt">(\d+)</span>', block, re.S).group(1))


def set_cnt(block, n):
    return re.sub(r'(<span class="cnt">)\d+(</span>)', lambda m: m.group(1) + str(n) + m.group(2), block, count=1)


def leafrows(block):
    return re.findall(r'<div class="leafrow(?: extleaf)?">(?:(?!</div>).)*</div>', block)


def row_of(block, doc):
    for r in leafrows(block):
        if f'data-doc="{doc}"' in r:
            return r
    raise KeyError(doc)


def node(name, n, inner, open_attr=""):
    return ('<details class="node"%s><summary><span class="caret"></span><span class="nm">%s</span>'
            '<span class="agg"></span><span class="cnt">%d</span></summary><div class="ch">%s</div></details>'
            % (open_attr, html.escape(name), n, inner))


blocks = collect(s)
if (1, "당근웹 설정") in blocks:
    print("이미 v1.4 구조입니다.")
    raise SystemExit(0)

settings_old = blocks.get((1, "설정 이해하기"))
carrot_old = blocks.get((2, "전체 설정"))
device_old = blocks.get((0, "장치 설정(Device 탭)"))
if not (settings_old and carrot_old and device_old):
    print("예상 구조(설정 이해하기/전체 설정/장치 설정)를 찾지 못했습니다.")
    raise SystemExit(1)

guide = leafrows(settings_old[settings_old.index(carrot_old) + len(carrot_old):])
device_rows = leafrows(device_old)
if len(guide) != 5:
    print("경고: 가이드 잎", len(guide))
if len(device_rows) != 5:
    print("경고: Device 잎", len(device_rows))

info = row_of(device_old, "RAW:LanguageSetting")
toggles = [r for r in device_rows if "RAW:LanguageSetting" not in r]
if len(toggles) != 4:
    print("경고: 토글 잎", len(toggles))

carrot_new = carrot_old.replace('<span class="nm">전체 설정</span>', '<span class="nm">CarrotPilot</span>', 1)
info_node = node("정보", 1, info)
toggle_node = node("토글", len(toggles), "".join(toggles))
device_new = node("Device", len(device_rows),
    '<div class="tip">Carrot Web의 Device 탭(정보/네트워크/토글/소프트웨어/개발자)에 노출되는 28개 중 5개입니다. '
    '나머지 그룹·항목은 이 도구의 28개 문서 범위 밖입니다.</div>'
    + info_node
    + node("네트워크", 0, '<div class="tip">이 28개 문서에는 네트워크 항목이 없습니다.</div>')
    + toggle_node
    + node("소프트웨어", 0, '<div class="tip">이 28개 문서에는 소프트웨어 항목이 없습니다.</div>')
    + node("개발자", 0, '<div class="tip">이 28개 문서에는 개발자 항목이 없습니다.</div>'), ' open')
settings_new = ('<details class="node" open=""><summary><span class="caret"></span><span class="nm">당근웹 설정</span>'
    '<span class="agg"></span><a class="ext" href="https://github.com/ajouatom/openpilot/blob/carrot-wip/docs/user/ko/settings.md" target="_blank" rel="noopener" title="원문 링크">↗</a>'
    '<span class="cnt">%d</span></summary><div class="ch">%s%s%s</div></details>'
    % (len(guide) + cnt(carrot_old) + len(device_rows), "".join(guide), carrot_new, device_new))

a = s.index(settings_old)
b = a + len(settings_old)
s = s[:a] + settings_new + s[b:]

# 옛 최상위 '장치 설정(Device 탭)' 제거
blocks = collect(s)
device_old2 = blocks.get((0, "장치 설정(Device 탭)"))
if device_old2:
    da = s.index(device_old2)
    db = da + len(device_old2)
    s = s[:da] + s[db:]

# 사용 설명서 개수 +Device 5
blocks = collect(s)
us = blocks.get((0, "사용 설명서"))
if us:
    ua = s.index(us)
    ub = ua + len(us)
    s = s[:ua] + set_cnt(us, cnt(us) + len(device_rows)) + s[ub:]

page.write_text(s, encoding="utf-8")
print("전체 설정 %d → CarrotPilot %d / Device %d / 당근웹 설정 %d / 사용 설명서 %d"
      % (cnt(carrot_old), cnt(carrot_old), len(device_rows),
         len(guide) + cnt(carrot_old) + len(device_rows),
         cnt(blocks.get((0, "사용 설명서"), "")) + len(device_rows) if blocks.get((0, "사용 설명서")) else 0))