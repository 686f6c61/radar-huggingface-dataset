# sakuya9t/efz

## Resumen

EFZ agents es una coleccion de agentes de refuerzo entrenados para jugar a Eternal Fighter Zero, un juego de lucha doujin japones, controlando al personaje Ayu contra cualquier otro personaje. El desarrollo corre a cargo de sakuya9t, que publica tanto los archivos de agente como el port nativo del juego sobre el que se ejecutan. No se trata de un modelo de lenguaje: es un sistema de inferencia de politica (policy network) empaquetado en archivos `.efzagent` que el propio juego carga para controlar a un jugador de forma autonoma.

La relevancia de esta ficha es limitada dentro del catalogo habitual de modelos de IA generativa, ya que el repositorio no contiene pesos de un transformer ni una model card al uso, sino artefactos de aprendizaje por refuerzo para un dominio muy concreto: la IA de un juego de lucha. El entrenamiento combina imitacion de repeticiones de la comunidad (clonando el comportamiento humano con un retardo de reaccion realista) y una liga de oponentes entrenados entre si, con rondas sucesivas documentadas en el repositorio de GitHub.

El tamano del repositorio es de 2,6 GB, repartido entre varios archivos de agente y los archivos de la CPU. La informacion disponible no incluye numero de parametros, arquitectura de red, contexto ni licencia, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de politica de aprendizaje por refuerzo empaquetada en archivos `.efzagent`; no se detalla la topologia) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la politica observa el estado del juego con 11 o 14 fotogramas de retardo segun el archivo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje natural; el dominio es el estado del juego) |
| Licencia | No disponible |
| Formato de pesos | Archivos propietarios `.efzagent` (policy, rutas de combos, modulos y parte de entrenamiento con critico y ajustes); no son safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la topologia de la red neuronal. Lo que si se detalla es el proceso de aprendizaje: los agentes aprendieron primero de repeticiones de la comunidad, clonando el juego humano con un retardo de reaccion comparable al de una persona, y despues mediante una liga de oponentes entrenados. Cada archivo incluye la red de politica, las rutas de combos planificadas a partir de repeticiones, modulos auxiliares (okiplan, pressplan, airthrow, rise, risk) y una parte de entrenamiento con el critico y los ajustes necesarios para seguir entrenando.

Los archivos de la ronda 20 y 18k8 estan entrenados y evaluados con un retardo de 11 fotogramas, mientras que las rondas 16 y 17 operan con 14 fotogramas de retardo. La ronda 20 incorpora una guarda de despertar que responde a las guardas de retroceso (recoil guards) tal como las muestra el combate, y castiga esa situacion. El proceso de entrenamiento y evaluacion por rondas esta documentado en `docs/training-v2.md` del repositorio.

## Capacidades

- Juego de lucha autonomo: controla a Ayu contra cualquier personaje dentro del port nativo del juego.
- Planificacion de combos: las rutas se derivan de repeticiones humanas y el planificador las ejecuta tras conectar un golpe.
- Modulos de comportamiento: okiplan (okizeme), pressplan (presion), airthrow (agarre aereo), rise (levantarse) y risk.
- Guarda de despertar que responde y castiga guardas de retroceso en la ronda 20.
- Adaptacion a retardo de reaccion: opera con 11 o 14 fotogramas de retardo segun el archivo.
- Entrenamiento adicional: el archivo incluye critico y ajustes para seguir entrenando la politica.
- Integracion en red: juega a traves del mismo byte de entrada por fotograma que un mando humano, compatible con EfzRevival 1.02h.
- La CPU del juego con combos: los archivos de la carpeta `cpu/` dotan a la CPU nativa de combos planificados por personaje.

## Casos de uso

- Benchmark de IA para juegos de lucha: usar los agentes como oponente de referencia para medir el progreso de otras politicas en el mismo juego.
- Entrenamiento de nuevos agentes: partir del archivo de la ronda 20, que incluye critico y ajustes, para continuar el entrenamiento con la liga.
- Investigacion en imitacion de comportamiento humano: estudiar como el clonado de repeticiones con retardo realista afecta al estilo de juego resultante.
- Evaluacion de planificadores de combos: comparar las rutas planificadas contra las repeticiones de la comunidad y medir dano medio por nivel de CPU.
- Mejora de la CPU nativa en modos ARCADE y VS CPU: distribuir los archivos de `cpu/` para que la CPU del juego ejecute combos de hasta 1.244 HP de media en nivel 4.
- Pruebas de robustez frente a habitos humanos: los oponentes scriptados con guardas de retroceso, reversals, techs, escapes, jump-ins, lows y throws permiten evaluar la respuesta del agente ante patrones concretos.
- Analisis de partidas reproducibles: el registro de combate guarda cada cesion y las entradas pulsadas, de modo que una pelea se reproduce sin los archivos.

## Benchmarks y rendimiento

La model card incluye resultados de la ronda 20 frente a la ronda 18k8, con 64 partidas por emparejamiento jugadas a traves del codigo del propio juego y oponentes tambien con 11 fotogramas de retardo (mas menos un error estandar):

| Metrica | Ronda 18k8 | Ronda 20 |
|---|---|---|
| Victorias contra los once oponentes entrenados de la liga | 93,5 ±0,9 % | 95,3 ±0,7 % |
| HP propio perdido por ronda en esa liga | 54,8 ±0,7 % | 50,2 ±0,8 % |
| Victorias contra todos los habitos scriptados a la vez | 75,0 ±2,3 % | 90,0 ±1,6 % |
| Victorias contra guardas de retroceso | 80,0 ±2,0 % | 88,8 ±1,3 % |
| Victorias contra la CPU de nivel 4 con los combos del agente | 31,2 ±6,2 % | 43,8 ±4,8 % |

En pruebas de combos con el archivo de Akane contra un oponente inmobil y planificador con tiempo ilimitado, un combo infligio de media 400, 489, 688 y 1.244 HP en los niveles 1 a 4 de la CPU.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU en la informacion disponible; los agentes se ejecutan dentro del port nativo del juego, no como un modelo servido.
- El planificador de combos dispone de un maximo de 8 ms por fotograma para completar el plan, de modo que el juego no se entrecorte; en maquinas lentas un plan incompleto se elige entre las rutas ya probadas y un combo de nivel 4 puede infligir menos dano.
- El repositorio ocupa 2,6 GB, por lo que se necesita ese espacio en disco para descargar los archivos de agente y de CPU.
- El despliegue se realiza compilando el juego desde la rama `release/next` del repositorio (afac5c4 o posterior para las rondas 18k8 y 20; df8208d o posterior para la opcion CPU COMBO) y colocando los archivos en la carpeta `agents` o en la de guardado.
- No se indican latencias ni throughput medidos mas alla del limite de 8 ms por fotograma del planificador.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes de juego de lucha comparables ni datos de modelos de la misma categoria con los que contrastar parametros, contexto o licencia.

## Limitaciones y advertencias

- La ronda 20 pierde mas de la mitad de las partidas contra la CPU de nivel 4 dotada de sus propios combos (43,8 % de victorias).
- Deja escapar al oponente de la esquina.
- El oponente se libra de la mitad de sus combos grandes recuperandose.
- Inicia movimientos hacia golpes que ya estan en marcha.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial ni la redistribucion.
- No se documentan sesgos ni riesgos de alucinacion porque el sistema no genera lenguaje natural; el riesgo relevante es de comportamiento en el juego.
- La compatibilidad depende de la version del juego: la rama `main` solo reproduce el archivo de la ronda 16 hasta que incorpore los cambios de la rama `release/next`.
- Las partidas en red no usan la CPU y no se ven afectadas por los archivos de `cpu/`.
- En maquinas lentas el planificador puede no completar el plan en 8 ms y degradar el dano de los combos de nivel 4.
- No hay datos de parametros, arquitectura ni cuantizacion, lo que impide estimar coste de inferencia fuera del propio juego.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sakuya9t/efz
- Repositorio del juego y los agentes en GitHub: https://github.com/sakuya9t/efz
- Documentacion de entrenamiento por rondas: https://github.com/sakuya9t/efz/blob/release/next/docs/training-v2.md
- Documentacion del formato de archivo y modulos: https://github.com/sakuya9t/efz/blob/release/next/docs/agents.md
