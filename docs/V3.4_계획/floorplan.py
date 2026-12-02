# V3.4 floor plan concept: two V3.3 sets side by side (Stator x0-170, Rotor x170-340), one battery input at the left
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams['font.family'] = 'Malgun Gothic'
fig, ax = plt.subplots(figsize=(15, 6.6))
def box(x1, y1, x2, y2, fc, t='', ec='k', fs=8, a=1.0, ls='-'):
    ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fc=fc, ec=ec, alpha=a, ls=ls, lw=1))
    if t: ax.text((x1 + x2) / 2, (y1 + y2) / 2, t, ha='center', va='center', fontsize=fs)
box(0, 0, 340, 125, '#f4f1e8')
box(0, 0, 170, 125, 'none', '', ec='#4a7', ls='--'); box(170, 0, 340, 125, 'none', '', ec='#47a', ls='--')
ax.text(85, 64, 'Stator 세트 (V3.3 그대로, 부품 번호 그대로)', ha='center', fontsize=10, color='#2a6')
ax.text(255, 64, 'Rotor 세트 (V3.3 그대로, 부품 번호 +100)', ha='center', fontsize=10, color='#26a')
for off, tag in ((0, 0), (170, 100)):
    for x in (53, 67, 115, 129):      # top row bridge FETs Q7-Q10
        box(off + x, 8.6, off + x + 10.5, 13.5, '#555', '')
    for x in (58, 74, 122, 138):      # bottom row Q5,Q6,Q3,Q4
        box(off + x, 113.5, off + x + 10.5, 118.4, '#555', '')
    box(off + 90.5, -1, off + 112.4, 28, '#e9c46a', 'J%d 모터B' % (5 + tag), fs=7)
    box(off + 87.6, 97, off + 109.5, 126, '#e9c46a', 'J%d 모터A' % (4 + tag), fs=7)
    y2 = 107 if tag == 0 else 114
    box(off + 28, y2 - 42, off + 51, y2, '#a8dadc', 'C%d·C%d\n470µF%s' % (1 + tag, 2 + tag, '\n(6mm 위로)' if tag == 0 else ''), fs=7)
# reverse FETs: 4 in parallel at the left (top pair = Stator Q1/Q2 as now, bottom pair = Rotor Q101/Q102 moved)
for x in (11, 25):
    box(x, 8.6, x + 10.5, 13.5, '#c1121f', ''); box(x, 113.5, x + 10.5, 118.4, '#c1121f', '')
ax.text(23, 18, '역접 FET Q1·Q2', ha='center', fontsize=7, color='#c1121f')
ax.text(23, 110, '역접 FET Q101·Q102 (옮김)', ha='center', fontsize=7, color='#c1121f')
box(2, 55, 15, 68, '#222', ''); ax.text(8.5, 52, 'BAT-', ha='center', fontsize=8, weight='bold')
box(22, 55, 35, 68, '#c1121f', ''); ax.text(28.5, 52, 'BAT+', ha='center', fontsize=8, weight='bold')
ax.text(18, 72, 'REDCUBE M6 ×2\n(250A)', ha='center', fontsize=7)
box(0, 15, 18, 112, '#888', '', a=0.25)
ax.text(-2, 85, 'BAT_N 띠(F·B)', rotation=90, fontsize=7, ha='right', va='center')
# seam: ESP connectors on the top edge
box(146, -1, 174, 12, '#2a9d8f', 'J3 (Stator ESP 신호)', fs=7)
box(178, -1, 200, 12, '#f4a261', 'J2 12V/3V3 (공통 1개)', fs=6.5)
box(322, 74.5, 346, 103, '#2a9d8f', 'J103\n(Rotor\nESP)', fs=7)
box(140, 15, 172, 40, '#ffb3b3', '', a=0.6); ax.text(156, 27.5, 'In2 48V 띠\n(Rotor로 가는 길)', ha='center', fontsize=6.5)
for (x, y) in ((5, 5), (335, 5), (5, 120), (335, 120), (215, 5), (170, 120)):
    ax.add_patch(plt.Circle((x, y), 1.7, fc='white', ec='k'))
ax.annotate('', xy=(330, 30), xytext=(40, 30), arrowprops=dict(arrowstyle='->', color='#c1121f', lw=1.5))
ax.text(250, 33, '48V 전류: In2 48V 판(거의 전면) 따라 오른쪽으로', fontsize=7, color='#c1121f')
ax.set_xlim(-12, 350); ax.set_ylim(130, -8); ax.set_aspect('equal')
ax.set_title('V3.4 배치 안 (340×125mm, 윗면에서 봄) — 왼쪽 Stator · 오른쪽 Rotor, 배터리 입력 하나', fontsize=11)
ax.set_xticks(range(0, 341, 20)); ax.set_yticks(range(0, 126, 25)); ax.grid(alpha=0.2)
plt.tight_layout(); plt.savefig('V3.4_배치안.png', dpi=110)
