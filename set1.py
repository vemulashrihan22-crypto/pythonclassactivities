sc={'blue','black','red','orange','yellow'}
mc={'purple','red','yellow','orange'}
print("shrihans favorite colors are\n",sc)
print()
print("monkeys favorite colors are\n",mc)
print("\n common colors are:",sc.intersection(mc))
print("all colors are",sc.union(mc))
print("shrihans favorite colors other than common",sc.difference(mc))
print("monkeys favorite colors other than common",mc.difference(sc))
print("symmetric difference is",sc.symmetric_difference(mc))

