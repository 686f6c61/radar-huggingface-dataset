# prithivMLmods/Ajax-9B-GGUF

## Resumen

Ajax-9B-GGUF es la distribucion en formato GGUF de Ajax-9B, un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B orientado a tareas agenticas y busqueda web, desarrollado por prithivMLmods a partir del modelo base pewdsiepie/Ajax-9B. El modelo esta disenado para funcionar dentro del framework Odysseus (odysseus-dev/odysseus) junto a un router de herramientas de 0,8B (pewdsiepie/Ajax-Router, basado en Qwen/Qwen3.5-0.8B) que selecciona las 8 herramientas principales en cada paso. Su propuesta es un modelo de 9B parametros especializado en uso de herramientas, razonamiento multi-paso y busqueda web, con un contexto declarado en la model card de hasta 262.144 tokens al servirse con vLLM.

Este repositorio concreto ofrece una matriz amplia de cuantizaciones GGUF (desde BF16/F16 de 18,4 GB hasta IQ2_XXS de 3,36 GB), incluidas variantes con Multi-Token Prediction (MTP) repackado que integran decodificacion especulativa en los propios pesos sin necesidad de un modelo borrador separado. Es relevante ahora porque permite ejecutar un modelo agentico de 9B en hardware local y con llama.cpp, manteniendo las capacidades de tool calling y busqueda web del checkpoint original, y porque incluye variantes de calibracion por importance matrix (imatrix) para las cuantizaciones de baja precision.

La licencia es Apache 2.0, el pipeline declarado es image-text-to-text (aunque el uso descrito es de generacion de texto y agentes) y el unico idioma declarado es ingles. El repositorio ocupa 203,0 GB en total por incluir todas las cuantizaciones, no por el tamano de un unico archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen/Qwen3.5-9B), con cabezas de Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 9B (checkpoint base); parametros exactos de la variante GGUF no disponibles |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens al servir con vLLM (`--max-model-len 262144`) segun la model card |
| Tipos de cuantizacion | BF16, F16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0 (la lista aparece truncada en la informacion disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los archivos se distribuyen como .gguf; el modelo base tambien tiene variantes GPTQ-Int4 y MLX) |

Tabla de tamanos de archivo GGUF disponibles (segun la model card):

| Archivo | Cuantizacion | Tamano |
|---|---|---|
| Ajax-9B.BF16.gguf | BF16 | 18,4 GB |
| Ajax-9B.F16.gguf | F16 | 18,4 GB |
| Ajax-9B.IQ4_NL.gguf | IQ4_NL | 5,61 GB |
| Ajax-9B.IQ4_XS.gguf | IQ4_XS | 5,4 GB |
| Ajax-9B.Q4_0.gguf | Q4_0 | 5,45 GB |
| Ajax-9B.IQ3_M.gguf | IQ3_M | 4,61 GB |
| Ajax-9B.IQ3_S.gguf | IQ3_S | 4,56 GB |
| Ajax-9B.IQ3_XS.gguf | IQ3_XS | 4,43 GB |
| Ajax-9B.IQ3_XXS.gguf | IQ3_XXS | 4,15 GB |
| Ajax-9B.Q3_K_L.gguf | Q3_K_L | 5,15 GB |
| Ajax-9B.Q3_K_M.gguf | Q3_K_M | 4,8 GB |
| Ajax-9B.Q3_K_S.gguf | Q3_K_S | 4,36 GB |
| Ajax-9B.IQ2_M.gguf | IQ2_M | 3,84 GB |
| Ajax-9B.IQ2_S.gguf | IQ2_S | 3,67 GB |
| Ajax-9B.IQ2_XS.gguf | IQ2_XS | 3,53 GB |
| Ajax-9B.IQ2_XXS.gguf | IQ2_XXS | 3,36 GB |
| Ajax-9B.Q2_K.gguf | Q2_K | 4,01 GB |

## Arquitectura y entrenamiento

Ajax-9B es un fine-tune de Qwen/Qwen3.5-9B con arquitectura transformer y cabezas de Multi-Token Prediction (MTP). Segun la model card, se entreno en varias fases: eliminacion de rechazos mediante Heretic (ARA, con KL 0,042 en prompts inofensivos), generacion de tareas sinteticas derivadas de codigo resueltas por DeepSeek V4 Flash (se conservo el 98 % de 5.360 filas de entrenamiento con trayectorias verificadas), tres rondas de LoRA con LLaMA-Factory y una fase de GRPO con 336 tareas y 8 rollouts por tarea premiando respuestas correctas.

La innovacion tecnica destacada es la integracion de MTP en el propio archivo GGUF: en lugar de usar un modelo borrador separado para decodificacion especulativa, el formato MTP GGUF incluye cabezas de salida adicionales que predicen varios tokens futuros en una sola pasada. Las cuantizaciones de baja precision se generan con calibracion por importance matrix (imatrix). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-paso en ingles.
- Soporte de tool calling / function calling, con parser `qwen3_coder` al servir con vLLM.
- Comportamiento agentico: seleccion de herramientas mediante un router externo de 0,8B (top 8 herramientas por paso) y ejecucion de trayectorias multi-paso.
- Busqueda web y navegacion (evaluado con BrowseComp y WideSearch).
- Resolucion de tareas de agentes en entorno real (evaluado con GAIA).
- Generacion de codigo, dado que el entrenamiento sintetico se genero a partir de tareas derivadas de codigo.
- Decodificacion especulativa nativa mediante MTP en las variantes GGUF con repackado MTP.
- Capacidad de vision parcial: el pipeline declarado es image-text-to-text, aunque la model card no detalla tareas de vision.
- Soporte de conversacion multi-turno (tag `conversational`).

## Casos de uso

- Agentes de busqueda web automatizada: el modelo se evaluo especificamente en BrowseComp (31,0) y WideSearch (51,3 F1 por item), por lo que es adecuado para tareas de investigacion en abierto con recuperacion y sintesis de informacion.
- Asistentes agenticos en local: con las cuantizaciones IQ4_XS o IQ4_NL (5,4-5,6 GB) y llama.cpp o Ollama se puede desplegar un agente en una estacion de trabajo sin GPU de datacenter, aprovechando el tool calling y el router de herramientas.
- Automatizacion de flujos con herramientas externas: el soporte de function calling permite conectarlo a APIs internas, bases de datos o servicios de correo dentro de pipelines Python.
- Servidores de inferencia con vLLM: la model card documenta la configuracion con vLLM 0.36.0, `--max-model-len 262144`, cache KV en FP8 y decodificacion especulativa MTP de 2 tokens, adecuada para atender conversaciones largas con muchos documentos de contexto.
- Evaluacion de codigo y tareas derivadas de programacion: al haberse entrenado con tareas sinteticas derivadas de codigo, puede usarse para generar parches, explicar codigo o resolver problemas acotados.
- Prototipado de sistemas RAG con contexto extenso: los 262.144 tokens de contexto declarados permiten cargar corcheas documentales completas antes de responder.
- Investigacion sobre decodificacion especulativa: las variantes MTP GGUF sirven para medir aceleraciones de inferencia local frente a cuantizaciones sin MTP.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint principal (Ajax-9B) y su variante GPTQ-Int4:

| Benchmark | Ajax-9B | Ajax-9B GPTQ-Int4 | Base en Odysseus | OpenClaw |
|---|---|---|---|---|
| GAIA | 54,7 | 52,2 | 39,7 | 26,2 |
| BrowseComp | 31,0 | 35,3 | 13,0 | 8,0 |
| WideSearch (item F1) | 51,3 | 49,3 | 44,3 | 32,3 |

No se han publicado resultados de benchmarks para las variantes GGUF concretas en la informacion disponible.

## Requisitos de hardware

- Los tamanos de archivo GGUF disponibles van de 3,36 GB (IQ2_XXS) a 18,4 GB (BF16/F16). La VRAM necesaria depende tambien de la longitud de contexto y del cache KV.
- Cuantizaciones de 4 bits (IQ4_XS 5,4 GB, IQ4_NL 5,61 GB, Q4_0 5,45 GB): caben en GPUs de consumo con 8-12 GB de VRAM, como RTX 3060 12 GB, RTX 4070 o RTX 4080, siempre que se limite el contexto.
- Cuantizaciones de 3 bits (4,1-5,15 GB) y 2 bits (3,36-4,01 GB): aptas para GPUs de 6-8 GB o ejecucion mixta CPU/GPU con llama.cpp.
- BF16/F16 (18,4 GB): requiere al menos 24 GB de VRAM para cargar los pesos, por ejemplo RTX 3090, RTX 4090, A5000 o superiores; con contexto largo conviene A100 40/80 GB o H100.
- Opciones de despliegue documentadas: llama.cpp (`llama-cli`), vLLM (0.36.0, con parser de tool calling `qwen3_coder`, cache KV FP8 y MTP especulativo de 2 tokens) y MLX para Apple Silicon (el modelo base distribuye variantes MLX-4bit de 7,5 GB y MLX-8bit de 10,4 GB).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GAIA | BrowseComp | Licencia | Formato disponible |
|---|---|---|---|---|---|---|
| Ajax-9B (este) | 9B | hasta 262.144 (vLLM) | 54,7 | 31,0 | Apache 2.0 | GGUF, GPTQ-Int4, MLX |
| Ajax-9B GPTQ-Int4 | 9B | no disponible | 52,2 | 35,3 | Apache 2.0 | GPTQ-Int4 |
| Base en Odysseus | no disponible | no disponible | 39,7 | 13,0 | no disponible | no disponible |
| OpenClaw | no disponible | no disponible | 26,2 | 8,0 | no disponible | no disponible |

No se dispone de datos comparativos frente a otros modelos de 9B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el unico idioma declarado es ingles; el rendimiento en castellano no esta documentado.
- Tamano del recuento de parametros sin verificar: la propia ficha advierte de que el alcance del recuento de parametros no esta verificado, por lo que no deben inferirse tamanos de pesos ni VRAM a partir de el.
- Riesgo de alucinacion: como modelo generativo de 9B sin verificacion factual integrada, puede producir respuestas incorrectas en tareas de busqueda web; los benchmarks muestran un rendimiento de 31,0 en BrowseComp, lejos de saturacion.
- El entrenamiento incluye una fase explicita de eliminacion de rechazos (Heretic/ARA con KL 0,042), lo que puede reducir las negativas del modelo ante solicitudes sensibles; conviene anadir capas de moderacion en produccion.
- Las cuantizaciones de 2 y 3 bits estan descritas por el autor como de calidad notablemente inferior; para produccion se recomiendan IQ4_XS o IQ4_NL.
- La model card aparece truncada en la lista de archivos, por lo que puede haber variantes adicionales no documentadas en la informacion disponible.
- Requiere un router externo (pewdsiepie/Ajax-Router, 0,8B) para el comportamiento agentico completo descrito; sin el, el rendimiento agentico puede diferir de los resultados publicados.
- Licencia Apache 2.0: permite uso comercial, pero sin garantias; el cumplimiento de las condiciones de atribucion es responsabilidad del usuario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Ajax-9B-GGUF
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Router de herramientas: https://huggingface.co/pewdsiepie/Ajax-Router
- Framework Odysseus: https://github.com/odysseus-dev/odysseus
- Modelo origen (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
