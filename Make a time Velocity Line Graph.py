import matplotlib.pyplot as plt
x= [0,6,11,16,21,26,31]
y1=[11,16,21,21,31,16,0]
y2=[11,13,16,13,21,11,0]
plt.plot(x,y1, linestyle="dashed", marker='D')
plt.plot(x,y2,linestyle="dashed",marker='D')
plt.title("velocity-time graph")
plt.xlabel( "velocity m/s")
plt.ylabel("Time(s)")
plt.xlim(5,25)
plt.ylim(5,25)
plt.legend( )
plt.show()