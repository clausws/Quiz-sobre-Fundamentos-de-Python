preguntas = {
    'ask_1': '''1. ¿Qué es un booleano?

A) Un booleano es un tipo de dato que solo puede tener dos valores: verdadero (True) o falso (False).

B) Un booleano es un tipo de dato que solo puede tener dos valores: 0 o 1, y no admite True ni False.

C) Un booleano es un tipo de dato que puede tener tres valores: verdadero (True), falso (False) o vacío.
''',

    'ask_2': '''
    
    2. ¿Quién creó el lenguaje de programación Python?

A) Python fue creado por Guido van Rossum, un programador neerlandés, y se lanzó públicamente en 1991.

B) Python fue creado por Guido van Rossum, un programador neerlandés, y se lanzó públicamente en 2001.

C) Python fue creado por James Gosling, un programador canadiense, y se lanzó públicamente en 1991.
''',

    'ask_3': '''
    
    3. Un estadounidense con genes dominantes sobre todos los demás come una manzana con sabor a kiwi. Si mientras se la come se pone sus pantuflas, ¿de qué color es su conjunto de pijama?

A) Rosa
B) Verde pastel
C) Fucsia
D) Musgo cálido

E) Omitir

Nota: No tiene nada que ver, simplemente es lógica...
''',

    'ask_4': '''
    
    4. Una afirmación:

A) En Python, input() siempre devuelve un str, y si el usuario presiona Enter sin escribir nada, lanza un ValueError.

B) En Python, input() siempre devuelve un str, y si el usuario presiona Enter sin escribir nada, devuelve None.

C) En Python, input() siempre devuelve un str, y si el usuario presiona Enter sin escribir nada, devuelve "\\n".

D) En Python, input() siempre devuelve un str, y si el usuario presiona Enter sin escribir nada, devuelve una cadena vacía "".
''',

    'ask_5': '''
    
    5. Python es:

A) Python es un lenguaje de programación de bajo nivel, interpretado y de propósito general, que usa la indentación para delimitar bloques de código.

B) Python es un lenguaje de programación de alto nivel, interpretado y de propósito general, que usa llaves {} para delimitar bloques de código.

C) Python es un lenguaje de programación de alto nivel, interpretado y de propósito general, que usa la indentación para delimitar bloques de código.

D) Python es un lenguaje de programación de alto nivel, compilado y de propósito general, que usa la indentación para delimitar bloques de código.
''',
}

respuestas = {
  'ask_1': 'a',
  'ask_2': 'a',
  'ask_3': ('b', 'd'),
  'ask_4': 'd', 
  'ask_5': 'c'
}

puntaje = 0

print('''Holaaa, mi nombre es Claudio, creador de este código base con el fin de aplicar los conocimientos que adquirí al completar la unidad de Fundamentos de Python por freeCodeCamp. Un agradecimiento fuerte y les deseo suerte en este quiz :)... \n''')

print(preguntas['ask_1'])

respuesta = input('¿Cuál es la respuesta correcta?: ').lower().strip()
if respuesta == 'a':
  puntaje += 2
  print('\n ¿Sabías que todo aquello que no tenga valor —dígase cadena vacía o el 0— es considerado como False, mientras que todo lo contrario es considerado True?')
elif respuesta == 'b':
      print('\n Aunque 0 se considera como un valor False y 1 un valor True, los únicos booleanos que existen como acabo de mencionar son: "True" y "False".')
elif respuesta == 'c':
      print('\n Solo existen dos booleanos: True y False.')
else:
  while True:
    print(f'\n {respuesta} no es una de las respuestas que puedes seleccionar. Las únicas opciones son: A, B y C.')
    respuesta = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()

    if respuesta not in ['a', 'b', 'c']:
      continue
    elif respuesta == 'a':
      puntaje += 2
      print('\n ¿Sabías que todo aquello que no tenga valor —dígase cadena vacía o el 0— es considerado como False, mientras que todo lo contrario es considerado True?') 
      break
    elif respuesta == 'b':
      print('\n Aunque 0 se considera como un valor False y 1 un valor True, los únicos booleanos que existen como acabo de mencionar son: "True" y "False".')
      break
    elif respuesta == 'c':
      print('\n Solo existen dos booleanos: True y False.')
      break
  
  
print(preguntas['ask_2'])

respuesta_2 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()
if respuesta_2 == 'a':
  puntaje += 2
  print('\n Guido van Rossum empezó a crear Python en diciembre de 1989 como un proyecto pasatiempo durante las vacaciones de Navidad, mientras su oficina estaba cerrada.')
elif respuesta_2 == 'b':
  print('\n El lanzamiento público inicial de Python ocurrió en 1991.')
elif respuesta_2 == 'c':
  print('\n James Gosling es el creador del lenguaje Java.')
else:
  while True:
    print(f'\n {respuesta_2} no es una de las respuestas que puedes seleccionar. Las únicas opciones son: A, B y C.')
    respuesta_2 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()
    if respuesta_2 not in ['a', 'b', 'c']:
      continue
    elif respuesta_2 == 'a':
      puntaje += 2
      print('\n Guido van Rossum empezó a crear Python en diciembre de 1989 como un proyecto pasatiempo durante las vacaciones de Navidad, mientras su oficina estaba cerrada.')
      break
    elif respuesta_2 == 'b':
      print('\n El lanzamiento público inicial de Python ocurrió en 1991.')
      break
    elif respuesta_2 == 'c':
      print('\n James Gosling es el creador del lenguaje Java.')
      break


print(preguntas['ask_3'])

respuesta_3 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()
if respuesta_3 == 'a':
  print('\n Los genes que dominan por sobre todos los demás son los de los españoles; en base a las opciones podemos deducir que este es rubio, por lo que al mezclar un color rubio con el otro que nos dan (manzana sabor a kiwi, o sea verde :v) deducimos que los dos posibles colores son B y D.')
elif respuesta_3 == 'b':
  puntaje += 2
  print('\n Aprendí ese dato sobre genes durante una evaluación sorpresa, y vaya que se me quedó...')
elif respuesta_3 == 'c':
  print('\n Los genes que dominan por sobre todos los demás son los de los españoles; en base a las opciones podemos deducir que este es rubio, por lo que al mezclar un color rubio con el otro que nos dan (manzana sabor a kiwi, o sea verde :v) deducimos que los dos posibles colores son B y D.')
elif respuesta_3 == 'd':
  puntaje += 2
  print('\n Aprendí ese dato sobre genes durante una evaluación sorpresa, y vaya que se me quedó...')
elif respuesta_3 == 'e':
  print('\n Si te lo proponías, lo habrías logrado...')
else:
  while True:
    print(f'\n {respuesta_3} no es una de las respuestas que puedes seleccionar. Las únicas opciones son: A, B, C, D y E.')
    respuesta_3 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()

    if respuesta_3 not in ['a', 'b', 'c', 'd', 'e']:
      continue
    elif respuesta_3 == 'a':
      print('Los genes que dominan por sobre todos los demás son los de los españoles; en base a las opciones podemos deducir que este es rubio, por lo que al mezclar un color rubio con el otro que nos dan (manzana sabor a kiwi, o sea verde :v) deducimos que los dos posibles colores son B y D.')
      break
    elif respuesta_3 == 'b':
      puntaje += 2
      print('Aprendí ese dato sobre genes durante una evaluación sorpresa, y vaya que se me quedó...')
      break
    elif respuesta_3 == 'c':
      print('Los genes que dominan por sobre todos los demás son los de los españoles; en base a las opciones podemos deducir que este es rubio, por lo que al mezclar un color rubio con el otro que nos dan (manzana sabor a kiwi, o sea verde :v) deducimos que los dos posibles colores son B y D.')
      break
    elif respuesta_3 == 'd':
      print('Aprendí ese dato sobre genes durante una evaluación sorpresa, y vaya que se me quedó...')
      puntaje += 2
      break
    elif respuesta_3 == 'e':
      print('Si te lo proponías, lo habrías logrado...')
      break



print(preguntas['ask_4'])

respuesta_4 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()
if respuesta_4 == 'a':
  print('\n input() nunca lanza un ValueError cuando el usuario presiona Enter sin escribir nada; en ese caso devuelve simplemente una cadena vacía "".')
elif respuesta_4 == 'b':
  print('\n input() siempre devuelve una cadena de texto (str).')
elif respuesta_4 == 'c':
  print('\n Al presionar Enter, input() lee la línea y elimina automáticamente el salto de línea final (\\n) antes de devolver el resultado.')
elif respuesta_4 == 'd':
  puntaje += 2
  print('\n Cuando el usuario presiona Enter sin escribir nada, input() devuelve una cadena vacía "".')
else:
  while True:
    print(f'\n {respuesta_4} no es una de las respuestas que puedes seleccionar. Las únicas opciones son: A, B, C y D.')
    respuesta_4 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()

    if respuesta_4 not in ['a', 'b', 'c', 'd']:
      continue
    elif respuesta_4 == 'a':
      print('\n input() nunca lanza un ValueError cuando el usuario presiona Enter sin escribir nada; en ese caso devuelve simplemente una cadena vacía "".')
      break
    elif respuesta_4 == 'b':
      print('\n input() siempre devuelve una cadena de texto (str).')
      break
    elif respuesta_4 == 'c':
      print('\n Al presionar Enter, input() lee la línea y elimina automáticamente el salto de línea final (\\n) antes de devolver el resultado.')
      break
    elif respuesta_4 == 'd':
      puntaje += 2
      print('\n Cuando el usuario presiona Enter sin escribir nada, input() devuelve una cadena vacía "".')
      break


print(preguntas['ask_5'])

respuesta_5 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()
if respuesta_5 == 'a':
  print('\n Python es un lenguaje de alto nivel (cercano al lenguaje humano y abstraído del hardware/memoria directa), no de bajo nivel como ensamblador o código máquina.')
elif respuesta_5 == 'b':
  print('\n Python no usa llaves {} para delimitar bloques de código (eso es común en C, C++, Java o JavaScript); Python usa indentación (espacios o tabulaciones).')
elif respuesta_5 == 'c':
  puntaje += 2
  print('\n Python es de alto nivel, de propósito general, se ejecuta mediante un intérprete y delimita bloques de código (como if, for, def) mediante la indentación.')
elif respuesta_5 == 'd':
  print('\n Python se trata habitualmente como un lenguaje interpretado (aunque internamente compila código fuente a bytecode .pyc antes de que lo ejecute la máquina virtual de Python, no es un lenguaje compilado tradicional a código nativo como C o C++) :v')
else:
  while True:
    print(f'\n {respuesta_5} no es una de las respuestas que puedes seleccionar. Las únicas opciones son: A, B, C y D.')
    respuesta_5 = input('\n ¿Cuál es la respuesta correcta?: ').lower().strip()

    if respuesta_5 not in ['a', 'b', 'c', 'd']:
      continue
    elif respuesta_5 == 'a':
      print('\n Python es un lenguaje de alto nivel (cercano al lenguaje humano y abstraído del hardware/memoria directa), no de bajo nivel como ensamblador o código máquina.')
      break
    elif respuesta_5 == 'b':
      print('\n Python no usa llaves {} para delimitar bloques de código (eso es común en C, C++, Java o JavaScript); Python usa indentación (espacios o tabulaciones).')
      break
    elif respuesta_5 == 'c':
      puntaje += 2
      print('\n Python es de alto nivel, de propósito general, se ejecuta mediante un intérprete y delimita bloques de código (como if, for, def) mediante la indentación.')
      break
    elif respuesta_5 == 'd':
      print('\n Python se trata habitualmente como un lenguaje interpretado (aunque internamente compila código fuente a bytecode .pyc antes de que lo ejecute la máquina virtual de Python, no es un lenguaje compilado tradicional a código nativo como C o C++) :v')
      break


if respuesta == respuestas['ask_1']:
  respuesta = True
else:
  respuesta = False

if respuesta_2 == respuestas['ask_2']:
  respuesta_2 = True
else:
  respuesta_2 = False

if respuesta_3 in respuestas['ask_3']:
  respuesta_3 = True
else:
  respuesta_3 = False

if respuesta_4 == respuestas['ask_4']:
  respuesta_4 = True
else:
  respuesta_4 = False

if respuesta_5 == respuestas['ask_5']:
  respuesta_5 = True
else:
  respuesta_5 = False

v = 'Correcta'
f = 'Incorrecta'
ask = 0
respuestas_del_usuario = [respuesta, respuesta_2, respuesta_3, respuesta_4, respuesta_5]

for resultado in respuestas_del_usuario:
  if resultado:
    ask += 1
    print(f'\n Tu respuesta número {ask} es {v}')
  else:
    ask += 1 
    print(f'\n Tu respuesta número {ask} es {f}')

print(f'\n Por lo que tu puntaje es de: {puntaje}')
if puntaje < 4:
  print('Échale ganas :)')
elif puntaje >= 4 and puntaje < 8:
  print('Puedes lograr más que eso...')
elif puntaje >= 8:
  print('Bravo che, ahora sígueme para que veas cómo evoluciona mi código <3')
