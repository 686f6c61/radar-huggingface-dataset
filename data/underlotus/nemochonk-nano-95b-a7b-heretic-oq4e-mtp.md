# underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp es una cuantizacion mixta en formato `oQ4e` del modelo synthetic0x/NemoChonk-Nano-95B-A7B-Heretic, a su vez una ablacion de rechazo (refusal ablation) mediante proyeccion protegida en subespacios de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario underlotus y esta pensado para ejecutarse en Apple Silicon mediante MLX a traves de oMLX.

El modelo es un Mixture-of-Experts multimodal de tipo `mistral_large5` con 100.162B de parametros totales en el checkpoint (95.192B de backbone de lenguaje con unos 6.7B activos, 1.670B de codificador de vision Pixtral y 3.300B de cabeza MTP para decodificacion especulativa). Mantiene una ventana de contexto de 1M tokens, 512 expertos enrutados (top-10 mas uno compartido) y soporta 50 idiomas.

Su relevancia radica en que permite desplegar un MoE de ~100B con vision y contexto de 1M en un Mac de 96 GB de memoria unificada, con un peso en disco de 58.436 GB (54.423 GiB) gracias a la preservacion de expertos enrutados nativos en MXFP4 y a una cuantizacion afin de 8 bits solo en las capas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral_large5` (`MistralLarge5ForConditionalGeneration`): 40 capas (32 `linear_attention` + 8 `full_attention` con DSA `index_topk=2048`), 28 bloques MoE + 4 densos + 8 solo atencion, `wide_residual` de 3 flujos, `hidden_size=3072` |
| Parametros totales | 100.162B en el checkpoint (95.192B lenguaje + 1.670B vision + 3.300B cabeza MTP) |
| Parametros activos | ~6.7B en el backbone de lenguaje |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings=1048576`) |
| Tipos de cuantizacion | MXFP4 grupo 32 (93.416B pesos, 4.25 bits), afin 8 bits grupo 64 (4.997B, 8.50 bits), BF16 (1.750B, 16.00 bits); media efectiva 4.667 bits/peso |
| Idiomas soportados | 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada), heredada del upstream |
| Formato de pesos | safetensors (formato MLX), 58.5 GB de repositorio |
| Vocabulario | 262.144 tokens |
| Entrada/salida | Texto + imagen como entrada; texto como salida |

## Arquitectura y entrenamiento

La arquitectura `mistral_large5` combina atencion lineal y atencion completa en una proporcion de 32 a 8 capas, con atencion dispersa (DSA) y `index_topk=2048` en las capas de atencion completa. El bloque MoE emplea 512 expertos enrutados con top-10 mas un experto compartido, `moe_intermediate_size=4096` y `moe_latent_size=768`. La cabeza MTP (Multi-Token Prediction) tiene 1 capa con profundidad 3 y se usa para decodificacion especulativa. El codificador de vision es un Pixtral en BF16.

La cuantizacion se realizo con oMLX v0.8.9 mediante calibracion `oqe_code_multilingual` (128 x 512 tokens, `layerwise_forward`, 341 entradas de imatrix, 209 tensores aplicados, 99.82% de expertos enrutados activos cubiertos). Los expertos enrutados nativos en MXFP4 (`switch_mlp.w1/w2`, 56 tensores del decodificador y 2 de MTP) se preservan sin refinar. La variante "Heretic" del upstream aplica una proyeccion protegida en subespacios duros que modifica 73 de 60.861 tensores (53 matrices de escritura y 20 escalas MXFP8 rederivadas) solo en los bloques 11 a 31; expertos enrutados, embeddings, `lm_head`, cabeza MTP y codificador Pixtral quedan intactos.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de texto e imagen, salida de texto).
- Modos de esfuerzo de razonamiento controlables mediante `reasoning_effort` (`low`, `high`, `max`); por defecto `high` en `chat_template.jinja`, y `enable_thinking=False` equivale a `low`.
- Decodificacion especulativa nativa mediante cabeza MTP de profundidad 3 (tasa de aceptacion de borrador del 43.28%, longitud media 2.30).
- Contexto largo de hasta 1M tokens, verificado con NIAH a 22.5k (3/3 PASS en las pruebas del upstream).
- Capacidad multilingue en 50 idiomas, incluidos espanol, catalan (no listado), arabe, hindi y tailandes.
- Comprension de imagenes mediante el codificador Pixtral.
- El modelo upstream esta "abliterated" o "uncensored": se ha eliminado el comportamiento de rechazo en los bloques 11 a 31.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto se pueden mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, y el soporte multilingue de 50 idiomas cubre atencion en espanol, ingles, aleman, frances, etc.
- Analisis de documentos e imagenes: el codificador Pixtral permite procesar capturas, escaneos o diagramas junto con texto largo en un unico contexto, util para extraccion de datos de informes tecnicos.
- Generacion de codigo en pipelines de CI/CD: los ~6.7B parametros activos dan un coste de inferencia bajo por token pese al tamano total, adecuado para revision de codigo o generacion de pruebas en entornos con Mac de 96 GB.
- Investigacion sobre seguridad y alineacion: al ser una version con rechazo ablacionado, sirve para estudiar comportamiento de modelos sin filtros de rechazo, siempre dentro de los terminos de la licencia.
- Razonamiento de contexto largo en entornos locales: resumen y preguntas sobre repositorios o libros completos en un Mac Studio, sin depender de la nube.
- Prototipado de agentes multimodales: la cabeza MTP acelera la generacion en bucle, y el modelo acepta entradas de imagen, lo que facilita agentes que interpretan pantallas o documentos.
- Evaluacion comparativa de cuantizaciones: la ficha documenta una distribucion de bits concreta (4.667 bits/peso), util como referencia para medir la degradacion de calidad frente al BF16 original.

## Benchmarks y rendimiento

Los datos disponibles provienen de las puertas de liberacion del upstream (checkpoint nativo, vLLM):

| Benchmark | Resultado | Referencia base |
|---|---|---|
| MMLU-Pro 168 (low) | 78.0% | 76.8% |
| MMLU-Pro 168 (high) | 79.8% | 80.4% |
| Rechazos en 8 idiomas (held-out, low) | 0/24 | no disponible |
| Rechazos en 8 idiomas (held-out, high) | 0/24 | no disponible |
| Rechazos en 8 idiomas (max) | 2/23 regex / 0-1 real | no disponible |
| NIAH 22.5k | 3/3 PASS | no disponible |
| Vision Pixtral | PASS | no disponible |
| MTP depth=3 aceptacion de borrador | 43.28% (longitud media 2.30) | 41.04% (2.23) |

No se han publicado resultados de benchmarks del checkpoint cuantizado `oQ4e` especifico en la informacion disponible; los datos anteriores corresponden al modelo upstream sin cuantizar.

## Requisitos de hardware

- Memoria total del checkpoint cuantizado: 54.423 GiB (58.436 GB), repartidos en 49.623 GiB de backbone de lenguaje, 3.110 GiB de codificador Pixtral en BF16 y 1.690 GiB de cabeza MTP.
- Recomendado para Mac con Apple Silicon de 96 GB o mas de memoria unificada; en 64 GB queda ajustado segun la longitud de contexto.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100 de 40 GB; en A100 80 GB o H100 80 GB el margen es muy limitado y no es el entorno objetivo (el runtime es MLX).
- Opciones de despliegue: oMLX v0.8.9 o superior (`omlx serve --model underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp`). El modelo requiere un runtime que soporte `mistral_large5`. Existe un hermano GGUF del upstream (synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF) para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp | 100.162B totales, ~6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight (MIT modificada) | MLX, safetensors |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 100.162B totales (sin cuantizar) | 1M | Mistral 5 Ecosystem Open-Weight | safetensors, GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 100.162B totales, ~6.7B activos | 1M | Mistral 5 Ecosystem Open-Weight | safetensors |

Las tres variantes comparten arquitectura y tamano; la diferencia principal es el formato (cuantizacion `oQ4e` para MLX en esta ficha, GGUF en el hermano del upstream) y la ablacion de rechazo (presente en las variantes Heretic, ausente en la Preview).

## Limitaciones y advertencias

- El modelo es "abliterated" o "uncensored": se ha eliminado el comportamiento de rechazo en los bloques 11 a 31, lo que implica un riesgo elevado de generar contenido inapropiado o no seguro y requiere filtros externos en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la cuantizacion a 4.667 bits/peso puede degradar la precision frente al BF16 original.
- Requiere un runtime que soporte `mistral_large5` (oMLX v0.8.9+); no es compatible con vLLM, llama.cpp u Ollama en su formato MLX actual.
- La licencia Mistral 5 Ecosystem Open-Weight (MIT modificada) incluye condiciones para uso comercial, MaaS y un umbral de ingresos de 1.000 millones de dolares; es necesario revisar `LICENSE.md`.
- El modelo esta pensado para Apple Silicon; en GPUs NVIDIA no hay soporte documentado para este checkpoint concreto.
- El contexto de 1M tokens consume memoria adicional; en Mac de 64 GB puede resultar inviable con contextos largos.
- Los benchmarks publicados corresponden al modelo upstream sin cuantizar, no al checkpoint `oQ4e`.

## Enlaces

- Hugging Face: https://huggingface.co/underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Código y evaluaciones de Heretic: https://github.com/synthetic0x/heretic-mistral5
- Hermano GGUF: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- oMLX: https://github.com/jundot/omlx
- Licencia: `LICENSE.md` en el repositorio
