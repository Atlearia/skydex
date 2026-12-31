"""Replot the June 1996 UCLES velocity scan and all 32 wavelength blocks.

Run python3 figure.py next to profiles.csv, predictions.csv, blocks.csv and
audit.py. Requires NumPy, Matplotlib, Pillow with WebP and the audit dependencies.
Output is a zoom on the central part of the unmodified scan. No image input.
"""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from audit import maxima

HERE = Path(__file__).resolve().parent


def draw():
    s = np.genfromtxt(HERE / 'profiles.csv', names=True, delimiter=',')
    v = s['km_s']
    block = np.loadtxt(HERE / 'blocks.csv', delimiter=',', skiprows=1)
    g, d = block[:, 1:].T.reshape(2, 32, len(v))
    assert np.array_equal(v, block[:, 0]) and np.all(d > 0)
    assert np.allclose(g.sum(0) / np.sqrt(d.sum(0)), s['star'], atol=1e-8)
    peak, sky = maxima(v, np.stack([s['star'], s['sky']]))
    j = np.argmax(s['star'])
    pos = np.count_nonzero(g[:, j] > 0)
    with (HERE / 'predictions.csv').open() as f:
        base = next(r for r in csv.DictReader(f) if r['case'] == 'base')
    pred = (float(base['H1']) + float(base['H2'])) / 2
    assert (round(peak, 2), round(sky, 2), round(pred, 2), pos) == (28.01, 11.21, 29.28, 30)
    ink, muted, faint = '#F3F4EF', '#B4C4D0', '#89A1B2'
    bg, grid, warm, cool = '#101922', '#2C3B48', '#FFBB67', '#5ED3E0'
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 13,
                         'axes.unicode_minus': True, 'text.color': ink,
                         'axes.labelcolor': muted, 'xtick.color': muted,
                         'ytick.color': muted, 'axes.facecolor': bg})
    fig = plt.figure(figsize=(12.8, 8.0), facecolor=bg, dpi=120)
    def txt(x, y, t, size, color=ink, **kwargs):
        return fig.text(x, y, t, fontsize=size, color=color, va='center', **kwargs)
    txt(.054, .935, 'NSV 19992', 23, weight='bold')
    txt(.948, .933, '7 JUNE 1996    /    AAT  ·  UCLES', 13, muted, ha='right',
        family='DejaVu Sans Mono')
    fig.add_artist(plt.Line2D([.054, .948], [.88, .88], lw=1, color='#394B59'))
    x0, x1 = -60.75, 90.75
    left, width = .101, .847
    a = fig.add_axes([left, .455, width, .365], xlim=(x0, x1), ylim=(-4, 9.5))
    ticks = np.arange(-60, 91, 15)
    a.set_xticks(ticks)
    a.set_yticks([-4, 0, 4, 8])
    a.set_ylabel('Template match score', fontsize=13.0, labelpad=11)
    a.tick_params(axis='x', labelbottom=False, length=0)
    a.tick_params(axis='y', length=0, pad=10)
    for sp in a.spines.values():
        sp.set_visible(False)
    a.grid(axis='both', color=grid, linewidth=.7, zorder=-1)
    a.axhline(0, color='#657785', lw=.85, zorder=1)
    a.axvline(pred, color='#F5F3DD', lw=1.25, ls=(0, (3, 3)), alpha=.92)
    for curve, vx, col in [('sky', sky, cool), ('star', peak, warm)]:
        a.plot(v, s[curve], color=col, linewidth=2.65, solid_capstyle='round')
        a.plot(v, s[curve], color=col, marker='o', ms=2.7, lw=0)
        a.plot(vx, s[curve].max(), 'o', mfc=bg, mec=col, mew=2.1, ms=7.3, zorder=8)
    # Peak labels are parabolic estimates, not the nearest grid samples.
    a.plot([-9, sky-2], [7.54, 7.54], lw=1.0, color=cool, alpha=.9)
    a.text(-11, 7.54, f'Sky  {sky:+.2f}', color=cool, weight='bold', ha='right', va='center', fontsize=15)
    a.plot([peak+2, 43], [6.73, 6.73], lw=1.0, color=warm)
    a.text(45, 6.73, f'Faint star  {peak:+.2f}', color=warm, weight='bold', va='center', fontsize=15)
    a.plot([pred, 43], [4.57, 4.57], lw=1, color=muted, ls=(0, (3, 3)))
    a.text(45, 4.57, f'Orbit prediction  {pred:+.2f}', color=ink, va='center', fontsize=13)
    # Show each signed matched-filter score on a shared linear color scale.
    im = fig.add_axes([left, .186, width, .211], xlim=(x0, x1))
    cm = LinearSegmentedColormap.from_list('block',
            ['#435B82', '#273B53', '#13212C', '#956440', '#FFD38B'])
    im.imshow(g / np.sqrt(d), aspect='auto', interpolation='nearest',
              extent=(v[0]-.75, v[-1]+.75, 32.5, .5), vmin=-3, vmax=3, cmap=cm)
    im.set_yticks([1, 16, 32])
    im.set_ylabel('Wavelength block', fontsize=12.5, labelpad=10)
    im.set_xticks(ticks)
    im.tick_params(length=0, pad=9, labelsize=12)
    im.set_xlabel('Velocity relative to the eclipsing pair (km/s)', fontsize=14, labelpad=10)
    for sp in im.spines.values():
        sp.set_visible(False)
    im.plot(v[j], .4, 'v', color=warm, ms=7, clip_on=False)
    txt(.101, .044, f'{pos} of 32 blocks are positive at the peak grid point ({v[j]:+.1f} km/s)', 12.5, ink)
    txt(.751, .044, '−3', 11, muted, ha='right')
    txt(.915, .044, '+3', 11, muted)
    cb = fig.add_axes([.761, .036, .144, .016])
    cb.imshow(np.arange(256)[None, :], cmap=cm, aspect='auto')
    cb.set_axis_off()
    txt(.833, .066, 'Block score', 10, muted, ha='center')
    target = HERE.parents[1] / 'assets' / HERE.name / 'velocity.webp'
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target, dpi=130, format='webp', pil_kwargs={'quality': 92, 'method': 6})
    plt.close(fig)
    assert target.stat().st_size <= 150 * 1024
    print(target.name, target.stat().st_size, 'bytes')


if __name__ == '__main__':
    draw()
