# SlowGuess/ABForge-Qwen3-8B-Task1

## Resumen
ABForge-Qwen3-8B-Task1 es un checkpoint de 8.190.735.360 parametros desarrollado por SlowGuess, derivado de Qwen/Qwen3-8B mediante el pipeline de post-entrenamiento ABForge (SFT seguido de GRPO guiado por rubricas). El modelo esta especializado en la Tarea 1 del benchmark ABForge: "Ablation Objective Identification". Dada la seccion de un articulo cientifico sin ablaciones, propone objetivos de ablacion candidatos, cada uno compuesto por un Target Module (el componente a ablacionar) y una Research Question que dicho experimento deberia responder.

Esta orientado a investigacion cientifica asistida por IA: automatiza el diseno experimental de ablaciones controladas sobre arquitecturas y metodos publicados, un paso clave que suele consumir semanas de trabajo manual. Es relevante como caso de estudio de post-entrenamiento por refinamiento (SFT -> GRPO) sobre un modelo base generalista compacto, con licencia Apache-2.0 y pesos en safetensors compatibles con transformers.

El modelo trabaja exclusivamente en ingles (idioma declarado: en), tiene contexto hereditario de la familia Qwen3-8B (no especificado en la model card) y su repo ocupa 16,4 GB en bf16/fp32 mixto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), fine-tuning del modelo base Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible en la model card; se recomienda bf16 (dtype usado en la inferencia de referencia) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B (transformer decoder-only de 8.19B de parametros) y aplica un pipeline de post-entrenamiento en dos fases descritas en el paper ABForge: (1) SFT sobre las filas etiquetadas \`in_sft_task1\` del dataset \`SlowGuess/abforge-data\`, y (2) GRPO guiado por rubricas sobre las filas \`in_rl_task1\`. Los datos derivan de articulos de investigacion publicados, con licencias originales de cada articulo.

La tarea de la Tarea 1 no es generacion libre: el modelo debe emitir propuestas estructuradas de ablacion, con pares Target Module + Research Question, y la evaluacion se realiza con el protocolo Ablation-Eval (\`eval/ablationbench_200.jsonl\`), con generacion a \`--max-new-tokens 5120\`, \`--temperature 0.0\` y parada por el marcador \`</Result>\`. El paso de RL (GRPO) se utiliza para alinear las propuestas con rubricas de calidad de ablaciones.

No se documents en la model card detalles como composicion exacta del dataset, numero de tokens de entrenamiento, ni innovaciones arquitectonicas propias.

## Capacidades
- Generacion de texto en ingles con encuadre en razonamiento cientifico y diseno experimental.
- Identificacion de objetivos de ablacion: a partir del texto de un articulo, proponer componentes a ablacionar y la pregunta de investigacion que cada ablacion responde.
- Salida estructurada con marcador de cierre \`</Result>\` para integracion con pipelines de evaluacion.
- Conversacional (tag \`conversational\` en la metadata de Hub).
- Compatible con Text Generation Inference (TGI) y endpoints compatibles OpenAI (tags \`text-generation-inference\`, \`endpoints_compatible\`).
- Soporte multilingue: no (solo ingles declarado).
- Vision, audio, tool calling o capacidades de agente: no disponibles en la informacion proporcionada.

## Casos de uso
- Revision sistematica de articulos de ML: ingestion de papers y generacion de hipotesis de ablacion para validar componentes clave de cada propuesta; el modelo ofrece Target Module y Research Question listos para el equipo de investigacion.
- Diseno de experimentos en laboratorio: a partir de una seccion Methods sin experimentos ablativos, el modelo sugiere que modulos quitar o sustituir y que variable independiente mide cada intervencion.
- Benchmarking de modelos cientificos: uso como baseline en tareas de razonamiento experimental (Ablation-Eval), mediante el script de evaluacion provisto en el repositorio codigo del autor.
- Asistente de revision por pares: apoyo a revisores que necesitan comprobar si un articulo demuestra claim por ablation, generando preguntas criticas priorizadas.
- Curricula y formacion investigadora: generacion de ejercicios donde el alumnado debe defender o refutar las propuestas de ablacion producidas por el modelo.
- Integracion en TGI/endpoints OpenAI: despliegue como servicio para que equipos internos consulten proposals de ablacion desde herramientas de gestion de experimentos (MLflow, Weights & Biases).
- Deteccion de claims sin soporte experimental: el modelo identifica componentes mencionados en texto sin experimentos controlados que los respalden, utiles en pipelines de revision automatizada.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que la evaluacion se reproduce con Ablation-Eval (`eval/ablationbench_200.jsonl`) y el repositorio codigo del autor (scoring con un juez OpenAI-compatible), pero no reporta valores concretos en la ficha consultada.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: ~16-17 GB de pesos (8,19B parametros x 2 bytes) mas overhead de KV cache y activaciones; el comando de referencia usa `--device-map auto` y `--dtype bf16`.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB) para inferencia holgada; una RTX 4090 de 24 GB puede alojar los pesos en bf16 si el contexto no es muy largo.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 4090/3090) en bf16 con contexto moderado; en cuantizacion 8-bit o 4-bit entraria en GPUs de 16 GB y 12 GB respectivamente, aunque el autor no publica checkpoints cuantizados.
- Despliegue: transformers (local), TGI, endpoints compatibles OpenAI; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni Splash. El script de referencia es `run_inference_local.py` del repo del autor.
- Latencia y throughput: no disponible. La referencia de inferencia usa `--max-new-tokens 5120`, `--temperature 0.0` y parada por `</Result>`, lo que sugiere generaciones largas por muestra.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABForge-Qwen3-8B-Task1 (este) | 8,19B | no disponible | Ablation objective identification (post-entrenamiento SFT+GRPO) | Apache-2.0 | Hugging Face (81 descargas) |
| ABForge-Qwen3-8B-Task1-SFT | no disponible | no disponible | Variante solo SFT del mismo pipeline | Apache-2.0 (heredada) | Hugging Face |
| ABForge-Qwen3-8B-Task1-RL | no disponible | no disponible | Variante RL del mismo pipeline | Apache-2.0 (heredada) | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible en esta ficha | Modelo generalista multilingue | Apache-2.0 (heredada) | Hugging Face |

No se dispone de benchmarks comparativos publicados ni de otros modelos de la misma categoria (razonamiento experimental automatizado) en la informacion proporcionada.

## Limitaciones y advertencias
- Idioma: el modelo solo declara soporte de ingles; no debe esperarse calidad en castellano sin nuevo fine-tuning.
- Riesgo de alucinacion: al proponer ablaciones sobre papers, puede citar componentes inexistentes o formular preguntas de investigacion no alineadas con el texto; se recomienda supervision humana en produccion.
- Especializacion estrecha: fuera de la tarea de identificacion de objetivos de ablacion no se ha evaluado el rendimiento ni se garantiza que se preserve el comportamiento generalista del modelo base Qwen3-8B.
- Dominio: los datos de entrenamiento provienen de articulos cientificos; puede no generalizar a informes tecnicos internos o documentacion no academica.
- Sesgos: no se documentan analisis de sesgo ni filtrado de datos especifico en la model card.
- Contexto: la longitud maxima de contexto efectiva no esta especificada; generaciones largas (hasta 5120 tokens de salida en la referencia) pueden consumir memoria relevante.
- Licencia: Apache-2.0 permite uso comercial, pero los datos subyacentes derivan de papers bajo sus licencias originales; verificar terminos al redistribuir derivados.
- Estado de mantenimiento: modelo con 81 descargas y 0 likes; creado en junio de 2026 y actualizado el 2 de enero de 2027; implica validacion comunitaria minima.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-Task1
- Paper: https://huggingface.co/papers/2612.49973
- arXiv: https://arxiv.org/abs/2612.49973
- Dataset: https://huggingface.co/datasets/SlowGuess/abforge-data
- Codigo: https://github.com/SlowGuess/Abforge
- Variante SFT: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-Task1-SFT
- Variante RL: https://huggingface.co/SlowGuess/ABForge-Qwen3-8B-Task1-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
