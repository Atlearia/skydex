"""Draw the measured correlations and the independent orbit prediction."""
import argparse
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from orbit import ROOT, compare, read


def plot(folder, destination):
    rows, pred = compare(folder)
    curves = read(folder / 'profiles.csv')
    bg, fg, pale = '#0c1829', '#f3f6fa', '#b6cadd'
    blue, amber, green = '#79bbff', '#ffbc65', '#50e6c6'
    fig = plt.figure(figsize=(9, 7.7), dpi=144, facecolor=bg)
    fig.text(.045, .931, 'HIP 4754', color=fg, weight='bold', size=21)
    fig.text(.95, .939, 'KECK  /  NIRSPEC', ha='right', color=pale, size=11, weight='bold')
    fig.text(.045, .882, 'Two cool-star signals separate on five of six nights', size=15, color=fg)
    handles = [
        Line2D([], [], lw=2, color=blue, label='Template correlation'),
        Line2D([], [], ls='', marker='v', color=amber, ms=7, label='Fitted velocity'),
        Line2D([], [], lw=1.6, ls='--', color=green, label='Predicted center')
    ]
    fig.legend(handles=handles, loc='center left', bbox_to_anchor=(.034, .828),
               frameon=False, labelcolor=pale, ncol=3, fontsize=11, columnspacing=1.7)
    fig.text(.947, .765, 'Gap (km/s)', ha='right', color=pale, size=10)
    fig.text(.045, .765, 'Date (UT)', color=pale, size=10)
    for i, (row, predicted) in enumerate(zip(rows, pred)):
        data = np.array([[float(r['velocity']), float(r['correlation'])]
                         for r in curves if r['date']==row['date']])
        y = .653 - i*.104
        ax = fig.add_axes([.211, y, .603, .101], facecolor=bg)
        ax.set(xlim=(-160,-10), ylim=(-.24,.56), yticks=[], xticks=np.arange(-150,0,25))
        ax.spines[:].set_visible(False)
        ax.tick_params(axis='x', colors=pale, labelsize=10, length=0, labelbottom=i==5)
        ax.grid(axis='x', color='#203549', lw=.8)
        ax.axhline(0, color='#476078', lw=.7)
        ax.axvline(predicted, color=green, lw=1.5, dashes=(3,2))
        ax.plot(*data.T, color=blue, lw=1.65)
        cols = ['blue','red'] if row['blue'] else ['center']
        for field in cols:
            v = float(row[field])
            h = np.interp(v, *data.T)
            ax.plot(v, h+.075, marker='v', color=amber, ms=6)
        date = datetime.strptime(row['date'], '%Y%m%d').strftime('%d %b %Y')
        gap = f"{float(row['separation']):.1f}" if row['separation'] else 'Blend'
        fig.text(.045, y+.038, date, fontsize=11, color=fg, va='center')
        fig.text(.947, y+.038, gap, fontsize=12, ha='right', va='center', color=amber)
        if i in (0,5):
            for value in (0, .4):
                ax.text(-162, value, f'{value:g}', color=pale, va='center', ha='right', fontsize=8)
    fig.text(.514, .067, 'Barycentric radial velocity (km/s)', color=fg, ha='center', size=11)
    fig.text(.045, .022, 'Shared correlation scale. Predicted centers use only historical and Gaia velocities.',
             color=pale, size=9.5)
    destination.parent.mkdir(exist_ok=True, parents=True)
    fig.savefig(destination, format='webp', pil_kwargs={'quality': 89, 'method': 6})
    plt.close(fig)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path, default=Path('hip4754.webp'))
    args = parser.parse_args()
    plot(args.input, args.out)
