# 蒙特卡罗模拟函数
defmonte carlo simulation(result):
cost=0
money =0
L=[| for _in range(8)
H=|Πfor in range(3)]
H L=[{for in range(3)]
for j in range(8):
L[i]= [0 ifrandom.random()< Mlfi, 0]else l for in range(number)]Lj],cost =test(j,L, cost, result)
#半成品组装
cost, H[0]= assemble produet({L{0], L1], L|2]], H{0], H L0], 0, cost, result)cost, H[1]= assemble product([L{3], L[4], L[5]], H{1], H L{1], 1, cost, result)cost, H[2]= assemble product([L6], L[7]], H[2], H L{2], 2, cost, result)
#成品组装
while len(H[0])>0 and len(H[1])> 0 and len(H[2])> 0:
index0=random.randint(0, len(H[0])-1)
indexl =random,randint(0, len(H[1])-1)index2=random.randint(0,len(H[2])-1)
index = [index0,indexl, index2]
sum result =H[0][index0]+ H[1][index1]+ H[2][index2]
cost += M3[1]
success = 0 ifrandom,random() < M3[0]else 1
ifresult[11]:#成品检测
cost += M2[2]
ifsum result < 3 or not success:
cost=destroy2(cost,result, index, H, H . L)
continue
ifsum result < 3 or not success:
cost += loss
cost= destroy2(cost, result, index, H,H L,L)
else:
money += sell
del H[0][index0]del H L[0][index0]del H[1][index1]del H L[1][index1]del H[2][index2]del H L[2][index2]
total profit=money-cost-buy cost
retumn total profit
#并行计算适应度函数
deffitness parallel(population):
with Pool(processes=cpu count()) as pool:
fitness scores =list(tqdm(pool.imap(monte carlo simulation, population),total=len(population),desc="Evaluating Population"))
retum fitness scores