# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB

## Resumen

Mistral-5-Nano-LookAtMyQuant-24GB es una cuantizacion agresiva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario shinmegamiboson bajo el ecosistema de licencias open weight de Mistral. El objetivo es comprimir un modelo Mixture-of-Experts (MoE) de 95B parametros totales y 7B activos hasta un peso de 25,68 GB en disco (24,03 GB residentes con la preseta `all`), de modo que pueda ejecutarse en una unica GPU de 24 GiB o en un Apple Silicon con memoria unificada.

La cuantizacion combina varias tecnicas: cuantizacion Row Trellis por experto (con un minimo de 1,75 bits por peso), cuantizacion Lloyd-Max de 6 bits para las capas de atencion y el output head, cuantizacion afin de 4 bits en grupos de 64 para expertos compartidos y capas feed-forward densas, y BF16 para routers, embeddings, proyecciones latentes y normalizacion. El runtime `lookatmyquant` (lamq) permite hacer streaming de expertos desde disco u host memory, con presets de 24, 16 y 12 GB.

La relevancia de esta ficha radica en que demuestra que un MoE de 95B puede caber en hardware consumer de 24 GB con una perdida de precision moderada (76,25% de acierto frente al 77,50% del modelo original en una bateria de 240 intentos de razonamiento y codigo). No obstante, se trata de una cuantizacion experimental de un modelo base en estado preview, con licencia restrictiva y sin datos publicados sobre idiomas o arquitectura detallada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, segun los datos de la model card (28 capas, 512 expertos por capa, atencion lineal y atencion dispersa) |
| Parametros totales | 95B (segun el nombre del modelo base) |
| Parametros activos | 7B (segun el nombre del modelo base) |
| Longitud de contexto | Al menos 131.072 tokens (probado en tareas de retrieval con 32.768, 65.536 y 131.072 tokens) |
| Tipos de cuantizacion | Row Trellis por experto (1,75 a 2,5 bits por peso), Lloyd-Max de 6 bits, afin de 4 bits en grupos de 64, BF16 para routers/embeddings/normalizacion, FP32 para biases y escalas de router |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Pesos propios del runtime `lookatmyquant` (lamq), no safetensors ni GGUF; tamano del repo 25,7 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 95B parametros totales y 7B activos, distribuidos en 28 capas con 512 expertos enrutados por capa (14.336 expertos en total, segun la model card). La arquitectura combina atencion lineal, atencion dispersa y capas feed-forward densas con expertos compartidos, lo que es coherente con las familias recientes de Mistral orientadas a contextos largos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion. Los 14.336 expertos enrutados ocupan 20,80 GB y reciben precision individual mediante Row Trellis: 12.001 expertos a 1,75 bits por peso, 855 a 2,0 bits, 563 a 2,25 bits y 917 a 2,5 bits. Las demas capas (atencion lineal, atencion dispersa y output head) usan Lloyd-Max de 6 bits y suman 3,23 GB. Los expertos compartidos y las capas feed-forward densas usan cuantizacion afin nativa de 4 bits en grupos de 64. Los routers, embeddings, proyecciones latentes y pesos de normalizacion se mantienen en BF16, y los biases y escalas de router en FP32. Ademas, el runtime lee filas individuales de la tabla de embeddings (1,61 GB) desde disco, lo que reduce el peso residente a 24,03 GB con `--preset all`.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, evaluado en AIME 2025 y GPQA Diamond.
- Generacion de codigo, evaluado en LiveCodeBench v6.
- Recuperacion en contexto largo: 100% de acierto en 24 tareas de retrieval con ventanas de 32.768, 65.536 y 131.072 tokens.
- Razonamiento matematico basico y avanzado (preguntas de AIME 2025).
- Capacidades de vision opcionales mediante un encoder Pixtral separado (`Mistral-5-Nano-LookAtMyQuant-vision`), con evaluacion en ChartQA y DocVQA.
- Decodificacion especulativa opcional mediante un modelo drafter (`Mistral-5-Nano-LookAtMyQuant-mtp`).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con streaming.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPU de 24 GB: el modelo cabe completo en una RTX 4090 o similar con todos los expertos en memoria (22,67 GiB de pico medido en H100), lo que permite ejecutar un MoE de 95B en hardware consumer sin offloading.
- Servidor de chat compatible con OpenAI en estaciones de trabajo: mediante `lamq serve` se expone un endpoint `/v1/chat/completions` con streaming, adecuado para integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI.
- Razonamiento y resolucion de problemas matematicos en local: con un 85,0% de acierto en AIME 2025 y 83,8% en GPQA Diamond, es util para asistencia en problemas de competicion y preguntas cientificas de nivel avanzado.
- Generacion de codigo asistida en entornos con GPU unica: el 65,0% en LiveCodeBench v6 y el 96,7% de acierto en los intentos completados por ambos modelos lo hacen viable para autocompletado y revision de codigo en local.
- Procesamiento de documentos largos y recuperacion de informacion: el 100% de acierto en tareas de retrieval con ventanas de hasta 131.072 tokens permite resumir contratos, informes o expedientes extensos sin fragmentacion.
- Analisis de graficos y documentos escaneados: con el encoder Pixtral opcional, obtiene 30-31 respuestas correctas sobre 50 preguntas de ChartQA y DocVQA, suficiente para extraccion de datos de figuras y formularios.
- Despliegue en Apple Silicon con streaming de expertos: en un M5 Max de 128 GB alcanza 46,15 tokens/s con una cache de 12,5 GB y 16,21 GB de memoria pico, lo que permite usar el modelo en portatiles de gama alta.
- Evaluacion comparativa de tecnicas de cuantizacion: la model card publica resultados frente al modelo original y a presets de 32 y 38 GB, lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion extrema en MoE.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Cada modelo resolvio los mismos 120 problemas de razonamiento y codigo con dos semillas aleatorias y esfuerzo maximo de razonamiento (240 intentos por modelo); los intentos que alcanzaron el limite de 32.768 tokens sin terminar se contaron como fallos.

| Test | Intentos | 24 GB correctos | 24 GB accuracy | 32 GB correctos | 38 GB correctos | Original correctos |
|---|---:|---:|---:|---:|---:|---:|
| Razonamiento y codigo | 240 | 183 | 76,25% | 195 | 193 | 186 |
| AIME 2025 | 60 | 51 | 85,0% | 56 | 53 | 49 |
| GPQA Diamond | 80 | 67 | 83,8% | 74 | 72 | 70 |
| LiveCodeBench v6 | 100 | 65 | 65,0% | 65 | 68 | 67 |
| TriviaQA | 200 | 148 | 74,0% | 154 | 161 | 161 |
| Retrieval en contexto largo | 24 | 24 | 100,0% | 23 | 24 | 23 |

Precision global: 76,25% para el modelo de 24 GB, 77,50% para el original, 80,42% para el de 38 GB y 81,25% para el de 32 GB. La diferencia entre el modelo de 24 GB y el original no es estadisticamente significativa (McNemar exacto p = 0,6636). En LiveCodeBench v6, 65 de las 70 entregas completadas por el modelo de 24 GB pasaron. En los 183 intentos que ambos modelos pequenos completaron, el de 24 GB acerto 177 (96,7%) y el de 32 GB 178 (97,3%). En TriviaQA a libro cerrado, el original obtuvo 80,5% y el de 24 GB 74,0%.

Evaluacion multimodal con encoder Pixtral (25 preguntas de ChartQA y 25 de DocVQA):

| Precision del encoder Pixtral | Aciertos con el modelo de 24 GB |
|---|---:|
| BF16 | 30/50 |
| 5,5 bits por peso | 30/50 |
| 4,0 bits por peso | 30/50 |
| 2,5 bits por peso | 31/50 |

El modelo original con encoder Pixtral en BF16 obtuvo 32/50.

Velocidad de decodificacion en Apple M5 Max (128 GB): 67,41 tokens/s en la primera pasada con 24,04 GB activos en MLX, y 21,38 tokens/s en un segundo prompt, con un pico de 24,44 GB. Con streaming desde SSD y cache de 12,5 GB (`24gb_mac`), 45,73 tokens/s en frio y 46,15 tokens/s en caliente, con 16,21 GB de memoria pico y un 97,91% de aciertos de cache.

## Requisitos de hardware

- VRAM para inferencia con todos los expertos residentes: 22,67 GiB de pico medido en una H100 con CUDA, y 24,03 GB de pesos residentes con `--preset all`.
- GPU recomendadas: H100 (medicion oficial), cualquier GPU NVIDIA de 24 GB o mas (RTX 4090, RTX 3090, A5000, L4 de 24 GB), y GPUs de 32-38 GB si se quiere mayor precision mediante los presets equivalentes.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con todos los expertos en memoria; con los presets `16gb` y `12gb` se hace streaming de expertos desde host memory, reduciendo el requisito de VRAM.
- Apple Silicon: funciona en M5 Max de 128 GB con 24,04 GB activos en MLX, y con streaming desde disco y cache de 12,5 GB baja a 16,21 GB de memoria pico.
- Opciones de despliegue: runtime `lookatmyquant` (lamq) version 0.8.8 o superior, instalable desde GitHub con extra `[cuda]` para NVIDIA o sin extra para Apple Silicon; incluye `lamq generate`, `lamq chat`, `lamq serve` (servidor compatible con OpenAI) y soporte opcional de drafter (`--drafter auto`) y encoder de vision (`--vision auto`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 67,41 tokens/s en primera pasada y 21,38 tokens/s en segunda pasada en M5 Max con todos los expertos residentes; 45,73 tokens/s en frio y 46,15 tokens/s en caliente con streaming desde SSD y cache de 12,5 GB. No hay datos de throughput en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision global (bateria 240 intentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-24GB | 95B totales / 7B activos | >=131.072 tokens | 76,25% | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime lamq |
| Mistral-5-Nano-LookAtMyQuant-32GB (preset) | 95B totales / 7B activos | >=131.072 tokens | 81,25% | mistral-5-ecosystem-open-weight-license | Mismo repo, preset 32 GB |
| Mistral-5-Nano-LookAtMyQuant-38GB (preset) | 95B totales / 7B activos | >=131.072 tokens | 80,42% | mistral-5-ecosystem-open-weight-license | Mismo repo, preset 38 GB |
| Modelo original (NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos | >=131.072 tokens | 77,50% | mistral-5-ecosystem-open-weight-license | Hugging Face |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada. La comparacion interna muestra que el preset de 32 GB obtiene la mayor precision (81,25%) a costa de 8 GB adicionales de memoria, mientras que el de 24 GB sacrifica 1,25 puntos porcentuales frente al original a cambio de caber en una GPU de 24 GB.

## Limitaciones y advertencias

- La cuantizacion extrema (1,75 bits por peso en 12.001 expertos) degrada el conocimiento parametrico: en TriviaQA a libro cerrado el modelo de 24 GB baja al 74,0% frente al 80,5% del original.
- El modelo base esta etiquetado como "Preview" y fue publicado en diciembre de 2026; no hay garantia de estabilidad de la arquitectura ni de soporte a largo plazo.
- La licencia `mistral-5-ecosystem-open-weight-license` es restrictiva y no equivale a Apache 2.0 ni MIT; es obligatorio revisar el archivo LICENSE.md antes de cualquier uso comercial.
- No se documentan los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- No se documenta soporte de tool calling, function calling ni modo thinking, lo que limita su uso en pipelines de agentes.
- El formato de pesos es propietario del runtime `lookatmyquant`; no es compatible con safetensors, GGUF, vLLM, llama.cpp ni Ollama, lo que ata el despliegue a una unica herramienta mantenida por el autor.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin evidencia de uso en produccion ni de mantenimiento comunitario.
- El rendimiento en contexto largo solo se ha validado en tareas de retrieval, no en generacion creativa ni en razonamiento de multiples pasos con ventanas de 131.072 tokens.
- La evaluacion multimodal con Pixtral cuantizado se limita a 50 preguntas y muestra una caida de 1-2 aciertos frente al encoder BF16 original.
- Los intentos que agotan el limite de 32.768 tokens se cuentan como fallos, lo que penaliza al modelo en tareas de razonamiento muy largo.
- El streaming de expertos desde disco depende de la velocidad del SSD; en sistemas con almacenamiento lento el throughput puede caer por debajo de los valores reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Modelo drafter (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Encoder de vision: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Licencia: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB/blob/main/LICENSE.md
