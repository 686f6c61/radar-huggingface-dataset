# verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF

## Resumen

Qwen4-35B-A3B-REAP-20B-12GB-GGUF es una cuantizacion GGUF de un modelo Qwen4-35B-A3B podado mediante la tecnica REAP (Layerwise Cerebras REAP, arXiv:2510.13999) por el autor verycoololiver. El modelo parte de `gr0010/Qwen4-35B-A3B-TableFree`, una variante de `Qwen/Qwen4-35B-A3B` a la que se le elimino la tabla n-gram PLE de capa 2 de 41 GB, y aplica poda de expertos enrutados de 256 a 128 en las 40 capas MoE, resultando en aproximadamente 20.2B parametros totales con 3B activos.

El objetivo principal es hacer viable la inferencia en GPU de 12 GB de VRAM y Macs de 16 GB de RAM con calidad 4-bit real, algo imposible con el modelo original (Q4_K_M ~33 GB) o incluso con el TableFree sin podar (20.56 GiB). El archivo principal `Q4_K_M` pesa 11.10 GiB e `IQ4_XS` pesa 9.88 GiB, ambos en un unico archivo sin sidecar Engram, con vision (`mmproj`) y MTP intactos.

La relevancia actual radica en que permite ejecutar un modelo MoE de ~20B en hardware de consumo con cuantizacion calibrada por imatrix, manteniendo un 90% de exactitud en GSM8K y hasta un 85% de pass@1 en HumanEval con IQ4_XS, a costa de un aumento significativo en perplejidad de WikiText-2 (de 7.72 a ~13.8-14.1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con poda REAP de expertos enrutados (256 a 128 en 40 capas MoE) |
| Parametros totales | 19.355.674.496 (~20.2B) |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible en la informacion proporcionada (el comando de ejemplo usa `-c 32768`) |
| Tipos de cuantizacion | IQ4_XS (9.88 GiB), Q4_K_M (11.10 GiB), Q5_K_M (12.91 GiB), Q6_K (14.84 GiB), Q8_0 (19.20 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file, sin sidecar Engram) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE con 40 capas MoE y 256 expertos enrutados por capa. Sobre la variante `TableFree` (que elimina la tabla PLE n-gram de capa 2 de 41 GB), el autor aplica poda REAP con `weighted_ean_sum` segun el paper arXiv:2510.13999, reduciendo los expertos enrutados de 256 a 128 en todas las capas MoE. El conjunto de calibracion fue de 128 muestras balanceadas de Qwen4-chat (Coding + Math/Reasoning + General, 65.536 tokens), y los 128 expertos conservados retienen el 89.0% de la masa de activacion ponderada por router y el 82.6% de todos los enrutamientos, sin expertos de pico raro (minimo de enrutamientos = 278).

Las cuantizaciones GGUF se generaron desde `Q8_0` con `llama.cpp` (commit upstream `10c75011184e`) y calibracion imatrix (`imatrix.gguf`, 191.1 MiB, train-split WikiText-2). El modelo conserva la capacidad de vision mediante un proyector `mmproj` BF16 (0.84 GiB) y mantiene MTP (multi-token prediction). No se dispone de informacion sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico (GSM8K 90% exact-match con Q4_K_M e IQ4_XS).
- Generacion de codigo Python (HumanEval execution pass@1 de 70% con Q4_K_M y 85% con IQ4_XS).
- Capacidad de vision (image-text-to-text) mediante el proyector `mmproj` BF16 opcional.
- Soporte de modo de razonamiento con etiquetas think (reasoning_effort configurable; el autor evalua con `reasoning_effort=low`).
- MTP (multi-token prediction) intacto.
- Compatibilidad con LoRAs de agente de codigo (`Qwen4-35B-A3B-Agent-LoRA-GGUF`) y de correccion multilingue (`LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada, aunque el tag `conversational` y la compatibilidad con LoRAs de agente sugieren soporte; no se confirma en la model card.

## Casos de uso

- Asistencia de codigo en portatiles con GPU de 12 GB: el archivo IQ4_XS (9.88 GiB) permite cargar el modelo completo con `-ngl 99` en una RTX 3060 12 GB o similar, ofreciendo un 85% de pass@1 en HumanEval en pruebas deterministas, adecuado para autocompletado y generacion de funciones Python en local.
- Razonamiento matematico en entornos sin conexion: con un 90% de exactitud en GSM8K (18/20 problemas), el modelo es util para resolver problemas aritmeticos de varios pasos en portatiles Mac de 16 GB de RAM usando Ollama (`ollama run hf.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF:Q4_K_M`).
- Chat multimodal en hardware de consumo: cargando el `mmproj` BF16 (0.84 GiB) junto con el GGUF, el modelo procesa imagenes y texto para tareas de descripcion, VQA o extraccion de informacion de capturas, viable en 12 GB de VRAM con contexto moderado.
- Agentes de codigo con LoRA dedicada: el modelo es compatible con `verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF` (`--lora qwen4-35b-a3b-opencode-xhigh-f16.gguf`), lo que permite desplegar agentes de edicion de codigo en pipelines locales sin depender de APIs externas.
- Sustitucion de modelos densos de 7B-8B en tareas de razonamiento: al tener 3B parametros activos, la velocidad de decodificacion es comparable a un modelo denso de ~3B, pero con capacidad de razonamiento de un MoE de 20B, util para clasificacion, resumen y generacion de texto en produccion con latencia contenida.
- Evaluacion e investigacion de tecnicas de poda: el repositorio incluye `eval_results.json`, `imatrix.gguf` y los logs completos de GSM8K/HumanEval/PPL antes y despues, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de REAP sobre modelos MoE.
- Despliegue en Macs de 16 GB con Apple Silicon: la variante IQ4_XS (9.88 GiB) deja margen para el KV cache en contexto largo, permitiendo usar el modelo como asistente local en aplicaciones de escritorio via llama.cpp.

## Benchmarks y rendimiento

Evaluacion determinista (`temperature=0`, `reasoning_effort=low`, `max_tokens=1536`, llama.cpp, mismos subconjuntos de test):

| Metrica | TableFree 256E Q4_K_XL (20.56 GiB) | REAP 128E Q4_K_M (11.10 GiB) | REAP 128E IQ4_XS (9.88 GiB) |
|---|---:|---:|---:|
| Tamano GGUF single-file | 20.56 GiB | 11.10 GiB (-46%) | 9.88 GiB (-52%) |
| GSM8K test exact-match (20 problemas) | 95.0% (19/20) | 90.0% (18/20) | 90.0% (18/20) |
| HumanEval execution pass@1 (20 problemas) | 65.0% (13/20) | 70.0% (14/20) | 85.0% (17/20) |
| Tasa de cierre limpio de etiquetas think / Stop Rate | 100% / 95-100% | 100% / 85-90% | 100% / 95-100% |
| Perplejidad WikiText-2 (10 chunks) | 7.7198 | 13.7872 | 14.0595 |
| Velocidad de decodificacion CPU (4 vCPU Xeon) | 4.4 tok/s | 4.9 tok/s | 4.2 tok/s |

Nota del autor: la poda del 50% de expertos sobre TableFree intercambia perplejidad de trivia de Wikipedia (7.72 a 13.79) por mantener razonamiento (90% GSM8K) y codigo Python (70-85% HumanEval) con aproximadamente la mitad del tamano.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 9.88 GiB (IQ4_XS), 11.10 GiB (Q4_K_M), 12.91 GiB (Q5_K_M), 14.84 GiB (Q6_K), 19.20 GiB (Q8_0).
- GPU recomendadas: RTX 3060 12 GB o superior (RTX 4070, RTX 4080) para IQ4_XS y Q4_K_M; RTX 4060 Ti 16 GB, RTX 4080 16 GB o RTX 4090 24 GB para Q5_K_M y Q6_K; 24-32 GB (RTX 3090, RTX 4090, A100) para Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB con IQ4_XS o Q4_K_M (con margen limitado para KV cache), y en 16 GB con Q5_K_M.
- Macs Apple Silicon: 16 GB de RAM con IQ4_XS o Q4_K_M; 24 GB con Q5_K_M/Q6_K/Q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... -ngl 99 -c 32768 --jinja`), LM Studio (tag `lmstudio`). Compatible con `--mmproj` para vision y `--lora` para adaptadores.
- Latencia y throughput: en CPU (4 vCPU Xeon) el autor mide 4.9 tok/s con Q4_K_M, 4.2 tok/s con IQ4_XS y 4.4 tok/s con el baseline Q4_K_XL. No se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Tamano Q4 |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP-20B (Q4_K_M) | ~20.2B totales / 3B activos | No disponible (ejemplo usa 32768) | 90.0% | 70.0% | Apache-2.0 | 11.10 GiB |
| Qwen4-35B-A3B-REAP-20B (IQ4_XS) | ~20.2B totales / 3B activos | No disponible | 90.0% | 85.0% | Apache-2.0 | 9.88 GiB |
| Qwen4-35B-A3B TableFree (sin podar, Q4_K_XL) | ~35B totales / 3B activos | No disponible | 95.0% | 65.0% | Apache-2.0 | 20.56 GiB |
| Qwen4-35B-A3B original (Q4_K_M) | ~35B totales / 3B activos | No disponible | No disponible | No disponible | Apache-2.0 | ~33 GB + sidecar 10-38 GB |

No hay datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada. La comparativa se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- La poda REAP del 50% de expertos degrada notablemente la perplejidad en WikiText-2 (de 7.72 a ~13.8-14.1), lo que indica perdida de calidad en conocimiento factual de cola larga y trivia.
- El modelo esta entrenado y orientado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior. Existe una LoRA de correccion multilingue externa (`LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) que sugiere problemas conocidos de multilingue.
- La evaluacion se realizo con subconjuntos pequenos (20 problemas de GSM8K y 20 de HumanEval), por lo que los porcentajes tienen alta varianza y no deben extrapolarse a rendimiento general.
- La tasa de cierre limpio de etiquetas think baja al 85-90% en Q4_K_M (frente al 95-100% del baseline y de IQ4_XS), lo que puede provocar respuestas truncadas o mal formadas en produccion con Q4_K_M.
- El modelo hereda los sesgos y riesgos de alucinacion del modelo base Qwen4-35B-A3B; no se documentan mitigaciones especificas.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo base y el TableFree deben verificarse individualmente; la model card no detalla restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados reportados por el autor.
- La longitud de contexto no se especifica en la model card; el ejemplo de llama.cpp usa 32768 tokens, pero no se confirma como maximo oficial.
- El tag `mtp` sugiere soporte de multi-token prediction, pero no se documenta si esta activo por defecto en los GGUF o requiere configuracion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base TableFree: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- Paper REAP: https://arxiv.org/abs/2510.13999
- LoRA de agente de codigo: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Sitio del autor: https://obstudio.org
