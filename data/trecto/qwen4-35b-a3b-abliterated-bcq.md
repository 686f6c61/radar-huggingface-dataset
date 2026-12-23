# Trecto/Qwen4-35B-A3B-abliterated-BCQ

## Resumen

Qwen4-35B-A3B-abliterated-BCQ es una cuantizacion en formato BCQ (`short-v3`) del modelo orcarouter/Qwen4-35B-A3B-abliterated, publicada por el usuario Trecto. El modelo base es un MoE de Qwen4 con 35B parametros totales y 3B activos por token, en una variante "abliterated" (sin censura, con rechazos reducidos). Esta version cuantizada esta optimizada para ejecutarse en una GPU AMD BC-250 de 16 GB mediante el runtime PreonStar (`p36`), con 12,23 GiB de pesos residentes en VRAM.

Es relevante porque demuestra un flujo completo de cuantizacion agresiva (2,670 bits por peso en los expertos enrutados) sobre un MoE de gran tamano, con atencion dispersa QSA que permite contexto de hasta 192K tokens en 16 GB, y decodificacion especulativa con Multi-Token Prediction (MTP) que alcanza 107,8 t/s en rafagas de 48 tokens en frio. El formato BCQ no es GGUF y solo funciona en PreonStar, lo que limita su portabilidad pero habilita inferencia de un modelo de 35B en hardware de gama baja.

La licencia es Apache 2.0. Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion dispersa QSA, GatedDeltaNet (linear attention), hyper-connections, indexer y PLE n-gram |
| Parametros totales | 35B (32,21B en expertos enrutados: 40 capas x 256 expertos) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | Hasta 192K tokens en BC-250 de 16 GB (QSA); ejemplo de arranque con `-c 65536` |
| Tipos de cuantizacion | BCQ `short-v3`: expertos enrutados a 2,670 bpw promedio (codecs `pv2` 2,125 bpw, `pv25` 2,625 bpw, `nf4b` 4,125 bpw); trunk en `q8r` (8,125 bpw) y `q6r` (6,125 bpw); capas normales en f16/f32/bf16; tabla PLE en Q4 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (`short-v3`) nativo, no GGUF; safetensors por componentes (`trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `experts/experts_00..39.safetensors`) mas `ple/ple_ngram.bin` y manifiesto `bcq.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B parametros totales y 3B activos. La arquitectura combina atencion dispersa QSA (que reduce el coste de atencion para contextos largos), capas de atencion lineal GatedDeltaNet, hyper-connections (`hc_down`/`hc_up`), un indexer para seleccion de tokens relevantes y una tabla PLE (Positional/Perplexity Lookup Embedding) de n-gramas con 160.003.584 filas almacenada en disco y mapeada en memoria del host, no cargada en VRAM. Los expertos enrutados se organizan en 40 capas x 256 expertos.

La cuantizacion BCQ aplica una receta mixta con codebooks vectoriales globales 2-D (`cb_gu`, `cb_dn`), rotaciones de signo Hadamard WHT-32 por capa y asignacion de bits ponderada por sensibilidad con Hessian (GPTQ secuencial con damping adaptativo por experto y 3 iteraciones de refinamiento de escalas). El trunk sensible (routers, proyecciones de atencion, shared expert, `lm_head`) se mantiene en `q8r`/`q6r`, y las normas y parametros auxiliares en f16/f32/bf16. El `lm_head` usa FlashHead (512 x 485 clusters de k-means esferico). Se incluye una capa opcional MTP para decodificacion especulativa. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y matemáticas (el modelo base Qwen4 incluye modo de razonamiento; la model card de esta cuantizacion no detalla etiquetas think, pero los KLD por dominio incluyen "Reasoning").
- Generacion de codigo (dominio "Code" evaluado con KLD 0,072 y top-1 93,4%).
- Vision opcional mediante `mmproj` BCQ-nativo (`q6r` 338 MiB o `q8r` 444 MiB), compatible tambien con mmproj GGUF.
- Contexto largo de hasta 192K tokens en 16 GB gracias a QSA.
- Decodificacion especulativa con Multi-Token Prediction (`--mtp-draft 5 --mtp-margin 1.0`).
- Variante abliterated con rechazos reducidos (sin capa de moderacion propia).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU AMD BC-250 de 16 GB: es el caso principal; el modelo cabe con 12,23 GiB residentes y ofrece 93-103 t/s en decodificacion plana y 135-143 t/s con MTP, lo que permite servir un MoE de 35B en hardware de bajo coste.
- Asistentes de codigo en local: el dominio de codigo muestra el mejor KLD tras razonamiento (0,072, top-1 93,4%), adecuado para autocompletado y generacion de funciones en entornos sin acceso a la nube.
- Procesamiento de documentos largos: con contexto de hasta 192K tokens en 16 GB (QSA), permite resumir o consultar contratos, informes o repositorios completos sin trocear en exceso.
- Analisis de imagenes con el modulo de vision opcional: el mmproj `q6r` (338 MiB) codifica imagenes aproximadamente 2x mas rapido que el GGUF de 586 MiB, util para extraccion de informacion de capturas o documentos escaneados.
- Chat multilingue ingles-chino: el modelo declara soporte para en y zh, con KLD multilingue de 0,208 y top-1 79,9%, aceptable para traduccion y atencion en esos dos idiomas.
- Experimentacion en investigacion sobre cuantizacion extrema: la verificacion bit-pack (PASS en 642 tensores de trunk y 560 matrices de expertos) y las metricas KLD frente al profesor FP32 lo convierten en una referencia reproducible para estudiar el impacto de 2,670 bpw en MoE.
- Despliegue interno sin filtros para pruebas de robustez: la variante abliterated permite evaluar comportamiento del modelo sin rechazos, siempre con una capa de moderacion propia delante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion frente al modelo FP32 de referencia (`orcarouter/Qwen4-35B-A3B-abliterated`):

| Metrica | Valor |
|---|---|
| KLD eval all-32 (`ref_top64`, profesor FP32) | 0,2025 (p99 3,324, acuerdo top-1 86,9%) |
| KLD eval non-chat (`ref_top64`) | 0,1159 (acuerdo top-1 89,2%) |
| KLD / top-1 razonamiento | 0,055 / 94,3% |
| KLD / top-1 documentos | 0,065 / 90,5% |
| KLD / top-1 codigo | 0,072 / 93,4% |
| KLD / top-1 wiki | 0,191 / 86,1% |
| KLD / top-1 multilingue | 0,208 / 79,9% |
| Verificacion bit-pack (40 capas) | PASS (trunk max_abs_diff <= 4,77e-7; expertos <= 3,58e-7) |
| FlashHead (`lm_head` 512 x 485) | PASS (0 diferencias en 248.320 filas) |

Rendimiento en BC-250 segun la model card: 107,8 t/s en rafaga de 48 tokens en frio (MTP d5/m1); ~93-103 t/s en decodificacion plana; ~135-143 t/s con `--mtp-draft 5 --mtp-margin 1.0`; ~71,5 t/s a 123K tokens con QSA.

## Requisitos de hardware

- VRAM: 12,23 GiB residentes en GPU (11,978 GiB de pesos: trunk 1,485 + expertos 10,013 + lm_head 0,481 GiB). Opcionalmente 259,7 MiB adicionales para los pesos MTP.
- Memoria del host: `embed_tokens` 970,0 MiB (BF16) y `ple/ple_ngram.bin` 10,13 GiB (Q4), mapeados en memoria sin cargarse en VRAM.
- GPU objetivo: AMD BC-250 de 16 GB con Vulkan. No se indica compatibilidad con NVIDIA ni con otras GPUs en la informacion disponible.
- Cabe en GPU consumer: si, en la BC-250 de 16 GB; no hay datos para RTX 4090, A100 o H100.
- Despliegue: exclusivamente PreonStar (`p36-server --vulkan`), commit minimo `feat/bcq` P9+ o `main`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser GGUF.
- Latencia y throughput: 107,8 t/s en rafaga de 48 tokens en frio; ~93-103 t/s en decodificacion plana; ~135-143 t/s con MTP; ~71,5 t/s a 123K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-abliterated-BCQ | 35B totales / 3B activos | Hasta 192K en BC-250 | KLD all-32 0,2025; 93-103 t/s plana en BC-250 | Apache 2.0 | Hugging Face, solo runtime PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ | 35B totales / 3B activos | Hasta 192K en BC-250 | Mismo layout y codecs; ~93-103 t/s plana | No disponible en la informacion | Hugging Face, solo PreonStar |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | No disponible | Es el modelo base FP32 de referencia | No disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Referencia oficial (tabla PLE SHA256-identica) | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es una variante abliterated (sin censura) con rechazos reducidos: no debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- El formato BCQ (`short-v3`) solo funciona en PreonStar (`p36`); no hay soporte en llama.cpp, vLLM, Ollama ni TGI.
- Idiomas limitados a ingles y chino; el rendimiento multilingue es el mas bajo de los dominios evaluados (KLD 0,208, top-1 79,9%).
- La cuantizacion a 2,670 bpw en expertos introduce degradacion medible: KLD all-32 de 0,2025 y acuerdo top-1 del 86,9% frente al profesor FP32, con mayor perdida en wiki y multilingue.
- Requiere 10,13 GiB adicionales de memoria del host para la tabla PLE, ademas de los 12,23 GiB de VRAM.
- Vision opcional requiere un build de PreonStar con soporte BCQ vision o un mmproj GGUF.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser un fine-tune abliterated, los sesgos del modelo base pueden amplificarse al reducirse los mecanismos de rechazo.
- El modelo tiene 110 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de produccion.
- La model card no detalla el entrenamiento del modelo base ni resultados de benchmarks estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-abliterated-BCQ
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo relacionado (mismo layout): https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
