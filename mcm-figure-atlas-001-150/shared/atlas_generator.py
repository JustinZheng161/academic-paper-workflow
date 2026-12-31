import matplotlib as m
m.use('Agg')
import matplotlib.pyplot as p,numpy as n,fitz,glob,zipfile
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import *
from scipy.stats import gaussian_kde,probplot
from scipy.cluster.hierarchy import linkage,dendrogram
from matplotlib.lines import Line2D
C=['#236399','#dc7043','#139185','#9267a9','#d9a12c','#536880'];B,O,G,V,Y,K=C;D='#18354a'
m.rcParams.update({'font.family':'Noto Sans CJK JP','axes.spines.top':False,'axes.spines.right':False,'axes.prop_cycle':m.cycler(color=C),'axes.linewidth':.65,'axes.edgecolor':K,'text.color':D,'axes.labelcolor':D,'xtick.color':K,'ytick.color':K,'font.size':10,'legend.frameon':False,'legend.fontsize':9,'axes.unicode_minus':False})
pdf=PdfPages('atlas.pdf');names=[];r=n.random.default_rng(32);R=r.normal;L=n.linspace;A=n.arange;pi=n.pi;co=n.cos;si=n.sin
def save():
 pdf.savefig(f);p.close(f)
def new(s,pr=None):
 global f,a
 i=len(names)%4
 if i==0:
  if names:save()
  f=p.figure(figsize=(12,9))
  for x,y in [([.5,.5],[.03,.97]),([.025,.975],[.5,.5])]:f.add_artist(Line2D(x,y,color='#d8e3ea',lw=.7))
 x=.5*(i%2);y=.5*(1-i//2);names.append(s)
 f.text(x+.035,y+.443,s,size=15,weight='bold')
 if data:f.text(x+.461,y+.446,'示意数据',ha='right',color=G,size=9)
 a=f.add_axes([x+.079,y+.082,.377,.314],projection=pr)
 if pr=='3d':a.set_position([x+.025,y+.041,.405,.379]);a.tick_params(pad=0,labelsize=8);a.view_init(28,-55);a.xaxis.set_major_locator(m.ticker.MaxNLocator(4));a.yaxis.set_major_locator(m.ticker.MaxNLocator(4));a.zaxis.set_major_locator(m.ticker.MaxNLocator(4))
 if pr=='polar':a.grid(alpha=.25)
 return a
def off(b):b.axis('off');return b
def sub(x=0,y=0,w=1,h=1,pr=None):return a.inset_axes([x,y,w,h],projection=pr)
def pair(s,pr=None):
 off(new(s));return [sub(i*.56,0,.44,1,pr) for i in range(2)]
def lab(x,y,b=None):(b or a).set(xlabel=x,ylabel=y)
def cb(z,t='值'):
 if a.get_position().width>.36:a.set_position(a.get_position().shrunk(.914,1))
 c=f.colorbar(z,cax=sub(1.025,.13,.032,.74));c.ax.set_title(t,size=9);c.solids.set_rasterized(False)
def canvas(s):
 off(new(s));a.set(xlim=(0,10),ylim=(0,6))
def txt(x,y,s,c=D,b=None,**kw):(b or a).text(x,y,s,ha='center',va='center',color=c,**kw)
def arrow(x,y,u,v,c=K,rad=0):
 a.add_patch(FancyArrowPatch((x,y),(u,v),arrowstyle='-|>',mutation_scale=13,color=c,connectionstyle=f'arc3,rad={rad}',lw=1.35))
def circ(s):
 canvas(s);a.set_aspect('equal');a.set(xlim=(-1.25,1.25),ylim=(-1.2,1.2))
def pt(t,k=1):return k*co(t),k*si(t)
data=True
N=['', '和弦关系图', '多层环形热图', '环形云雨图', '相关网络矩阵', '三元组成图', '双角热图与分层环', '对角切分热图', '径向山脊图', '层级旭日图', '分组边际回归图', '分组置信椭圆图', '分面山脊散点图', '三维曲面与投影', '径向堆叠柱图', '多面板云雨图', '聚类树与热图', '多组相关椭圆矩阵', '双侧镜像气泡图', '扇形相关矩阵', '三维密度山脊', '六边形密度与边际图', '分面区间预测图', '多组流场等高线', '轨迹与三面投影', '弧形网络图', '环形误差棒柱图', '多层平行坐标图', '双轴水文分面图', '蜂群与贡献排序图', '分面模型校准图', '分面双变量响应图', '分组森林图', '环状分区流带图', '立体矩阵柱图', '分面概率密度图', '分层环形关联图']
t=L(0,2*pi,13)[:-1];x=L(-3,3,150);X,H=n.meshgrid(L(-3,3,36),L(-3,3,36));Z=n.exp(-((X-1)**2+H**2)/2)+.72*n.exp(-((X+1.5)**2+(H-1)**2))
u=R(size=850);v=.68*u+R(size=len(u))*.64;groups=[R(j*.55,.46+j*.07,85) for j in range(4)]
def chord(i):
 circ(N[i])
 for j,h in enumerate(t):
  for k in range(1+(i==36)*2):
   a.add_patch(Wedge((0,0),.95+.083*k,j*30+1,j*30+29,width=.075,color=C[j//(2+k)%6] if k!=1 else p.cm.YlGnBu(r.uniform(.2,.9))))
  txt(*pt(h+pi/12,1.08+.1*(i==36)),chr(65+j),size=8)
 for j,l in [(0,6),(0,8),(1,5),(2,9),(3,7),(4,10),(5,11),(6,10),(7,11)]:
  h,g=t[j]+pi/12,t[l]+pi/12
  if i==33:
   w=.045+.02*(j%4);a.add_patch(PathPatch(m.path.Path([pt(h-w,.87),(0,0),pt(g+w,.87),pt(g-w,.87),(0,0),pt(h+w,.87)],[1,3,3,2,3,3]),fc=C[j//2],alpha=.66))
  else:a.add_patch(PathPatch(m.path.Path([pt(h,.87),(0,0),pt(g,.87)],[1,3,3]),fc='none',ec=C[j//2],lw=1+j%4 if i==1 else 1.3,alpha=.74))
chord(1)
new(N[2],'polar');a.grid(False);cb(a.pcolormesh(L(0,2*pi,25),A(6)+2,r.random((5,24)),cmap='YlGnBu',edgecolors='white',lw=.6));a.set(xticks=t,xticklabels=A(12)+1,yticks=[])
def ridge(b,j,polar=False,rain=False):
 d=groups[j];h=gaussian_kde(d)(x);q=C[j];k=1+j
 T=lambda v:(v+3)*.88 if polar else v
 b.fill_between(T(x),k,k+h*.91,color=q,alpha=.42);b.plot(T(x),k+h*.91,color=q,lw=1)
 if rain:
  b.scatter(T(d),k-r.uniform(.09,.33,len(d)),s=4,color=q)
  b.plot(T(n.percentile(d,[25,75])),[k]*2,color=q,lw=5);b.plot(T(n.median(d)),k,'|',color=D,ms=10)
for i in [3,8]:
 new(N[i],'polar')
 for j in range(4):ridge(a,j,True,i==3)
 a.set(xticks=(A(7))*.88,xticklabels=A(7)-3,yticks=[1,2,3,4],yticklabels=list('ABCD'));a.set_rlabel_position(330);a.set_ylim(0,5)
M=n.corrcoef(n.array([u,v,-v+.5*R(size=len(u)),R(size=len(u)),u-v,-u+.3*v]))
def mat(s,i=0):
 new(s);a.set_aspect('equal');a.set(xlim=(-.5,5.5),ylim=(5.5,-.5),xticks=A(6),yticks=A(6),xticklabels=list('ABCDEF'),yticklabels=list('ABCDEF'));a.spines[:].set_visible(False);a.tick_params(length=0)
 for (j,k),q in n.ndenumerate(M):
  if i in [4,6,46] and j<k:continue
  if i==6 and ((j<3 and k>2) or (k<3 and j>2)):continue
  if i==17 and j<k:q=M[(j+1)%6,(k+1)%6]
  c=p.cm.RdBu((q+1)/2)
  if i in [17,19,47]:
   a.add_patch(Rectangle((j-.5,k-.5),1,1,fc='#f1f5f8',ec='white'))
   if i==19:a.add_patch(Wedge((j,k),.41,90,90+360*abs(q),fc=c))
   else:a.add_patch(Ellipse((j,k),.85,.85*n.sqrt(1-q*q+.008),angle=-45*n.sign(q),fc=c))
  elif i==7:
   for b,h in [(1,q),(-1,M[(j+1)%6,(k+1)%6])]:a.add_patch(Polygon([(j-.5,k-.5),(j+.5*b,k-.5*b),(j+.5,k+.5)],fc=p.cm.RdBu((h+1)/2),ec='white',lw=.5))
  else:a.add_patch(Rectangle((j-.5,k-.5),1,1,fc=c,ec='white'))
 cb(m.cm.ScalarMappable(m.colors.Normalize(-1,1),'RdBu'),'r')
 if i==4:
  for j,k in [(0,2),(0,4),(1,5),(2,5),(3,4)]:a.add_patch(FancyArrowPatch((j,j),(k,k),connectionstyle="arc3,rad=.6",color=B if M[j,k]>0 else O,lw=1+abs(M[j,k])*2))
 if i==46:
  a.set_xlim(-3,5.5)
  for j in range(6):
   b=j%2;a.add_patch(FancyArrowPatch((-2,2+2*b),(j-.55,j),connectionstyle='arc3,rad=.23',color=C[b],lw=.65+abs(M[j,0])*2))
   a.scatter(-2,2+2*b,color=C[b]);txt(-2.55,2+2*b,'XY'[b])
 if i==6:
  for j in range(6):
   for k in range(j):
    if k<3 and j>2:continue
    a.add_patch(Rectangle((j-.5,k-.5),1,1,fc=p.cm.RdBu((M[(j+1)%6,(k+1)%6]+1)/2),ec="white"))
  for j in range(3):a.add_patch(Wedge((4,1),1.35-j*.33,20,245+j*44,width=.28,fc=C[3+j],ec="white"))
  for j in range(3):a.add_patch(Wedge((1,4),1.35-j*.33,20,310-j*48,width=.28,fc=C[j],ec="white"))
mat(N[4],4)
circ(N[5]);a.set(xlim=(-.2,1.2),ylim=(-.14,1))
P=n.array([[0,0],[1,0],[.5,.866]])
for j in range(3):
 for h in L(0,1,6):a.plot(*((1-h)*P[j]+h*P[[(j+1)%3,(j+2)%3]]).T,color='#c4d2db',lw=.7)
 a.scatter(*(r.dirichlet(n.eye(3)[j]*5+2,45)@P).T,s=12,color=C[j]);txt(*(P[j]+[0,.066 if j==2 else -.07]),'ABC'[j]+' 100%')
mat(N[6],6);mat(N[7],7)
new(N[9]);a.pie([5,3,2],radius=.76,colors=C,wedgeprops=dict(width=.36,ec='white'),labels=list('ABC'),labeldistance=.75);a.pie([2,2,1,1,2,1,1],colors=[B,B,B,O,O,G,G],wedgeprops=dict(width=.24,alpha=.66,ec='white'),labels=list('1234567'))
def marginal(i):
 new(N[i] if i else '边缘分布散点图');a.set_position(a.get_position().shrunk(.755 if i==21 else .81,.81));b=sub(0,1.04,1,.2);d=sub(1.04,0,.15,1);off(b);off(d)
 for j in range(2 if i==10 else 1):
  U=u+j;W=v+j*1.6;c=C[j]
  if i==21:
   z2=a.hexbin(U,W,gridsize=22,mincnt=1,cmap='viridis');cc=f.colorbar(z2,cax=sub(1.25,.2,.039,.65));cc.ax.set_title('n',size=9);cc.solids.set_rasterized(False);d.set_position(d.get_position())
  else:a.scatter(U,W,s=5,alpha=.32,color=c)
  if i==10:a.plot(x+j,n.polyval(n.polyfit(U,W,1),x+j),color=c)
  b.hist(U,22,color=c,alpha=.65);d.hist(W,22,color=c,orientation='horizontal',alpha=.65)
 b.set_xlim(a.get_xlim());d.set_ylim(a.get_ylim());lab('X','Y')
marginal(10)
def ell(s,mean):
 new(s)
 for j in range(3):
  U=n.array([u[:40]+j*2,v[:40]*(-1)**j+j]);a.scatter(*U,s=10,color=C[j],alpha=.55)
  from scipy.stats import f as F
  w,e=n.linalg.eigh(n.cov(U));a.add_patch(Ellipse(U.mean(1),*n.sqrt(w)*2*(n.sqrt(2*39/38*F.ppf(.95,2,38)/40) if mean else 1),angle=n.degrees(n.arctan2(*e[::-1,0])),fc='none',ec=C[j],lw=2))
 lab('X','Y')
ell(N[11]+' · 均值 95%',1)
for i in [12,15]:
 for j,b in enumerate(pair(N[i])):
  for k in range(2):ridge(b,k+2*j,False,i==15)
  b.set(yticks=[1+2*j,2+2*j],yticklabels=list('ABCD'[2*j:2*j+2]),xlabel='X')
  if i==12:
   for k in range(2):b.scatter(groups[k+j*2],1+2*j+k+r.random(85)*.15,s=5)
for i in [13,37,38]:
 new({13:N[13],37:'三维表面形貌与等高线',38:'半透明双曲面与线框对照'}[i],'3d')
 if i!=38:
  z1=a.plot_surface(X,H,Z,cmap='viridis',vmin=0,vmax=1,lw=.1)
  a.contour(X,H,Z,10,offset=-.7 if i==13 else None,cmap='viridis' if i==13 else None,colors=None if i==13 else 'white',linewidths=.6,vmin=0,vmax=1)
  if i==13:a.set_zlim(-.7,1);a.set_zticks([0,.5,1])
  cb(z1,'Z')
 else:
  for j,q in enumerate([Z,n.fliplr(Z)*.8]):a.plot_surface(X,H,q,color=C[j],alpha=.28);a.plot_wireframe(X,H,q,rstride=3,cstride=3,color=C[j],lw=.6,label='AB'[j])
  a.legend(loc='upper left')
 lab('X','Y')
for i in [14,26,39]:
 new(N[i] if i<39 else '南丁格尔玫瑰图','polar');h=r.uniform(2,6,12)
 a.bar(t,h,width=.5,color=B if i!=39 else C*2,yerr=.55 if i==26 else None,alpha=.86)
 if i==14:a.bar(t,7-h+r.random(12)*2,width=.5,bottom=h,color=O)
 a.set(xticks=t,xticklabels=A(12)+1,yticks=[2,4,6]);a.set_rlabel_position(15)
 if i==26:a.set_xlabel('± SD')
new(N[16]);a.set_position(a.get_position().shrunk(.93,.89));d=sub(0,1,1,.22);off(d);idx=dendrogram(linkage(M),ax=d,above_threshold_color=K)['leaves'];cb(a.pcolormesh(M[idx][:,idx],cmap='RdBu',vmin=-1,vmax=1),'r');a.set(xticks=A(6)+.5,yticks=A(6)+.5,xticklabels=n.array(list('ABCDEF'))[idx],yticklabels=n.array(list('ABCDEF'))[idx])
mat(N[17],17)
new(N[18]);J=A(7)
for j in range(2):a.scatter((1-2*j)*r.uniform(1,5,7),J,s=r.uniform(40,500,7),color=C[j],alpha=.8)
a.axvline(0,c=K,lw=1);lab('差值   ·   面积 ∝ 数量','组别')
mat(N[19],19)
new(N[20],'3d')
from mpl_toolkits.mplot3d.art3d import PolyCollection
for j,d in enumerate(groups):
 h=gaussian_kde(d)(x);a.add_collection3d(PolyCollection([[(-3,0),*zip(x,h),(3,0)]],facecolors=C[j],alpha=.64),zs=j,zdir='y')
a.set(xlim=(-3,3),ylim=(0,3),zlim=(0,1),xlabel='X',ylabel='组别',zlabel='密度')
marginal(21)
for j,b in enumerate(pair(N[22])):
 h=si(x+j)+x*.4;w=.1+.085*(x+3);b.fill_between(x,h-w,h+w,alpha=.2,color=C[j]);b.plot(x,h,color=C[j]);b.set(xlabel='t',title='AB'[j]+' · 90% PI',ylim=(-3,3))
for j,b in enumerate(pair(N[23])):
 b.contour(X,H,Z,8,colors=K,linewidths=.55);b.streamplot(X,H,H+j,-X+j,density=.54,color=C[j],linewidth=.9,arrowsize=.8);lab('X','Y',b)
new(N[24],'3d');q=x*2
for j,xyz in enumerate([(co(q),si(q),x),(co(q),si(q),x*0-3),(q*0-1,si(q),x),(co(q),q*0+1,x)]):a.plot(*xyz,color=C[j],lw=2 if j==0 else 1)
lab('X','Y')
canvas(N[25])
for j,k in [(1,8),(2,4),(5,9),(3,6),(2,7),(6,8),(1,3),(4,5)]:a.add_patch(Arc(((j+k)/2,1),k-j,1.22*(k-j),theta2=180,ec=C[j%5],lw=1+k%3))
a.scatter(A(1,10),[1]*9,s=85,c=(C*2)[:9]);[txt(j,.55,str(j)) for j in range(1,10)]
new(N[27])
for j in range(5):a.axvline(j,c=K,lw=.8)
for j in range(3):a.plot(A(5),r.beta(2+j,4-j,(5,7)),color=C[j],alpha=.57,lw=1.2)
a.set(xticks=A(5),xticklabels=list('ABCDE'),ylim=(0,1),ylabel='归一化值')
for j,b in enumerate(pair(N[28])):
 h=r.gamma(2,3,20);b.bar(A(20),h,color=B,alpha=.52);b.invert_yaxis();d=b.twinx();d.plot(n.convolve(h,[.2,.5,.3])[:20],color=O);b.set(xlabel='日',title='雨量 mm   /   流量 m³/s')
new(N[29]+' · SHAP')
for j in J:
 h=R(size=80);a.scatter(h*(.1+.12*j),j+r.uniform(-.22,.22,80),c=h,cmap='coolwarm',s=9);a.barh(j,n.mean(abs(h*(.1+.12*j))),color=B,alpha=.17)
a.axvline(0,c=K,lw=.7);lab('SHAP   ·   柱长 = 平均绝对值','变量')
for j,b in enumerate(pair(N[30])):
 h=L(0,1,9);b.plot(h,h,'--',c=K);b.plot(h,h**(1.7-j*.95),'o-',c=C[j]);b.set(xlabel='预测概率',title='AB'[j]+' · 观察频率')
for j,b in enumerate(pair(N[31])):b.contourf(X,H,Z if not j else Z.T,10,cmap='viridis');lab('X','Y',b)
new(N[32]+' · 95% CI')
for j in range(2):a.errorbar(R(size=4),A(4)+5*j,xerr=r.uniform(.4,1,4),fmt='s',capsize=3,label='AB'[j])
a.axvline(0,color=K,ls='--');a.legend();lab('效应','研究编号')
chord(33)
new(N[34],'3d');xx,yy=n.indices((5,5)).reshape(2,-1);h=r.uniform(1,8,25);a.bar3d(xx,yy,xx*0,.7,.7,h,color=p.cm.viridis(h/8));lab('X','Y')
for j,b in enumerate(pair(N[35])):
 for d in groups[j:j+2]:b.fill_between(x,gaussian_kde(d)(x),alpha=.32);b.plot(x,gaussian_kde(d)(x))
 b.set(xlabel='X',title='AB'[j]+' · 密度')
chord(36)
marginal(0);ell('协方差椭圆图 · 1 SD',0)
mat('相关性热图');mat('Mantel 检验网络图 · 线宽 ∝ |r|',46)
new('双三角热图');a.pcolormesh(n.where(n.triu(n.ones_like(M)),M,M[::-1,::-1]),cmap='RdBu',vmin=-1,vmax=1);a.plot([0,6],[0,6],c='white');lab('上三角 A','下三角 B')
new('气泡矩阵图');cb(a.scatter(*n.indices(M.shape),s=abs(M)*680,c=M,cmap='RdBu',vmin=-1,vmax=1),'r');lab('变量','变量')
new('冗余分析双标图');a.scatter(u[:60],v[:60],s=13);a.axhline(0,c=K,lw=.6);a.axvline(0,c=K,lw=.6)
for j,(h,k) in enumerate([(2,1),(-1,2),(.8,-1.6)]):arrow(0,0,h,k,O);txt(h*1.1,k*1.1,'ABC'[j])
lab('RDA 1','RDA 2')
new('泰勒图','polar');a.set_thetamax(90);a.set_xticks(n.arccos([1,.9,.7,.5,0]),['1','.9','.7','.5','0']);a.scatter([0,.25,.48,.65],[1,.95,1.3,.72],c=C[:4],s=60);a.set_ylim(0,1.6);a.set_xlabel('角度 arccos(r)   ·   半径 SD')
for h in [.25,.5,.75,1]:a.contour(*n.meshgrid(L(0,pi/2,80),L(0,1.6,80)),n.sqrt(1+L(0,1.6,80)[:,None]**2-2*L(0,1.6,80)[:,None]*co(L(0,pi/2,80))),levels=[h],colors=G,linewidths=.7)
new('帕累托前沿图');h=L(1,8,14);a.scatter(r.uniform(1,8,80),r.uniform(4.1,7,80),alpha=.35);a.plot(h,4/h,'o-',color=O);lab('成本','误差')
new('二维核密度图');cb(a.contourf(X,H,gaussian_kde([u,v])(n.vstack([X.ravel(),H.ravel()])).reshape(X.shape),10,cmap='YlGnBu'),'密度');lab('X','Y')
new('等高线图');a.clabel(a.contour(X,H,Z,8,cmap='viridis'),fontsize=9);lab('X','Y')
new('六边形分箱回归图');cb(a.hexbin(u,v,gridsize=24,mincnt=1,cmap='Blues'),'n');a.plot(x,n.polyval(n.polyfit(u,v,1),x),c=O);lab('X','Y')
new('六边形分箱与条件分位线');cb(a.hexbin(u,v,gridsize=18,mincnt=1,cmap='YlGnBu'),'n');h=L(-2,2,12);w=n.array([n.percentile(v[abs(u-k)<.18],[25,50,75]) for k in h]);a.plot(h,w[:,1],c=O);a.plot(h,w[:,[0,2]],'--',c=V);lab('X','Y · Q1 / Q2 / Q3')
new('山脊分布与回归散点图')
for j in range(4):ridge(a,j)
a.scatter(u[:65],2+v[:65]*.6,s=8,c=K);a.plot(x,2+.6*.68*x,c=D);lab('X','Y')
new('直方密度图');a.hist(u,26,density=True,alpha=.4);a.plot(x,gaussian_kde(u)(x),c=O);lab('X','密度')
new('经验累积分布图')
for d in groups:a.step(n.sort(d),A(1,len(d)+1)/len(d))
lab('X','F(x)')
new('小提琴箱线图');a.violinplot(groups,showextrema=False,widths=.89);a.boxplot(groups,widths=.14);lab('组别','X')
new('多组箱线图 · 须 1.5 IQR');bp=a.boxplot(groups,showmeans=True,patch_artist=True)
for b,c in zip(bp['boxes'],C):b.set_facecolor(c);b.set_alpha(.32)
a.legend([bp['means'][0],bp['medians'][0]],['均值','中位数']);lab('组别','X')
new('自助法分布图');h=r.choice(u[:55],(1500,55)).mean(1);a.hist(h,32,color=G,alpha=.66)
for k in n.percentile(h,[2.5,97.5]):a.axvline(k,c=O,ls='--')
lab('重采样均值 · 95% CI','频数')
new('正态分位数图');(h,w),(s,b,_)=probplot(u);a.scatter(h,w,s=9);a.plot(x,s*x+b,c=O);lab('理论分位数','样本分位数')
h=L(0,1,70)
new('ROC 曲线');a.plot(h,h,'--',c=K);a.plot(h,h**.28);a.plot(h,h**.55);lab('假阳性率','真阳性率')
new('精确率–召回率曲线');a.plot(h,1-.8*h**4);a.plot(h,1-.75*h**2);lab('召回率','精确率')
new('混淆矩阵');q=n.array([[42,3,1],[4,36,6],[2,4,40]]);a.pcolormesh(q,cmap='Blues');a.set(xticks=A(3)+.5,yticks=A(3)+.5,xticklabels=list('ABC'),yticklabels=list('ABC'));a.invert_yaxis()
for (j,k),w in n.ndenumerate(q):txt(k+.5,j+.5,str(w),'white' if k==j else D,size=14)
lab('预测类别','实际类别')
new('预测–实际一致性散点图');a.set_aspect('equal');a.plot(x,x,'--',color=K);w=u[:100]+v[100:200]*.35;a.scatter(u[:100],w,s=14);lab('实际值   ·   n = 100','预测值')
new('残差散点图');a.axhline(0,c=O,ls='--');a.scatter(u,v-.68*u,s=8,alpha=.36);lab('拟合值','残差')
new('一致性分析图 · Bland–Altman');q=u-v;a.scatter((u+v)/2,q,s=7,alpha=.35)
for k in [-1.96,0,1.96]:a.axhline(q.mean()+k*q.std(),c=O if k else D,ls='--' if k else '-')
lab('两次测量均值','差值 · 均值 ± 1.96 SD')
new('收敛曲线')
for j in range(3):a.semilogy(A(70),n.exp(-h*(5+j*2))+.001*r.random(70))
lab('迭代次数','损失')
new('多系列折线图')
for j in range(3):a.plot(A(12)+1,si(t+j)+.2*r.random(12),['o-','s--','^-'][j],ms=4)
lab('月','指数')
new('区间带图');q=si(x);w=.12+.22*co(x)**2;a.fill_between(x,q-w,q+w,alpha=.2);a.plot(x,q);lab('t','均值 ± SD')
new('双色差值图');a.plot(x,si(x),c=B);a.plot(x,co(x),c=O)
for j in range(2):a.fill_between(x,si(x),co(x),where=(si(x)>co(x))==j,color=[O,B][j],interpolate=True,alpha=.35)
lab('t','响应')
new('双轴柱线组合图');a.bar(J,[3,6,4,7,9,4,5],alpha=.5);a.set_position(a.get_position().shrunk(.91,1));d=a.twinx();d.plot(J,[12,32,30,39,28,19,23],'o-',color=O);d.set_ylabel('占比 %',color=O);lab('周期','数量')
off(new('事件驱动共享时间轴图'))
for j in range(2):
 b=sub(0,j*.56,1,.41);b.axvspan(3,6,color=G,alpha=.1);b.axvline(5,c=O,ls='--');b.set_xlim(0,10)
 if j:b.plot(h*10,2+si(h*8));b.set(xticks=[],ylabel='存量 kg')
 else:b.step([0,2,5,8,10],[0,2,5,6,6],where='post');lab('日','累计 kg',b)
new('堆叠面积图');a.stackplot(h,2+si(h*8),1.2+h,2+co(h*6),labels=list('ABC'),alpha=.85);a.legend(ncol=3,loc='upper left');a.set_ylim(0,9);lab('t','总量')
b,d=pair('堆叠条形图与箱线图');w=A(4);b.barh(w,[2,4,3,6]);b.barh(w,[3,1,4,2],left=[2,4,3,6]);d.boxplot(groups,positions=w,vert=False);b.set(yticks=w,ylim=(-.5,3.5),xlabel='总量');d.set_xlabel('分布')
new('百分比堆叠条形图');q=r.dirichlet([2,4,2],7).T*100
for j in range(3):a.barh(J,q[j],left=q[:j].sum(0),label='ABC'[j])
a.set_xlim(0,100);lab('占比 %','组别')
new('双向子弹图与环形图');a.set_xlim(-11,16)
for j in range(2):
 k=(-1)**j;a.barh(w,k*n.array([8,7,9,8]),color=C[j],alpha=.16);a.barh(w,k*n.array([5,6,4+j,7-j]),height=.36,color=C[j]);a.scatter(k*n.array([6,5,7,6]),w,marker='|',s=300,c=D)
sub(.756,.64,.25,.33).pie([6,4],colors=C,wedgeprops=dict(width=.37));lab('偏差 · 竖线为目标','类别')
new('龙卷风敏感性图')
for j in range(2):a.barh(J,(-1)**j*(J+1)*r.uniform(.84,1,7),label=['下限','上限'][j])
a.legend(loc='lower right');lab('目标变化','参数')
new('分组柱状图与误差棒')
for j in range(3):a.bar(w+j*.25,r.uniform(2,6,4),.23,yerr=.42,capsize=3)
a.set_xticks(w+.25,list('ABCD'));lab('条件','均值 ± SD')
new('成对哑铃图');q=r.uniform(1,4,7);b=q+r.uniform(-1,3,7);a.hlines(J,q,b,color=K);a.scatter(q,J,label='前');a.scatter(b,J,label='后');a.legend(ncol=2,loc="lower left");lab('得分','对象')
new('雷达图','polar');T=L(0,2*pi,7)
for j in range(2):
 q=r.uniform(.3,1,6);q=n.r_[q,q[0]];a.plot(T,q);a.fill(T,q,alpha=.16)
a.set(xticks=T[:-1],xticklabels=list('ABCDEF'),ylim=(0,1),yticks=[.5,1])
new('区间排名条形图 · 90% PI');q=A(7)*2+5;a.barh(J,q,color=B,alpha=.68);a.errorbar(q,J,xerr=1,fmt='none',c=D,capsize=3)
for j,k in enumerate(q):a.text(k+1.4,j,f'[{k-1}, {k+1}]',va='center')
a.set_yticks(J,list('ABCDEFG'));[a.scatter([.55],[jj],marker=['D','o','s'][jj%3],s=16,color='white') for jj in J];a.set_xlim(0,23);a.set_xlabel('预测值')
new('双系列随机效应排名点图');q=n.sort(R(size=7));a.axvline(0,c=K,lw=1);a.scatter(q,J,label='A');a.scatter(q+R(0,.6,7),J,marker='^',label='B');a.legend();lab('随机效应','对象')
new('消融差值与等效区间图');a.axvspan(-.2,.2,color=G,alpha=.13);a.axvline(0,c=K);a.errorbar(R(size=7),J,xerr=.26,fmt='o',capsize=3);lab('相对基线差值 · 95% CI','模块')
new('瀑布图');q=n.array([4,2,-3,4,-2,1]);a.bar(J,n.r_[q,q.sum()],bottom=n.r_[0,q.cumsum()[:-1],0],color=[G if k>0 else O for k in q]+[B]);a.set_xticks(J,[*'ABCDEF','总计']);a.set_ylabel('贡献')
new('发散点线图');q=n.sort(R(size=7));a.hlines(J,0,q,color=n.where(q>0,B,O));a.scatter(q,J,c=n.where(q>0,B,O));a.axvline(0,c=K);lab('偏差','对象')
new('预算–性能曲线');a.plot(h*100,1-n.exp(-4*h));a.axvline(40,c=O,ls='--');a.scatter(40,1-n.exp(-1.6),c=O);lab('预算','得分')
new('斜率图')
for j,k in enumerate([4,1,6,2,5,3]):a.plot([0,1],[j+1,k],'o-')
a.set(xticks=[0,1],xticklabels=['初始','终期'],ylabel='得分')
new('排名热图');q=n.array([r.permutation(5)+1 for i in J]).T;a.pcolormesh(q,cmap='YlGnBu_r',edgecolors='white')
for (j,k),h1 in n.ndenumerate(q):txt(k+.5,j+.5,str(h1),'white' if h1<3 else D)
lab('阶段','方案')
new('多线误差条图')
for j in range(3):a.errorbar(J+j*.07,si(J+j)+j,yerr=.3,fmt=['o-','s--','^-'][j],capsize=3)
lab('阶段','均值 ± SD')
new('并列条带散点图')
for j,d in enumerate(groups):a.scatter(j+r.uniform(-.18,.18,len(d)),d,s=10,alpha=.65)
a.set_xticks(w,list('ABCD'));lab('组别','X')
new('甘特图');a.barh(w,[3,4,2,3],left=[0,2,5,6],color=C[:4]);a.set_yticks(w,['采集','建模','测试','部署']);a.invert_yaxis();a.grid(axis='x',alpha=.2);a.set_xlabel('周')
new('事件栅格图');a.eventplot([r.uniform(0,10,12+j*3) for j in J],colors=(C*2)[:7]);lab('时间 s','通道')
new('多集合交集图 · UpSet');q=n.array([[1,1,1,0],[1,0,1,0],[0,1,1,0],[1,0,0,1],[0,1,0,1],[1,1,0,1],[0,0,1,1]]);a.bar(J,[19,16,15,10,9,7,3]);a.set(xticks=[],ylabel='交集数');a.set_position(a.get_position().shrunk(1,.59).translated(0,.126));b=sub(0,-.68,1,.56);b.set(xlim=a.get_xlim(),xticks=[],yticks=w,yticklabels=list('ABCD'));b.spines[:].set_visible(False)
for j,d in enumerate(q):
 k=n.where(d)[0];b.plot([j,j],[min(k),max(k)],c=B);b.scatter([j]*4,w,c=n.where(d,B,'#dfe7ee'))
canvas('矩形树图')
for j,(l,b,w1,h1) in enumerate([(0,0,5,6),(5,0,3,4),(5,4,3,2),(8,0,2,3),(8,3,2,2),(8,5,2,1)]):
 a.add_patch(Rectangle((l,b),w1,h1,fc=C[j],ec='white',lw=2));txt(l+w1/2,b+h1/2,'ABCDEF'[j]+' '+str(w1*h1),'white')
canvas('桑基流量图')
def ribbon(x,y,u,v,w,c):
 T=L(0,1,90);q=y+(v-y)*T*T*(3-2*T);a.fill_between(x+(u-x)*T,q,q+w,color=c,alpha=.52,lw=0)
for x1,y1,u1,v1,w1,c in [(1,1,5,.4,2,B),(1,3,5,3,2,G),(5,.4,9,.2,1.3,B),(5,1.7,9,2,.7,B),(5,3,9,2.7,.8,G),(5,3.8,9,4,1.2,G)]:
 ribbon(x1,y1,u1,v1,w1,c)
 for j,k in [(x1,y1),(u1,v1)]:a.add_patch(Rectangle((j-.09,k),.18,w1,color=D))
for j,k,w1 in [(0.5,3,40),(9.5,.85,13),(9.5,2.75,15),(9.5,4.6,12)]:txt(j,k,str(w1))
canvas('冲积图')
for j,order in enumerate([[0,1,2,3],[1,2,0,3],[2,3,0,1]]):
 for k,l in enumerate(order):
  y1=.65+k*1.15;a.add_patch(Rectangle((1+4*j-.11,y1),.22,1.08,color=C[l]))
  if j:ribbon(1+4*(j-1),.65+prev.index(l)*1.15,1+4*j,y1,1.08,C[l])
 prev=order;txt(1+4*j,5.65,'阶段 '+str(j+1))
new('气泡散点图');a.scatter(u[:43],v[:43],s=r.uniform(10,450,43),alpha=.48,edgecolors=B);lab('X · 面积 ∝ 规模','Y')
data=False
def box(x,y,s,c=B,w=1.8,h=.8):
 a.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc='white',ec=c,zorder=3));a.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=c,alpha=.1,zorder=3));txt(x,y,s,zorder=4)
def row(y,labels):
 xx=L(1.1,8.9,len(labels))
 for j,(x1,s) in enumerate(zip(xx,labels)):
  box(x1,y,s,C[j])
  if j:arrow(xx[j-1]+.9,y,x1-.9,y)
def line(x,y,u,v,c=K):a.plot([x,u],[y,v],c=c,lw=1.4)
canvas('三集合韦恩图');a.set_aspect('equal')
for j,(x1,y1) in enumerate([(4,3.7),(6,3.7),(5,2)]):a.add_patch(Circle((x1,y1),1.86,color=C[j],alpha=.36));txt(x1,y1,'ABC'[j])
canvas('多层次概念框架图')
layers=[['气候','需求','资源'],['选址','容量'],['预算','排放','供给'],['成本','可靠性'],['综合目标']]
for j,ls in enumerate(layers):
 xx=L(3,9,len(ls)) if len(ls)==3 else [4,8] if len(ls)==2 else [6];y1=.65+1.17*j;txt(.9,y1,['基础','决策','约束','评价','目标'][j]);a.add_patch(Polygon([(1.8,y1-.46),(9.7,y1-.46),(10,y1+.46),(2.1,y1+.46)],fc=C[j],alpha=.09))
 for k,x1 in enumerate(xx):
  if j:
   for x2 in prev:
    if abs(x1-x2)<=2:line(x1,y1,x2,y1-1.17)
  box(x1,y1,ls[k],C[j],1.66,.63)
 prev=xx
canvas('同心圆辐射式因素图');a.set_aspect('equal')
for k in [1.4,2.6]:a.add_patch(Circle((5,3),k,ec=K,fc='none',ls=':'))
for j,s in enumerate('气温 风速 湿度 地形 密度 交通 绿地 水域'.split()):
 h1=j*pi/4;box(5+3.5*co(h1),3+2.55*si(h1),s,C[j//2],1.4,.71)
for j,s in enumerate(['气象','地表','人群','生态']):box(5+1.7*co(j*pi/2),3+1.4*si(j*pi/2),s,C[j],1.25,.66)
box(5,3,'热岛',K,1.22,.66)
canvas('分支汇聚式建模路线图');box(5,5.35,'数据清洗',B,2.4);box(5,.62,'联合优化',O,2.4)
for j,s in enumerate(['需求预测','成本估计','风险分析']):
 x1=1.65+3.35*j;box(x1,3,s,C[j],2.35);arrow(5,4.95,x1,3.45);arrow(x1,2.58,5,1.06);a.add_patch(Rectangle((x1-1.45,2.25),2.9,1.5,fc='none',ec=C[j],ls='--'))
canvas('领域机制循环图 · 水循环');a.fill_between([0,10],0,1,color=B,alpha=.32);a.add_patch(Polygon([(4,.8),(7,3.6),(10,.8)],fc='#aed2bf'));a.add_patch(Polygon([(6.4,3.04),(7,3.6),(7.6,3.04)],fc='white'))
for k in [3.25,4,4.8,5.6]:a.add_patch(Ellipse((k,4.9),1.9,1+.4*si(k*2),fc='#c2dce9'))
arrow(1.2,1.22,3,4.53,B,.25);arrow(5.9,4.76,7.3,3.74,B,.2);arrow(6.64,3,3.7,.83,G);txt(1,3.4,'蒸发');txt(4.4,4.9,'凝结');txt(7.4,4.7,'降水');txt(6.3,1.77,'径流');txt(2,.5,'海洋')
canvas('分层有向食物网 · 能量流')
for i,j in [(2,1),(2,5),(5,5),(8,5),(8,9)]:arrow(i,1.2,j,2.6,G)
for i,j in [(1,3),(5,3),(5,7),(9,7)]:arrow(i,3.4,j,4.8,O)
for j,ls in enumerate([['草','谷物','灌木'],['兔','鼠','昆虫'],['鹰','蛇']]):
 for x1,s in zip([[2,5,8],[1,5,9],[3,7]][j],ls):box(x1,.8+2.2*j,s,[G,O,B][j],1.6)
canvas('技术路线图')
for j,(s,ls) in enumerate([('问题界定',['需求','边界','指标']),('模型构建',['数据','拟合','求解']),('验证交付',['回测','诊断','方案'])]):
 x1=1.6+3.4*j;a.add_patch(Rectangle((x1-1.4,.5),2.8,5,fc=C[j],alpha=.08));txt(x1,5,s,C[j],weight='bold')
 for k,l in enumerate(ls):box(x1,3.9-1.35*k,l,C[j])
 if j:arrow(x1-2.5,2.55,x1-.9,2.55)
canvas('算法流程图 · 收敛判断');box(2,5,'初始化');box(5,5,'迭代更新',G);arrow(2.9,5,4.1,5);arrow(5,4.6,5,3.67);a.add_patch(Polygon([(5,3.65),(6.5,2.7),(5,1.75),(3.5,2.7)],ec=O,fc='#fff4eb'));txt(5,2.7,'收敛？');line(6.5,2.7,8,2.7);line(8,2.7,8,5);arrow(8,5,5.9,5);txt(8.4,3.8,'否');arrow(5,1.75,5,1);box(5,.6,'输出');txt(5.42,1.4,'是')
canvas('方法流水线图');row(1.2,['波形','频谱','特征','分类'])
a.plot(1.1+x*.29,3.7+si(x*5)*.8,linewidth=1)
for j in range(8):line(3.05+.18*j,3,3.05+.18*j,3+1.8*n.exp(-.6*(j-3)**2),O)
for j in range(4):a.add_patch(Rectangle((5.7+j*.35,3.1),.32,1.3,fc=G,alpha=.25+j*.2))
txt(8.9,3.7,'A',V,size=24)
canvas('端到端模型流水线图');row(4.6,['传感器','标准化','编码器','分类头']);arrow(8.9,4.2,8.9,1.9);box(8.9,1.5,'概率',V);box(5,1.5,'阈值判定',O);box(1.1,1.5,'告警',G);arrow(8,1.5,5.9,1.5);arrow(4.1,1.5,2,1.5);txt(3.7,3.7,'T × 3');txt(6.3,3.7,'64 维')
canvas('多阶段训练流程图');row(4.65,['样本','预训练','微调','验证']);box(3.7,2.5,'重构损失',O);box(6.3,2.5,'交叉熵',G);arrow(3.7,2.9,3.7,4.24);arrow(6.3,2.9,6.3,4.24);txt(3.7,1.45,'更新编码器');txt(6.3,1.45,'冻结编码器');box(6.3,.55,'类别标签',K);arrow(7.2,.55,7.2,2.45,K,-.55)
canvas('系统架构图')
for j,s in enumerate(['存储层','服务层','接入层']):
 y1=1+2*j;a.add_patch(Rectangle((0,y1-.76),10,1.52,fc=C[j],alpha=.09));txt(1,y1,s)
 for k in range(2):
  x1=3.6+4*k;box(x1,y1,[['时序库','对象库'],['查询服务','分析服务'],['监控端','管理端']][j][k],C[j],2.4)
  if j:arrow(x1,y1-.4,x1,y1-1.6)
arrow(4.8,3,6.4,3)
canvas('深度学习模型架构图')
for j,(x1,k,s) in enumerate([(1,1,'32 × 32'),(3.6,4,'16 × 16 × 4'),(6.25,6,'8 × 8 × 6'),(9,1,'2 类')]):
 for l in range(k):a.add_patch(Rectangle((x1-.78+l*.13,3-1.23/(j+1)+l*.09),1.55/(j+1),2.46/(j+1),fc=['#c6dfef','#f8d3c0','#aedfd5','#d4c0e4'][j],ec=C[j]))
 txt(x1,1,s);txt(x1,5,['输入','卷积 / 2','卷积 / 2','池化 + FC'][j])
 if j:arrow(x1-1.7,3,x1-.82,3)
canvas('残差模块计算图');row(2.4,['输入 x','线性层','激活层','相加']);line(1.1,2.8,1.1,4.75);line(1.1,4.75,8.9,4.75);arrow(8.9,4.75,8.9,2.8);txt(5,5.17,'恒等映射');txt(8.9,1.5,'x + F(x)')
canvas('量子门线路图')
for j,y1 in enumerate([4.3,1.7]):
 line(1,y1,9.4,y1);txt(.55,y1,'|0〉');box(8.4,y1,'M',G,.95,1.1)
box(2.5,4.3,'H',B,1,1.1);line(5,1.7,5,4.3);a.scatter(5,4.3,s=80,color=D);a.add_patch(Ellipse((5,1.7),.84,.8,ec=D,fc='none'));line(5,1.3,5,1.7)
canvas('双工况三维剖切对照图')
for j,x1 in enumerate([.35,5.55]):
 for l,c in enumerate([B,G,O]):
  y1=.7+l*.95;a.add_patch(Polygon([(x1,y1),(x1+3,y1),(x1+3.8,y1+.55),(x1+3.8,y1+1.37),(x1+.8,y1+1.37),(x1,y1+.82)],fc=c,alpha=.35,ec=c));a.add_patch(Rectangle((x1,y1),3,.82,fc=c,alpha=.68));txt(x1+.86,y1+.41,['负极','隔膜','正极'][l],'white')
 arrow(x1+2.42,3.15-2*j,x1+2.42,1.15+2*j,D);txt(x1+3.45,2.12,'Li+');txt(x1+1.9,5,['充电','放电'][j])
data=True
canvas('神经网络剪枝拓扑对照图')
for j,x1 in enumerate([.4,5.7]):
 txt(x1+1.9,5.55,['原始网络','幅值剪枝 · 虚线为删除边'][j])
 for l in range(2):
  for k,y1 in enumerate([1,2.5,4] if not l else [.7,1.9,3.1,4.3]):
   for g,y2 in enumerate([.7,1.9,3.1,4.3] if not l else [1.5,3.5]):
    cut=j and abs(si(17*k+3*g+l))<.7;a.plot([x1+l*1.9,x1+(l+1)*1.9],[y1,y2],ls=':' if cut else '-',color='#b1bfca' if cut else K,lw=1)
 for l,ys in enumerate([[1,2.5,4],[.7,1.9,3.1,4.3],[1.5,3.5]]):a.scatter([x1+l*1.9]*len(ys),ys,s=145,c=C[l],zorder=5,ec='white')
new('邻接矩阵图');q=r.integers(0,2,(8,8));n.fill_diagonal(q,0);a.pcolormesh(q,cmap=m.colors.ListedColormap(['#f2f6f9',B]),ec='white');a.set_aspect('equal');lab('目标节点','起点')
new('误差热图');cb(a.pcolormesh(r.random((6,10))**2,cmap='magma_r',ec='white'),'MAE');lab('时段','模型')
new('单因素敏感性曲线')
for j in range(3):a.plot(x*10,n.exp(x*(j-1)*.24)+.04*j*x**2,label='ABC'[j])
a.axvline(0,c=K,ls=':');a.legend();lab('参数变化 %','相对响应')
data=False
canvas('里程碑时间轴');line(.3,3,9.7,3)
for j,s in enumerate(['启动','采样','训练','验收','上线']):
 x1=1+2*j;y1=3+(-1)**j*1.4;line(x1,3,x1,y1);a.scatter(x1,3,marker='D',s=110,c=C[j],zorder=3);box(x1,y1,s,C[j],1.45);txt(x1,3-(-1)**j*.6,'W'+str(1+2*j))
canvas('地铁线路式站点图')
for j,path in enumerate([[(1,1),(3,1),(5,3),(7,3),(9,5)],[(1,5),(3,5),(5,3),(7,1),(9,1)]]):
 a.plot(*zip(*path),lw=6,c=C[j]);a.scatter(*zip(*path),s=90,fc='white',ec=C[j],lw=2,zorder=3)
 for k,(x1,y1) in enumerate(path):
  if k!=2:txt(x1,y1+.48,'AB'[j]+str(k+1))
txt(5,3.8,'换乘')
canvas('辐射星型网络')
for j,h1 in enumerate(L(0,2*pi,9)[:-1]):
 x1,y1=5+3.9*co(h1),3+2.4*si(h1);line(5,3,x1,y1);box(x1,y1,'N'+str(j+1),G,1.1,.7)
box(5,3,'枢纽')
canvas('括号式层级图')
for j,s in enumerate(['输入','输出']):
 y1=4.5-j*3;box(5,y1,s,G);line(2.2,3,3,3);line(3,3,3,y1);line(3,y1,4.1,y1)
 for k in range(2):
  y2=y1+.67*(-1)**k;line(5.9,y1,6.8,y1);line(6.8,y1,6.8,y2);line(6.8,y2,7.5,y2);box(8.4,y2,['信号','配置','预测','误差'][2*j+k],O)
box(1.3,3,'接口')
canvas('金字塔层级图')
for j,s in enumerate(['基础数据','信息抽取','知识推理','决策']):
 h1=4.6-j*1.12;k=h1-1.12;y1=.4+j*1.33;a.add_patch(Polygon([(5-h1,y1),(5+h1,y1),(5+k,y1+1.26),(5-k,y1+1.26)],fc=C[j]));txt(5,y1+.52,s,'white')
canvas('实体关系图 · ER')
for j,s in enumerate(['客户','订单','商品']):
 x1=1.35+3.65*j;box(x1,4,s,C[j],2.47);box(x1,2.6,['客户号 PK','订单号 PK','商品号 PK'][j],C[j],2.47,2);txt(x1,2,['姓名','客户号 FK','单价'][j])
 if j:line(x1-2.42,3,x1-1.23,3);txt(x1-1.81,3.43,['','1 : N','N : M'][j])
canvas('跨部门泳道图')
for j,s in enumerate(['采集','分析','审核']):
 y1=5-2*j;a.add_patch(Rectangle((0,y1-.92),10,1.84,fc=C[j],alpha=.09));txt(.67,y1,s);box(2+3.3*j,y1,['提交','评估','签发'][j],C[j])
 if j:arrow(2+3.3*(j-1),y1+1.6,2+3.3*j,y1+.4)
canvas('状态机图')
for j,s in enumerate(['空闲','运行','暂停']):
 x1,y1=[(1.4,3),(5,4.6),(8.6,3)][j];a.add_patch(Ellipse((x1,y1),2.1,1.52,fc='white',ec=C[j],lw=2));txt(x1,y1,s)
arrow(2.3,3.4,4,4.3);arrow(6,4.5,7.7,3.45);arrow(7.55,2.95,5.45,3.88,K,-.28);arrow(4.6,3.86,1.6,2.23,K,-.46);txt(2.9,4.45,'启动');txt(7,4.5,'中断');txt(6.4,2.58,'恢复');txt(3.7,1.87,'完成')
canvas('迭代闭环图')
for j,s in enumerate(['计划','执行','检查','修正']):
 x1,y1=[(5,5),(8.3,3),(5,1),(1.7,3)][j];box(x1,y1,s,C[j])
for pts in [(5.9,5,8.3,3.4),(8.3,2.6,5.9,1),(4.1,1,1.7,2.6),(1.7,3.4,4.1,5)]:arrow(*pts,G,-.32)
canvas('数据血缘图')
for j,s in enumerate(['日志','订单','账户']):box(1,5-2*j,s,B)
for j,s in enumerate(['行为特征','交易特征']):box(5,4.4-2.8*j,s,G,2.25);arrow(6.14,4.4-2.8*j,8,3)
for j,k in [(0,0),(1,0),(1,1),(2,1)]:arrow(1.9,5-j*2,3.86,4.4-k*2.8)
box(9,3,'画像',O)
canvas('决策树')
for j,(x1,y1,s) in enumerate([(5,5,'X ≤ 2'),(2,3,'类别 A'),(7,3,'Y ≤ 4'),(5,1,'类别 B'),(9,1,'类别 C')]):box(x1,y1,s,C[j])
for x1,y1,x2,y2,s in [(5,5,2,3,'是'),(5,5,7,3,'否'),(7,3,5,1,'是'),(7,3,9,1,'否')]:arrow(x1,y1-.4,x2,y2+.4);txt((x1+x2)/2+.45,(y1+y2)/2,s)
canvas('鱼骨因果图');arrow(.25,3,8.05,3);box(9,3,'延误',O)
for j,s in enumerate(['人员','设备','材料','方法','环境','测量']):
 x1=1.1+2.55*(j//2);y1=3+2*(-1)**j;arrow(x1,y1,x1+1.55,3);box(x1,y1,s,C[j]);line(x1+.8,3+(-1)**j*1,x1-.42,3+(-1)**j*1)
canvas('故障树');box(5,5.5,'停机',O);line(5,5.1,5,4.65);box(5,4.28,'OR',K,1.2)
for j,s in enumerate(['断电','过热']):
 x1=2+6*j;line(5,3.88,5,3.6);line(5,3.6,x1,3.6);line(x1,3.6,x1,3.1);box(x1,2.7,s,G)
line(2,2.3,2,1.95);box(2,1.65,'AND',K,1.2,.6)
for j,s in enumerate(['主源失效','备用失效']):line(2,1.35,1+2*j,.95);box(1+2*j,.55,s)
canvas('五问追因链 · 5 Why')
for j,s in enumerate(['迟交','返工','漏检','缺项','未更新','无责任人']):
 x1=1+1.6*j;y1=5.4-.94*j;box(x1,y1,s,C[j])
 if j:arrow(x1-1.6,y1+.54,x1-.94,y1)
canvas('四象限决策矩阵')
for j,s in enumerate(['暂缓','快速实施','长期规划','优先实施']):
 x1=1.3+4.2*(j%2);y1=.86+2.38*(j//2);a.add_patch(Rectangle((x1,y1),4.13,2.3,fc=C[j],alpha=.2));txt(x1+2,y1+1.14,s)
txt(5.4,.38,'可行性 →');txt(.69,3.22,'收益 →',rotation=90)
canvas('局部剖面与放大框')
for j,c in enumerate([B,G,O]):a.add_patch(Rectangle((.4,1.6+j*.8),4.7,.8,fc=c,alpha=.57));a.add_patch(Rectangle((6.5,.7+j*1.5),3,1.5,fc=c,alpha=.57))
a.add_patch(Rectangle((3,2.1),1.1,1.4,fc='none',ec=D));line(4.1,3.5,6.5,5.2);line(4.1,2.1,6.5,.7)
for j in range(5):a.add_patch(Circle((6.9+j*.55,2.93),.16,fc='white'))
txt(2.6,4.65,'层状结构');txt(8,5.64,'局部孔隙')
save();pdf.close()
d=fitz.open('atlas.pdf')
d.set_toc([[1,s,j//4+1] for j,s in enumerate(names)])
d.set_metadata({'title':'美赛建模图形语法图册','author':'OpenAI'})
d.save('MCM_ICM_Atlas.pdf',garbage=4,deflate=True);d.close()
d=fitz.open('MCM_ICM_Atlas.pdf')
assert [s for _,s,_ in d.get_toc()]==names
assert all(any(s.startswith(k) for s in names) for k in N[1:])
print(len(names),len(set(names)),len(d),sum(len(g.get_images()) for g in d));open('names','w').write('\n'.join(names))

