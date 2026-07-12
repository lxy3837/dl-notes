import torch

x=torch.tensor(3.0)
y=torch.tensor(2.0)
print(f"{x+y}\n{x*y}\n{x/y}\n{x**y}")

a=torch.arange(4)
print(f"{a}\n{a[3]}\n{len(a)}\n{a.shape}")

A=torch.arange(20,dtype=torch.float32).reshape(5,4)
print(f"{A}\n{A.T}\n{A.shape}\n{A.T.shape}\n{A[2,3]}\n{A[2:,3:]}\n{len(A)}")
B = A.clone()
print(f"{A}\n{A+B}\n{A*B}")
B = torch.tensor([[1,2,3],[2,0,4],[3,4,5]])
i