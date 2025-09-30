import matplotlib.pyplot as plt
import numpy as np
population=np.random.randint(0,100,10000)
sample_sizes=[1,10,50,100]
plt.figure(figsize=(12,8))
for i,size in enumerate(sample_sizes,1):
    sample_means=[]
    for _ in range(1000):
        sample=np.random.choice(population,size=size)
        sample_means.append(np.mean(sample))
    plt.subplot(2,2,i)
    plt.hist(sample_means,bins=20,color="skyblue",edgecolor="black")
    plt.title(f"Sample size={size}")
    plt.xlabel("Sample mean")
    plt.ylabel("Frequency")
plt.tight_layout()
plt.show()