from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
from scipy import stats
from sklearn import metrics as m
from sklearn.calibration import calibration_curve
from matplotlib.patches import Ellipse
from matplotlib.colors import LinearSegmentedColormap
C=['#22658B','#EA785A','#22A897','#E9B34A','#8066A6','#A94268']
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,
 'axes.prop_cycle':mpl.cycler(color=C),'axes.spines.top':False,
 'axes.spines.right':False,'axes.edgecolor':'#37465B',
 'axes.axisbelow':True,'grid.alpha':.23,'lines.linewidth':2,
 'svg.fonttype':'none','pdf.fonttype':42})
cm=LinearSegmentedColormap.from_list('balance',[C[0],'#FAF6EB',C[1]])
# 数据区。按需替换下列数组，保持输入长度一致。
rng=np.random.default_rng(42)
N=rng.normal
x=np.arange(1,25)
Y=np.array([10+i*3+.4*x+3*np.sin(x/3+i)+N(0,.7,24) for i in range(3)])
y,z,w=Y
g=np.arange(6)
L=list('ABCDEF')
D=[N(3+i*.65, .5+i*.09,120) for i in g]
v=np.mean(D,axis=1)
e=np.std(D,axis=1,ddof=1)/np.sqrt(120)
B=rng.integers(12,58,(3,6))
P=B/B.sum(0)*100
a=N(5,1.25,1500)
b=.83*a+1+N(0,.75,len(a))
X=np.column_stack([a,b,8-a+N(0,1,len(a)),N(0,1,len(a)),a+b,N(0,1,len(a))])
R=np.corrcoef(X.T)
u=np.linspace(-3,3,80)
U,V=np.meshgrid(u,u)
Z=np.sin(U)*np.cos(V)+.13*U*V
t=np.arange(6)*np.pi/3
# 二分类真值与三个模型的预测概率
h=N(0,1,800)
truth=rng.binomial(1,1/(1+np.exp(-2*h)))
scores=[1/(1+np.exp(-2*(h+N(0,s,len(h))))) for s in [.2,.65,1.1]]
fig=plt.figure(figsize=(6.3,4.4),layout='constrained')
ax=fig.add_subplot(projection='rectilinear')
# 混淆矩阵。固定分类阈值后统计预测结果。按行归一化便于比较两类召回率。
M=m.confusion_matrix(truth,scores[0]>=.5,normalize='true')
p=ax.imshow(M,cmap='Blues',vmin=0,vmax=1)
for i,j in np.ndindex(M.shape):
    ax.text(j,i,f'{M[i,j]:.1%}',ha='center',color='white' if i==j else 'black',size=16)
ax.set(xticks=[0,1],yticks=[0,1],xlabel='Predicted',ylabel='Actual')
root=Path(__file__).resolve().parent
for ext in ['png','svg']:
    folder=root/ext.upper()
    folder.mkdir(exist_ok=True)
    fig.savefig(folder/('04.'+ext),dpi=300,bbox_inches="tight",pad_inches=.12)
plt.close(fig)
