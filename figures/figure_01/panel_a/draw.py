#!/usr/bin/env python3
"""Render Figure 1a from the ages and sampling counts recorded below."""

import argparse
from pathlib import Path
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Polygon, Rectangle


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).resolve().parent / "outputs")
    parser.add_argument("--font", default="Arial", help="Installed font family")
    args = parser.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    family = args.font
    try:
        font_manager.findfont(font_manager.FontProperties(family=[family]),
                              fallback_to_default=False)
    except ValueError:
        warnings.warn(f"{family} unavailable. Using DejaVu Sans. Text metrics may differ.")
        family = "DejaVu Sans"
    matplotlib.rcdefaults()
    matplotlib.rcParams.update({"ps.fonttype": 42, "pdf.fonttype": 42, "font.family": family})
    print(f"Matplotlib {matplotlib.__version__}, font {family}, output {out}")


    fig=plt.figure(figsize=(19.5,12.2),facecolor='white')
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1950); ax.set_ylim(1220,0); ax.axis('off')
    # Triangle bases retain their existing page position.
    PRESENT_Y = 1027
    CUT_Y = 982
    def y(age):
        if age == 0: return PRESENT_Y
        assert 150 <= age <= 550
        return 145 + (550-age) * (CUT_Y-145) / 400
    ink='#263442'; muted='#52616d'
    def text(x,yy,s,size=12,**kw): return ax.text(x,yy,s,fontsize=size,color=ink,va='center',**kw)
    text(65,48,'Ancestral vertebrate phylogeny',24,weight='bold')
    ax.text(65,83,'ROADIES-derived ancestral ages | million years before present (Ma)',fontsize=12,color=muted,va='center')
    periods = [
        ('Ediacaran', 550, 539, '#e2e4e7'),
        ('Cambrian', 539, 487, '#b8cba0'),
        ('Ordovician', 487, 443, '#8bbfad'),
        ('Silurian', 443, 420, '#b5d4bc'),
        ('Devonian', 420, 359, '#d9b783'),
        ('Carboniferous', 359, 299, '#a6c7c4'),
        ('Permian', 299, 252, '#d99d91'),
        ('Triassic', 252, 201, '#b4a5c5'),
        ('Jurassic', 201, 150, '#9ac6d8'),
    ]
    for name,old,young,col in periods:
        ax.add_patch(Rectangle((133,y(old)),151,y(young)-y(old),facecolor=col,edgecolor='white',lw=1))
        text(208.5,(y(old)+y(young))/2,name,10 if name=='Ediacaran' else 11,ha='center')
        ax.plot([335,1860],[y(young),y(young)],color='#e4e8ec',lw=.65,zorder=0)
    for name,old,young,col in [('Precambrian',550,539,'#cbd0d6'),('Paleozoic',539,252,'#b7c6aa'),('Mesozoic',252,150,'#abc6cf')]:
        ax.add_patch(Rectangle((65,y(old)),67,y(young)-y(old),facecolor=col,edgecolor='white',lw=1))
        if name=='Precambrian': text(98,(y(old)+y(young))/2,'Precam.',8,ha='center')
        else: text(98,(y(old)+y(young))/2,name,12,ha='center',rotation=90,weight='bold')
    text(98,122,'Era',11,ha='center',weight='bold'); text(208,122,'Period',11,ha='center',weight='bold'); text(312,122,'Ma',11,ha='center',weight='bold')
    ax.plot([335,335],[y(550),y(150)],color=ink,lw=1)
    for age in list(range(550,149,-25)):
        ax.plot([329,335],[y(age),y(age)],color=ink,lw=1)
        text(321,y(age),str(age),10,ha='right')
    # Double break on the age axis only, followed by present time.
    ax.plot([335,335],[CUT_Y,996],color=ink,lw=1)
    ax.plot([335,335],[1016,PRESENT_Y],color=ink,lw=1)
    for yy in (1002,1010):
        ax.plot([328,342],[yy+3,yy-3],color=ink,lw=1.5)
    ax.plot([329,335],[PRESENT_Y,PRESENT_Y],color=ink,lw=1)
    text(321,PRESENT_Y,'0',10,ha='right')
    text(208,PRESENT_Y,'Present',10,ha='center')
    # A pruned tree: only the selected clades are drawn.
    # Only tip x coordinates are fixed. Internal nodes are centered below.
    tip_x = {'Mammalia': 500, 'Sauropsida': 780, 'Amphibia': 1000,
             'Coelacanth': 1180, 'Actinopterygii': 1440, 'Chondrichthyes': 1710}
    edges = [
        ('Chordata', 'Vertebrata'),
        ('Vertebrata', 'Gnathostomata'),
        ('Gnathostomata', 'Euteleostomi'),
        ('Gnathostomata', 'Chondrichthyes'),
        ('Euteleostomi', 'Sarcopterygii'),
        ('Sarcopterygii', 'Tetrapoda'),
        ('Sarcopterygii', 'Coelacanth'),
        ('Euteleostomi', 'Actinopterygii'),
        ('Tetrapoda', 'Amniota'),
        ('Tetrapoda', 'Amphibia'),
        ('Amniota', 'Sauropsida'),
        ('Amniota', 'Mammalia'),
    ]
    # Available reconstructions column B (ROADIES / Siavash), read 2026-12-14.
    # Use the ages as displayed to the nearest million years in the spreadsheet.
    roadies_ages = {
        'Chordata': 540, 'Vertebrata': 510, 'Gnathostomata': 441,
        'Euteleostomi': 427, 'Sarcopterygii': 401, 'Tetrapoda': 341,
        'Actinopterygii': 329, 'Amniota': 321, 'Amphibia': 295,
        'Sauropsida': 267, 'Mammalia': 175, 'Chondrichthyes': 400,
    }
    nodes = {name: (tip_x.get(name), age) for name, age in roadies_ages.items()}
    nodes['Coelacanth'] = (tip_x['Coelacanth'], roadies_ages['Sarcopterygii'])
    for parent,child in edges:
        assert nodes[parent][1] >= nodes[child][1], (parent,child)
    # Center each branching node between its immediate descendants.
    children = {}
    for parent, child in edges:
        children.setdefault(parent, []).append(child)

    def center_node(name):
        descendants = children.get(name, [])
        if descendants:
            x = sum(center_node(child) for child in descendants) / len(descendants)
            nodes[name] = (x, nodes[name][1])
        return nodes[name][0]

    center_node('Chordata')
    for parent, descendants in children.items():
        if len(descendants) == 2:
            assert abs(nodes[parent][0] - sum(nodes[c][0] for c in descendants)/2) < 1e-9
    for a,b in edges:
        xa,aa=nodes[a]; xb,ab=nodes[b]
        ax.plot([xa,xb,xb],[y(aa),y(aa),y(ab)],color=ink,lw=2,solid_capstyle='round',zorder=3)
    # A short root stem and two schematic branches without present-day counts.
    line = dict(color=ink, lw=2, solid_capstyle='round', zorder=3)
    root_x, root_age = nodes['Chordata']
    ax.plot([root_x, root_x], [y(root_age) - 30, y(root_age)], **line)
    for parent, label in [('Chordata', 'Cephalochordata'),
                          ('Vertebrata', 'Cyclostomata')]:
        x, age = nodes[parent]
        end_x = x + 155
        ax.plot([x, end_x], [y(age), y(age)], **line)
        text(end_x + 12, y(age), label, 11.5, ha='left', bbox=dict(fc='white', ec='none', pad=2))

    # Schematic whole-genome duplications at branch midpoints.
    x, age = nodes['Vertebrata']
    for neighbor in ('Chordata', 'Gnathostomata'):
        midpoint = (y(age) + y(nodes[neighbor][1])) / 2
        ax.plot(x, midpoint, 'o', ms=6, color='#dc2027', mew=0, zorder=6)

    colors = {
        'Mammalia': '#b8785a',
        'Sauropsida': '#658f62',
        'Amphibia': '#9c81b3',
        'Actinopterygii': '#589ab0',
        'Chondrichthyes': '#c49a52',
        'Coelacanth': '#7d9c99',
    }
    # Column E: Mammalia E40:E41, Sauropsida E17:E18, Amphibia E60,
    # Actinopterygii E64, Chondrichthyes E73. Coelacanth has no separate row;
    # the original panel assigns it one genome.
    counts = {
        'Mammalia': 166,
        'Sauropsida': 192,
        'Amphibia': 32,
        'Actinopterygii': 157,
        'Chondrichthyes': 16,
        'Coelacanth': 1,
    }
    for name,n in counts.items():
        x,age=nodes[name]; half=n*.57
        ax.add_patch(Polygon([(x,y(age)),(x-half,y(0)),(x+half,y(0))],closed=True,facecolor=colors[name],edgecolor=ink,lw=1.3,zorder=2))
        text(x,y(0)+24,name,13,ha='center',weight='bold')
        text(x,y(0)+48,f'{n} extant genome' + ('s' if n != 1 else ''),12,ha='center')
    # Alternate labels on the close succession of early ancestral nodes.
    placements = {
        'Chordata': (-16, 0, 'right'),
        'Vertebrata': (-16, 0, 'right'),
        'Gnathostomata': (-16, -17, 'right'),
        'Euteleostomi': (16, -16, 'left'),
        'Sarcopterygii': (-16, -17, 'right'),
        'Tetrapoda': (-16, -17, 'right'),
        'Amniota': (-16, -17, 'right'),
        'Actinopterygii': (16, -5, 'left'),
        'Amphibia': (16, 0, 'left'),
        'Sauropsida': (16, -6, 'left'),
        'Mammalia': (-16, -6, 'right'),
        'Chondrichthyes': (-16, -6, 'right'),
    }
    for name,(x,age) in nodes.items():
        if name == 'Coelacanth': continue  # No separate crown age was supplied.
        ax.plot(x,y(age),'o',ms=5.5,color=ink,zorder=5)
        dx,dy,ha=placements[name]
        text(x+dx,y(age)+dy,name,11.5,ha=ha,zorder=6, bbox=dict(fc='white', ec='none', pad=2) if name == 'Chordata' else None)
    text(65,1126,f'Triangle base width is proportional to the number of extant descendant genomes ({sum(counts.values())} shown).',11)
    text(65,1151,'Double break: 150–0 Ma is omitted from the timeline; triangle bases represent present-day sampling.',11)
    text(65,1176,'Source: Available reconstructions, column B (ROADIES ages) and column E (genome counts); Coelacanth retained at 1 genome.',10)
    for ext in ("png", "pdf"):
        fig.savefig(out/f'Vertebrate_ancestral_timeline.{ext}',dpi=180,facecolor='white')
    plt.close(fig)


if __name__ == "__main__":
    main()
