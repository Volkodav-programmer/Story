def has_lamp(ch, *args):
    print("HAS LAMP?")
    print(ch.inventory)
    if "lamp" in ch.inventory:
        ch.inventory.remove("lamp")
        return 56
    return 60

def temple_visited(ch, *args):
    return 24 if ch.visited_temple else 70
