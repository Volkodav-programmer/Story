def take_sword_and_lamp(ch):
    ch.inventory.append("lamp")
    ch.inventory.append("sword")

def visit_temple(ch):
    ch.visited_temple = True