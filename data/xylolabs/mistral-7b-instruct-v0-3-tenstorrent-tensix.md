# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es una distribucion cuantizada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un artefacto de pesos empaquetados en formatos de bloque de coma flotante (BFP4 y BFP8) que las NPU de Tenstorrent pueden consumir directamente a traves de tt-metal y ttnn.

El modelo base es un transformer denso de 7.000 millones de parametros con una ventana de contexto de 32.768 tokens, licencia Apache 2.0 y capacidad de generacion de texto y codigo. La contribucion de Xylolabs consiste en una cuantizacion post-entrenamiento (estilo GPTQ sobre formatos block-floating-point) que preserva la fidelidad respecto a BF16 con perdidas de divergencia KL muy contenidas: 0,00070 para BFP8 y 0,03221 para BFP4 frente al modelo de referencia en BF16.

La relevancia de esta publicacion reside en que permite desplegar un modelo de 7B en hardware de inferencia especializado (Tenstorrent) con un peso empaquetado de 4,46 GB en BFP4 y 7,95 GB en BFP8, facilitando escenarios de inferencia local o en el borde sin depender de GPUs de gran formato. El repositorio ocupa 28,5 GB porque incluye ambos formatos y material auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible en la model card; el conjunto de calibracion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (ttnn), con metadatos quant4.json e index JSON |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.3 es un transformer decoder-only denso con atencion de multiples cabezas, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo original fue entrenado por Mistral AI y posteriormente ajustado con instrucciones y tecnicas de alineacion; la model card del artefacto cuantizado no detalla el volumen de tokens de entrenamiento ni la composicion del dataset, por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica del artefacto es la cuantizacion en formatos block-floating-point nativos de Tensix. Cada matriz de atencion y MLP se empaqueta en bloques con exponente compartido (bfloat4_b o bfloat8_b), mientras que el resto de tensores permanece en bf16. El proceso se realiza con el codigo tensix-bfp-gptq de Xylolabs e incluye scripts de empaquetado (pack_tensix.py) y verificacion de rejilla (verify_grid.py). La validacion de fidelidad se mide como divergencia KL media sobre 16.288 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un limite de 1,5 veces la KL de referencia de Q4_K_M.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia del modelo base.
- Razonamiento y respuesta a instrucciones en el estilo de Mistral-Instruct.
- Generacion de codigo y tareas de programacion basicas heredadas del modelo base.
- Capacidad de tool calling / function calling segun el modelo base Mistral-7B-Instruct-v0.3 (la model card del artefacto no lo detalla explicitamente).
- Soporte de contexto largo de hasta 32.768 tokens.
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal v0.81.1 y ttnn.
- Compatibilidad con transformers para ejecucion en GPU/CPU cargando los pesos en bfloat16 con device_map auto.
- Cuantizacion seleccionable por carpeta (bfp4 o bfp8) segun el equilibrio fidelidad/tamano deseado.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Wormhole y Blackhole con tt-metal, lo que permite montar servidores de inferencia sobre aceleradores especializados sin GPUs de NVIDIA.
- Inferencia en el borde con BFP4: el formato BFP4 ocupa 4,46 GB empaquetados, adecuado para dispositivos con memoria limitada donde se prioriza el tamano sobre la fidelidad (KL de 0,03221).
- Asistentes conversacionales de contexto largo: la ventana de 32.768 tokens del modelo base permite gestionar dialogos multi-turno extensos o resumir documentos largos en una sola pasada.
- Generacion de codigo en pipelines internos: el modelo base soporta generacion de codigo y puede integrarse en herramientas de autocompletado o revision, ejecutandose en BFP8 para mayor fidelidad.
- Prototipado de investigacion en cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la fidelidad respecto a BF16, util para estudiar el impacto de BFP4/BFP8.
- Evaluacion comparativa de hardware: al ofrecer dos formatos con KL medida, sirve para comparar el rendimiento de la NPU Tensix frente a GPU en tareas de generacion de texto.
- Despliegue con transformers en entornos sin NPU: cargando la carpeta bfp8 con dtype bfloat16 y device_map auto se puede usar el modelo en GPU convencional para pruebas o fallback.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion (divergencia KL media respecto a BF16), no resultados de benchmarks de tareas como MMLU o HumanEval.

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 | 4,463 | 0,03221 |
| Xylolabs BFP8 | 7,953 | 0,00070 |

La KL se calcula sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de 1,5 veces la KL de referencia de Q4_K_M.

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en GPU: aproximadamente 14-15 GB en bfloat16 para cargar el modelo completo con transformers (7B parametros a 2 bytes), mas overhead de activaciones y cache KV.
- En NPU Tenstorrent: 4,46 GB de pesos empaquetados en BFP4 y 7,95 GB en BFP8, mas memoria para cache KV y activaciones en DRAM del dispositivo.
- GPUs recomendadas: A100, H100 o RTX 4090 para ejecucion en bfloat16 via transformers; el modelo base de 7B cabe en GPUs de consumo con 16 GB o mas (RTX 4080, 4090) en cuantizaciones de menor precision.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole con tt-metal v0.81.1 y ttnn.
- Opciones de despliegue: tt-metal + tt-transformers (demo simple_text_demo.py con --use_hf_rope), transformers con device_map auto, y scripts propios de empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (este) | 7B | 32.768 | Apache 2.0 | Hugging Face | Cuantizado BFP4/BFP8 para NPU Tensix |
| Mistral-7B-Instruct-v0.3 (base) | 7B | 32.768 | Apache 2.0 | Hugging Face | Pesos originales en BF16 |
| Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Apache 2.0 | Hugging Face | Version anterior del modelo base |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Llama 3.1 Community | Hugging Face | Mayor contexto, licencia con restricciones |

La comparativa se limita a caracteristicas estructurales; no se dispone de resultados de benchmarks de tareas para comparar rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es una cuantizacion: la fidelidad respecto a BF16 no es perfecta, especialmente en BFP4 (KL de 0,03221), lo que puede degradar tareas sensibles a la precision numerica.
- La model card no detalla sesgos conocidos del modelo base; se heredan los del Mistral-7B-Instruct-v0.3 original.
- Riesgo de alucinacion inherente a los modelos de 7B, agravado por la cuantizacion en BFP4.
- El conjunto de calibracion KL cubre solo ingles y coreano; el comportamiento en otros idiomas, incluido el castellano, no esta validado en la model card.
- El uso esta ligado al hardware Tensix para el que fue empaquetado; ejecutarlo en GPU requiere cargar los pesos en bfloat16 y no aprovecha la cuantizacion BFP.
- Requiere tt-metal v0.81.1 y la opcion --use_hf_rope para la ruta de tt-transformers; versiones distintas pueden no ser compatibles.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios realizados por Xylolabs.
- El repositorio incluye dos formatos en carpetas separadas; descargar solo la carpeta necesaria para evitar los 28,5 GB completos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks del artefacto: BENCHMARKS.md en el repositorio de Hugging Face
