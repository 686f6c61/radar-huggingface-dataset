# qpaig-mit/AtArray-3-Qwen4-35B-A3B

## Resumen
AtArray-3-Qwen4-35B-A3B es un adaptador LoRA multimodal de razonamiento cientifico publicado por el grupo qpaig-mit (MIT QPAIG) sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura MoE hibrida que combina atencion clasica con GatedDeltaNet y cuenta con 35B parametros totales y 3B activos. El adaptador esta especializado en computacion cuantica con atomos neutros, fisica atomica, molecular y optica (AMO), control optimo de compuertas Rydberg, arrays de qubits dinamicos programables por zonas (DPQA) y uso de herramientas cientificas en conversaciones multiturno.

El modelo resuelve el problema de la baja fiabilidad de los LLM generalistas en derivaciones fisicas sin herramientas externas y en la sintesis de codigo para simulaciones de fisica de atomos neutros. Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y libreria PEFT, y esta entrenado mediante GRPO sobre un conjunto de tareas cientificas con evaluacion ciega sobre splits bloqueados.

Es relevante ahora porque demuestra que un adaptador de bajo rango sobre un MoE de 3B parametros activos puede mejorar de forma estadisticamente significativa el rendimiento en un dominio cientifico especializado sin provocar olvido catastrofico en capacidades generales (100% de retencion en el conjunto General-Retention-60), lo que lo convierte en una referencia practica para adaptar modelos abiertos a nichos de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con GatedDeltaNet y capacidades vision-lenguaje (modelo base Qwen4-35B-A3B); adaptador LoRA |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen4, no confirmadas en la informacion) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en su formato original |
| Tamano del repositorio | 0,3 GB |
| Libreria | PEFT |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920) |
| Metodo de entrenamiento | GRPO sobre adaptador LoRA |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen4-35B-A3B, un modelo que segun la model card combina una arquitectura MoE (35B totales, 3B activos) con GatedDeltaNet y capacidades de vision-lenguaje. El adaptador en si es un LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre tareas de derivacion fisica, interpretacion de graficos experimentales, sintesis de literatura con Python y simulacion agentica de fisica de atomos neutros. El repositorio ocupa 0,3 GB, coherente con un adaptador de bajo rango y no con los pesos completos del modelo base.

La seleccion del modelo se realizo estrictamente sobre un split de desarrollo de 16 suites entre 10 candidatos entrenados o fusionados, seguido de una evaluacion ciega unica sobre el split bloqueado, sin acceso previo a locked_test. El entrenamiento reporta mejoras en recompensa verificada, reduccion de truncamientos de razonamiento (de 40/40 a 11/40 en Hard-StressTest-40 y de 12/20 a 0/20 en DPQA-Hard-v2) y un uso mas eficiente de tokens (4,1 veces menos en la tarea agentica DPQA). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Razonamiento cientifico de dominio: derivaciones de fisica AMO sin formulas ni herramientas externas, con resultados del 70% al 90% de acierto en los conjuntos GPQA-Hard v2, v3 y v4 del autor.
- Vision-lenguaje: interpretacion de graficos experimentales de atomos neutros (54% de acierto en AtArray-Vision-100), pipeline image-text-to-text.
- Generacion de codigo cientifico: simulaciones de fisica de atomos neutros en modo agentico multiturno (91,67% en AtArray-NovelSim-24) y uso de herramientas cientificas multimodales (60% en AtArray-Agentic-Skills-40).
- Uso de herramientas y agentes: soporte de razonamiento multi-paso con verificadores, ejecucion de codigo (code_exec) y sintesis de literatura combinada con Python (100% en AtArray-TwinBench-12).
- Razonamiento con etiquetas think: la model card menciona el modo de pensamiento del modelo base; el adaptador reduce los truncamientos de dicho razonamiento.
- Retencion de capacidades generales: 100% en General-Retention-60, con 10/10 en GPQA-Physics, 10/10 en HumanEval y 10/10 en MathComp segun el autor.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso
- Diseno de compuertas Rydberg: el adaptador permite generar y razonar sobre secuencias de pulsos y parametros de control optimo para compuertas de dos qubits, aprovechando su especializacion en control optimo Rydberg y los resultados del 100% en el subconjunto p4_rydberg_gates.
- Planificacion de arrays DPQA: para arquitecturas de qubits programables por zonas, el modelo puede razonar sobre el movimiento y la reconfiguracion de atomos en modo agentico, con una recompensa verificada 5,7 veces superior al modelo base en DPQA-Hard-v2 y menor consumo de tokens.
- Analisis de graficos experimentales: dado que el pipeline es image-text-to-text, se puede usar para interpretar figuras de experimentos de fisica atomica (espectros, mapas de fluorescencia, curvas de perdida) y extraer conclusiones cualitativas, aunque con precision limitada (54%).
- Generacion de codigo de simulacion: en un flujo agentico de seis turnos, el modelo escribe y depura codigo Python para simulaciones de fisica de atomos neutros, adecuado para prototipado rapido en laboratorios de investigacion.
- Asistente de derivaciones teoricas: util para investigadores que necesitan derivaciones de fisica AMO sin depender de herramientas externas, con un rendimiento del 70-90% en los conjuntos de evaluacion del autor.
- Sintesis de literatura con codigo: combinacion de busqueda y analisis de articulos con ejecucion de Python para verificar resultados numericos, escenario en el que el autor reporta un 100% en TwinBench-12.
- Evaluacion interna de adaptadores cientificos: como referencia metodologica para equipos que quieran replicar el esquema de seleccion en dev y evaluacion ciega en locked_test con GRPO y LoRA.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false`):

| Tarea | Conjunto (split locked_test) | Metrica | Valor |
|---|---|---|---|
| Derivacion AMO sin formulas ni herramientas | AtArray-GPQA-Hard-v2-40 | Accuracy | 70,0 |
| Derivacion AMO con cero solapamiento | AtArray-GPQA-Hard-v3-20 | Accuracy | 90,0 |
| Derivacion AMO sin formulas v4 | AtArray-GPQA-Hard-v4-60 | Accuracy | 83,33 |
| Retencion de capacidad general | General-Retention-60 | Accuracy | 100,0 |
| Interpretacion de graficos de atomos neutros | AtArray-Vision-100 | Accuracy | 54,0 |
| Sintesis de literatura y Python | AtArray-TwinBench-12 | Accuracy | 100,0 |
| Simulacion de fisica agentica (6 turnos) | AtArray-NovelSim-24 | Accuracy | 91,67 |
| Uso de herramientas cientificas multimodal | AtArray-Agentic-Skills-40 | Accuracy | 60,0 |

Metricas agregadas reportadas por el autor: ganancia de recompensa emparejada de +0,0513 (IC 95% [+0,0156, +0,0879]) sobre N=340 items en 16 suites; Macro-16 de recompensa media de 0,4946 a 0,5447 y tasa de aprobacion de 45,79% a 48,17%. En DPQA-Hard-v2 la recompensa media pasa de 0,057 a 0,322 y los truncamientos de razonamiento de 12/20 a 0/20 con 4,1 veces menos tokens. En Hard-StressTest-40 la recompensa continua pasa de 0,000 a 0,116 y los truncamientos de 40/40 a 11/40. En AtArray-Hard-30 la tasa de aprobacion pasa de 20,0% a 26,7%.

## Requisitos de hardware
- El adaptador LoRA ocupa 0,3 GB, pero requiere cargar el modelo base Qwen4-35B-A3B (35B parametros totales, 3B activos) para inferencia.
- VRAM estimada: no disponible de forma explicita en la informacion; por el tamano del modelo base, en precision completa se necesitarian del orden de 70 GB o mas, y con cuantizacion de 4 bits el orden de 18-22 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponibles. Por el tamano del modelo base, son plausibles A100 80 GB, H100 y configuraciones multi-GPU, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; con cuantizacion agresiva podria ser viable en GPUs de 24 GB, pero no hay datos del autor.
- Opciones de despliegue: al ser un adaptador PEFT, se puede fusionar con el modelo base y servir con vLLM, TGI o llama.cpp (si el modelo base tiene soporte GGUF), o cargar con la libreria PEFT; no se especifican recetas de despliegue en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtArray-3-Qwen4-35B-A3B | 35B totales / 3B activos (adaptador LoRA) | no disponible | Fisica AMO, atomos neutros, DPQA, vision cientifica | Apache 2.0 | Hugging Face (qpaig-mit) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | Proposito general multimodal | no disponible en la informacion | Hugging Face (Qwen) |
| qpaig-mit/AtArray-3 (AtArray-Inkling-Mini-Scientist-v3) | no disponible | no disponible | Razonamiento cientifico, hermano del modelo | no disponible en la informacion | Hugging Face (qpaig-mit) |

La comparacion con modelos de proposito general de tamano similar (por ejemplo, otros MoE de 30-40B) no se puede realizar con datos verificables a partir de la informacion proporcionada; los benchmarks del autor usan conjuntos propios (AtArray-*) y no son directamente comparables con MMLU, HumanEval o GSM8K estandar.

## Limitaciones y advertencias
- Todos los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden de conjuntos propios del autor, no de evaluaciones independientes.
- El modelo esta especializado en un nicho muy concreto (fisica AMO, atomos neutros, DPQA); fuera de ese dominio su rendimiento puede degradarse respecto al modelo base.
- Idioma limitado al ingles segun la model card; no se garantiza un rendimiento adecuado en castellano.
- La interpretacion de graficos experimentales es la tarea con peor resultado reportado (54%), por lo que no es fiable como unico mecanismo de analisis visual.
- Riesgo de alucinacion en derivaciones fisicas y en la sintesis de literatura; se recomienda verificacion humana y uso de herramientas externas en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben comprobarse por separado, ya que no se detallan en la informacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion muy reciente sin validacion de la comunidad.
- No se especifican la longitud de contexto, los tipos de cuantizacion soportados ni los requisitos de hardware, lo que dificulta planificar un despliegue en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/qpaig-mit/AtArray-3-Qwen4-35B-A3B
- Modelo hermano AtArray-3: https://huggingface.co/qpaig-mit/AtArray-3
- Coleccion atom-array-models: https://huggingface.co/collections/qpaig-mit/atom-array-models
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
