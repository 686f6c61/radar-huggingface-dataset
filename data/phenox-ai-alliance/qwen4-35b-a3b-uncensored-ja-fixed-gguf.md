# PhenoX-AI-Alliance/Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF es un repositorio de cuantizaciones GGUF derivado del checkpoint `soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed`, un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B). Lo publica la organizacion PhenoX-AI-Alliance, que realiza la conversion y calibracion con matriz de importancia (`imatrix.dat`) orientada a flujos de trabajo en Google Colab (A100 High-RAM y L4) y Ollama.

El modelo base es una variante "uncensored" afinada para japones, con soporte multimodal (incluye un proyector de vision BF16 opcional) y una ventana de contexto que, segun la model card, alcanza los 256.000 tokens en la cuantizacion Q8_0. Su relevancia practica radica en que permite ejecutar un MoE de 35B con capa de embeddings por capa (PLE) mapeada en RAM del sistema, de modo que las 42 capas transformer caben en una GPU de 24 GB como la L4 con contexto de 64k.

El repositorio ocupa 111,6 GB e incluye cinco artefactos: dos shards Q8_0, IQ3_S, IQ2_XXS, el proyector de vision y la matriz de calibracion. No se dispone de informacion sobre licencia, idiomas declarados ni pipeline en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con N-gram / Per-Layer Embedding (PLE) tables en RAM del sistema; 42 capas transformer |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun la nomenclatura del modelo |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | Hasta 262.144 tokens (256k) en Q8_0; 65.536 (64k) recomendado en IQ3_S sobre L4 |
| Tipos de cuantizacion | Q8_0 (dos shards), IQ3_S, IQ2_XXS; proyector de vision en BF16 |
| Idiomas soportados | Japones e ingles (matriz de calibracion EN+JA); no se declaran idiomas oficiales en el Hub |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 42 capas transformer y un total de 56.376.690.560 parametros segun los metadatos del Hub, de los cuales solo unos 3.000 millones se activan por token. Un detalle tecnico relevante es la presencia de tablas N-gram / Per-Layer Embedding (PLE) de aproximadamente 10,7 GiB que el runtime de llama.cpp mantiene mapeadas en RAM del sistema (`CPU_Mapped`), lo que permite que las 42 capas y la cache KV en `q8_0` quepan en una GPU de 24 GB sin reparto de capas.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se indica que el checkpoint base fue afinado para japones con un ajuste "uncensored" y que la cuantizacion IQ3_S e IQ2_XXS se calibro con una matriz de importancia (`imatrix.dat`) sobre datos EN+JA, con `hc_*` en BF16 y `blk.40` en Q4_K/Q8_0. El repositorio incluye un proyector de vision BF16 de aproximadamente 0,84 GiB, lo que confirma soporte multimodal en el checkpoint base.

## Capacidades

- Generacion de texto y chat conversacional en japones e ingles.
- Razonamiento y comprension de contexto largo, hasta 256k tokens en Q8_0 y 64k en IQ3_S.
- Generacion y edicion de codigo, incluyendo edicion localizada de archivos individuales.
- Comprension de repositorios completos y analisis multi-archivo (recomendado solo con Q8_0).
- Soporte multimodal de vision mediante el proyector `mmproj-...-BF16.gguf`.
- Tool calling y function calling a traves del formato ChatML de Qwen4 (`RENDERER qwen4` / `PARSER qwen4` en Ollama).
- Modo de razonamiento con separacion automatica de los campos `thinking` y `content` (etiquetas think).
- Flujos agente multi-paso, con la advertencia de que en IQ3_S el rendimiento en bucles agente largos puede degradarse.
- Comportamiento "uncensored": el afinado reduce los rechazos del modelo base, lo que afecta al filtrado de contenido.

## Casos de uso

- Asistente conversacional en japones: el modelo puede mantener dialogos multi-turno con contexto de 64k en una L4 usando IQ3_S, lo que lo hace adecuado para atencion al usuario en japones con historial extenso.
- Edicion de codigo en un solo archivo: con IQ3_S sobre 24 GB de VRAM se pueden realizar cambios localizados y revisiones de funciones concretas manteniendo coherencia en japones e ingles.
- Comprension de repositorios completos: con Q8_0 en una A100 de 80 GB y contexto de 256k, el modelo puede analizar codebases multi-archivo y responder preguntas cruzadas entre modulos.
- Agentes de codigo autonomos: el soporte de tool calling con `PARSER qwen4` y el contexto de 262k permiten integrar el modelo en bucles agente que leen archivos, ejecutan herramientas y aplican parches; la model card lo recomienda explicitamente en Q8_0.
- Procesamiento de documentos con vision: usando el proyector BF16 se pueden describir imagenes, extraer texto de capturas o interpretar diagramas dentro de un pipeline Ollama.
- Analisis de texto en japones a gran escala: la calibracion EN+JA de la matriz de importancia y el contexto largo lo hacen util para resumen y extraccion sobre documentos japoneses extensos.
- Despliegue local en portatil o estacion con GPU consumer: IQ2_XXS (20,8 GiB) permite ejecucion en GPUs de 24 GB como respaldo para tareas de chat simple, aunque no se recomienda para codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estimaciones de memoria y recomendaciones de cuantizacion (por ejemplo, Q8_0 ocupa aproximadamente 55,9 GiB en dos shards; IQ3_S aproximadamente 26,1 GiB; IQ2_XXS aproximadamente 20,8 GiB; y en L4 con IQ3_S y 64k de contexto se usan aproximadamente 16,2 GiB de VRAM).

## Requisitos de hardware

- VRAM estimada: Q8_0 alrededor de 55,9 GiB (dos shards); IQ3_S alrededor de 26,1 GiB en disco y aproximadamente 16,2 GiB de VRAM con 64k de contexto en L4; IQ2_XXS alrededor de 20,8 GiB; proyector de vision BF16 aproximadamente 0,84 GiB.
- GPU recomendadas: A100 High-RAM de 80 GB para Q8_0 y contexto de 256k; L4 de 24 GB para IQ3_S con 64k de contexto; L4 o GPU de 24 GB como respaldo para IQ2_XXS.
- Cabe en GPU consumer: si, en GPUs de 24 GB (RTX 3090, RTX 4090) usando IQ3_S o IQ2_XXS, siempre que el host disponga de RAM suficiente para las tablas PLE (del orden de 52 GB en el caso de Colab L4).
- Opciones de despliegue: Ollama (v0.40+ recomendado, con `RENDERER qwen4` y `PARSER qwen4`), llama.cpp / `llama-server` con `--chat-template chatml` o el `chat_template.jinja` de `tokenizer-compat/`, y `llama-gguf-split --merge` para unir los shards Q8_0.
- Ajustes recomendados: `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`, `num_ctx 65536` en L4 y `num_ctx 262144` en A100; temperatura 0,7, top_p 0,80, top_k 20, repeat_penalty 1,05.
- Latencia y throughput: no disponibles. La model card advierte que en IQ3_S la comprension de contextos grandes puede tardar decenas de minutos en bucles agente multi-turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF | 56,4B totales / ~3B activos | Hasta 256k (Q8_0) | no disponible | GGUF en Hugging Face |
| Modelo base soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed | 56,4B totales / ~3B activos | no disponible | no disponible | Safetensors en Hugging Face |
| Qwen4-35B-A3B (familia oficial) | 35B totales / ~3B activos | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia no esta declarada en el Hub; antes de un uso comercial es necesario verificar los terminos del modelo base y del checkpoint original.
- El ajuste "uncensored" reduce los filtros de contenido del modelo base, lo que puede producir respuestas inapropiadas o no seguras en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- En IQ3_S y IQ2_XXS la cuantizacion agresiva y las tablas PLE mapeadas en CPU degradan la velocidad en contexto largo y el razonamiento multi-archivo; IQ2_XXS no se recomienda para codigo ni analisis de repositorios.
- Los GGUF no incluyen `tokenizer.chat_template` en la cabecera; sin configurar `RENDERER qwen4`/`PARSER qwen4` o los stop tokens, Ollama puede entrar en generacion infinita o producir formato roto.
- Los idiomas oficialmente soportados no estan declarados; la calibracion sugiere japones e ingles, pero no hay evaluacion multilingue publicada.
- El despliegue en L4 requiere RAM del sistema suficiente (del orden de 52 GB) para las tablas PLE; sin ella, el modelo no cargara completamente.
- El repositorio ocupa 111,6 GB, lo que exige planificar el almacenamiento antes de la descarga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/PhenoX-AI-Alliance/Qwen4-35B-A3B-Uncensored-ja-fixed-GGUF
- Modelo base: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- GitHub de PhenoX-AI-Alliance: https://github.com/PhenoX-AI-Alliance
- GitHub Sponsors: https://github.com/sponsors/PhenoX-AI-Alliance
