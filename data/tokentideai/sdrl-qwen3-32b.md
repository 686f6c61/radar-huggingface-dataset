# tokentideAI/SDRL-Qwen3-32B

## Resumen

SDRL-Qwen3-32B es un modelo de lenguaje de 32.762 millones de parametros desarrollado por tokentideAI, obtenido mediante ajuste fino por aprendizaje por refuerzo sobre Qwen/Qwen3-32B. Su proposito no es la generacion de texto generalista, sino convertir al modelo en un meta-solver adaptativo para problemas de optimizacion industrial: dada una descripcion de un problema de programacion lineal, entera o combinatoria, el modelo decide y ejecuta la estrategia de resolucion mas adecuada (solver exacto como Gurobi, algoritmo combinatorio exacto o busqueda heuristica).

La contribucion tecnica es el marco Strategy-Diverse Reinforcement Learning (SDRL), descrito en el articulo arXiv 2609.34427. SDRL introduce una recompensa jerarquica de diversidad condicionada por correccion, que fomenta la exploracion tanto entre familias de estrategias como dentro de cada una, evitando el colapso prematuro hacia una unica estrategia. Ademas, un esquema de entrenamiento de formato mixto permite manejar problemas autocontenidos en texto y tambien instancias industriales cuyos datos residen en ficheros externos que el modelo debe leer en tiempo de ejecucion.

El modelo es relevante porque ataca un cuello de botella practico: la formulacion y resolucion automatica de problemas de optimizacion a escala industrial, donde los enfoques de un solo paradigma fallan. Con licencia Apache 2.0 y pesos safetensors compatibles con transformers, se posiciona como una alternativa abierta a modelos frontera propietarios en tareas de modelado y resolucion de optimizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-32B), ajustada con RL |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 65,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer decoder-only denso de 32.762 millones de parametros, y se ajusta mediante aprendizaje por refuerzo con el marco SDRL. La innovacion central es la recompensa jerarquica de diversidad condicionada por correccion: solo se recompensan trayectorias que producen soluciones correctas (error relativo inferior a 1e-6 en la evaluacion), y dentro de ese conjunto se premia la diversidad de estrategias, tanto entre las tres familias (solver exacto Gurobi, algoritmo combinatorio exacto y busqueda heuristica tipo ALNS, GRASP, busqueda local o recocido simulado) como dentro de cada familia. Esto evita que el modelo colapse a una sola estrategia dominante durante el entrenamiento.

El conjunto de entrenamiento limpio contiene 20.320 instancias, que combinan problemas de optimizacion autocontenidos en texto y problemas anclados en ficheros (file-grounded), donde los datos estan distribuidos en ficheros CSV externos que el modelo debe leer y procesar en tiempo de ejecucion. El esquema de entrenamiento de formato mixto soporta ambos tipos de entrada de forma conjunta. El articulo tambien evalua la transferencia del paradigma a tareas de diseno automatico de algoritmos (AAD), como el problema de empaquetado de contenedores (bin packing) en linea. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla del recuento de instancias.

## Capacidades

- Razonamiento sobre problemas de optimizacion: formulacion de modelos LP/MILP a partir de descripciones en lenguaje natural.
- Enrutamiento adaptativo de estrategias: selecciona entre solver exacto (Gurobi), algoritmo combinatorio exacto (programacion dinamica, greedy, grafos, backtracking) y busqueda heuristica (ALNS, GRASP, busqueda local, recocido simulado).
- Generacion de codigo para invocar solvers y ejecutar algoritmos de optimizacion.
- Procesamiento de instancias ancladas en ficheros: lectura y manejo de datos externos (por ejemplo CSV) en tiempo de ejecucion.
- Razonamiento multi-paso orientado a la resolucion completa de un problema, no solo a la formulacion.
- Diseno automatico de algoritmos (AAD): generacion de heuristicas y algoritmos de optimizacion.
- Capacidades generales heredadas de Qwen3-32B (generacion de texto, codigo, matematicas), aunque el ajuste esta especializado en optimizacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Formulacion automatica de modelos de optimizacion: dado un enunciado de negocio en lenguaje natural (por ejemplo, planificacion de produccion con restricciones de capacidad), el modelo genera el modelo LP/MILP correspondiente y lo resuelve con Gurobi cuando la escala es tratable.
- Planificacion logistica a gran escala: para instancias NP-hard de rutas o asignacion, el modelo opta por busqueda heuristica (ALNS, recocido simulado) en lugar de un solver exacto, ajustando la estrategia al tamano del problema.
- Procesamiento de instancias industriales con datos externos: el modelo lee ficheros CSV de demanda, capacidades o costes y construye la solucion, lo que encaja en pipelines donde los datos no caben en el prompt.
- Generacion de codigo de optimizacion en produccion: produce scripts que invocan solvers o implementan heuristicas, integrables en pipelines de CI/CD para resolver instancias de forma reproducible.
- Diseno automatico de algoritmos: generacion y refinamiento de heuristicas para problemas como bin packing en linea, evaluando su calidad frente a cotas inferiores.
- Asistencia a investigadores de investigacion operativa: comparacion de estrategias de resolucion y exploracion de formulaciones alternativas para un mismo problema.
- Verificacion de factibilidad: comprobacion de que una solucion propuesta cumple las restricciones del modelo, util en revision de planes de produccion o asignacion.

## Benchmarks y rendimiento

Resultados de la model card en siete benchmarks NL-to-Opt (porcentaje de soluciones validas con error relativo < 1e-6). Los seis primeros son autocontenidos; MIPLIB-NL es anclado en ficheros.

| Metodo | NL4Opt | MAMO-E | MAMO-C | Ind-OR | OptMath | OptiBench | MIPLIB-NL | Media |
|---|---|---|---|---|---|---|---|---|
| Qwen3-32B (base) | 85,3 | 88,8 | 66,0 | 39,0 | 17,5 | 60,0 | 10,5 | 52,4 |
| ORLM-Llama3-8B | 85,7 | 82,3 | 37,4 | 24,0 | 2,6 | 51,1 | 0,6 | 40,5 |
| OptMATH-Qwen2.5-32B | 95,9 | 89,9 | 54,1 | 31,0 | 34,7 | 66,1 | 5,5 | 53,9 |
| SIRL-Qwen2.5-32B | 98,0 | 94,6 | 61,1 | 42,0 | 45,8 | 67,4 | 1,4 | 58,6 |
| StepORLM-Qwen3-8B | 89,8 | 89,9 | 52,2 | 40,0 | 14,5 | 56,5 | 0,9 | 49,1 |
| SDRL-Qwen3-4B | 96,3 | 92,4 | 79,3 | 55,0 | 41,0 | 67,1 | 23,6 | 64,6 |
| SDRL-Qwen3-32B | 96,3 | 96,0 | 81,8 | 56,0 | 59,0 | 69,1 | 30,0 | 69,7 |
| DeepSeek-V4-Pro | 95,5 | 90,0 | 87,2 | 63,0 | 49,4 | 66,9 | 28,2 | 68,6 |
| Qwen3.5-397B-A17B | 94,7 | 91,4 | 81,3 | 64,0 | 42,2 | 65,5 | 32,3 | 67,3 |
| GPT-5.5 | 95,5 | 93,8 | 92,1 | 67,0 | 40,4 | 69,6 | 29,1 | 69,6 |
| Claude-Opus-4.8 | 92,2 | 94,2 | 93,1 | 64,0 | 60,2 | 64,6 | 39,1 | 72,5 |
| Gemini-3.1-Pro-Preview | 90,2 | 91,6 | 93,0 | 67,0 | 51,8 | 66,1 | 40,9 | 71,5 |

La model card menciona tambien una evaluacion en tareas AAD (bin packing en linea, exceso de contenedores sobre la cota inferior), pero los datos de esa tabla estan truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 65 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se necesitan 2 GPU de 48 GB o una de 80 GB.
- Cuantizacion a 8 bits: alrededor de 33 GB de pesos, viable en una GPU de 48 GB.
- Cuantizacion a 4 bits: alrededor de 17-18 GB de pesos, potencialmente ejecutable en una RTX 4090 (24 GB) con contexto reducido.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU (2x A6000 48 GB, 2x RTX 4090) para precision completa.
- Cabe en GPU de consumo solo con cuantizacion agresiva (4 bits) y ventanas de contexto cortas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media NL-to-Opt | MIPLIB-NL | Licencia |
|---|---|---|---|---|---|
| SDRL-Qwen3-32B | 32,8 B | no disponible | 69,7 | 30,0 | Apache 2.0 |
| SIRL-Qwen2.5-32B | 32 B (aprox.) | no disponible | 58,6 | 1,4 | no disponible |
| OptMATH-Qwen2.5-32B | 32 B (aprox.) | no disponible | 53,9 | 5,5 | no disponible |
| Qwen3-32B (base) | 32,8 B | no disponible | 52,4 | 10,5 | Apache 2.0 |
| GPT-5.5 (referencia propietaria) | no disponible | no disponible | 69,6 | 29,1 | propietaria |
| Claude-Opus-4.8 (referencia propietaria) | no disponible | no disponible | 72,5 | 39,1 | propietaria |

Frente a los ajustes especializados de la misma familia de tamano (SIRL, OptMATH), SDRL-Qwen3-32B mejora la media en mas de 10 puntos y multiplica por mas de 5 el rendimiento en instancias ancladas en ficheros (MIPLIB-NL). Frente a modelos frontera propietarios de mayor tamano, iguala o supera la media de DeepSeek-V4-Pro y Qwen3.5-397B-A17B, y queda por debajo de Claude-Opus-4.8 y Gemini-3.1-Pro-Preview.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste RL esta orientado a optimizacion; su rendimiento en tareas generales de texto puede degradarse respecto al Qwen3-32B base.
- Riesgo de alucinacion en la formulacion: el modelo puede generar modelos matematicos sintacticamente validos pero semanticamente incorrectos; la validacion con solver es imprescindible en produccion.
- Dependencia de herramientas externas: el uso de Gurobi requiere licencia comercial; el modelo asume disponibilidad de solver y de lectura de ficheros.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no documentados; la evaluacion se realiza en ingles.
- Longitud de contexto: no documentada, lo que complica el dimensionamiento para instancias grandes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-32B puede tener condiciones adicionales que conviene revisar.
- Comunidad muy reducida (62 descargas, 0 likes) y pocos datos de validacion independiente; el articulo es reciente y no ha sido replicado de forma amplia.
- Los resultados de benchmarks provienen de la propia model card; no hay verificacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokentideAI/SDRL-Qwen3-32B
- Modelo hermano SDRL-Qwen3-4B: https://huggingface.co/tokentideAI/SDRL-Qwen3-4B
- Articulo arXiv: https://arxiv.org/abs/2609.34427
- Repositorio GitHub: https://github.com/tokentideAI/LLMMetaSolver
- Dataset de entrenamiento: https://github.com/tokentideAI/LLMMetaSolver/raw/refs/heads/main/data/train.parquet
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Referencia SIRL: https://huggingface.co/chenyitian-shanshu/SIRL
