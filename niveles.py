# Fuente de los 12 niveles. Genera el bloque LEVELS de index.html y verifica que cada mapa se pueda completar.
# Uso: python3 niveles.py  (reemplaza el bloque entre //MAPS_START y //MAPS_END)
import json, sys, re
OLD = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'niveles_base.json'))

def river_map():
    W, rows = 32, []
    for z in range(15):
        if z in (0, 14): rows.append('#' * W); continue
        r = ['#'] + ['.'] * 5 + ['~'] * 20 + ['.'] * 5 + ['#']
        if z in (2, 3):                       # piedras para saltar (ruta norte)
            for c in range(7, 26, 2): r[c] = '.'
        if z == 5: r[15] = '.'                # piedra que lleva a la isla
        if z in (6, 7, 8):                    # isla central
            for c in range(14, 18): r[c] = '.'
        if z == 11: r[6] = '='                # balsa (ruta sur)
        rows.append(r)
    put = lambda c, z, ch: rows[z].__setitem__(c, ch)
    put(1, 1, 'P'); put(3, 4, 'e'); put(2, 8, 'a'); put(4, 12, 'e'); put(3, 6, 'h'); put(2, 10, 'o')
    put(15, 7, 'h'); put(16, 7, 's'); put(14, 6, 'o')
    put(28, 2, 'a'); put(29, 4, 'e'); put(28, 7, 'B'); put(27, 10, 'a'); put(29, 11, 'h'); put(28, 13, 'E'); put(30, 6, 'o')
    return [''.join(r) for r in rows]

LV = [
 dict(key='covadonga', copy=0, mode='combate', cry='¡Por Pelayo y por la Virgen de Covadonga!', waves=['esqueleto', 'esqueleto', 'murcielago', 'arquero']),
 dict(name='II · CLAVIJO (844)', theme='field', mode='supervivencia', time=110, after='santiago',
  title='Capítulo II — Clavijo, año 844',
  story='Año 844. El emir de Córdoba exige a los cristianos el humillante <b>tributo de las cien doncellas</b>. El rey <b>Ramiro I de Asturias</b> se niega y sale a batallar cerca de Clavijo, en La Rioja.<br><br>La primera jornada es un desastre: los musulmanes son muchos más. Esa noche, cuenta la leyenda, el rey sueña con el apóstol <b>Santiago</b>, que le promete la victoria.<br><br><b>Resiste en el campo hasta que aparezca Santiago.</b> No hay jefe: solo oleadas que no paran.',
  cry='¡Aguantad! ¡Santiago vendrá en nuestra ayuda!', waves=['esqueleto', 'murcielago', 'arquero'],
  map=["############################",
       "#..........................#",
       "#..C.......e........C......#",
       "#......a...........e.......#",
       "#..........................#",
       "#....C...........C.....a...#",
       "#..e.......................#",
       "#.........h......o.........#",
       "#...........P..............#",
       "#....s.................h...#",
       "#..........................#",
       "#..C........C........C.....#",
       "#......e...........e.......#",
       "#..........................#",
       "#.....o.........s......C...#",
       "#..........................#",
       "#....a..........e..........#",
       "#..C..........E.........C..#",
       "############################"]),
 dict(name='III · SIMANCAS (939)', theme='night', mode='sigilo', collect=dict(need=3, name='carta', plural='cartas del califa', verb='Roba'),
  title='Capítulo III — Simancas, año 939',
  story='Año 939. El califa <b>Abderramán III</b>, el soberano musulmán más poderoso de su tiempo, marcha hacia el norte con un ejército enorme. Ramiro II de León lo espera junto a Simancas.<br><br>La noche antes de la batalla te infiltras en el campamento califal. <b>Roba las 3 cartas</b> con los planes de ataque sin que te descubran.<br><br><b>Sigilo:</b> los guardias solo te ven si estás delante de ellos y cerca. Si atacas con el hueso a uno que no te ha visto, cae de un golpe. Si te descubren, sonará la alarma y llegarán refuerzos.',
  cry='Silencio... que no me oigan.', waves=['esqueleto', 'murcielago', 'arquero'],
  map=["##############################",
       "#P...........#...............#",
       "#.....##.....#....##....e....#",
       "#.....##..e.......##.........#",
       "#..........................d.#",
       "#..##....##.......##....##...#",
       "#..##.e..##...a...##....##.e.#",
       "#............................#",
       "####...##......##.....##.....#",
       "#..d...##..e...##..e..##.....#",
       "#............................#",
       "#...e....##........##....a...#",
       "#........##...e....##........#",
       "#............................#",
       "#..##..........##.......##...#",
       "#..##...a......##...d...##...#",
       "#.......................e....#",
       "#.......e..........E.........#",
       "##############################"]),
 dict(name='IV · TOLEDO (1085)', theme='toledo', mode='llaves',
  title='Capítulo IV — Toledo, año 1085',
  story='Año 1085. <b>Alfonso VI de León y Castilla</b> pone sitio a Toledo, la antigua capital visigoda, en manos de la taifa musulmana. La ciudad está cerrada con portones reforzados.<br><br><b>Busca las tres llaves</b> — de bronce, de plata y de oro — para abrir los portones uno a uno hasta llegar al estandarte.<br><br>La flecha y el mapa te indican siempre la siguiente llave o el portón que puedes abrir.',
  cry='¡Toledo volverá a ser cristiana! ¡A por las llaves!', waves=['esqueleto', 'arquero', 'murcielago', 'brujo'],
  map=["##############################",
       "#P.....#.........#...........#",
       "#......#...e.....#.....a.....#",
       "#..e...#.........#...........#",
       "#......X....h....Y.....3.....#",
       "#..1...#.........#...........#",
       "#......#....a....#..e........#",
       "#..h...#.........#........e..#",
       "########.........#####Z#######",
       "#......#....e....#...........#",
       "#..s.......2.....#...e....h..#",
       "#......#.........#...........#",
       "#..e...#....o....#.....a.....#",
       "#......#.........#...........#",
       "#......#.........#....E......#",
       "##############################"]),
 dict(name='V · SAGRAJAS (1086)', theme='field', mode='carrera', time=120,
  title='Capítulo V — Sagrajas, año 1086',
  story='Año 1086. Tras la caída de Toledo, los reinos musulmanes de taifas piden ayuda a los <b>almorávides</b> del norte de África. Su emir, <b>Yusuf ibn Tasufin</b>, cruza el estrecho y derrota a Alfonso VI en Sagrajas, cerca de Badajoz.<br><br>El rey está herido y el ejército cristiano se retira. <b>Tienes 2 minutos para escapar</b> hasta el estandarte antes de que te rodeen.<br><br>No te pares a pelear con todos: ¡corre!',
  cry='¡Retirada! ¡Proteged al rey y corred!', waves=['murcielago', 'murcielago', 'esqueleto', 'arquero'],
  map=["##################################",
       "#P.......#..........#............#",
       "#........#....e.....#.....a......#",
       "#...e....#..........#............#",
       "#........#....##....#....##......#",
       "#...........a##..........##..e...#",
       "#.............................s..#",
       "######..###########..#########...#",
       "#..........h.........#...........#",
       "#...e.........a......#....e......#",
       "#....................#...........#",
       "#...##########......##....##.....#",
       "#...#.......o#.................e.#",
       "#...#..e.....#......e............#",
       "#...#........###########.....#####",
       "#...................a........#..E#",
       "#.......e.....................h..#",
       "##################################"]),
 dict(name='VI · VALENCIA (1094)', theme='toledo', mode='combate', boss='caudillo',
  title='Capítulo VI — Valencia, año 1094',
  story='Año 1094. <b>Rodrigo Díaz de Vivar, el Cid Campeador</b>, ha conquistado Valencia tras un largo asedio. Pero un gran ejército almorávide llega para recuperarla.<br><br>Eres uno de los caballeros del Cid. Recorre las calles, rompe el cerco y derrota al <b>Caudillo almorávide</b>, que lucha con lanza y embiste sin miedo.<br><br>Si choca contra un muro quedará aturdido: es tu momento.',
  cry='¡Por el Cid Campeador! ¡Valencia es nuestra!', waves=['esqueleto', 'murcielago', 'arquero', 'brujo'],
  map=["##############################",
       "#P.....#.......#.............#",
       "#......#...e...#....a....e...#",
       "#..e........................o#",
       "#......#.......#.............#",
       "###.####..a....####..######..#",
       "#.........#####.......#......#",
       "#..h...e..#...#...e...#..s...#",
       "#.........#...#.......#......#",
       "#####..####...####..###..#####",
       "#............................#",
       "#..C...e....C....e....C...a..#",
       "#...........................h#",
       "######..############..########",
       "#............................#",
       "#..C.....C.....C.....C....C..#",
       "#..o.....e.....B.....e.....h.#",
       "#............................#",
       "#..C.....C.....C.....C....C..#",
       "#.............E..............#",
       "##############################"]),
 dict(name='VII · ALMERÍA (1147)', theme='castle', mode='palancas', order=[2, 0, 1],
  title='Capítulo VII — Almería, año 1147',
  story='Año 1147. <b>Alfonso VII</b>, «el Emperador», ataca Almería, el gran puerto musulmán de al-Ándalus, con ayuda de las flotas de Génova y Barcelona.<br><br>Dentro de la alcazaba, un rastrillo de hierro cierra el paso al estandarte. Se abre con <b>tres palancas que hay que mover en orden: I, II y III</b>. Cada palanca tiene su número encima.<br><br>Si te equivocas de orden, las palancas vuelven a su sitio... y llegan guardias.',
  cry='¡Por el Emperador! ¡A abrir esa alcazaba!', waves=['esqueleto', 'arquero', 'brujo', 'murcielago'],
  map=["##############################",
       "#P.......#..........#........#",
       "#........#....e.....#...L....#",
       "#..e.........................#",
       "#........#..........#........#",
       "####..####...a......####..####",
       "#........#..........#........#",
       "#..L.....#....h.....#....e...#",
       "#...........e................#",
       "#..e.....#..........#...a....#",
       "####..########..#########..###",
       "#............................#",
       "#...e......L...........o.....#",
       "#............................#",
       "##############GG##############",
       "#............................#",
       "#...a........E.........e..h..#",
       "##############################"]),
 dict(key='navas', copy=1, mode='combate', cry='¡Por Castilla, Aragón y Navarra! ¡Deus vult!', waves=['esqueleto', 'murcielago', 'murcielago', 'arquero', 'brujo']),
 dict(name='IX · CÓRDOBA (1236)', theme='nightcity', mode='sigilo', collect=dict(need=3, name='ballesta', plural='ballestas de la muralla', verb='Sabotea'),
  title='Capítulo IX — Córdoba, año 1236',
  story='Año 1236. Una noche de invierno, un grupo de <b>almogávares</b> cristianos escala en silencio las murallas de Córdoba, la antigua capital del califato. Toman una torre y abren paso al rey <b>Fernando III el Santo</b>.<br><br>Tú vas con ellos. <b>Sabotea las 3 ballestas</b> de la muralla sin que den la alarma.<br><br>Recuerda: si golpeas por la espalda a un guardia que no te ha visto, cae de un solo golpe.',
  cry='Ni un ruido... Córdoba despierta cristiana.', waves=['esqueleto', 'murcielago', 'arquero', 'brujo'],
  map=["##############################",
       "#P....#.............#........#",
       "#.....#...e.........#....d...#",
       "#.........##....##.......e...#",
       "#.....#...##....##..#........#",
       "###.###.............###.###..#",
       "#.........e..##..........#...#",
       "#..d.........##.....a....#...#",
       "#......##..........##........#",
       "#......##...e......##....e...#",
       "####..#####....#######..######",
       "#............................#",
       "#..e.....##.......##.....d...#",
       "#........##...a...##.........#",
       "#............................#",
       "#.......e..........E.....e...#",
       "##############################"]),
 dict(name='X · SEVILLA (1248)', theme='river', mode='plataformas', boss='almirante',
  title='Capítulo X — Sevilla, año 1248',
  story='Año 1248. Fernando III asedia Sevilla, la mayor ciudad de al-Ándalus. Un <b>puente de barcas</b> sobre el Guadalquivir une la ciudad con Triana y la abastece. El almirante <b>Ramón de Bonifaz</b> lo rompe con sus naves.<br><br><b>Cruza el río saltando</b> de piedra en piedra (ruta norte) o súbete a la <b>balsa</b> (ruta sur). Si caes al agua, vuelves a la orilla con menos salud.<br><br>En la otra orilla te espera el <b>Almirante de Sevilla</b>.',
  cry='¡A cruzar el Guadalquivir! ¡Por Fernando el Santo!', waves=['esqueleto', 'arquero', 'murcielago'],
  map=river_map()),
 dict(name='XI · EL SALADO (1340)', theme='field', mode='supervivencia', time=80, after='boss', boss='sultan',
  title='Capítulo XI — El Salado, año 1340',
  story='Año 1340. El sultán <b>benimerín</b> de Marruecos, aliado con el reino nazarí de Granada, cruza el estrecho con un ejército inmenso y sitia Tarifa. <b>Alfonso XI de Castilla</b> y <b>Alfonso IV de Portugal</b> acuden juntos a socorrerla.<br><br>Junto al río Salado, <b>resiste las oleadas</b> hasta que su campeón entre en batalla, y después derrótalo.<br><br>Será la última gran invasión desde África.',
  cry='¡Castilla y Portugal juntas! ¡Que vengan!', waves=['esqueleto', 'murcielago', 'arquero', 'brujo', 'brujo'],
  map=["##############################",
       "#............................#",
       "#..C......e.......e......C...#",
       "#......a..............a......#",
       "#............................#",
       "#....C........h.........C....#",
       "#..e......................e..#",
       "#...........B................#",
       "#............................#",
       "#..o......C.......C.......s..#",
       "#............................#",
       "#..e.........P............e..#",
       "#............................#",
       "#....C.....s......o.....C....#",
       "#..a......................a..#",
       "#..........h.......h.........#",
       "#.............E..............#",
       "##############################"]),
 dict(key='granada', copy=2, mode='combate', cry='¡Por los Reyes Católicos! ¡Granada será cristiana!', waves=['esqueleto', 'murcielago', 'arquero', 'brujo', 'brujo']),
]
MUSICA = ['shadow', 'lengua', 'qanun', 'senda', 'firestring', 'jaleo', 'flamencologia', 'rebeles', 'yerbaguena', 'juxta', 'perro', 'nuncagranada']
ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']

def check(L):
    R = L['map']; W = max(map(len, R)); D = len(R); errs = []
    if any(len(r) != W for r in R): errs.append('filas desiguales')
    g = lambda x, z: R[z][x] if 0 <= z < D and 0 <= x < len(R[z]) else '#'
    start = next((x, z) for z in range(D) for x in range(W) if g(x, z) == 'P')
    raft_rows = {z for z in range(D) if '=' in R[z]}
    keys, opened = set(), set()
    def passable(ch):
        if ch in '# C': return False
        if ch in 'XYZ': return {'X': '1', 'Y': '2', 'Z': '3'}[ch] in keys
        if ch == 'G': return 'G' in opened
        return True
    def land(ch): return passable(ch) and ch not in '~='
    while True:
        seen = {start}; q = [start]
        while q:
            x, z = q.pop()
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, nz = x + dx, z + dz; ch = g(nx, nz)
                ok = False
                if ch in '~=': ok = nz in raft_rows
                elif passable(ch): ok = True
                if ok and (nx, nz) not in seen: seen.add((nx, nz)); q.append((nx, nz))
                if ch == '~' and land(g(x, z)) and land(g(x + 2 * dx, z + 2 * dz)):   # salto de una casilla
                    j = (x + 2 * dx, z + 2 * dz)
                    if j not in seen: seen.add(j); q.append(j)
        new = {g(x, z) for x, z in seen if g(x, z) in '123'} - keys
        levers = [p for p in seen if g(*p) == 'L']
        if L.get('mode') == 'palancas' and len(levers) == 3 and 'G' not in opened: opened.add('G'); continue
        if not new: break
        keys |= new
    ents = [(g(x, z), x, z) for z in range(D) for x in range(W) if g(x, z) not in '.#~ C=XYZG']
    un = [e for e in ents if (e[1], e[2]) not in seen]
    if un: errs.append('inalcanzables: ' + str(un))
    if L.get('mode') in ('sigilo',) and sum(r.count('d') for r in R) < L['collect']['need']: errs.append('faltan objetos')
    return errs, sum(1 for e in ents if e[0] in 'eabwB')

out = []
for i, L in enumerate(LV):
    if 'copy' in L:
        o = OLD[L['copy']]; base = dict(name=o['name'], theme=o['theme'], boss=o.get('boss'), title=o['title'], story=o['story'], map=o['map'])
        base.update({k: v for k, v in L.items() if k not in ('copy', 'key')}); L = base
    num = ROMAN[i]
    L['name'] = num + ' · ' + L['name'].split(' · ', 1)[1]
    L['title'] = 'Capítulo ' + num + ' — ' + L['title'].split(' — ', 1)[1]
    errs, ne = check(L)
    print(f"{L['name']:<34} {L['mode']:<14} {len(L['map'][0])}x{len(L['map'])} enemigos={ne}", 'OK' if not errs else errs)
    L['music'] = MUSICA[i]
    out.append(L)
js = '//MAPS_START\nconst LEVELS = ' + json.dumps(out, ensure_ascii=False, indent=1) + ';\n//MAPS_END'
s = open('index.html', encoding='utf-8').read()
s = re.sub(r'//MAPS_START.*?//MAPS_END', lambda m: js, s, count=1, flags=re.S)
open('index.html', 'w', encoding='utf-8').write(s)
print('niveles escritos:', len(out))
