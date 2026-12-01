from math import comb
import json

M=260
I=65

# Euler product through degree M and exact Mahonian recurrence.
F=[1]+[0]*M
for j in range(1,M+1):
    for k in range(M,j-1,-1):
        F[k]-=F[k-j]
rows=[[1]+[0]*M]
for n in range(1,M+1):
    prev=rows[-1]; row=[]; s=0
    for k in range(M+1):
        s+=prev[k]-(prev[k-n] if k>=n else 0)
        row.append(s)
    rows.append(row)

def mulbin(s,i,M):
    return [sum((-1)**j*comb(i,j)*s[m-j] for j in range(min(i,m)+1)) for m in range(M+1)]

def sur(i,m):
    if m==i:
        return F[m]
    if m<i:
        return sum(F[m-j]*(-1)**j*comb(i-m,j) for j in range(min(m,i-m)+1))
    return sum(F[m-j]*comb(m-i-1+j,j) for j in range(m+1))

def predictor(i):
    full=[0]*(M+1)
    one=[0]*(M+1)
    for n in range(M-i+1):
        one[n+i]=sum(F[j]*comb(n+i-1-j,i-1-j) for j in range(i))
    full[:i]=[-sur(i,m) for m in range(i)]
    for n in range(i-1):
        m=n+i
        parts=[1]+[0]*m
        for j in range(n+1,m+1):
            for k in range(j,m+1):
                parts[k]+=parts[k-j]
        for k in range(n+1,m+1):
            parts[k]-=1
        parts[0]-=1
        if n==0:
            full[m]+=sum(parts[k]*F[m-k] for k in range(m+1))
        else:
            prod=[sum(F[d-j]*comb(n-1+j,j) for j in range(d+1)) for d in range(m+1)]
            full[m]+=sum(parts[k]*prod[m-k] for k in range(m+1))
    return mulbin([a+b for a,b in zip(full,one)],i,M)

listed=[[-1,2],[-1,4,-4,1,1],[-1,6,-12,10,-2,-1,2,-1],[-1,8,-24,35,-25,6,4,-3,3,-3,1]]
for i in range(1,I+1):
    actual=[(rows[m-i][m] if m>=i else 0)-sur(i,m) for m in range(M+1)]
    numerator=mulbin(actual,i,M)
    assert numerator==predictor(i),i
    degree=max(j for j,c in enumerate(numerator) if c)
    assert degree==3*i-2
    assert numerator[degree]==(2 if i==1 else (-1)**i)
    if i<=4:
        assert numerator[:degree+1]==listed[i-1]
print(json.dumps({"i_through":I,"x_degree_through":M,"coefficient_comparisons":I*(M+1),"first_four":listed,"mismatches":0},indent=2))
