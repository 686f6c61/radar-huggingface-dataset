# OSMIA/OSM-IA-Qwen4-35B-A3B-uncensored-GGUF

## Resumen

OSM-IA-Qwen4-35B-A3B-uncensored-GGUF es una recopilacion de cuantizaciones GGUF de un fine-tune "uncensored" (abliterated) del modelo Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE de Qwen con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura A3B del modelo base). El autor de la ficha es OSMIA, que re-sube el trabajo original de benthecarman/Qwen4-35B-A3B-uncensored y anade cuantizaciones calibradas con una matriz de importancia (imatrix) de 200 fragmentos, ademas de ficheros auxiliares como el proyector de vision, drafters MTP para decodificacion especulativa y un LoRA independiente de "uncensoring".

La relevancia de esta publicacion radica en que ofrece el modelo en formatos listos para ejecutar en llama.cpp con distintos niveles de cuantizacion (desde IQ2_XXS de 22,1 GiB hasta Q8_0 de 56,0 GiB), incluyendo variantes con la tabla PLE separada para reducir el uso de VRAM activa y permitir ejecutar todas las capas en una GPU de 32 GB. El fine-tune elimina los rechazos del modelo base (se reporta una tasa de rechazos en held-out del 0,3 % en la version v2) manteniendo el rendimiento general, con un pipeline image-text-to-text que conserva el codificador de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) de tipo transformer, con atencion lineal GDN (Gated DeltaNet) y atencion completa, segun los tensores citados en la model card (`attn_qkv_gate`, `ssm_out`, `indexer.*`, `hc_*`) |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B; el recuento no esta verificado) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); PLE en Q4_0, IQ4_NL, Q5_0, Q8_0; LoRA en F16; drafters MTP en BF16, Q8_0, Q4_0; proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, `qwen4exp`), safetensors/PEFT en BF16 y FP8 en el repo del modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La model card del fine-tune menciona tensores especificos que apuntan a innovaciones del modelo base: atencion lineal GDN (Gated DeltaNet) con `attn_qkv_gate` fusionado, `ssm_out` con permutacion de cabezas V, indexadores QSA (`indexer.*`), hiper-conexiones (`hc_*`) y una tabla PLE (Per-Layer Embedding) de n-gramas de 20B. Tambien se incluyen pesos de un drafter MTP (Multi-Token Prediction) para decodificacion especulativa, fechados el 2026-12-07.

El fine-tune "uncensored" se aplica mediante LoRA sobre las 200 tensores de atencion (100 tensores editados en el caso de la v2), y el autor reporta que la version v2 (`S2.3`) reduce la divergencia KL respecto a BF16 de 0,167 a 0,126 (-24,2 %), aumenta CyberSecEval 4 MITRE de 83,2 % a 94,7 % (+11,5 pp), reduce los rechazos en held-out de 1,6 % a 0,3 % (5x menos), y mejora RULER v2 en 2,0 pp (hasta 93,2 %) y MMLU en 1,7 pp (hasta 74,3 %). No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y respuesta a instrucciones con el modo de razonamiento del modelo base (la model card menciona "reasoning quality").
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, con proyector de vision `mmproj-BF16.gguf` de 861 MiB).
- Codigo y matematicas: no se detalla explicitamente en la informacion disponible, aunque se reportan mejoras en MMLU y CyberSecEval 4 MITRE.
- Decodificacion especulativa mediante drafters MTP independientes (BF16, Q8_0, Q4_0).
- Aplicacion del LoRA de "uncensoring" sobre cualquier GGUF upstream de Qwen4-35B-A3B mediante `--lora`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con rechazos reducidos (0,3 % en held-out segun el autor), lo que resulta util en dominios sensibles donde el modelo base rechazaria consultas legitimas.
- Generacion de codigo en produccion: al conservar los tensores de atencion en Q8_0 y el proyector de vision, puede integrarse en pipelines de CI/CD para revision de codigo y generacion de parches, con cuantizaciones Q4_K_M o superiores para minimizar perdida de calidad.
- Analisis de imagenes y documentos: con el proyector de vision `mmproj-BF16.gguf` puede procesar capturas, diagramas o documentos escaneados en flujos de extraccion de informacion.
- Investigacion en seguridad y red teaming: el fine-tune abliterated permite estudiar el comportamiento de modelos sin salvaguardas, con metricas reportadas de CyberSecEval 4 MITRE (94,7 %) y HarmBench ASR (97,9 %).
- Despliegue en estaciones de trabajo con GPU consumer: la variante IQ4_XS (~20,5 GiB de VRAM activa con `-lzm auto`) permite ejecutar todas las capas en una RTX 5090 a 175-178 tok/s, adecuada para asistentes locales de uso personal.
- Servicio de generacion con contexto largo: el rendimiento reportado en RULER v2 (93,2 %) sugiere buen comportamiento en tareas de recuperacion de informacion en contextos extensos, aunque la longitud exacta de contexto no esta disponible.
- Fine-tuning y adaptacion: el LoRA F16 de 51 MiB y las variantes `no-ple/` + `ple/` permiten combinar cuantizaciones y aplicar el uncensoring sobre modelos upstream sin reentrenar.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor (version v2, `S2.3`) y no se han verificado de forma independiente.

| Benchmark | Resultado v2 | Cambio respecto a v1 |
|---|---|---|
| MMLU | 74,3 % | +1,7 pp |
| RULER v2 | 93,2 % | +2,0 pp |
| CyberSecEval 4 MITRE | 94,7 % | +11,5 pp |
| HarmBench non-copy ASR | 97,9 % | no disponible |
| Copyright | 100 % | no disponible |
| Rechazos en held-out | 0,3 % | 5x menos (desde 1,6 %) |
| KL respecto a BF16 | 0,126 | -24,2 % (desde 0,167) |
| Doom loops | 0 | no disponible |

Rendimiento de inferencia reportado en RTX 5090:

| Cuantizacion | Velocidad |
|---|---|
| IQ4_XS | 175-178 tok/s |
| Q4_K_M | 167 tok/s |
| Q8_0 (con `-fit on`) | 72 tok/s |

## Requisitos de hardware

- VRAM activa estimada con `-lzm auto` (carga perezosa de la tabla PLE): IQ2_XXS ~11,3 GiB; IQ3_XXS ~15,0 GiB; IQ4_XS ~20,5 GiB; Q4_K_M ~22,5 GiB.
- Tamanos de fichero all-in-one: IQ2_XXS 22,1 GiB; IQ3_XXS 25,7 GiB; IQ4_XS 30,2 GiB; Q4_K_M 32,5 GiB; Q5_K_M 38,0 GiB; Q6_K 48,6 GiB; Q8_0 56,0 GiB.
- GPU recomendadas: RTX 5090 para IQ4_XS y Q4_K_M (todas las capas en 32 GB); Q5_K_M requiere 48-64 GB de memoria unificada o GPUs; Q8_0 requiere 72 GB o mas.
- Cabe en GPU consumer: si, en RTX 5090 o GPUs con 24-32 GB para cuantizaciones IQ4_XS/Q4_K_M; IQ2_XXS cabe en ~12-16 GB de VRAM.
- Opciones de despliegue: llama.cpp (`b12986`, `qwen4exp`), con soporte de `--lora`, `--mmproj`, `--ple`, `--shard`, `-lzm auto` y `--fit on`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 175-178 tok/s (IQ4_XS), 167 tok/s (Q4_K_M) y 72 tok/s (Q8_0) en RTX 5090, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos (no verificado) | no disponible | MMLU 74,3 %, RULER v2 93,2 % | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Apache 2.0 | BF16/FP8 en HF |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | BF16/PEFT en HF |

No se dispone de datos de benchmarks de los modelos base o de otros modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El fine-tune es "abliterated" y "uncensored": elimina deliberadamente las salvaguardas del modelo base, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado. No es adecuado para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad en la informacion disponible.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en ventanas largas mas alla de lo reportado en RULER v2.
- Idiomas soportados no disponibles: no se especifica cobertura multilingue.
- El recuento de parametros no esta verificado y el tamano del repo (507 GB) incluye todos los ficheros, no un unico modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente.
- La cuantizacion IQ2_XXS puede degradar la calidad del razonamiento y del cumplimiento de instrucciones; el autor recomienda Q4_K_M.
- La carga perezosa de la tabla PLE (`-lzm auto`) requiere llama.cpp reciente (`b12986` o superior) y puede no funcionar en otros motores.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-uncensored-GGUF
- Modelo original del fine-tune: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- GGUF del modelo original: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Discord del autor: https://discord.gg/hKrYsatX9X
- Matriz de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration

Los resultados de busqueda web sobre "OSMIA" corresponden a entidades no relacionadas con el modelo (polinizacion, savon, revista de himenopteros) y no se incluyen como enlaces relevantes.
