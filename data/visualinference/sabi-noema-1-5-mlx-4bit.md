# VisualInference/Sabi-Noema-1.5-MLX-4bit

## Resumen

Sabi-Noema 1.5 MLX 4-bit es una cuantizacion en 4 bits, en formato MLX y orientada a Apple silicon, del modelo base `sabicap/sabi-noema-1.5`, publicada por VisualInference. El port mantiene la arquitectura LoopRes del original y ejecuta las dos pasadas aprendidas del modelo, por lo que no puede cargarse como un decoder Qwen convencional sin perder parte de su comportamiento. El repositorio ocupa 16,2 GB e incluye 14,17 GiB de pesos del decoder, ademas de un encoder de vision opcional de 0,86 GiB.

El modelo esta pensado para respuestas estructuradas, uso de herramientas y razonamiento con distintos niveles de esfuerzo. La model card documenta una simulacion de herramientas de 19.347 tokens completada a 14,9 tokens/s con un pico de 17,52 GiB de memoria MLX, y una bateria de pruebas locales en un M5 Max de 36 GiB. La licencia es Apache 2.0 y la libreria de referencia es `mlx` con `mlx-lm`.

Su relevancia actual radica en que ofrece una via de ejecucion local en Apple silicon para un modelo con tool calling, modo de razonamiento configurable y soporte opcional de imagen y video, con cuantizaciones alternativas de 3 a 8 bits y metricas de divergencia frente a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder tipo transformer con bucle LoopRes de dos pasadas sobre 64 capas fisicas (96 visitas), atencion y estado recurrente separados por visita; encoder de vision opcional |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona una simulacion de 19.347 tokens y advierte de que las pruebas no cubren la longitud de contexto configurada completa) |
| Tipos de cuantizacion | 4 bits (este repo); el autor publica tambien builds de 3-bit Mixed, Agent Mixed, 5-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible (las pruebas locales incluyen traduccion a espanol y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (`mlx`, `mlx-lm`), con codigo personalizado (`noema.py`, `run_vision.py`) |

## Arquitectura y entrenamiento

La model card describe un decoder con arquitectura LoopRes: el modelo ejecuta dos pasadas aprendidas y realiza 96 visitas a 64 capas fisicas, manteniendo estados de atencion y recurrentes separados para cada visita. Cargar el decoder como un Qwen estandar omitiria la segunda pasada aprendida por las capas 16 a 47. El port incluye `noema.py` con el cargador especifico y requiere `trust_remote_code`.

La cuantizacion afecta a 402 matrices empaquetadas en 4 bits con grupos afines de 64. Las proyecciones pequenas de decaimiento y actualizacion de DeltaNet quedan sin cuantizar; se convirtieron los layouts de convolucion, se aplicaron offsets de RMSNorm en FP32 y se promovieron a FP32 los 23 tensores de router procedentes del adaptador fijado. La asignacion Agent se calculo con 255 posiciones de asistente en otra sesion de herramientas de estructura similar. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia.
- Modo de razonamiento configurable mediante `reasoning_effort`: por defecto `xhigh`, con soporte para `low` y `medium`; tambien se puede desactivar el pensamiento con `enable_thinking=False`.
- Tool calling y function calling: la plantilla preserva llamadas estructuradas del asistente con argumentos en diccionario y los resultados se envian como mensajes `tool`; el cliente decide que llamadas ejecutar.
- Razonamiento de varios pasos y simulaciones de herramientas largas (la model card cita una simulacion de 19.347 tokens y otra de seis turnos con 14 llamadas a herramientas).
- Capacidades multilingues: las pruebas locales incluyen traduccion a espanol y chino.
- Entrada opcional de imagen y fotogramas de video mediante un encoder de vision separado de 0,86 GiB, con `run_vision.py`, fusion multimodal y embedding rotatorio multimodal; esta ruta usa decodificacion greedy con pensamiento desactivado.
- Edicion de codigo y resolucion de ejercicios de Python en las pruebas locales.
- Dos tokens de parada del modelo original habilitados.

## Casos de uso

- Asistentes de herramientas en local para Apple silicon: el modelo puede gestionar conversaciones con llamadas estructuradas a funciones y devolver resultados como mensajes `tool`, lo que permite integrarlo en agentes que ejecutan acciones sobre ficheros o APIs sin salir del equipo.
- Edicion y validacion de codigo en pipelines locales: las pruebas documentadas incluyen dos ediciones simuladas de Python y una prueba de API local que edita y valida un fichero JSON temporal, un patron adecuado para tareas de refactorizacion acotada.
- Razonamiento con presupuesto de esfuerzo ajustable: el parametro `reasoning_effort` permite usar `low` o `medium` en tareas de intervalo o aritmetica y reservar `xhigh` para problemas mas complejos, controlando el coste de tokens.
- Traduccion y atencion multilingue: las comprobaciones locales cubren espanol y chino, por lo que es util en flujos de traduccion o soporte en esos idiomas, aunque no hay lista oficial de idiomas soportados.
- Analisis de imagenes y fotogramas de video: con el encoder de vision y `run_vision.py` se pueden describir imagenes o comparar fotogramas cronologicos a una tasa de muestreo fija, por ejemplo para revision de capturas o deteccion de cambios entre frames.
- Recuperacion de estado en flujos de agentes: la prueba de seis turnos con 14 llamadas y recuperacion de un ID anterior muestra su uso en agentes que deben recordar identificadores y corregir objetivos de prueba a lo largo de una sesion.
- Evaluacion y prototipado en investigacion: las metricas de KL frente a BF16 y las builds de 3 a 8 bits permiten comparar el impacto de la cuantizacion en un entorno MLX antes de desplegar.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Incluye, en cambio, comprobaciones locales en un M5 Max de 36 GiB:

| Build | GiB | Bits/peso | Short KL (menor es mejor) | Tool KL (menor es mejor) | Coincidencias top-1 en herramientas | Preguntas (24) | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3-bit Mixed | 11,83 | 3,78 | 0,020368 | 0,002128 | 384/384 | 19/24 | 16,5 |
| Agent Mixed | 13,21 | 4,22 | 0,011682 | 0,001254 | 383/384 | 20/24 | 16,4 |
| 4-bit | 14,17 | 4,52 | 0,007019 | 0,001008 | 383/384 | 20/24 | 15,7 |
| 5-bit | 17,30 | 5,52 | 0,001830 | 0,000226 | 383/384 | 21/24 | 12,4 |
| 6-bit | 20,43 | 6,52 | 0,000525 | 0,000090 | 384/384 | 19/24 | 9,8 |
| 8-bit | 26,68 | 8,52 | 0,000212 | 0,000027 | 384/384 | 19/24 | 9,1 |

La referencia es el decoder BF16 original ejecutado en la misma implementacion MLX, cargando una capa cada vez. KL mide la divergencia media de vocabulario completo en nats por posicion muestreada, sobre 136 posiciones de respuesta corta y 384 posiciones de asistente en una conversacion de herramientas de 16.522 tokens con continuaciones fijas. Las 24 preguntas son sondas de cuatro opciones con pensamiento desactivado; BF16 obtuvo 20/24. La velocidad de decodificacion procede de un ejercicio Python de dos ediciones y excluye el procesamiento del prompt y la carga del modelo. La propia model card advierte de que estas pruebas limitadas no establecen el rendimiento en los benchmarks del modelo original ni en toda la longitud de contexto configurada.

## Requisitos de hardware

- Inferencia en Apple silicon con MLX; probado con Python 3.12, `mlx==0.32.5`, `mlx-lm==0.32.2` y `transformers==5.27.1`.
- Pesos del decoder en 4 bits: 14,17 GiB; el repositorio completo ocupa 16,2 GB e incluye el encoder de vision de 0,86 GiB.
- Pico de memoria MLX documentado: 17,52 GiB durante una simulacion de herramientas de 19.347 tokens a 14,9 tokens/s.
- Pruebas realizadas en un M5 Max con 36 GiB; la model card recomienda empezar con una sola secuencia y dejar margen para la cache de prompt, buffers temporales, macOS y otras aplicaciones.
- Ruta de vision: requiere ademas `torch==2.16.0`, `torchvision==0.29.2` y `pillow==13.0.0`.
- Velocidad de decodificacion de la build 4-bit: 15,7 tokens/s en el ejercicio de dos ediciones; las builds de 3 a 5 bits se mueven entre 12,4 y 16,5 tokens/s.
- No se proporcionan requisitos para GPU NVIDIA ni opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; el unico runtime documentado es MLX.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona Qwen solo para advertir de que cargar el decoder como un Qwen estandar omitiria la segunda pasada de LoopRes, no como comparativa de rendimiento. Tampoco se ofrecen resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Requiere ejecutar codigo personalizado (`trust_remote_code`) con `noema.py`; la model card pide revisarlo antes de habilitarlo. Cargar el modelo como un Qwen plano omite la segunda pasada aprendida por las capas 16 a 47.
- Las pruebas publicadas son limitadas y locales: 24 preguntas de cuatro opciones, dos trazas fijas y ejercicios concretos; no establecen el rendimiento en los benchmarks del modelo original ni en toda la longitud de contexto configurada.
- En las pruebas con pensamiento desactivado, las builds 3-bit Mixed y Agent Mixed devolvieron rangos correctos como objetos donde el comprobador estricto esperaba pares.
- Las builds de 6 y 8 bits fallaron una pregunta de ordenamiento que la referencia BF16 respondio correctamente.
- La ruta de vision usa decodificacion greedy con pensamiento desactivado y exige fotogramas de dimensiones iguales y en orden cronologico, con la tasa de muestreo ajustada a la frecuencia de los fotogramas.
- No hay lista oficial de idiomas soportados ni datos sobre sesgos; el riesgo de alucinacion no esta cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo personalizado deben revisarse por separado antes de desplegar.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-4bit
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Revision concreta del modelo base citada en la model card: https://huggingface.co/sabicap/sabi-noema-1.5/tree/5124b31c9d04218c82623a0bd963a4db5e16ef99
- Coleccion Apple silicon del autor: https://huggingface.co/collections/VisualInference/sabi-noema-15-apple-silicon-mlx-6b25607b18ace0fdfd39400c
- Cargador LoopRes: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-4bit/blob/main/noema.py
- Runner de vision: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-4bit/blob/main/run_vision.py
- Encoder de vision: https://huggingface.co/VisualInference/Sabi-Noema-1.5-MLX-4bit/tree/main/vision
