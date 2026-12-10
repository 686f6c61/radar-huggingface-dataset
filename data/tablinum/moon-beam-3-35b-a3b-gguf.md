# tablinum/Moon-Beam-3-35B-A3B-GGUF

## Resumen

Moon-Beam 3 · 35B-A3B · GGUF es una distribucion cuantizada en formato GGUF de un modelo de lenguaje y vision de tipo mezcla de expertos (MoE), publicada por el usuario tablinum en Hugging Face. El modelo base es CTRL-35B-A3B, un checkpoint post-entrenado de Qwen4-35B-A3B, y los pesos de Moon-Beam 3 son byte a byte identicos a los GGUF de CTRL-35B-A3B de la misma cuantizacion (mismo SHA-256), solo renombrados. Por tanto, no hay entrenamiento nuevo detras de la extension de contexto: Moon-Beam 3 es una propuesta de despliegue, no un modelo reentrenado.

La propuesta central es servir ese modelo con una ventana de contexto de 10.485.760 tokens (10M) mediante una combinacion de YaRN x10 sobre la ventana nativa de 1M, una cache KV de 4 o 2 bits (TurboTerraKV) alojada en memoria del sistema y un "session ledger" de terrabeam que indexa cada turno de la conversacion y anade los pasajes relevantes al ultimo turno del usuario. El autor reporta que, en una RTX A2000 de 12 GB, el fichero IQ1_S con cache de 2 bits en RAM carga un contexto de 10M tokens en 48 segundos, usando 10.994 MiB de VRAM y unos 46 GB de RAM del sistema para la cache.

El modelo es relevante porque aborda un problema practico de ingenieria: extender el recall de conversaciones muy largas sin reentrenar, desplazando la memoria del modelo al harness de servicio. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, con soporte declarado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con vision; modelo base CTRL-35B-A3B (post-entrenado de Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); la nomenclatura comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 10.485.760 tokens (10M) mediante YaRN x10 sobre ventana nativa de 1M |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ2_M, Q4_K_XL, Q8_0 (en dos partes); cache KV TurboTerraKV de 4 o 2 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es una mezcla de expertos con unos 35B parametros totales y aproximadamente 3B activos por token, con capacidad de vision (pipeline image-text-to-text). Procede de CTRL-35B-A3B, que a su vez es un checkpoint post-entrenado de Qwen4-35B-A3B. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas en el modelo base, ya que la model card de esta distribucion no los incluye.

La innovacion tecnica de esta publicacion no esta en los pesos, que son identicos a los de CTRL-35B-A3B, sino en la capa de servicio: extension de contexto con YaRN x10 mas alla de la ventana nativa de 1M, una cache KV cuantizada a 4 o 2 bits (TurboTerraKV) mantenida en RAM del sistema, y un session ledger que indexa cada turno de la conversacion y recupera pasajes relevantes para el ultimo turno del usuario. Segun el autor, la extension de contexto no implico entrenamiento nuevo.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto de hasta 10M tokens.
- Procesamiento de imagen y texto (image-text-to-text), con soporte de vision (desactivable con la opcion `--no-vision`).
- Recall de detalles en conversaciones muy largas mediante el session ledger de terrabeam (busquedas, hechos actualizados y sumas sobre cifras mencionadas antes).
- Razonamiento de multiples pasos sobre historial cacheado.
- Soporte declarado unicamente en ingles.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se dispone de informacion sobre tool calling o function calling en la documentacion proporcionada.

## Casos de uso

- Analisis de conversaciones de negocio muy largas: con hasta 10M tokens de contexto y el session ledger, el modelo puede responder preguntas sobre hechos, cifras y actualizaciones ocurridas a lo largo de un historial extenso, como demuestra el benchmark Staircase.
- Asistencia documental sobre corpus masivos: carga de grandes volumenes de texto en la cache y consulta de detalles concretos sin reindexar el historial en cada pregunta.
- Despliegue en hardware modesto: el fichero IQ1_S con cache de 2 bits permite servir 10M tokens en una GPU de 12 GB (RTX A2000) apoyandose en unos 46 GB de RAM del sistema, util para entornos con GPUs de gama media.
- Auditoria y trazabilidad de conversaciones: el session ledger indexa cada turno, lo que facilita localizar el pasaje que respalda una respuesta en un historial largo.
- Procesamiento de imagenes con contexto extenso: al soportar image-text-to-text, puede combinarse la entrada visual con historiales de conversacion largos.
- Investigacion sobre estrategias de servicio de contexto largo: sirve como banco de pruebas reproducible para evaluar YaRN, cuantizacion de cache KV y recuperacion por ledger en comparacion con el modelo solo.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al benchmark Staircase del autor (conversacion de negocio que crece de 8K a 10M tokens, 10 tareas por paso, con Q8_0 y cache TurboTerraKV de 4 bits en cuatro GPU L40S):

| Contexto | Modelo solo | Con session ledger |
|---|---|---|
| 8M tokens | 1/10 | 10/10 |
| 10M tokens | 1/10 | 9/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun fichero: IQ1_S (21,3 GB) para GPU de 12-16 GB; IQ2_M (26,6 GB) para 24 GB; Q4_K_XL (36,2 GB) para 32 GB; Q8_0 (60,0 GB, dos partes) para 48 GB o mas.
- Medicion del autor: en una RTX A2000 de 12 GB, IQ1_S con cache de 2 bits en RAM carga un contexto de 10M tokens en 48 s, con 10.994 MiB de VRAM y unos 46 GB de RAM del sistema para la cache (mas la tabla de n-gramas).
- GPU recomendadas: RTX A2000 12 GB (medida), L40S (usadas en el benchmark Staircase); por tamano de fichero, tambien encaja en GPUs de 24, 32 y 48 GB o superiores.
- Cabe en GPU de consumo solo en el caso IQ1_S y con apoyo intensivo de RAM del sistema; no se detallan modelos concretos de consumo.
- Opciones de despliegue: formato GGUF, por lo que es compatible con el ecosistema llama.cpp; la model card menciona opciones como `--ctx` y `--no-vision` propias del harness terrabeam.
- Latencia y throughput: solo se conoce el tiempo de carga del contexto de 10M tokens (48 s en la configuracion indicada); no se publican cifras de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 3 35B-A3B GGUF | ~35B totales, ~3B activos | 10M (YaRN x10 + ledger) | Apache 2.0 | GGUF en Hugging Face |
| CTRL-35B-A3B (GGUF) | ~35B totales, ~3B activos | 1M nativo | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B | ~35B totales, ~3B activos | no disponible en la informacion | no disponible en la informacion | safetensors en Hugging Face |

Los pesos de Moon-Beam 3 son identicos a los GGUF de CTRL-35B-A3B de la misma cuantizacion; la diferencia practica es la capa de servicio (YaRN, TurboTerraKV y session ledger) y las mediciones publicadas. No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No hay entrenamiento nuevo: los pesos son byte a byte identicos a CTRL-35B-A3B; las mejoras de recall dependen del harness (ledger) y no del modelo en si.
- El recall sin ledger es muy bajo en contextos extremos (1/10 en 8M y 10M tokens en el benchmark del autor).
- Soporte declarado solo en ingles; no se documentan capacidades multilingues.
- La extension a 10M depende de YaRN x10, lo que puede degradar la calidad respecto a la ventana nativa de 1M.
- El despliegue a 10M exige grandes cantidades de RAM del sistema (unos 46 GB en la medicion) ademas de la VRAM.
- Las cifras de benchmark proceden del propio autor y de un unico escenario (Staircase); no hay validacion independiente ni benchmarks estandar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El tag de fecha de creacion (2026-12-06) y el nombre Qwen4 no permiten confirmar la version exacta del modelo base con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Descarga de GGUFs: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF/tree/main
- Paper "Memory belongs to the harness": https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- PDF del paper: https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness/resolve/main/paper/memory-belongs-to-the-harness.pdf
- Space con resultados y scripts: https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Modelo base CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUFs de CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia arXiv: https://arxiv.org/abs/2504.19874
