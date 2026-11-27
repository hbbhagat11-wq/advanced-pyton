
import gc

# Check automatic garbage collection
print("Garbage Collection Enabled:", gc.isenabled())

# Disable automatic garbage collection
gc.disable()
print("After disabling GC:", gc.isenabled())

# Create circular references
class Demo:
    def __init__(self):
        self.ref = None

obj1 = Demo()
obj2 = Demo()

obj1.ref = obj2
obj2.ref = obj1

# Delete objects
del obj1
del obj2

print("Objects deleted.")

# Perform manual garbage collection
collected = gc.collect()

print("Garbage collected objects:", collected)

# Enable automatic garbage collection
gc.enable()
print("After enabling GC:", gc.isenabled())
