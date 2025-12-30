import matplotlib.pyplot as plt

blood_sugar_men= [113,85,90,150,149,88,93,115,135,80,77,82,129]
blood_sugar_women= [113,85,90,150,149,88,93,115,135,80,77,82,129]

type=[blood_sugar_men,blood_sugar_women]
color=['g','r']
label=['men','women']
bins=[80,100,125,150]
plt.xlabel("Blood Sugar Range")
plt.ylabel("Total no. of patients")
plt.hist(type,bins=bins,rwidth=0.95,color=color,label=label,orientation='horizontal')
plt.title('Blood Sugar Level Chart')
plt.legend()
plt.show()
