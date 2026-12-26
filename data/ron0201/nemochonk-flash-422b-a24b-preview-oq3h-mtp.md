# ron0201/NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp es un checkpoint cuantizado en precision mixta oQ3h del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), publicado por el usuario ron0201. La cuantizacion se realizo con oQ/oMLX v0.8.7 a partir del checkpoint original de Mistral y esta pensada para ejecucion en Apple Silicon mediante la libreria MLX.

El checkpoint completo incluye el modelo de lenguaje, el codificador de vision y una cabeza de prediccion multi-token (MTP). El modelo base es un MoE con 422,1B parametros en el modelo de lenguaje y 24,1B parametros activos; el checkpoint cuantizado contiene 435.472.274.731 parametros tensoriales logicos al incluir vision y MTP. Acepta entrada de texto e imagen y produce salida de texto, con una longitud maxima de posicion de 1.048.576 tokens.

Su relevancia radica en que permite ejecutar un modelo MoE de 422B parametros en un formato de 190,28 GiB con una media efectiva de 3,75 bits por parametro logico, algo impracticable con pesos BF16. No obstante, requiere un runtime muy especifico (oMLX v0.8.7 o superior con cargador oQh v2 trellis y soporte Lightning MTP) y no es compatible con cargadores genericos de Transformers o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralLarge5ForConditionalGeneration (model_type: mistral_large5), MoE con 52 capas |
| Parametros totales | 422,1B en el modelo de lenguaje; 435.472.274.731 parametros tensoriales logicos en el checkpoint completo (incluyendo vision y MTP) |
| Parametros activos | 24,1B |
| Longitud de contexto | Hasta 1.048.576 posiciones (maximum position embeddings) |
| Tipos de cuantizacion | oQ3h mixta: oQh Trellis 3,50-bit (82,85% de parametros), 4,00-bit (10,36%), 6,00-bit (2,95%), MXFP4 4-bit grupo 32 (2,59%), affine 8-bit grupo 64 (0,81%), BF16 sin cuantizar (0,44%), FP32 sin cuantizar (0,00%); media efectiva 3,75 bits por parametro logico |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (31 shards), libreria mlx; 190,28 GiB de almacenamiento total (189,10 GiB de pesos y 1,18 GiB de metadatos de cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo MistralLarge5, con 52 capas en el modelo de lenguaje. Cada capa MoE dispone de 512 expertos enrutados, de los cuales 10 se activan por token, mas 1 experto compartido. El checkpoint incluye ademas una cabeza MTP de 1 capa y profundidad 3, y un codificador de vision de 1.697.140.736 parametros logicos (3,16 GiB). Los expertos MoE suponen el 89,92% del almacenamiento (171,10 GiB).

El checkpoint cuantizado se genero con oMLX v0.8.7. La cuantizacion oQ3h combina codigos trellis con rotacion de Hadamard (oQh), MXFP4, cuantizacion affine de 8 bits y tensores sin cuantizar. La calibracion empleo 128 muestras de `oqe_code_multilingual`, con una cobertura de activacion de expertos de 36.338 / 36.864 (98,57%). Nueve modulos seleccionados por sensibilidad, incluidos `lm_head` y porciones de las capas 23, 44 y 49, recibieron almacenamiento de 8 bits. El fichero `oq_imatrix_report.json` recoge esta procedencia de calibracion. No se proporciona informacion sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

El checkpoint usa MTP para decodificacion especulativa, habilitada por defecto. El autor indica que se debe usar oMLX en lugar de un cargador generico de Transformers o vLLM, ya que los metadatos oQh y el runtime MTP son necesarios para cargar y ejecutar el checkpoint correctamente.

## Capacidades

- Generacion de texto e imagenes como entrada (pipeline image-text-to-text), con salida de texto.
- Razonamiento con tres niveles de esfuerzo configurables: `low`, `high` (por defecto) y `max`; `reasoning_effort="high"` en las pruebas.
- Tool calling y function calling, incluyendo argumentos JSON anidados (probado en `nested_tool_calling`).
- Generacion de JSON estricto sin vallado de codigo (probado en `strict_json`).
- Cumplimiento de restricciones negativas: devuelve solo la declaracion de incertidumbre requerida (probado en `negative_constraint`).
- Decodificacion especulativa via cabeza MTP (1 capa, profundidad 3), habilitada en la generacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas en la informacion disponible; la calibracion uso muestras de codigo multilingue, pero no se reportan resultados de evaluacion.

## Casos de uso

- Despliegue local en Apple Silicon: el checkpoint esta en formato MLX y cuantizado a 3,75 bits por parametro, lo que permite cargar un MoE de 422B con 24,1B activos en una maquina Mac con suficiente memoria unificada (190,28 GiB de almacenamiento). Adecuado para equipos con Apple Silicon de alta capacidad que necesiten inferencia privada sin GPU de datacenter.
- Razonamiento con esfuerzo configurable: los niveles `low`, `high` y `max` permiten ajustar el coste de computo a la tarea. En tareas de analisis complejo se usaria `high` o `max`; en consultas simples, `low` para reducir latencia.
- Agentes con tool calling anidado: el modelo genera argumentos JSON anidados (validado con `book_hotel`), por lo que puede integrarse en pipelines de agentes que encadenan llamadas a API con parametros estructurados.
- Salida JSON estricta para integracion en sistemas: el modelo pasa `strict_json` sin vallado de codigo, lo que facilita extraccion de datos estructurados en pipelines de backend sin post-procesado heuristica.
- Razonamiento multimodal texto-imagen: al incluir codificador de vision (1,66% del almacenamiento, 3,16 GiB), puede procesar imagenes junto con texto, por ejemplo para extraer informacion de documentos o capturas y devolver texto estructurado.
- Decodificacion especulativa con MTP: la cabeza MTP de profundidad 3 permite acelerar la generacion en el runtime oMLX, util para cargas interactivas donde la latencia por token importa.
- Evaluacion comparativa de cuantizacion: el autor publica distribucion de bits, calibracion y sondas de calidad, lo que permite usar el checkpoint como caso de estudio para analizar el impacto de una cuantizacion mixta de 3,75 bits sobre un MoE grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta tres sondas de calidad locales con `max_tokens=2048`, `reasoning_effort="high"` y sampling (temperature 1,0, top_p 1,0, min_p 0,005):

| Sonda | Resultado | Nota |
|---|---|---|
| strict_json | PASS | JSON valido sin vallado de codigo |
| negative_constraint | PASS | Devuelve solo la declaracion de incertidumbre requerida |
| nested_tool_calling | PASS | Genera argumentos JSON anidados para `book_hotel` |

Resultado total de la suite: 3/3 PASS. El autor indica explicitamente que no se midio la divergencia KL frente a los pesos originales, por lo que no se reclama ningun valor de KL. El protocolo Aya/Code de la tarjeta de referencia (304 documentos Aya en siete idiomas y 64 documentos Python con razonamiento desactivado) no se ejecuto para este checkpoint.

## Requisitos de hardware

- VRAM/memoria estimada: el almacenamiento del checkpoint es de 190,28 GiB (189,10 GiB de pesos y 1,18 GiB de metadatos); la inferencia requiere al menos esa cantidad de memoria disponible, mas espacio para KV cache y activaciones.
- GPU recomendadas: no se especifican GPU concretas en la informacion disponible. El checkpoint esta pensado para Apple Silicon (tags `mlx` y `apple-silicon`), con memoria unificada de alta capacidad.
- GPU consumer: no hay datos que confirmen compatibilidad con GPU consumer; los 190,28 GiB de almacenamiento superan la memoria de cualquier GPU consumer actual.
- Opciones de despliegue: obligatoriamente oMLX v0.8.7 o superior con cargador oQh v2 trellis y soporte Lightning MTP. El autor indica explicitamente que no se use un cargador generico de Transformers o vLLM.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor indica que el throughput y el tiempo de carga varian con el hardware y la version del runtime. La decodificacion especulativa via MTP esta habilitada por defecto.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ron0201/NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp | 422,1B LM / 24,1B activos (435,5B logicos totales) | 1.048.576 | oQ3h mixta, 3,75 bits medio, MLX safetensors, 190,28 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face, 72 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422,1B LM / 24,1B activos | 1.048.576 | Pesos originales de Mistral (no detallado en la informacion disponible) | mistral-5-ecosystem-open-weight-license | Hugging Face (referenciado como base_model) |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La cuantizacion puede alterar las salidas; las tres sondas locales son pruebas de humo, no una evaluacion amplia de tareas, seguridad, multilenguaje ni contexto largo.
- No se ha medido la divergencia KL frente a los pesos originales; no hay garantia cuantitativa de fidelidad respecto al modelo base.
- Requiere oMLX v0.8.7 o superior con el cargador oQh v2 trellis y Lightning MTP; no funciona con cargadores genericos de Transformers o vLLM.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face): existen restricciones de uso comercial definidas en `LICENSE.md`, que conviene revisar antes de desplegar en produccion.
- Idiomas soportados: no disponibles en la informacion proporcionada; no hay evaluacion multilingual reportada para este checkpoint.
- El recuento de parametros no esta verificado por la plataforma; no se deben inferir tamanos de pesos ni VRAM a partir de ese dato.
- El numero de descargas (72) y likes (0) indican un uso muy limitado y poca validacion comunitaria; el checkpoint se creo el 23 de diciembre de 2026.
- El almacenamiento de 190,28 GiB limita el despliegue a sistemas con memoria unificada o VRAM muy alta; no es viable en GPU consumer.
- No hay datos sobre sesgos del modelo base ni sobre riesgos de alucinacion especificos de esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ron0201/NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio oMLX (oQ/oMLX): https://github.com/jundot/omlx
