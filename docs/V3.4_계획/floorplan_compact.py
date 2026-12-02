# V3.4 compact concept: fresh layout, ~200 x 135 mm. Same parts/circuit as V3.3 x2 + common input.
# Each long edge: reverse FET pair + two H-bridges (HS/LS legs either side of the motor XT90), TO-220 pitch 12.7 on one heatsink bar.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
plt.rcParams['font.family'] = 'Malgun Gothic'
W, H = 200, 135
fig, ax = plt.subplots(figsize=(12, 8.4))
def box(x1, y1, x2, y2, fc, t='', fs=7, a=1.0, ec='k', ls='-'):
    ax.add_patch(Rectangle((x1, y1), x2 - x1, y2 - y1, fc=fc, ec=ec, alpha=a, ls=ls, lw=1))
    if t: ax.text((x1 + x2) / 2, (y1 + y2) / 2, t, ha='center', va='center', fontsize=fs)
box(0, 0, W, H, '#f4f1e8')
P = 12.7
def row(y, top, names):
    x = 5
    out = []
    # reverse FET pair
    for i in range(2):
        box(x, y, x + 10.4, y + 4.9, '#c1121f'); x += P
    x += 4
    for setname, legs, mot in names:
        x0 = x
        for k in range(2):
            box(x, y, x + 10.4, y + 4.9, '#555'); x += P
        xm = x + 0.5
        box(xm, (y - 9 if top else y - 9), xm + 21.9, (y + 20 if top else y + 20), '#e9c46a', mot, fs=6.5) if False else None
        box(xm, -1 if top else H - 28, xm + 21.9, 28 if top else H + 1, '#e9c46a', mot, fs=6.5)
        x = xm + 21.9 + 1.5
        for k in range(2):
            box(x, y, x + 10.4, y + 4.9, '#555'); x += P
        box(x0, (y + 6) if top else (y - 36), x, (y + 40) if top else (y - 2), '#cfe8cf' if setname == 'S' else '#cfd8f0', '', a=0.5)
        ax.text((x0 + x) / 2, (y + 33) if top else (y - 29), legs, ha='center', fontsize=7)
        x += 3
    return x
xe1 = row(8.6, True, [('S', 'Stator B상\n(드라이버·게이트 뒷면)', 'J5'), ('R', 'Rotor B상', 'J105')])
xe2 = row(H - 13.5, False, [('S', 'Stator A상', 'J4'), ('R', 'Rotor A상', 'J104')])
ax.text(18, 19, '역접 FET ×2', fontsize=6.5, color='#c1121f', ha='center')
ax.text(18, H - 17, '역접 FET ×2', fontsize=6.5, color='#c1121f', ha='center')
# middle band
box(2, 58, 15, 71, '#222'); ax.text(8.5, 55.5, 'BAT-', ha='center', fontsize=7, weight='bold')
box(2, 74, 15, 87, '#c1121f'); ax.text(8.5, 90, 'BAT+', ha='center', fontsize=7, weight='bold')
for i, x in enumerate((22, 47, 112, 137)):
    box(x, 52, x + 23.6, 72, '#a8dadc', '470µF', fs=6.5)
box(72, 52, 106, 90, '#fde2e4', '공통 12V/3V3\n켤 때 지연 ×2\n(U9, U109)', fs=6.5)
box(165, 50, 186, 92, '#e0e0e0', '입력 필터\nStator·Rotor\n(뒷면)', fs=6.5)
box(188, 36, 202, 64, '#2a9d8f', 'J3\nStator', fs=6.5)
box(188, 66, 202, 94, '#2a9d8f', 'J103\nRotor', fs=6.5)
box(188, 96, 202, 118, '#f4a261', 'J2\n12V', fs=6.5)
for (x, y) in ((4, 4), (W - 4, 4), (4, H - 4), (W - 4, H - 4)):
    ax.add_patch(plt.Circle((x, y), 1.7, fc='white', ec='k'))
ax.set_xlim(-5, W + 8); ax.set_ylim(H + 6, -6); ax.set_aspect('equal')
ax.set_title('V3.4 압축안 개념 (약 %d×%d mm, 윗면) — 부품·회로는 V3.3 그대로, 배치·배선은 새로' % (W, H), fontsize=11)
ax.set_xticks(range(0, W + 1, 20)); ax.set_yticks(range(0, H + 1, 25)); ax.grid(alpha=0.2)
print('row ends', round(xe1, 1), round(xe2, 1))
plt.tight_layout(); plt.savefig('V3.4_압축안.png', dpi=110)
