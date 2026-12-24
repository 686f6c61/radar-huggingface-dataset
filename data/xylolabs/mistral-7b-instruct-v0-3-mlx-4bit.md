# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-4bit es una cuantización en 4 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y empaquetada específicamente para el framework MLX de Apple (librería `mlx-lm`), pensado para inferencia en hardware de Apple Silicon (chips M1/M2/M3/M4). El modelo base es un transformer denso de 7.000 millones de parámetros con 32.768 tokens de contexto, ajustado para instrucciones y conversación.

La relevancia de esta variante radica en que reduce el peso del repositorio hasta 4,20 GB mediante una cuantización afín mixta de 4 y 6 bits con optimización de pesos de segundo orden, manteniendo una fidelidad alta frente al modelo original en BF16 (KL de 0,021 en WikiText-2 y 93,50 % de coincidencia top-1). Esto permite ejecutar un modelo de 7B en equipos con memoria unificada de 8 a 16 GB, algo imposible con el modelo en BF16 (aproximadamente 14,5 GB), a costa de una degradación moderada pero medible en la calidad de la salida.

La ficha describe las características del modelo base junto con las particularidades de la cuantización; los datos no presentes en la información proporcionada se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Mistral-7B-Instruct-v0.3) |
| Parametros totales | ~7,24 mil millones (modelo base); repositorio cuantizado de 4,20 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base, no verificado en el README de esta cuantización) |
| Tipos de cuantizacion | 4-bit y 6-bit mixta (grupo de 64; 6-bit en 8 capas `mlp.down_proj` y 8 `self_attn.v_proj`; 4-bit en el resto de capas lineales, embeddings y `lm_head`; escalas, sesgos y normas en `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors` con cuantización MLX) |
| Libreria | mlx-lm (versión recomendada 0.32.2) |
| Tamano del repositorio | 4,2 GB |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un decoder-only transformer denso de ~7,24 mil millones de parámetros y 32 capas, con atención GQA (Grouped Query Attention), ventana de contexto de 32.768 tokens y tokenizador SentencePiece con 32.768 entradas (no verificable en la información de esta cuantización). El modelo base fue ajustado por Mistral AI para instrucciones y conversación, con plantilla de chat propia y soporte de tool calling según las notas de la versión v0.3 (no incluida explícitamente en los datos proporcionados; se indica como no disponible el detalle de RLHF/DPO).

La cuantización aplicada por Xylolabs es una cuantización afín mixta 4/6-bit con tamaño de grupo 64: las 8 capas `mlp.down_proj` y las 8 `self_attn.v_proj` se mantienen en 6 bits para preservar mayor precisión en proyecciones sensibles, mientras que el resto de capas lineales, embeddings y `lm_head` se cuantizan a 4 bits. Escalas, sesgos y normas se conservan en `bfloat16`. La optimización se realizó con dos pasadas de optimización de pesos de segundo orden (OBS), incluyendo `lm_head`, sobre 192 secuencias de 1024 tokens. El tokenizador y la plantilla de chat originales se conservan sin cambios.

## Capacidades

- Generación de texto en modo instructivo y conversacional con plantilla de chat original.
- Ventana de contexto de 32.768 tokens (según el modelo base).
- Generación de código y razonamiento matemático (capacidad del modelo base; no se aportan benchmarks en esta ficha).
- Soporte de tool calling y function calling según la versión v0.3 del modelo base (no verificado en los datos de la cuantización).
- Capacidad multilingüe del modelo base: no disponible en detalle.
- No dispone de modo visión, audio ni modo thinking explícito.
- Ejecución nativa en Apple Silicon mediante MLX (`mlx-lm`).

## Casos de uso

- Asistente local en equipos Apple Silicon: con 4,20 GB de pesos puede ejecutarse en MacBook de 8 GB de memoria unificada, ofreciendo un asistente conversacional privado sin conexión a la nube.
- Generación de código en entorno de escritorio: el modelo base soporta generación y completado de código, y su contexto de 32.768 tokens permite incluir archivos completos en el prompt para tareas de refactorización.
- Automatización de tareas de texto en producción con presupuesto de memoria reducido: despliegues en servidores Mac Mini con MLX permiten atender resúmenes, clasificación y reescritura sin GPU dedicada.
- Prototipado de agentes con tool calling: la plantilla de chat y el soporte de function calling del modelo base permiten construir agentes de varios pasos en local.
- Chat multi-turno en aplicaciones de escritorio: gracias al contexto de 32.768 tokens, se pueden mantener conversaciones largas con historial extenso.
- Educación e investigación sobre cuantización: el repositorio incluye tablas comparativas 3/4/6/8-bit con medidas de fidelidad (KL, top-1), útiles para estudiar el equilibrio entre tamaño y calidad.
- Procesamiento de documentos extensos en local: tareas de extracción y resumen sobre documentos de varios miles de tokens sin recurrir a servicios externos.

## Benchmarks y rendimiento

El repositorio publica medidas de fidelidad frente a la referencia BF16 (`mistralai/Mistral-7B-Instruct-v0.3@c170c708`), no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 4,20 GB | 0,021049 | 93,50 % | 0,025143 | 93,57 % |
| Xylolabs MLX 8-bit | 7,701360 GB | 0,000540 | 98,603 % | 0,000732 | 98,647 % |
| Xylolabs MLX 6-bit | 5,957 GB | 0,001894 | 97,90 % | 0,002579 | 97,77 % |
| Xylolabs MLX 3-bit | 3,390 GB | 0,102687 | 86,45 % | 0,133357 | 84,07 % |

Puntualizaciones: WikiText-2 con 80 fragmentos de 512 tokens; conjunto held-out con 40 fragmentos de 512 tokens; token BOS de valor 1 por fragmento. La cuantización 4-bit mantiene una coincidencia top-1 superior al 93 % frente al BF16, muy por encima de la variante 3-bit (86,45 % en WikiText-2 y 84,07 % en held-out), con divergencia KL de 0,021 en WikiText-2.

## Requisitos de hardware

- Peso del modelo cuantizado: 4,20 GB en disco; pico de memoria de ejecución en torno a 5 a 6 GB, no verificable en los datos proporcionados.
- Hardware principal: Apple Silicon (M1/M2/M3/M4) con memoria unificada de 8 GB o superior.
- Cabe en Mac con 8 GB de memoria unificada; recomendable 16 GB para contextos largos.
- No es ejecutable en GPU NVIDIA mediante MLX; para esas plataformas habría que usar la variante GGUF o el modelo base.
- Motor de despliegue: `mlx-lm` (versión indicada 0.32.2) mediante `mlx_lm.generate` o la API de generación de MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Fidelidad/Licencia |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | ~7,24B (4-bit mixta) | 32.768 tokens (base) | 4,20 GB | Apache 2.0 | Fidelidad BF16: 93,50 % top-1 |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | ~7,24B (8-bit) | 32.768 tokens (base) | 7,70 GB | Apache 2.0 | 98,603 % top-1, KL 0,00054 |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 6-bit | ~7,24B (6-bit) | 32.768 tokens (base) | 5,96 GB | Apache 2.0 | 97,90 % top-1, KL 0,00189 |
| Xylolabs Mistral-7B-Instruct-v0.3 GGUF | ~7,24B (GGUF) | 32.768 tokens (base) | no disponible | Apache 2.0 | no disponible |

No se proporcionan datos para comparar con modelos de otros proveedores (por ejemplo, Llama-3-8B-Instruct o Qwen2-7B-Instruct); se indica como no disponible.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: la divergencia KL de 0,021 y la coincidencia top-1 del 93,50 % implican que aproximadamente uno de cada quince tokens difiere de la salida BF16, con efectos acumulativos en textos largos.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon). No es compatible con vLLM, TGI ni llama.cpp; para esos casos hay una variante GGUF del mismo autor.
- Riesgo de alucinacion del modelo base, acentuado por la cuantizacion, especialmente en tareas factuales y contexto largo.
- Idiomas soportados no disponibles en la informacion; no se confirma el soporte completo del castellano ni su calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base conserva su propia licencia (Apache 2.0) y el autor pide respetar el archivo NOTICE.
- El repositorio es de terceros (Xylolabs), no de Mistral AI; la version 0.3 del modelo base no fue incluida en la documentacion de esta cuantizacion, por lo que el contexto de 32.768 tokens se asume del modelo base.
- Descargas y likes muy bajos (620 descargas y 2 likes en la fecha de actualizacion), lo que reduce la evidencia comunitaria sobre su robustez en produccion.
- No se han publicado advertencias especificas sobre sesgos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto Tensix/BFP-GPTQ de Xylolabs (imágenes y documentación): https://github.com/XylolabsInc/tensix-bfp-gptq
