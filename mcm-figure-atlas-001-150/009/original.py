seed=2100
idx=9
kind=None
cm='Spectral_r'
C=['#185589', '#e45045', '#34807f', '#f4b557', '#8471a8', '#91bad6']
# 安装：pip install numpy scipy matplotlib
# 全部输入为模拟数据。替换数据时请同时核对轴、单位和分组。
import matplotlib
matplotlib.use('Agg')
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.patches import Wedge,Ellipse,PathPatch,FancyArrowPatch
from matplotlib.path import Path as MP
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb
from scipy.cluster.hierarchy import linkage,dendrogram
from scipy.stats import gaussian_kde
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.65})
pi=np.pi
r=np.random.default_rng(seed)
phase=seed%10*.28
view=-65+seed%10*4
tan='#b38d53'
alpha=r.uniform(.55,1.6,3)
t=np.linspace(0,10,180)
q=np.linspace(0,2*pi,480)
T=np.linspace(1,3.6,80)
X,Y=np.meshgrid(np.linspace(-3,3,54),np.linspace(-3,3,54))
Z=np.cos(X*1.45+phase)*np.sin(Y*1.4)*np.exp(-.13*(X*X+Y*Y))
M=np.corrcoef(r.normal(size=(14,4))@r.normal(size=(4,120)))
fig=plt.figure(figsize=(5,4.65))
ax=fig.add_axes([.11,.1,.81,.82],projection=kind)
if kind=='3d':ax.tick_params(labelsize=6)
if idx in [1,2,4,5,6,9,25,36]:
    ax.set_position([.04,.04,.92,.92]);ax.set_aspect('equal',adjustable='box' if idx in [6,25] else 'datalim')
def color(v):return plt.get_cmap(cm)(v)
def div(v):return plt.cm.RdBu_r((v+1)/2)
def mix(c,v):return 1-(1-np.array(to_rgb(c)))*v
def ring(a,b,h,w,c):ax.add_patch(Wedge((0,0),h,a,b,width=w,fc=c,ec='white',lw=.32))
def xy(a,h):return (np.cos(np.radians(a))*h,np.sin(np.radians(a))*h)
def tag(x,y,s,f=7,c='0.2'):ax.text(x,y,s,ha='center',va='center',fontsize=f,color=c)
def label(a,h,s,f=6):ax.text(*xy(a,h),s,rotation=(a+90)%180-90,ha='center',va='center',fontsize=f)
def ribbon(a,b,w,c,h=.91):
    pts=[xy(a,h),(0,0),xy(b,h),xy(b+w,h),(0,0),xy(a+w,h),xy(a,h)]
    ax.add_patch(PathPatch(MP(pts,[1,3,3,2,3,3,79]),fc=c,alpha=.42,lw=0))
def bar(a,h,v,w,c):ring(a-w/2,a+w/2,h+v,v,c)
def key(cols):
    for i,c in enumerate(cols):
        y=.5+(.5*len(cols)-i-.5)*.038
        ax.text(.5,y,'■  G'+str(i+1),color=c,transform=ax.transAxes,ha='center',va='center',fontsize=6)
def density(g,t):return gaussian_kde(g)(t)
def sector(a,c,i):
    ax.plot([a-.19,a-.19],[1,3.45],lw=.5,color='gray',ls=':')
    ax.bar(a, .05,bottom=3.48,width=.45,color=c)
    polartext(a,3.8,i)
def angles(n):return np.arange(n)*2*pi/n
def polartext(a,h,i):ax.text(a,h,str(i+1),fontsize=6,ha='center',va='center',rotation=(np.degrees(a)+90)%180-90)
def spokes(n,h):
    for i,a in enumerate(angles(n)):
        ax.plot([a,a],[.55,h-.2],lw=.5,color='.6',ls=':')
        polartext(a,h,i)
    ax.set_ylim(0,h+.2)
def upper(n):return zip(*np.triu_indices(n))
def bubble(x,y,v):
    ax.scatter(x,y,s=115*abs(v),color=div(v),ec='.5',lw=.3)
def arc(a,b,c,w):ax.add_patch(FancyArrowPatch(a,b,connectionstyle='arc3,rad=.16',arrowstyle='-',color=c,lw=w+.3,alpha=.72))
def node(pt,k):ax.scatter(*pt,s=45,color=C[k],zorder=5)
def triangle():
    V=np.array([[0,0],[1,0],[.5,.866]])
    for i in range(3):
        a,b,c=np.roll(V,i,axis=0)
        for h in np.arange(.1,1,.1):
            ax.plot(*np.array([a*h+b*(1-h),a*h+c*(1-h)]).T,color='.8',lw=.4)
            tag(*(a*h+b*(1-h)),str(round(h*100)),6)
        ax.plot(*np.array([a,b]).T,color='k',lw=1)
        tag(a[0],a[1]+(.05 if a[1] else -.05),'ABC'[i],10)
def tile(x,y,c):ax.add_patch(plt.Rectangle((x-.5,y-.5),1,1,fc=c,ec='w',lw=.45))
def parts(h):return r.dirichlet([4]*4)*h
def split(x,y,a,b):
    ax.fill([x,x,x+1],[y,y+1,y+1],color=color(a),lw=0)
    ax.fill([x,x+1,x+1],[y,y,y+1],color=color(b),lw=0)
def scale():fig.colorbar(plt.cm.ScalarMappable(cmap=cm),ax=ax,shrink=.68)
def margins():
    ax.set_position([.11,.1,.67,.68])
    a=fig.add_axes([.11,.79,.67,.17],sharex=ax)
    b=fig.add_axes([.79,.1,.17,.68],sharey=ax)
    a.axis('off');b.axis('off')
    return a,b
def sample(i,n=250):
    x=r.normal(3+i*1.35,1,n)
    return x,x*(.48+i*.2)+1+r.normal(0,.7,n)
def ellipse(x,y,c):
    v,U=np.linalg.eigh(np.cov(x,y))
    a=np.degrees(np.arctan2(*U[:,0][::-1]))
    ax.add_patch(Ellipse((x.mean(),y.mean()),*np.sqrt(v*5.991)*2,angle=a,fc=mix(c,.15),ec=c,zorder=0))
def panels(n,m):
    ax.remove()
    ps=fig.subplots(n,m,squeeze=False).flat
    fig.subplots_adjust(left=.08,right=.92,bottom=.07,top=.92,wspace=.45,hspace=.55)
    for p in ps:p.tick_params(labelsize=6,pad=1)
    return fig.axes
def title(p,j):p.set_title('('+chr(97+j)+')  Group '+str(j+1),fontsize=8,loc='left',pad=3)
def box(p,g,i):
    a,b,c=np.percentile(g,[25,50,75]);p.plot([a,c],[i,i],color='.2',lw=2);p.scatter(b,i,s=7,color='white',zorder=5)
def sectorcell(i,j,v):
    ax.add_patch(plt.Circle((i,j),.46,ec='.55',fill=False,lw=.5))
    ax.add_patch(Wedge((i,j),.46,90,90+360*abs(v),fc=div(v)))
def wave(j):return np.sin(t+phase+j)+.24*t+np.cos(t*2)*.32
def noise(n):return r.normal(0,.27,n)
def arch(i,j,c):
    a=np.linspace(0,pi,60)
    ax.plot((i+j)/2+(i-j)*np.cos(a)/2,(i-j)*np.sin(a)/2,color=c,lw=r.uniform(.5,2),alpha=.65)
if idx in (1,2,9,36):
    lim={1:1.15,2:1.22,9:1.2,36:1.33}[idx]
    ax.set(xlim=(-lim,lim),ylim=(-lim,lim),adjustable='box')

# 层级旭日图
ax.axis('off')
v=r.dirichlet([8]*5)
a=0
for i,h in enumerate(v*360):
    ring(a,a+h,.68,.47,C[i])
    label(a+h/2,.46,f'{h/3.6:.0f}%',9)
    b=a
    for j,z in enumerate(parts(h)):
        ring(b,b+z,1,.29,mix(C[i],.4+j*.14))
        label(b+z/2,1.09,f'{i+1}.{j+1}')
        b+=z
    a+=h
fig.savefig(Path(__file__).with_suffix('.png'),dpi=170,bbox_inches='tight',pad_inches=.14)
plt.close(fig)
