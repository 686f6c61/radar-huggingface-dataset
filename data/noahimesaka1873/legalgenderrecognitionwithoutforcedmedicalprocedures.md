# NoaHimesaka1873/LegalGenderRecognitionWithoutForcedMedicalProcedures

## Resumen

Este repositorio no contiene un modelo de lenguaje: es un agente de aprendizaje por refuerzo para Tetris Battle, empaquetado como un unico fichero ONNX (`model.onnx`, 0,836 MB) y publicado por el usuario NoaHimesaka1873 en el contexto de la asignatura Understanding Machine Learning de la HUFS (otoño de 2026). El artefacto implementa una red residual convolucional de 52.100 parametros denominada TRe(n)sNet, entrenada con TD(lambda) y busqueda de afterstate a 3 capas para jugar partidas de Tetris Battle contra bots y otros agentes.

El modelo resuelve un problema de control secuencial en tiempo real: dado un par de piezas (activa y en reserva), selecciona la mejor colocacion mediante una expansion conjunta `(k1=4, k2=2)` sobre 80 colocaciones candidatas y un controlador determinista de pulsaciones en grafo. Su relevancia es acotada al ambito academico y de investigacion en RL aplicado a juegos, no al procesamiento de lenguaje natural.

No dispone de tokenizador, vocabulario ni capacidades de generacion de texto. El nombre del repositorio es un mensaje politico del autor sobre el reconocimiento legal de genero en Corea del Sur y no guarda relacion tecnica con el contenido del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (TRe(n)sNet, Tetris/Trans Residual Network) con afterstate lookahead a 3 capas |
| Parametros totales | 52.100 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de frames uint8 `[1, 384, 640, 3]`) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`model.onnx`, 0,836 MB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional residual escalar `V(s)` que evalua estados del tablero. La entrada son frames RGB de `384x640` en uint8 que pasan por un extractor de caracteristicas dentro del propio grafo ONNX. Sobre esa representacion se aplica una busqueda de afterstate de Bellman a 3 capas con expansion conjunta de pieza activa y pieza en reserva `(k1=4, k2=2)` sobre las 40 + 40 colocaciones posibles. La red consume 6 canales estaticos del tablero mas 48 dimensiones de contexto. El controlador de pulsaciones (`HOLD -> ROT -> SHIFT -> HARD_DROP`) esta implementado como camino minimo determinista dentro del grafo, sin bucles.

El entrenamiento se realizo en una RX 9070 XT con PyTorch sobre ROCm en `bfloat16` y consta de tres fases: (1) en H7-H10, clonacion de comportamiento macro desde `StrongTeacherV3` y PPO sobre variantes Target y Afterstate; (2) en H13-H15, destilacion a una red escalar `AfterstateTDValueNetV2` de 52,1K parametros entrenada con TD(lambda) (`gamma=0.985`) en autojuego y simulacros de crisis curriculares contra `StrongTeacherV3`, `DefenseSurvivalBot`, `PCComboBot`, `H8/H9/H10` y snapshots historicos de TD (400 actualizaciones); (3) mejoras en tiempo de inferencia sin pesos adicionales: mascara de alcanzabilidad de escalera en forma cerrada min-plus (tropical) para gravedades LV 8-12, lectura del estado de flash `"TETRIS"` back-to-back y guarda letal sensible a la gravedad.

## Capacidades

- Juego de Tetris Battle en tiempo real con planificacion de 3 capas sobre colocaciones conjuntas de pieza activa y reserva.
- Manejo exacto de gravedad alta (LV 8-12, de 0,5 a 2,0 filas por pulsacion) mediante una mascara de alcanzabilidad en forma cerrada.
- Deteccion del estado de flash `"TETRIS"` back-to-back a partir del frame.
- Controlador determinista de pulsaciones con orden fijo `HOLD -> ROT -> SHIFT -> HARD_DROP`.
- Inferencia en CPU monohilo a 8,50 ms p50 y 9,27 ms p95, con 0 ticks de retardo y 0 bloqueos de 1,5 s o superiores en 500 partidas evaluadas.
- No soporta tool calling, function calling, agentes multi-paso fuera del juego, capacidades multilingues ni modos de razonamiento tipo thinking.

## Casos de uso

- Investigacion en aprendizaje por refuerzo aplicado a juegos: el modelo sirve como referencia reproducible de TD(lambda) con afterstate lookahead en un entorno de acciones discretas y observaciones visuales, con un unico fichero ONNX facil de cargar.
- Evaluacion de tecnicas de destilacion: la fase H13-H15 documenta como destilar un profesor de mayor capacidad a una red escalar de 52,1K parametros, util como caso de estudio en cursos de ML.
- Benchmark de agentes de Tetris: el autor proporciona conjuntos de semillas fijos (`90000..90019`, `91000..91019`) y comparaciones contra `StrongTeacherV3`, `DefenseSurvivalBot`, `PCComboBot` y `Peacesign19/tetris-battle`, lo que permite replicar evaluaciones.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,836 MB y ejecutarse en CPU monohilo, puede integrarse en sistemas embebidos o en pipelines de CI para pruebas de regresion de agentes.
- Estudio de controladores deterministas en grafo: el camino minimo de pulsaciones sin bucles es un ejemplo de como trasladar logica de control a ONNX para evitar dependencias de runtime.
- Comparacion de estrategias de busqueda: la expansion conjunta `(k1=4, k2=2)` frente a busquedas mas simples permite medir el impacto del ancho de busqueda en la tasa de victoria.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, con semillas reservadas y CPU monohilo (`charge_time=True`).

| Prueba | Resultado |
|---|---|
| Suite automatizada de 13 oponentes (260 partidas, semillas 90000-90019) | 260/260 (100,0 %), 0 ticks de retardo, 86,0 envios de media frente a `StrongTeacherV3(wait=4)` |
| Resistencia `act_game` de 40 partidas frente a `DefenseSurvivalBot(wait=4)` | 40/40 (100,0 %), 77,83 APM, 0 bloqueos |
| Resistencia `act_game` de 40 partidas frente a `PCComboBot(wait=4)` | 40/40 (100,0 %), 76,27 APM, 0 bloqueos |
| Cara a cara contra `H9` (semillas 90000-90019) | 20/20 (77,45 APM) |
| Cara a cara contra `H8` | 19/20 (79,60 APM) |
| Cara a cara contra `H10` | 20/20 |
| Cara a cara contra `riverstill05/tetris-battle-cnn@79026f57` | 20/20 (76,41 APM, 0 bloqueos) |
| Cara a cara contra `riverstill05/tetris-battle-cnn@latest` | 20/20 |
| Contra `Peacesign19/tetris-battle@a9dbd008` (semillas 90000-90019) | 19/20 (95,0 %), 74,4 APM, 0 bloqueos |
| Contra `Peacesign19/tetris-battle@a9dbd008` (semillas 91000-91019) | 16/20 (80,0 %), 75,7 APM, 0 bloqueos |
| Combinado contra `Peacesign19/tetris-battle@a9dbd008` | 35/40 (87,5 %), 0 bloqueos |

Latencia: 8,50 ms p50 y 9,27 ms p95 en 1 hilo de CPU.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU y el fichero ONNX ocupa 0,836 MB.
- GPU recomendadas: no se requiere GPU para inferencia; el entrenamiento se realizo en una RX 9070 XT con ROCm.
- Cabe en cualquier GPU consumer e incluso en CPU monohilo; no se documentan requisitos minimos de GPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime u otro compatible); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este artefacto.
- Latencia y throughput: 8,50 ms p50 y 9,27 ms p95 por decision en 1 hilo de CPU; APM observado entre 74,4 y 79,6 en las partidas evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TRe(n)sNet-TD3Ply) | 52.100 | no aplica (frames 384x640x3) | 100 % en suite de 260 partidas; 87,5 % contra `Peacesign19/tetris-battle` | GPL-3.0 | ONNX en Hugging Face |
| `riverstill05/tetris-battle-cnn@79026f57` | no disponible | no disponible | 0/20 frente a este modelo (76,41 APM) | no disponible | Hugging Face |
| `riverstill05/tetris-battle-cnn@latest` | no disponible | no disponible | 0/20 frente a este modelo | no disponible | Hugging Face |
| `Peacesign19/tetris-battle@a9dbd008` | no disponible | no disponible | 35/40 a favor de este modelo (87,5 %) | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparados mas alla de lo indicado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no admite tool calling ni razonamiento multi-paso fuera del juego.
- El autor advierte que el modelo y los benchmarks seguiran cambiando mientras continue el entrenamiento; los resultados no son definitivos.
- Las evaluaciones se limitan a semillas concretas (`90000..90039`, `91000..91019`) y a un conjunto acotado de oponentes; no hay validacion en entornos fuera de Tetris Battle.
- La licencia GPL-3.0 impone obligaciones de copyleft: cualquier distribucion de obras derivadas debe publicarse bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Riesgo de sobreajuste a los oponentes y semillas de entrenamiento; el rendimiento frente a `Peacesign19/tetris-battle` cae del 95,0 % al 80,0 % al cambiar de conjunto de semillas.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero el nombre del repositorio responde a una postura politica del autor y no debe interpretarse como una funcionalidad tecnica.
- No hay informacion sobre cuantizaciones, versiones previas ni garantias de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/NoaHimesaka1873/LegalGenderRecognitionWithoutForcedMedicalProcedures
- Rainbow Action (organizacion citada por el autor): https://rainbowaction.kr/
- Repositorio de referencia `riverstill05/tetris-battle-cnn`: https://huggingface.co/riverstill05/tetris-battle-cnn
- Repositorio de referencia `Peacesign19/tetris-battle`: https://huggingface.co/Peacesign19/tetris-battle
