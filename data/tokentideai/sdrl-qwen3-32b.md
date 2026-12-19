# tokentideAI/SDRL-Qwen3-32B

## Resumen

SDRL-Qwen3-32B es un ajuste fino de Qwen/Qwen3-32B desarrollado por tokentideAI mediante Strategy-Diverse Reinforcement Learning (SDRL), un marco de aprendizaje por refuerzo que convierte modelos de lenguaje abiertos en meta-resolutores adaptativos para problemas de optimizacion de escala industrial. El modelo no se limita a formular problemas matematicos: decide dinamicamente entre tres familias de estrategia (solver exacto con Gurobi, algoritmo combinatorio exacto como programacion dinamica o backtracking, y busqueda heuristica como ALNS, GRASP o recocido simulado) segun la estructura y el tamano de cada instancia.

La propuesta es relevante porque aborda el cuello de botella de los benchmarks clasicos de optimizacion (NL4Opt, MAMO, IndustryOR), donde los modelos suelen fallar al trasladar formulaciones a instancias industriales con datos en ficheros externos. SDRL introduce una recompensa jerarquica de diversidad condicionada por correccion y un esquema de entrenamiento de formato mixto que cubre tanto problemas textuales autocontenidos como instancias ancladas a ficheros. El modelo tiene 32.762.123.264 parametros, se distribuye en safetensors bajo licencia Apache 2.0 y su paper fue aceptado en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-32B, ajustado con RL) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 65,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer denso de 32.762 millones de parametros, y se ajusta mediante SDRL, un paradigma de RL que en lugar de fijar un unico paradigma integrado con solver premia la diversidad de estrategias. La recompensa es jerarquica y esta condicionada por correccion: primero se exige que la solucion sea valida (error relativo inferior a 1e-6 en el protocolo de evaluacion) y despues se incentiva la exploracion tanto entre familias de estrategia como dentro de cada una, evitando el colapso prematuro hacia una sola estrategia.

El entrenamiento emplea un subconjunto limpio de 20.320 instancias que combina problemas autocontenidos en texto y problemas anclados a ficheros (file-grounded), con un esquema de formato mixto que ensena al modelo a leer y procesar datos externos en tiempo de ejecucion. La evaluacion se extiende a tareas de diseno automatico de algoritmos (AAD) y a los benchmarks FrontierOR, lo que sugiere que la diversidad de estrategias transfiere mas alla de la modelizacion en lenguaje natural. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de SFT, DPO o RLHF adicionales.

## Capacidades

- Razonamiento y modelizacion de problemas de optimizacion: formulacion de LP y MILP a partir de descripciones en lenguaje natural.
- Enrutamiento adaptativo de estrategias: seleccion entre solver exacto (Gurobi), algoritmo combinatorio exacto (DP, greedy, grafos, backtracking) y busqueda heuristica (ALNS, GRASP, busqueda local, recocido simulado).
- Procesamiento de instancias ancladas a ficheros: lectura dinamica de datos externos (por ejemplo CSV) en tiempo de ejecucion para problemas industriales de gran escala.
- Generacion de codigo para solvers y algoritmos de optimizacion, incluyendo la implementacion de heuristicas y algoritmos exactos.
- Diseno automatico de algoritmos (AAD): generacion y descubrimiento de algoritmos de optimizacion, evaluado en tareas tipo Evolution of Heuristics.
- Verificacion de factibilidad y comprobacion de correccion de soluciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Planificacion de produccion industrial: el modelo recibe una descripcion del problema y ficheros con capacidades, demandas y costes, y decide si formula un MILP para Gurobi o aplica una heuristica ALNS cuando la instancia es demasiado grande para un solver exacto.
- Optimizacion de rutas y logistica: para instancias de enrutamiento de vehiculos de gran escala, el modelo puede generar una busqueda local o recocido simulado y verificar la factibilidad de la solucion frente a las restricciones de capacidad.
- Modelizacion de problemas de asignacion y scheduling: en problemas de asignacion de turnos o maquinas, el modelo produce la formulacion matematica y el codigo del solver, aprovechando su entrenamiento en benchmarks como IndustryOR y MAMO-ComplexLP.
- Diseno automatico de algoritmos: equipos de investigacion operativa pueden usar el modelo para generar y refinar heuristicas (por ejemplo, para bin packing) dentro de un bucle de evaluacion tipo EoH, reduciendo el exceso de bins sobre la cota inferior.
- Asistencia a analistas de investigacion operativa: el modelo actua como copiloto que traduce un enunciado de negocio en una formulacion LP/MILP, elige la estrategia de resolucion y valida la solucion con el criterio de error relativo 1e-6.
- Procesamiento de instancias industriales con datos externos: en escenarios donde los datos residen en ficheros CSV o similares, el modelo lee los ficheros en tiempo de ejecucion y construye el modelo, una capacidad que los modelos base Qwen3-32B apenas cubren (10,5 de media en MIPLIB-NL frente a 30,0 de SDRL-Qwen3-32B).
- Evaluacion y benchmarking de meta-resolutores: como referencia abierta para comparar tecnicas de RL aplicadas a optimizacion, dado que el checkpoint y el codigo de inferencia estan publicados.

## Benchmarks y rendimiento

Resultados en siete benchmarks NL-to-Opt (protocolo SIRL, solucion valida si error relativo < 1e-6):

| Metodo | NL4Opt | MAMO-E | MAMO-C | Ind-OR | OptMath | OptiBench | MIPLIB-NL | Avg. |
|---|---|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 72,7 | 68,9 | 42,4 | 40,0 | 17,5 | 54,1 | 7,7 | 43,3 |
| Qwen3-32B (base) | 85,3 | 88,8 | 66,0 | 39,0 | 17,5 | 60,0 | 10,5 | 52,4 |
| ORLM-Llama3-8B | 85,7 | 82,3 | 37,4 | 24,0 | 2,6 | 51,1 | 0,6 | 40,5 |
| OptMATH-Qwen2.5-7B | 94,7 | 86,5 | 51,2 | 20,0 | 24,4 | 57,9 | 0,0 | 47,8 |
| OptMATH-Qwen2.5-32B | 95,9 | 89,9 | 54,1 | 31,0 | 34,7 | 66,1 | 5,5 | 53,9 |
| SIRL-Qwen2.5-7B | 96,3 | 91,7 | 51,7 | 33,0 | 30,5 | 58,0 | 0,5 | 51,7 |
| SIRL-Qwen2.5-32B | 98,0 | 94,6 | 61,1 | 42,0 | 45,8 | 67,4 | 1,4 | 58,6 |
| StepORLM-Qwen3-8B | 89,8 | 89,9 | 52,2 | 40,0 | 14,5 | 56,5 | 0,9 | 49,1 |
| SDRL-Qwen3-4B | 96,3 | 92,4 | 79,3 | 55,0 | 41,0 | 67,1 | 23,6 | 64,6 |
| **SDRL-Qwen3-32B** | **96,3** | **96,0** | **81,8** | **56,0** | **59,0** | **69,1** | **30,0** | **69,7** |
| DeepSeek-V4-Pro | 95,5 | 90,0 | 87,2 | 63,0 | 49,4 | 66,9 | 28,2 | 68,6 |
| Qwen3.5-397B-A17B | 94,7 | 91,4 | 81,3 | 64,0 | 42,2 | 65,5 | 32,3 | 67,3 |
| GPT-5.5 | 95,5 | 93,8 | 92,1 | 67,0 | 40,4 | 69,6 | 29,1 | 69,6 |
| Claude-Opus-4.8 | 92,2 | 94,2 | 93,1 | 64,0 | 60,2 | 64,6 | 39,1 | 72,5 |
| Gemini-3.1-Pro-Preview | 90,2 | 91,6 | 93,0 | 67,0 | 51,8 | 66,1 | 40,9 | 71,5 |

SDRL-Qwen3-32B obtiene una media de 69,7, superando a su modelo base Qwen3-32B en 17,3 puntos y quedando por encima de DeepSeek-V4-Pro (68,6) y Qwen3.5-397B-A17B (67,3), y a menos de un punto de GPT-5.5 (69,6). Destaca en MIPLIB-NL (30,0 frente a 10,5 del base) y en OptMath (59,0 frente a 17,5). La model card tambien menciona resultados en tareas AAD (bin packing online, exceso de bins sobre la cota inferior), pero la tabla correspondiente no esta completa en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa por tamano (32.762 millones de parametros): en FP16/BF16 serian necesarios aproximadamente 65,5 GB de pesos mas la cache KV; en cuantizacion de 8 bits, alrededor de 33 GB; en 4 bits, alrededor de 17-18 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, un despliegue en precision completa requiere GPU de clase A100 80 GB, H100 80 GB o varias GPUs en paralelo; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB, aunque no hay confirmacion del autor.
- Cabe en GPU consumer: no confirmado; condicionado a cuantizacion y a la publicacion de pesos GGUF, que no consta.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta del Hub) y endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. NL-to-Opt | MIPLIB-NL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SDRL-Qwen3-32B | 32,8B | No disponible | 69,7 | 30,0 | Apache 2.0 | Hugging Face (49 descargas) |
| SIRL-Qwen2.5-32B | 32B (base Qwen2.5) | No disponible | 58,6 | 1,4 | No disponible | Hugging Face |
| OptMATH-Qwen2.5-32B | 32B (base Qwen2.5) | No disponible | 53,9 | 5,5 | No disponible | Hugging Face |
| Qwen3-32B (base) | 32,8B | No disponible | 52,4 | 10,5 | Apache 2.0 | Hugging Face |
| SDRL-Qwen3-4B | 4B | No disponible | 64,6 | 23,6 | Apache 2.0 | Hugging Face |

Frente a los ajustes finos de la misma familia de tamano (SIRL-Qwen2.5-32B y OptMATH-Qwen2.5-32B), SDRL-Qwen3-32B mejora la media en 11,1 y 15,8 puntos respectivamente, con una ventaja especialmente marcada en MIPLIB-NL (30,0 frente a 1,4 y 5,5). Frente a modelos frontera de mayor tamano, compite de cerca con GPT-5.5 y supera a DeepSeek-V4-Pro y Qwen3.5-397B-A17B en la media, aunque queda por debajo de Claude-Opus-4.8 y Gemini-3.1-Pro-Preview.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-32B hereda los sesgos del modelo base, no documentados en la model card.
- Riesgo de alucinacion: en tareas de modelizacion matematica, una formulacion incorrecta o un codigo de solver erroneo puede producir soluciones invalidas; el protocolo de evaluacion exige error relativo inferior a 1e-6, pero en produccion conviene validar la factibilidad de forma independiente.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de Gurobi como solver exacto, cuya licencia es comercial y no se incluye con el modelo.
- Caveats para produccion: el modelo esta especializado en optimizacion y diseno de algoritmos; su rendimiento fuera de ese dominio no esta evaluado y podria degradarse respecto al Qwen3-32B original. El numero de descargas (49) y de likes (0) indica una adopcion muy baja, por lo que la comunidad de usuarios aun no ha validado el checkpoint. El repo ocupa 65,5 GB, lo que exige almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokentideAI/SDRL-Qwen3-32B
- Modelo hermano SDRL-Qwen3-4B: https://huggingface.co/tokentideAI/SDRL-Qwen3-4B
- Paper en arXiv: https://arxiv.org/abs/2609.34427
- Repositorio GitHub (codigo y dataset): https://github.com/tokentideAI/LLMMetaSolver
- Dataset de entrenamiento (train.parquet): https://github.com/tokentideAI/LLMMetaSolver/raw/refs/heads/main/data/train.parquet
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Referencia SIRL: https://huggingface.co/chenyitian-shanshu/SIRL
