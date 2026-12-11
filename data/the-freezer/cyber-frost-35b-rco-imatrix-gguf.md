# The-freezer/Cyber-Frost-35B-RCO-Imatrix-GGUF

## Resumen

Cyber-Frost-35B-RCO-Imatrix-GGUF es una coleccion de cuatro cuantizaciones GGUF no uniformes del modelo Blackfrost-AI/Cyber-Frost-35B, publicado por el usuario The-freezer bajo el paraguas de "The Freezer · Friends of Frosty · Blackfrost AI Community Quantization Vault". El modelo base es una derivacion Apache-2.0 de Qwen/Qwen4-35B-A3B, modificada por Blackfrost AI para tareas de ciberseguridad (red-team y purple-team), con arquitectura MoE de 35B parametros totales y 3B activos, contexto nativo de 1M tokens y proyector multimodal de vision.

La relevancia de este repositorio es que hace accesible un modelo MoE de 35B en GPUs de consumo de 16-24 GB mediante cuantizaciones de 2.75 a 3.50 bits por peso (11.87-15.10 GB en GPU con `-ngl 99`), preservando la arquitectura completa, el contexto de 1M y la cabeza de prediccion multi-token (MTP) actualizada el 7 de diciembre de 2026. Las cuantizaciones siguen el mapa de precision por tensor RCO publicado por ISTA-DASLab, combinado con una matriz de importancia (imatrix) especifica del modelo.

El pipeline declarado es image-text-to-text y la licencia es Apache-2.0, lo que permite uso comercial. El repo ocupa 123.6 GB e incluye pesos GGUF, el proyector `mmproj` en BF16 y la tabla de embeddings n-gram de 20.5B parametros almacenada aparte en `ngram/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, derivado de Qwen4-35B-A3B) con vision projector y cabeza MTP |
| Parametros totales | 35B (20.480.458.752 segun safetensors del repo) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | IQ2_S (2.7505 bpw), Q2_K_XL (2.9999 bpw), IQ3_XXS (3.2490 bpw), IQ3_S (3.4983 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), 2 shards por build, mas `mmproj-Cyber-Frost-35B-BF16.gguf` y `ngram/` |
| Tamano del repo | 123.6 GB |
| Descargas | 1505 |
| Likes | 2 |
| Fecha de creacion | 2026-12-08 |
| Fecha de actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo Qwen4 con 35B parametros totales y 3B activos por token, contexto nativo de 1M tokens, proyector multimodal de vision y una cabeza de Multi-Token Prediction (`mtp.*` / `blk.40`) incorporada en la actualizacion de pesos del 7 de diciembre de 2026 (commit `e45bb95`). Blackfrost AI partio de Qwen/Qwen4-35B-A3B y aplico modificaciones de pesos orientadas a dominio de ciberseguridad (red-team y purple-team). No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Las cuantizaciones de este repo se construyen en tres pasos. Primero, se reproduce el mapa exacto de 911 asignaciones de cuantizacion por tensor (RCO, arXiv:2605.00649) publicado por ISTA-DASLab, con proteccion fuerte de atencion densa, expertos compartidos (`Q8_0`), hyper-connections (`Q8_0`), `token_embd.weight` (BF16, 1.02 GB en RAM) y `output.weight` (`Q5_K`/`Q6_K`), mientras las proyecciones de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) reciben asignaciones de bits no uniformes por capa segun sensibilidad. Segundo, cada tensor se cuantiza con `llama-quantize` guiado por una imatrix especifica de 515 chunks calculada sobre el modelo base con `--nextn --parse-special`, cubriendo los 652 tensores cuantizables incluidos `blk.40`. Tercero, se verifica que ninguna de las cuatro variantes, incluida IQ2_S a 2.7505 bpw, sufre colapso a 2 bits.

La tabla de embeddings n-gram de 20.5B parametros se almacena una sola vez en `ngram/` (shard `split.no=1`) y se mapea en memoria desde SSD, sin ocupar VRAM. Se verificaron el descubrimiento automatico de 2 shards (symlink `-00002-of-00002.gguf`) y el flag directo `--ple`. La cabeza MTP (`blk.40`, 0.49 GB) se cuantiza en Q4_K/BF16/F32 segun el layout de ISTA y llama.cpp la ignora por defecto salvo que se active decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con ventana nativa de 1M tokens.
- Capacidades multimodales de vision mediante el proyector `mmproj-Cyber-Frost-35B-BF16.gguf` (pipeline image-text-to-text).
- Especializacion en ciberseguridad: casos de red-team y purple-team segun la model card del autor.
- Decodificacion especulativa mediante la cabeza MTP (`blk.40`), opcional y sin coste de VRAM si no se activa.
- Modo de razonamiento (tag `reasoning` en los metadatos del repo).
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de seguridad asistido en estaciones de trabajo con GPU de 16 GB: la variante IQ2_S (11.87 GB en GPU, 12.55 GiB de VRAM medida a `-c 16384`) permite ejecutar un MoE de 35B en una RTX 4060 Ti de 16 GB o similar, con 158.7 tok/s de decodificacion, para tareas de triaje de alertas y redaccion de informes.
- Red-team controlado y generacion de hipotesis de ataque: el ajuste de dominio del modelo base esta orientado a red-team y purple-team, y el contexto de 1M permite cargar arboles completos de directorios, logs y trazas en una sola sesion.
- Analisis de documentos tecnicos y capturas de pantalla: gracias al proyector de vision puede procesar diagramas de red, capturas de consola o paneles de herramientas de seguridad junto con texto explicativo.
- Asistencia a analistas SOC en GPUs de consumo de 24 GB: la variante IQ3_S (15.10 GB en GPU) deja margen para KV cache y contexto extendido en una RTX 4090, con 157.3 tok/s de decodificacion medidos.
- Despliegue en Apple Silicon: la model card indica compatibilidad con sistemas Apple Silicon, adecuado para equipos de desarrollo sin GPU dedicada.
- Escenarios con GPUs de 8-12 GB mediante offload de expertos MoE a CPU: la arquitectura de 3B activos permite derivar expertos a RAM manteniendo velocidad aceptable, segun la model card.
- Investigacion sobre cuantizacion: el repo sirve como referencia reproducible del metodo RCO-Imatrix con mapa de 911 tensores y mediciones de perplejidad WikiText-2 publicadas.

## Benchmarks y rendimiento

Mediciones publicadas en la model card. Perplejidad sobre WikiText-2 (580 chunks, `n_ctx=512`, `batch_size=512`), baseline BF16 `7.2219 ± 0.0495` (16.00 bpw, 69.06 GB). Servidor: `llama-server -ngl 99 -c 16384`, `n_slots=4`, temperatura 1.0, top_p 0.95, top_k 20.

| Fichero | bpw medido | Pesos en GPU | Tamano de fichero | PPL WikiText-2 (delta vs BF16) | VRAM medida (`-c 16384`) | Velocidad de decodificacion |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_S | 2.7505 | 11.87 GB | 13.39 GB | 7.9374 ± 0.0547 (+0.7155 / +9.91%) | 12.55 GiB | 158.7 tok/s |
| Q2_K_XL | 2.9999 | 12.95 GB | 14.46 GB | 7.7851 ± 0.0539 (+0.5632 / +7.80%) | 13.55 GiB | 158.2 tok/s |
| IQ3_XXS | 3.2490 | 14.02 GB | 15.54 GB | 7.5879 ± 0.0520 (+0.3660 / +5.07%) | 15.64 GiB | 157.3 tok/s |
| IQ3_S | 3.4983 | 15.10 GB | no disponible | no disponible | no disponible | no disponible |

La model card indica que las cuatro variantes pasaron 911/911 gates RCO, verificacion de perplejidad, vision e inferencia hibrida. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12.55 GiB (IQ2_S), 13.55 GiB (Q2_K_XL), 15.64 GiB (IQ3_XXS) medidas con `-c 16384` y `-ngl 99`. IQ3_S no disponible.
- GPUs recomendadas: RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4080 16 GB, RTX 4090 24 GB, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con IQ2_S, Q2_K_XL e IQ3_XXS, y en 24 GB con IQ3_S y margen para contexto extendido. En GPUs de 8-12 GB es viable mediante offload de expertos MoE a CPU.
- Apple Silicon: soportado segun la model card.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-quantize`, `llama-perplexity`), con compatibilidad declarada de endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Throughput medido: 157.3-158.7 tok/s de decodificacion en configuracion de un solo GPU con `-c 16384`. Latencia no disponible.
- La tabla de embeddings n-gram (20.5B parametros) se mapea desde SSD y no consume VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|---|
| Cyber-Frost-35B-RCO-Imatrix (este repo) | 35B | 3B | 1M | GGUF 2.75-3.50 bpw | Apache-2.0 | Vision, MTP, ajuste en ciberseguridad |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | 35B | 3B | 1M | BF16 | Apache-2.0 | Maestro sin cuantizar, 69.06 GB de pesos |
| Qwen/Qwen4-35B-A3B | 35B | 3B | 1M | BF16 y otras | no disponible | Modelo base original sin ajuste de dominio |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | 3B | 1M | GGUF GSQ-RCO | no disponible | Referencia del mapa RCO de 911 tensores |

## Limitaciones y advertencias

- Las cuantizaciones de 2-3 bits introducen degradacion medible: +9.91% de perplejidad en IQ2_S y +5.07% en IQ3_XXS frente al BF16. Para tareas sensibles a precision conviene usar IQ3_S o el maestro BF16.
- El ajuste de dominio en ciberseguridad puede sesgar las respuestas hacia contenido ofensivo o tecnico especializado; requiere supervision en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base no publica evaluaciones de factualidad.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Tool calling, function calling y comportamiento agentico no documentados.
- La cabeza MTP solo aporta valor si se activa decodificacion especulativa; por defecto llama.cpp la ignora.
- El repo pesa 123.6 GB e incluye la tabla n-gram de 20.5B parametros; el despliegue requiere gestionar el shard `ngram/` y el symlink o el flag `--ple`.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- La model card advierte explicitamente de que estas builds son RCO-Imatrix y no GSQ-RCO; el refinador IQuant de ISTA-DASLab no esta publicado, lo que limita la reproducibilidad exacta del metodo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/The-freezer/Cyber-Frost-35B-RCO-Imatrix-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Issue GSQ (IQuant no publicado): https://github.com/IST-DASLab/GSQ/issues/9
