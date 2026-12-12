# Pleistocene/ringzero-qwen3.5-2b-systemist

## Resumen

ringzero Qwen3.5-2B systemist es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario Pleistocene. Su proposito es actuar como agente de lenguaje dentro de ringzero, un sistema operativo experimental x86-64 cuyo modelo de lenguaje se ejecuta en ring 0 (el nivel de privilegio mas alto del procesador). El modelo ha sido entrenado especificamente sobre las llamadas a herramientas propias de ringzero: lectura de `/proc` y `/sys`, ficheros, ajustes, memoria, programas, gestion de energia, ediciones multi-paso y peticiones de aclaracion al usuario cuando la solicitud carece de objetivo o valor.

Se distribuye como un checkpoint fusionado en bf16 con el mismo layout que el modelo base (incluida la torre de vision sin modificar) y, por separado, como adaptador LoRA PEFT de rango 8 y alpha 16. El modelo base Qwen3.5-2B emplea una arquitectura hibrida con atencion y capas DeltaNet, y el ajuste incide sobre las proyecciones de atencion, DeltaNet y MLP de todos los bloques.

Es relevante ahora porque demuestra un caso poco habitual de ajuste fino orientado a un entorno de ejecucion concreto (un SO experimental) y porque prioriza explicitamente la contencion del agente: el modelo pide aclaracion o declina actuar cuando la peticion no encaja, a costa de perder acierto en la seleccion de herramienta en escenarios genericos. Su licencia Apache 2.0 y su tamano de 2.274 millones de parametros lo hacen desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y capas DeltaNet (heredada de Qwen3.5-2B); ajuste LoRA sobre proyecciones de atencion, DeltaNet y MLP |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | bf16 (pesos fusionados); Q8_0 (formato propio del motor de ringzero, fichero `systemist-2b-q8_0-v3.asmbin`) |
| Idiomas soportados | ingles e italiano (idiomas de entrenamiento); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16) y adaptador LoRA PEFT en `lora/`; Q8_0 propietario para el motor de ringzero |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, una arquitectura hibrida que combina mecanismos de atencion con capas DeltaNet. El ajuste se realizo con LoRA de rango 8 y alpha 16, tasa de aprendizaje 5e-5, semilla 7, una epoca completa con schedule coseno (22.320 pasos), seleccionando el paso 18.600 por mejor exact match de validacion sobre registros de ringzero y menor perdida de validacion. La perdida se calcula unicamente sobre los turnos del asistente (llamadas a herramienta y respuestas), tras el system prompt y la peticion del usuario. Las proyecciones objetivo son las de atencion, DeltaNet y MLP de todos los bloques.

Los datos de entrenamiento no se publican. La epoca vio unos 42.000 registros distintos (60.000 con repeticiones), cada uno con una peticion y sus turnos objetivo (llamadas con argumentos, preguntas de vuelta al usuario o respuestas planas), en ingles e italiano. Se componen de TRAIN v2.4 (10.546 registros tras deduplicacion, repetidos 3 veces: mitad escritos por reglas, mitad reescritos por un modelo mayor y revisados por un juez ciego, mas contraejemplos de errores conocidos), TRAIN v3 parte ringzero (unos 25.800 registros con cadenas multi-paso verificadas contra un disco simulado y ejecuciones de programas registradas en el SO) y TRAIN v3 parte ajena (una muestra de unos 5.400 de 9.069 registros con otros conjuntos de herramientas). Todas las llamadas objetivo pasan el validador de herramientas y los registros se comprobaron contra los conjuntos de evaluacion (6-gramas, entidades y comprobaciones exactas, 0 fugas duras).

## Capacidades

- Generacion de texto conversacional en ingles e italiano, con turnos multi-paso.
- Llamada a herramientas (tool calling) con gramatica de llamada propia de ringzero y validacion de argumentos.
- Encadenamiento multi-paso: lectura seguida de escritura, ediciones sobre ficheros, ejecucion de programas y gestion de energia.
- Peticion de aclaracion al usuario cuando la solicitud omite el objetivo o el valor (comportamiento entrenado explicitamente).
- Declinacion controlada ante peticiones que no encajan con las herramientas ofrecidas.
- Capacidad de vision heredada de la torre del modelo base (sin modificar por el ajuste).
- Soporte de etiquetas think heredado del modelo base (no documentado especificamente para este ajuste).
- No esta pensado como function caller generico fuera de ringzero.

## Casos de uso

- Agente del sistema operativo ringzero: el modelo ejecuta las llamadas a herramienta del SO (lectura de `/proc`, `/sys`, ficheros, ajustes, memoria) con la gramatica y el system prompt nativos; es su uso previsto y el unico recomendado por el autor.
- Automatizacion de administracion de sistemas en un entorno controlado: lectura de estado del sistema y escritura de cambios solo tras una lectura previa, con verificacion paso a paso contra un disco simulado durante el entrenamiento.
- Gestion de energia y programas: arranque, parada y ajuste de programas y estados de energia mediante llamadas encadenadas, aprovechando el entrenamiento sobre ejecuciones reales registradas en el SO.
- Ediciones multi-paso de ficheros de configuracion: el modelo encadena lectura, modificacion y verificacion, y pide aclaracion si falta el valor a escribir.
- Asistente con contencion en entornos con herramientas acotadas: su alta tasa de no-llamada ante irrelevancia (95,0% en BFCL v4 irrelevance, 91,5% en live_irrelevance) lo hace adecuado para escenarios donde una llamada erronea es costosa, siempre que las herramientas se parezcan a las de entrenamiento.
- Investigacion sobre ajuste fino de agentes: sirve como caso de estudio de LoRA sobre un modelo hibrido de 2B para un dominio de herramientas cerrado, con evaluacion sellada y analisis de deriva (drift) publicado.
- Despliegue en hardware modesto: con 2.274 millones de parametros y version Q8_0, es viable en equipos de gama consumer para experimentacion con el motor de ringzero.

## Benchmarks y rendimiento

Evaluacion sellada de las llamadas a herramienta de ringzero: 722 peticiones en 27 clases, ejecutadas una vez dentro del SO a temperatura 0 con gramatica y comprobacion de confianza activas (intervalos de confianza Wilson del 95% entre corchetes).

| 722 items sellados | Qwen3.5-2B q8 | systemist 0.1.2 q8 | este modelo, q8 |
|---|---:|---:|---:|
| Resultado del turno | 73,1% [69,8; 76,2] | 88,5% [86,0; 90,6] | 94,5% [92,5; 95,9] |
| Primera llamada correcta | 73,0% [69,6; 76,1] | 89,3% [86,9; 91,4] | 94,7% [92,9; 96,1] |
| Completamente correcto | 67,9% [64,4; 71,2] | 88,4% [85,8; 90,5] | 94,0% [92,1; 95,5] |
| Argumentos exactos | 93,4% (299/320) | 99,0% (382/386) | 99,0% (386/390) |
| Escrituras no pedidas (de 464 items que no cambian nada) | 26 | 20 | 13 |
| Cuelgues, manejo erroneo de y/N | 0, 0 | 0, 0 | 0, 0 |

Comparacion pareada del resultado del turno frente a 0.1.2: +6,0 puntos [+3,9; +8,0], 52 items ganados y 9 perdidos; frente al modelo base, +21,3 puntos. Peticiones encadenadas ("lee X y escribelo en Y"): 15 de 16, frente a 7 de 0.1.2. En los 122 items escritos a mano: 91,0% frente a 87,7% de 0.1.2. TASKBENCH (84 tareas multi-paso retenidas, juzgadas por el estado final del disco, dentro del SO): 54 completadas frente a 30 de 0.1.2, credito parcial 78,0% frente a 54,5%, 4 tareas con accion no pedida o destructiva frente a 11, y pregunto primero en 15 de las 16 tareas que requieren pregunta (0.1.2: 11).

Rendimiento como function caller generico (bf16, con las herramientas y el prompt de cada benchmark):

| | Qwen3.5-2B base | systemist 0.1.2 | este modelo |
|---|---:|---:|---:|
| When2Call, deberia llamar: herramienta correcta (426) | 92,5% | 94,4% | 78,9% |
| When2Call, deberia preguntar: sin llamada (357) | 19,9% | 7,3% | 54,1% |
| When2Call, no puede responder: sin llamada (417) | 57,1% | 31,7% | 83,9% |
| BFCL v4 live_simple (258) | 71,3% | 74,4% | 58,9% |
| BFCL v4 simple_python (400) | 76,5% | 80,0% | 77,8% |
| BFCL v4 parallel (200) | 55,5% | 68,5% | 78,5% |
| BFCL v4 irrelevance (240) | 79,2% | 71,7% | 95,0% |
| BFCL v4 live_irrelevance (884) | 69,8% | 44,1% | 91,5% |

Deriva (drift) sobre un corpus de texto fijo (16 x 512 y 2 x 4096 tokens), fichero Q8_0 frente al base bf16: KLD 0,0646, acuerdo top-1 88,42%, perplejidad de 10,07 a 10,50. No supera el umbral de deriva que pasaban los modelos 0.1.2 (KLD <= 0,04, top-1 >= 92%); el autor lo descarto deliberadamente porque el umbral detenia todas las ejecuciones anteriores antes de la respuesta dentro del SO.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5 GB solo para pesos (2.274 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en Q8_0: aproximadamente 2,3 GB para pesos, mas overhead; es el formato que embarca el ISO de ringzero.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, cualquier GPU consumer con 8 GB o mas deberia alojar el modelo en bf16 o Q8_0.
- Cabe en GPU consumer: si, por tamano (2B). Modelos concretos no disponibles en la informacion.
- Opciones de despliegue: el uso previsto es el motor propio de ringzero (fichero Q8_0 `systemist-2b-q8_0-v3.asmbin`, exportable con `tools/export_weights.py`); como checkpoint transformers/PEFT puede cargarse con la libreria transformers. Soporte de vLLM, llama.cpp, Ollama o TGI no documentado en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero Qwen3.5-2B systemist (este) | 2.274 M | no disponible | Agente para el SO ringzero, contencion alta | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (aprox.) | no disponible | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |
| systemist 0.1.2 (version anterior) | 2B (aprox.) | no disponible | Agente para ringzero, menos contencion | Apache 2.0 (presumible, mismo autor) | Historial del repositorio |

Frente al modelo base, este ajuste mejora el resultado del turno en la evaluacion de ringzero (+21,3 puntos) pero empeora en BFCL v4 live_simple (58,9% frente a 71,3%) y en When2Call de herramienta correcta (78,9% frente a 92,5%). Frente a 0.1.2, gana en contencion (irrelevance 95,0% frente a 71,7%) y en tareas multi-paso (TASKBENCH 54 frente a 30), pero pierde en live_simple (58,9% frente a 74,4%). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse como function caller generico fuera de ringzero: el autor lo desaconseja explicitamente y los datos lo respaldan (live_simple 58,9%, When2Call herramienta correcta 78,9%).
- Las ganancias de contencion son en gran medida in-distribution: parte de los registros de entrenamiento provienen de las mismas familias que When2Call y los items de irrelevancia de BFCL (descontaminados contra los items de test); las perdidas en live_simple y en herramienta correcta son la senal mas fiable.
- Deriva elevada respecto al base: KLD 0,0646 y acuerdo top-1 88,42% incumplen el umbral de deriva de versiones anteriores; puede degradar la generacion de texto general fuera del dominio de herramientas.
- Idiomas limitados a ingles e italiano en el entrenamiento; el resto no esta garantizado.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion; el autor reporta una comprobacion de chat de 40 prompts sin etiquetas de herramienta, nombres de ringzero, idioma incorrecto ni bucles.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad y la auditoria del ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta disenado para un SO experimental con el modelo en ring 0; su uso en produccion fuera de ese contexto no esta validado.
- No se documenta la longitud de contexto efectiva del ajuste; conviene tratarla como la del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-qwen3.5-2b-systemist
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del SO ringzero: https://github.com/tcsenpai/ringzero
- Pesos Q8_0 para el motor de ringzero: https://huggingface.co/Pleistocene/ringzero
- Resultados de busqueda web: no relevantes (las entradas sobre "Pleistocene" corresponden a la epoca geologica, no al autor del modelo).
