"""Plot the Keck correlation map and the orbit fitted without Keck data."""
import argparse
from datetime import datetime
from pathlib import Path

import matplotlib as mpl
mpl.use('Agg')
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.lines import Line2D
import numpy as np

from orbit import ROOT, RATIO, fit, read, velocity

BG, INK, SOFT, DIM, RULE = '#10171e', '#f4f3ed', '#c4cdd5', '#a8b7c1', '#394752'
CYAN, GOLD = '#72d9e8', '#ffbc68'
SERIF, MONO = 'DejaVu Serif', 'DejaVu Sans Mono'


def plot(folder, destination):
    rows = read(folder / 'measurements.csv')
    profiles = read(folder / 'profiles.csv')
    jd, primary, center = np.array([[float(r[k]) for k in ('jd', 'primary', 'center')]
                                    for r in rows]).T
    split = np.array([bool(r['blue'] and r['red']) for r in rows])
    z = fit()  # Historical and Gaia primary velocities only.
    pred = z[6] - RATIO * (velocity(z, jd) - z[6])
    mpl.rcParams.update({
        'font.family': 'DejaVu Sans', 'font.size': 13.5, 'text.color': INK,
        'axes.facecolor': BG, 'axes.edgecolor': RULE, 'axes.labelcolor': SOFT,
        'xtick.color': DIM, 'ytick.color': DIM, 'axes.linewidth': 0.7,
    })
    fig = plt.figure(figsize=(10.8, 10.1), dpi=156, facecolor=BG)

    def label(x, y, text, size=13.3, color=SOFT, align='left', family=MONO):
        fig.text(x, y, text, va='center', ha=align, color=color, size=size, family=family)

    label(.05, .947, 'HIP 4754', 25, INK, family=SERIF)
    count = sum(int(r['exposures']) for r in rows)
    label(.949, .948, f'Keck / NIRSPEC     {count} exposures', align='right')
    label(.05, .884, 'Date (UT)', 12.7, DIM)
    label(.95, .884, 'Gap (km/s)', 12.7, DIM, 'right')
    label(.497, .884, 'Predicted center', 13.5, GOLD, 'center')

    # Shift each measured profile by its independently predicted velocity.
    # Only interpolate along velocity, never between visits.
    ax = fig.add_axes([.19, .615, .614, .242])
    v = np.linspace(-52, 52, 1051)
    heat, peaks = [], []
    for i, (row, ref) in enumerate(zip(rows, pred)):
        speed, corr = np.array([[float(p['velocity']), float(p['correlation'])]
                                for p in profiles if p['date'] == row['date']]).T
        heat.append(np.interp(v + ref, speed, corr))
        fields = ('blue', 'red') if split[i] else ('center',)
        peaks.extend((float(row[k]) - ref, i) for k in fields)
    cmap = LinearSegmentedColormap.from_list('correlation', [
        (0, '#05090e'), (.23, '#0f1a23'), (.33, '#213746'), (.47, '#557186'),
        (.59, '#a7bdcd'), (.68, '#d7e2e8'), (1, '#fff8df')])
    norm = Normalize(-.21, .45)
    dv = (v[1] - v[0]) / 2
    ax.imshow(heat, extent=(v[0]-dv, v[-1]+dv, len(rows)-.5, -.5),
              aspect='auto', origin='upper', interpolation='nearest', cmap=cmap, norm=norm)
    ax.set_yticks([])
    ax.set_xticks([-40, -20, 0, 20, 40], ['−40', '−20', '0', '+20', '+40'])
    ax.tick_params(length=3, pad=6)
    ax.set_xlabel('Velocity relative to the predicted center (km/s)', labelpad=7, size=14.3)
    for i, row in enumerate(rows):
        if i:
            ax.axhline(i-.5, color=BG, lw=2)
        date = datetime.strptime(row['date'], '%Y%m%d').strftime('%d %b %Y')
        gap = f"{float(row['separation']):.1f}" if split[i] else 'Blend'
        y = .615 + .242 * (1 - (i+.5) / len(rows))
        label(.05, y, date, 13.4)
        label(.925, y, gap, 14.2, INK if split[i] else GOLD, 'right')
    ax.axvline(0, color=GOLD, lw=1.15, dashes=(3, 3), alpha=.86)
    px, py = np.array(peaks).T
    ax.scatter(px, py-.31, marker='v', s=54, c=INK, linewidths=1.05, edgecolors=BG)
    label(.05, .513, 'Match to a cool star’s spectrum', 14, family='DejaVu Sans')
    bar = fig.add_axes([.596, .5065, .28, .013])
    bar.imshow(np.linspace(norm.vmin, norm.vmax, 512)[None, :], cmap=cmap,
               norm=norm, aspect='auto')
    bar.axis('off')
    label(.58, .513, '−0.21', 12.5, DIM, 'right')
    label(.89, .513, '0.45', 12.5, DIM)
    fig.add_artist(Line2D([.05, .95], [.471, .471], color=RULE, lw=.85))

    # Use the actual dates to preserve the variable argument of periastron.
    label(.05, .421, f'The {z[0]:.0f}-day orbit', 20, INK, family=SERIF)
    label(.95, .421, f"Latham + Gaia    {len(read(ROOT / 'primary.csv'))} velocities", align='right')
    ax = fig.add_axes([.143, .121, .801, .245])
    j0 = 2451545.0 - mdates.date2num(datetime(2000, 1, 1, 12))
    t = np.linspace(jd.min()-38, jd.max()+38, 1000)
    curve = velocity(z, t)
    ax.set_xlim(t[0]-j0, t[-1]-j0)
    ax.set_ylim(-111, -61)
    ax.set_yticks([-110, -100, -90, -80, -70])
    ax.set_ylabel('Radial velocity (km/s)', size=13, labelpad=9)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.tick_params(axis='both', length=0, pad=9)
    ax.spines[:].set_visible(False)
    ax.grid(axis='y', color=RULE, lw=.65, alpha=.72)
    ax.axhline(z[6], color='#738392', lw=.85)
    for line, observed, mask, color in [
        (curve, primary, np.ones(len(rows), dtype=bool), CYAN),
        (z[6] - RATIO * (curve - z[6]), center, split, GOLD),
    ]:
        ax.plot(t-j0, line, color=color, lw=2.35, zorder=2)
        ax.scatter(jd[mask]-j0, observed[mask], s=76, c=color, edgecolors=BG, lw=1.5, zorder=3)
    ax.scatter(jd[~split]-j0, center[~split], s=81, facecolors=BG, edgecolors=GOLD,
               marker='D', lw=1.7, zorder=3)
    for x, name, color, shape in [
        (.118, 'Bright star', CYAN, 'o'), (.397, 'Pair midpoint', GOLD, 'o'),
        (.713, 'Blended signal', GOLD, 'D'),
    ]:
        fig.add_artist(Line2D([x], [.034], marker=shape, ms=7.6, mew=1.55,
                              mfc=BG if shape == 'D' else color, mec=color, ls=''))
        label(x+.022, .034, name, 14.1, SOFT, family='DejaVu Sans')
    destination.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(destination, format='webp', pil_kwargs={'quality': 94, 'method': 6})
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, default=Path('hip4754.webp'))
    args = parser.parse_args()
    plot(args.input, args.out)
