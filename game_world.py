world = [[],[],[]]

def add_object(o, depth=0):
    # 수정: world 리스트의 'depth' 인덱스에 있는 리스트(레이어)에 객체를 추가합니다.
    if depth < len(world):
        world[depth].append(o)
    else:
        # depth가 범위를 벗어날 경우를 처리 (예: 0번 레이어에 추가)
        world[0].append(o)

def add_objects(ol, depth=0):
    world[depth] += ol

def remove_objects(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return

    raise ValueError('Cannot delete not existing object')

def update():
    for layer in world:
        for o in layer:
            o.update()

def render():
    for layer in world:
        for o in layer:
            o.draw()