# Guiones de los resúmenes en audio · IA con agentes

Salen de las respuestas modelo de las tarjetas `recall` de cada módulo. Audio pendiente de generar.

---

## m1

Módulo uno: de preguntar a dirigir. Un chat contesta y tú haces el resto. Un flujo fijo sigue siempre los mismos pasos, que alguien dejó definidos. Un agente recibe un resultado por lograr, decide los pasos según lo que encuentra, usa herramientas y sigue hasta terminar. El agente sirve cuando no puedes saber el camino de antemano. El flujo fijo gana cuando el camino nunca cambia, porque es más barato y falla menos. Cuando algo salga mal, no culpes al modelo. Revisa el encargo: si dijiste qué querías y cómo se ve terminado. Luego el contexto: si tenía el dato que necesitaba. Después las herramientas: si podía hacer lo que le pediste. También los permisos y la memoria. Y al final, la verificación: si había una prueba que habría detectado el error. Cambiar de modelo es lo último que se intenta, porque el siguiente tendría los mismos huecos.

## m2

Módulo dos: el encargo. Un buen encargo lleva cuatro partes. La meta, que es el resultado que quieres. El contexto, que dice para quién es y qué debe saber. Los límites, que son lo que no puede tocar ni enviar. Y cómo se ve terminado, con su prueba. Suma una frase con el porqué. La última parte importa porque, sin ella, el agente se detiene cuando el trabajo se ve listo, y la revisión completa te toca a ti. Suelta los parches viejos. Las mayúsculas hoy hacen que el modelo exagere la regla; si una regla no admite excepción, va como candado. Pedirle que piense paso a paso ya no es el control: eso lo mueve el nivel de esfuerzo. El rol de experto cambia el tono, no la exactitud. Sirve más decir para quién es, dar el contexto y poner una prueba concreta, que se pase o no se pase.

## m3

Módulo tres: contexto y memoria. Todo lo que está en la ventana se vuelve a leer y compite por la atención del agente. Dale el conjunto más chico que sirva. Con mucho texto todavía encuentra un dato suelto, pero falla al contar, juntar o comparar casos regados. Por eso abre un chat nuevo en cada tarea, resume cuando se alargue y deja los conteos a un programa. La memoria es otra cosa: sobrevive entre chats. Guarda pocas cosas, con fecha y con su origen: si lo dijiste tú, si se vio en un documento o si es una suposición. Las reglas solo salen de ti, nunca de un correo o una página. Una vez al mes, pide un repaso de lo repetido y lo vencido. Hazlo sobre una copia y aprueba los cambios. Y nunca guardes claves ni datos delicados de otras personas.

## m4

Módulo cuatro: verificar. Ya quedó es una afirmación, y los agentes tienden a calificarse de más. Pide evidencia que puedas ver sin confiar en nadie: una captura, dos totales que cuadran o la liga que abre. Pregunta también qué no pudo comprobar, porque eso te dice dónde mirar. Y déjalo como regla fija, para no pedirlo cada vez. Para saber si un cambio de verdad mejoró a tu agente, arma un examen de unos veinte casos: normales, raros, los que debe rechazar y los que ya fallaron. Mide antes, mueve una sola cosa y vuelve a medir. Quédate con el cambio solo si sube. Guarda preguntas escondidas para la prueba final. Así ves si mejoró en general o si solo se acomodó a las que vio. Y cuando ya no puedas revisar todo, revisa una muestra, lo raro y siempre lo que no se puede deshacer.

## m5

Módulo cinco: herramientas, skills y candados. Una regla dice algo que el agente debe saber siempre. Un skill guarda un procedimiento y se abre solo cuando toca. Un conector le da datos o acciones que no tenía. Un candado bloquea lo que no debe pasar, aunque el agente quiera hacerlo. Los primeros son peticiones; el último es una garantía para ese caso. Crea un skill solo si el procedimiento ya se repitió tres veces, o si corregiste lo mismo dos veces. Haz la tarea con el agente hasta que quede bien, y de ahí saca el skill, con tus errores reales y un ejemplo bueno. Pruébalo en tres casos, con y sin él. Si no cambia nada, bórralo. Y cuando cambie el modelo, vuelve a probar. Lo que cueste dinero, clientes o datos, súbelo a candado, y pide ver un intento bloqueado.

## m6

Módulo seis: autonomía. La confianza se da por tarea, no por agente, y sube un escalón a la vez. Primero lo hacen juntos. Luego él prepara y tú apruebas. Después hace, y revisas una muestra. Sube cuando haya una racha limpia y una prueba que detecte la falla más cara. Lo que no se puede deshacer, como pagar, enviar o borrar, siempre pide tu sí. Si cambia el modelo, o hay un error grave, baja un escalón. Y antes de armar un equipo, pregunta si el trabajo es independiente o va en cadena. Si son muchas búsquedas separadas, varios agentes ganan tiempo. Si cada paso depende del anterior, un solo agente con buen contexto suele salir igual o mejor, y cuesta menos, porque en cada entrega se pierde información. El freno siempre va afuera: un tope, un permiso que no tiene o un botón que tú aprietas.

## m7

Módulo siete: seguridad. La inyección de instrucciones es una orden escondida dentro de algo que la inteligencia artificial lee, como un correo o una página. Puede confundirla con una orden tuya, porque para ella todo es texto. Protégete con una regla, que las órdenes solo vienen de ti, y sobre todo con permisos: si cae en la trampa, que no pueda hacer mucho daño. Ningún modelo promete que no caerá nunca. Aplica la regla de dos. Hay tres capacidades: leer cosas de extraños, ver información sensible, y cambiar cosas o comunicarse hacia afuera. Sin supervisión, un agente debe tener máximo dos. Si necesita las tres, pártelo en pasos separados, o que una persona apruebe antes de la acción. Y si algo sale mal, no le pidas que se detenga: quítale el acceso, cambia las claves y recupera desde un respaldo que él no pueda tocar.

## m8

Módulo ocho: de primera mano. Quienes construyen estas herramientas comparten cómo trabajan, y conviene escucharlos sin creerles todo, porque también las venden. Copia primero la práctica que más dura: dale a la inteligencia artificial una forma de comprobar su trabajo. Que use la herramienta como una persona, que intente romperla y que te diga qué no pudo probar. Pide el resultado y no los pasos, con un número cuando se pueda medir. Sueña grande, pero revisa una maqueta y aprueba pieza por pieza. Escribe tus principios de producto, diseño y seguridad, y ponles fecha. Y cuando oigas que los expertos dejan que la inteligencia artificial apruebe todo, pregunta qué hay debajo: pruebas, etapas y regreso rápido. Para lo tuyo, usa una sola pregunta. Si se equivoca una vez, ¿lo puedo deshacer? Si puedes, suéltalo con una prueba. Si no, que se quede con tu firma.

## m9

Módulo nueve: criterio, costo y tu sistema. Cuando una respuesta salga mal, ve en orden. Primero revisa si tenía el contexto que necesitaba, porque es lo más común y lo más barato. Si lo tenía, pero saltó pasos, sube el esfuerzo. Si tenía todo, se esforzó y aun así falló, sube de modelo. Elige las dos cosas al inicio, porque cambiarlas a medio chat sale más caro. Y cuida que la inteligencia artificial no piense por ti. Escribe tu respuesta en una línea antes de preguntar, para tener con qué comparar. Pide el mejor argumento en contra, porque tiende a darte la razón. Escoge el dato que más te dolería que estuviera mal, y compruébalo. En lo que quieras aprender, haz el primer intento y pide explicaciones. No mandes nada que no puedas defender. Puedes delegar el trabajo, pero no el entendimiento.
