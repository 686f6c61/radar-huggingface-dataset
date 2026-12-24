# zaydmulani/Parry-53M

## Resumen

Parry-53M es un transformer causal de 52,8 millones de parametros desarrollado por zaydmulani que juega a PvP de espada 1v1 en Minecraft Java a partir de estado estructurado del juego, sin usar pixeles. El modelo recibe los ultimos 24 ticks de observaciones (251 floats por tick) mas el timing de los tres ultimos golpes del oponente, y predice los siguientes 5 ticks (250 ms) de acciones de movimiento, vision y clic a 20 Hz.

Su relevancia radica en que demuestra un pipeline completo de aprendizaje por refuerzo e imitacion en un dominio de juego competitivo: behavior cloning sobre 4,5 millones de frames, PPO con aproximadamente 50.000 combates y 4,9 millones de decisiones, y 25 rondas de DAgger con unas 14.600 peleas. Todo el entrenamiento se ejecuto en una unica RTX 5060 Ti de 16 GB, lo que lo convierte en un caso practico de entrenamiento de agentes de juego con recursos de consumo.

El modelo se distribuye con licencia MIT y pesos en safetensors, acompanado de un repositorio con el pipeline de entrenamiento y el bot cliente en Node.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, d=576, 13 capas, 9 cabezas de atencion |
| Parametros totales | 52.817.187 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24 ticks de observacion (entrada) + prediccion de 5 ticks |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acciones, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Especificaciones adicionales del modelo:

| Parametro | Valor |
|---|---|
| Entrada | 251 floats por tick (ver `spec.json` y `bot/src/agent.js`) |
| Salida | 5 ticks x 10 factores de accion, mas una estimacion de valor |
| Frecuencia de decision | 20 Hz (5 ticks = 250 ms por prediccion) |
| Ficheros | `model.safetensors`, `config.json`, `spec.json`, `results/` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal con dimension de modelo 576, 13 capas y 9 cabezas de atencion. Procesa una ventana de 24 ticks de estado estructurado del juego (251 caracteristicas por tick) y emite un bloque de 5 ticks de acciones (10 factores por tick) junto con una estimacion de valor, lo que permite planificar movimiento, vision y clic con una latencia de decision de 250 ms a 20 Hz. No utiliza vision por computador ni pixeles: toda la informacion proviene de caracteristicas numericas extraidas del estado del juego.

El entrenamiento consta de tres fases. Primero, behavior cloning sobre 4,5 millones de frames extraidos de aproximadamente 22.000 combates entre bots scriptados. Segundo, PPO contra bots scriptados, checkpoints anteriores y el propio modelo, con unas 50.000 peleas y 4,9 millones de decisiones; la recompensa es dano infligido menos dano recibido mas un bonus por victoria, con un termino KL hacia la politica clonada, y esta fase se estanco en torno al 34% de victorias frente al bot duelist. Tercero, DAgger durante 25 rondas con aproximadamente 14.600 peleas y 1,2 millones de ticks etiquetados: Parry juega y un script mas fuerte etiqueta la mejor accion en cada estado visitado, usando en las ultimas 14 rondas unicamente la informacion visible por Parry. Todo el proceso se ejecuto en una sola RTX 5060 Ti de 16 GB.

## Capacidades

- Juego de PvP 1v1 con espada en Minecraft Java a partir de estado estructurado, sin vision por pixeles.
- Prediccion de acciones de movimiento, vision y clic en bloques de 5 ticks (250 ms) a 20 Hz.
- Aprendizaje de patrones de timing del oponente: el modelo incorpora el timing de los tres ultimos golpes del rival.
- Estimacion de valor del estado, util para entrenamiento y evaluacion.
- Comportamiento multi-paso dentro de cada bloque de 5 ticks predichos.
- No dispone de tool calling, function calling, capacidades de agente generico, multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Entrenamiento de bots de PvP para servidores privados: el modelo puede actuar como sparring de alta calidad (96,1% de victorias frente al bot duelist scriptado) en arenas 1v1 controladas, siempre en servidores propios o mundos singleplayer.
- Investigacion en aprendizaje por refuerzo e imitacion: el repositorio incluye el pipeline completo (behavior cloning, PPO y DAgger) y sirve como referencia reproducible para entrenar agentes en dominios de juego con estado estructurado.
- Generacion de datos de combate sinteticos: al jugar a 20 Hz contra bots scriptados puede producir trazas etiquetadas de estados y acciones utiles para entrenar otros agentes.
- Evaluacion de bots scriptados: los resultados publicados frente a bots como duelist, hopper, patient, rhythm, rusher, kiter y mineflayer-pvp (niveles 1 a 3) permiten usar Parry como referencia de rendimiento.
- Estudio de tecnicas de DAgger: el modelo documenta el salto de rendimiento entre la fase de PPO (34% frente a duelist) y tras DAgger (96,1%), lo que lo hace util como caso de estudio metodologico.
- Desarrollo de clientes bot en Node.js: el repositorio incluye un bot cliente (`bot/src/agent.js`) que se conecta a un servidor local en `127.0.0.1:25565`, util como base para integrar el modelo en otros proyectos de automatizacion de Minecraft.
- Benchmarking interno de politicas: las tablas de resultados con intervalos de confianza al 95% permiten comparar checkpoints y variantes del propio modelo dentro del mismo repositorio.

## Benchmarks y rendimiento

Resultados del test final (una unica evaluacion con un checkpoint elegido solo con bots de desarrollo):

| Oponente | Combates | Victorias | Empates | Derrotas | Tasa de victoria | Intervalo 95% |
|---|---|---|---|---|---|---|
| duelist (bot scriptado mas fuerte) | 1000 | 961 | 0 | 39 | 96,1% | 95 a 97% |
| hopper (reservado hasta el test) | 250 | 232 | 0 | 18 | 92,8% | 89 a 95% |
| patient (reservado hasta el test) | 250 | 250 | 0 | 0 | 100,0% | 98 a 100% |
| rhythm (reservado hasta el test) | 250 | 216 | 0 | 34 | 86,4% | 82 a 90% |
| circler (bot de desarrollo) | 250 | 237 | 0 | 13 | 94,8% | 91 a 97% |
| Parry tras PPO, antes de DAgger | 250 | 201 | 0 | 49 | 80,4% | 75 a 85% |

Otras comparativas medidas despues con el mismo modelo:

| Oponente | Combates | Victorias | Empates | Derrotas | Tasa de victoria | Intervalo 95% |
|---|---|---|---|---|---|---|
| Parry duelist specialist (checkpoint anterior) | 250 | 17 | 0 | 233 | 6,8% | 4 a 11% |
| duelist que golpea cada 13 ticks | 250 | 209 | 0 | 41 | 83,6% | 79 a 88% |
| duelist que golpea cada 14 ticks | 100 | 93 | 0 | 7 | 93,0% | 86 a 97% |
| duelist que golpea cada 11 ticks | 100 | 90 | 0 | 10 | 90,0% | 83 a 94% |
| duelist que cambia de ritmo a mitad de combate | 100 | 79 | 0 | 21 | 79,0% | 70 a 86% |
| rusher (bot de desarrollo) | 100 | 95 | 0 | 5 | 95,0% | 89 a 98% |
| kiter (bot de desarrollo) | 100 | 100 | 0 | 0 | 100,0% | 96 a 100% |
| Parry tras imitacion solamente | 100 | 98 | 0 | 2 | 98,0% | 93 a 99% |
| duelist_lite | 100 | 100 | 0 | 0 | 100,0% | 96 a 100% |
| mineflayer-pvp, nivel 3 | 100 | 100 | 0 | 0 | 100,0% | 96 a 100% |
| mineflayer-pvp, nivel 2 | 100 | 100 | 0 | 0 | 100,0% | 96 a 100% |
| mineflayer-pvp, nivel 1 | 100 | 100 | 0 | 0 | 100,0% | 96 a 100% |

Cada combate se disputa en una arena amurallada de 25x25 con armadura de hierro, espadas de diamante y 2 manzanas doradas por jugador, a 20 ticks por segundo y con lados aleatorios. Los empates cuentan como media victoria. Parry pierde el 93% de sus combates frente a un checkpoint anterior de si mismo (el duelist specialist, que casi siempre ejecuta su segundo golpe un tick antes) y gana al menos el 79% frente al resto de oponentes de las tablas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 52,8 millones de parametros, lo que en precision completa (FP32) supone aproximadamente 211 MB de pesos; en FP16 unos 106 MB. Con buffers de contexto y overhead de PyTorch, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 5060 Ti, RTX 4090) es mas que suficiente para inferencia. El entrenamiento completo se realizo en una unica RTX 5060 Ti de 16 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM; tambien es viable en CPU para inferencia a 20 Hz.
- Opciones de despliegue: el modelo se sirve mediante el paquete Python `parry.play` del repositorio (`python -m parry.play --model weights --host 127.0.0.1 --port 25565 --target YourName`), con un bot cliente en Node.js (`bot/`) que se conecta al servidor de Minecraft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La decision se emite cada 5 ticks (250 ms) a 20 Hz, pero no se publican mediciones de latencia de inferencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada. Los unicos oponentes comparables documentados son bots scriptados del propio proyecto, no modelos publicados:

| Oponente | Tipo | Resultado de Parry-53M |
|---|---|---|
| duelist | bot scriptado mas fuerte del repo | 96,1% de victorias (1000 combates) |
| mineflayer-pvp niveles 1-3 | bots scriptados externos al pipeline | 100% de victorias (100 combates cada uno) |
| Parry duelist specialist | checkpoint anterior de Parry | 6,8% de victorias (250 combates) |

No hay datos de parametros, contexto, rendimiento ni licencia de alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo conoce un setup concreto (arena plana amurallada, armadura de hierro, espada de diamante, manzanas doradas). Se espera peor rendimiento con otros kits, terreno irregular, escudos, arcos o mas de dos jugadores.
- Sesgo hacia el bot duelist: fue el oponente individual mas frecuente en entrenamiento. Los bots reservados (hopper, patient, rhythm) son la prueba mas justa, y patient es un oponente facil.
- Vulnerabilidad a timing especifico: un oponente que adelanta solo su segundo golpe en un tick puede derrotarlo (vease la fila del duelist specialist, con solo 6,8% de victorias para Parry).
- Solo evaluado contra bots: no se ha medido frente a jugadores humanos.
- Sin lag de red en las mediciones: los bots esperan la decision del modelo en cada tick, por lo que los resultados no incluyen latencia de red; en servidores remotos con ping alto jugara peor.
- Tasas de victoria no comparables fuera del repositorio: los oponentes scriptados se escribieron para este proyecto, asi que los porcentajes solo son comparables dentro del mismo.
- Restriccion de uso: el autor indica explicitamente usarlo solo en servidores propios o mundos singleplayer alojados por el usuario, y no en servidores publicos.
- Licencia MIT: permite uso comercial y modificacion, pero el aviso de uso responsable sobre servidores publicos debe respetarse.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo puede producir acciones suboptimas fuera de la distribucion de estados vista en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaydmulani/Parry-53M
- Repositorio con codigo, pipeline de entrenamiento e instrucciones: https://github.com/zaydmulani09/parry
