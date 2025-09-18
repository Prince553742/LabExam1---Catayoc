
def tower(num, source, auxiliary, target):
    if num == 1:
        print(f"Move disk {num} from {source} to {target}")
        return
    tower(num-1, source, auxiliary, target)
    print(f"Move disk {num} from {source} to {target}")
    tower(num-1, auxiliary, target, source)

disk = int(input("Input how many disk: "))
tower(disk, "A", "B", "C")