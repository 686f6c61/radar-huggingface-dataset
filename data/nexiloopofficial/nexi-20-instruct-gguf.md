# nexiloopofficial/nexi-20-instruct-GGUF

## Resumen

NEXI-20-Instruct (GGUF) es una distribucion cuantizada en formato GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, un modelo de 26.400 millones de parametros con arquitectura MoE "looped" y licencia Apache-2.0. El trabajo de cuantizacion lo publica el usuario `nexiloopofficial` dentro del proyecto NEXI-Models-Drivers, con el objetivo explicito de permitir inferencia local en CPU sobre hardware convencional, sin GPU dedicada.

El modelo base esta orientado a tareas agenticas y de generacion de codigo, y su publicador lo presenta como el mejor modelo abierto por debajo de 100.000 millones de parametros en benchmarks de tipo agentico (DeepSWE 48,2 %, SWE-bench Verified 79,2 %). La distribucion GGUF incluye builds con cuantizacion iMatrix (UD-IQ2_XXS y UD-Q3_K_XL) pensadas para que el modelo quepa en equipos con entre 9 y 15 GB de RAM libre.

La relevancia practica de esta ficha es doble: por un lado documenta una via realista de ejecutar un modelo de razonamiento de 26B en CPU a velocidades de 3-5 tok/s; por otro, advierte de las limitaciones del ecosistema (runtime reciente obligatorio, RAM como cuello de botella critico y comportamiento de "pensamiento en voz alta" que puede confundir a quien espere un modelo conversacional clasico). La informacion disponible proviene de la model card del autor de la cuantizacion y de los metadatos de Hugging Face, sin verificacion independiente a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE "looped" (mezcla de expertos con capas recurrentes), segun model card; detalles internos no disponibles |
| Parametros totales | 26.070.390.272 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`, valor de ejemplo, no limite del modelo) |
| Tipos de cuantizacion | GGUF: UD-IQ2_XXS (8,5 GB) y UD-Q3_K_XL (13,6 GB), generadas con iMatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de tipo "looped", es decir, con reutilizacion de capas en bucle, segun la descripcion del autor de la cuantizacion. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la dimension oculta ni la composicion exacta del dataset de entrenamiento. La model card no detalla el volumen de tokens de preentrenamiento ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo con verificadores.

La innovacion tecnica documentada en esta distribucion no esta en el modelo sino en el pipeline de cuantizacion: se emplean calibraciones iMatrix y cuantizaciones mixtas (UD, "unsloth dynamic" en la nomenclatura habitual del ecosistema) para preservar la calidad en bitrates muy bajos. El autor reporta que la build IQ2_XXS es simultaneamente mas pequena y mas rapida que la Q3 en su banco de pruebas (4,7 tok/s frente a 3,3 tok/s en 8 vCPU), un resultado contraintuitivo que atribuye a efectos de descompresion y cache.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: el modelo emite secciones de pensamiento antes de la respuesta final (etiquetas think), segun la model card.
- Razonamiento agentico y planificacion multi-paso, orientado a bucles de computer-use.
- Generacion y edicion de codigo, con enfasis en tareas de ingenieria de software real (SWE-bench Verified).
- Capacidad declarada de actuar como profesor de destilacion para modelos mas pequenos.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agente local de planificacion en bucles de computer-use: el modelo puede sostener razonamiento multi-paso sin conexion a la nube, lo que encaja en entornos con requisitos de privacidad o sin red. La velocidad de 3-5 tok/s es suficiente porque el cuello de botella esta en las acciones externas, no en la generacion.
- Asistente de codigo offline: para revisiones, generacion de parches y explicacion de errores en maquinas sin GPU, usando la build IQ2_XXS con 10 GB de RAM libre y un runtime llama.cpp reciente.
- Profesor de destilacion: generar trazas de razonamiento de alta calidad (el autor publica el dataset `nexi-inkling-traces`) para entrenar modelos menores que se desplegaran en produccion.
- Prototipado de pipelines agenticos antes de escalar a GPU: validar prompts, herramientas y flujos con el modelo cuantizado en CPU y despues mover el mismo modelo a vLLM o TGI en hardware dedicado.
- Analisis de documentos largos por lotes en servidores sin acelerador: ejecutar resumenes y extraccion de informacion en cola nocturna, donde la latencia no es critica y el coste por token en CPU es marginal.
- Formacion y experimentacion: estudiar el comportamiento de un MoE con razonamiento explicito en un portatil, comparando las builds IQ2 y Q3 para medir la perdida de calidad por cuantizacion.
- Chat de lectura pausada: conversacion interactiva tolerando velocidades de lectura humana (3-5 tok/s), util en entornos educativos o de accesibilidad.

## Benchmarks y rendimiento

Los unicos datos publicados son los que el autor de la cuantizacion cita del comunicado de lanzamiento del modelo base, sin verificacion independiente a escala.

| Benchmark | Inkling-2-Mini (dato del publicador) |
|---|---|
| DeepSWE | 48,2 % |
| SWE-bench Verified | 79,2 % |

Rendimiento medido de las builds GGUF en 8 vCPU, solo CPU, llama.cpp:

| Build | Tamano | RAM pico | Velocidad |
|---|---|---|---|
| UD-IQ2_XXS | 8,5 GB | 9,01 GB | 4,7 tok/s |
| UD-Q3_K_XL | 13,6 GB | 14,77 GB | 3,3 tok/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para las builds documentadas (inferencia en CPU); para GPU, no disponible.
- RAM minima: 10 GB libres para IQ2_XXS; 15 GB libres para Q3_K_XL. Por debajo de ese umbral la carga falla o el sistema entra en swap.
- GPU recomendadas: no documentadas; el autor indica que "cualquier GPU transforma completamente" la experiencia, sin especificar modelos.
- Cabe en GPU de consumo: no confirmado; con 26,4B de parametros, una build IQ2 de 8,5 GB podria caber en GPUs de 12-16 GB de VRAM, pero no hay mediciones publicadas.
- Despliegue: llama.cpp / llama-server (`llama-server -m <archivo> -c 8192`), LM Studio (version 0.3.x o superior) y Ollama mediante `Modelfile`.
- Runtime: obligatorio llama.cpp de 2025 en adelante o LM Studio 0.3.x o superior; versiones antiguas no reconocen la arquitectura.
- Latencia y throughput: 4,7 tok/s (IQ2_XXS) y 3,3 tok/s (Q3_K_XL) en 8 vCPU; sin datos para GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de tamano o categoria equivalente, y no se dispone de datos verificables de alternativas en el mismo rango de parametros y licencia para esta ficha.

## Limitaciones y advertencias

- Es un modelo de razonamiento: genera secciones de pensamiento extensas antes de la respuesta. En LM Studio u Ollama esto produce salidas largas que pueden interpretarse erroneamente como fallos.
- La velocidad en CPU (3-5 tok/s) hace inviable el chat interactivo con expectativas de baja latencia; es apta para agentes y procesos por lotes.
- La RAM es el factor limitante real: si la memoria libre es inferior al tamano del archivo, la carga falla o el sistema entra en swap severo.
- Requiere runtimes recientes; versiones antiguas de llama.cpp, LM Studio u Ollama pueden no reconocer la arquitectura del modelo.
- Los benchmarks citados (DeepSWE, SWE-bench Verified) provienen del publicador del modelo base y no han sido verificados de forma independiente a escala por el autor de la cuantizacion.
- No hay informacion sobre sesgos, comportamiento multilingue, tasas de alucinacion ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar por su cuenta el cumplimiento en el modelo base y en las dependencias del runtime.
- La cuantizacion a 2 bits (IQ2_XXS) implica perdida de calidad respecto al modelo original; el autor solo confirma "spot-checks" de correccion, no evaluaciones completas.
- El repositorio tiene un volumen muy bajo de descargas (221) y cero likes en el momento de la consulta: no existe validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexiloopofficial/nexi-20-instruct-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comunicado de lanzamiento del modelo base: https://thinkingmachines.ai/news/inkling-2-mini/
- Dataset de trazas de destilacion: https://huggingface.co/datasets/nexiloopofficial/nexi-inkling-traces
