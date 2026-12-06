# RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4

## Resumen

Qwen4-35B-A3B-EuroGEC-QSA-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo especialista en correccion gramatical europea (GEC) y traduccion multilingue RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA, construido sobre el modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de tipo qwen4_moe, ~56.800 millones de parametros totales). El autor, RheinIndustries, ha fusionado quirurgicamente un adaptador LoRA de 10 capas Full QSA (3,9 millones de parametros, 7,4 MB) sobre el checkpoint NVFP4 de RadixArk, preservando intactos los bloques de expertos enrutados cuantizados y la tabla N-gram en FP8.

El objetivo del modelo es ofrecer calidad cercana al BF16 completo (70 GB) en una sola GPU de consumo RTX 5090 de 32 GiB, con velocidades de hasta 309 tok/s por usuario gracias al drafter nativo MTP3. Resuelve el problema de desplegar un especialista multilingue de correccion y traduccion con requisitos de VRAM muy reducidos, manteniendo cero error de cuantizacion en los pesos adaptados.

La relevancia actual radica en su combinacion de licencia Apache 2.0, soporte para SGLang con decodificacion especulativa y un rendimiento medido sobre 1.036 filas de test publicas bloqueadas, con mejoras sustanciales frente al modelo base en F0.5 de GEC (0,7282 frente a 0,4375) y en validez de JSON explicado (98,3% frente a 83,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Mixture of Experts) con capas Full QSA y drafter nativo MTP3 |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla N-gram de 20,5B), BF16 (tensores QSA adaptados) |
| Idiomas soportados | 12 idiomas europeos (EuroGEC y EuroMT de 12 lenguas); lista exacta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con SGLang |
| Tamano del repo | 46,9 GB |
| Modalidad | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B; RadixArk/Qwen4-35B-A3B-NVFP4 |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MoE Qwen4-35B-A3B, con un total de 56.800 millones de parametros y un drafter nativo MTP3 (multi-token prediction de 3 pasos) que actua como decodificador especulativo. El checkpoint NVFP4 de RadixArk cuantiza los 40 bloques de expertos enrutados a NVFP4 y mantiene una tabla N-gram de 20.500 millones de parametros en FP8. Sobre esta base, RheinIndustries ha fusionado un adaptador LoRA de 10 capas Full QSA (solo el 0,011% de los pesos) que se mantiene en BF16 puro, garantizando cero error de cuantizacion en las 50 tensores QSA adaptados.

El entrenamiento del especialista se realizo exclusivamente sobre los splits publicos `train` de los datasets RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (licencia CC BY-SA 4.0). La innovacion tecnica clave es la fusion quirurgica: 6 de las 11 shards permanecen byte-identicas (SHA-256) al checkpoint NVFP4 original, y los 41 grupos cuantizados (expertos enrutados NVFP4 y tabla N-gram FP8) no se modifican. Al adaptar solo 10 capas, el drafter MTP3 congelado permanece alineado, lo que explica la ganancia de velocidad en traduccion automatica (+19,6 tok/s frente al base). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Correccion gramatical y de estilo (GEC) en 12 idiomas europeos, con salida limpia o explicada.
- Traduccion automatica multilingue en 66 pares de idiomas (EuroMT), incluyendo direcciones X↔Y y EN↔X.
- Generacion de JSON explicado para correcciones (98,3% de validez JSON medida).
- Generacion de texto general con retencion del 95,0% respecto al modelo base.
- Capacidad multimodal image-text-to-text segun los tags del repositorio.
- Soporte de decodificacion especulativa nativa MTP3 en SGLang.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues limitadas a las 12 lenguas europeas del dataset de entrenamiento.
- No se documenta tool calling ni function calling en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Correccion gramatical en produccion editorial: el modelo devuelve texto corregido con F0.5 de 0,7282 en 12 lenguas, adecuado para pipelines de revision automatica de articulos, documentacion o subtitulos antes de publicacion.
- Traduccion automatica de bajo coste en una sola GPU: con 61,12 chrF++ en 66 pares y 265 tok/s, sirve para traducir documentacion interna o contenido web en una RTX 5090 sin infraestructura en cloud.
- Generacion de feedback explicado para aprendizaje de idiomas: la salida JSON explicada (98,3% valida) permite construir interfaces que muestren al usuario el error y la justificacion, integrable en apps educativas.
- Servicio de atencion al cliente multilingue: al conservar el 95% de retencion general y velocidad de 309 tok/s en modo interactivo, puede gestionar conversaciones multi-turno en las 12 lenguas soportadas con baja latencia (7,62 ms ITL).
- Preprocesado de corpus para investigacion en NLP: la licencia Apache 2.0 y los datasets CC BY-SA permiten usar el modelo para normalizar y traducir corpus europeos en proyectos academicos.
- Despliegue en estaciones de trabajo con una sola GPU: con 31,2 GiB de VRAM en modo interactivo y 29,9 GiB en batching, encaja en workstations con RTX 5090 para prototipado y demos internas.
- Evaluacion comparativa de cuantizacion: sirve como referencia de que una fusion LoRA quirurgica sobre NVFP4 puede igualar o superar el BF16 completo, util para equipos que investigan tecnicas de cuantizacion.

## Benchmarks y rendimiento

Resultados sobre 1.036 filas de test publicas bloqueadas, medidos en una RTX 5090 de 32 GiB:

| Benchmark | Base NVFP4 (32 GB) | P0 Full BF16 (96 GB) | P0-NVFP4 (1x RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 en 12 idiomas (OE limpio) | 0,4375 (40,6%) | 0,6975 (8,9%) | 0,7282 (7,8%) |
| JSON explicado F0.5 (JSON valido) | 0,5405 (83,3%) | 0,7382 (91,7%) | 0,7470 (98,3%) |
| EuroMT chrF++ 66 pares (X↔Y / EN↔X) | 60,59 (59,59 / 65,81) | 61,14 (60,04 / 66,88) | 61,12 (60,10 / 66,42) |
| Retencion general (40 items) | 77,5% | 97,5% | 95,0% |
| Velocidad single-user C=1 con MTP3 (31,2 GiB) | 303,0 / 278,5 / 245,5 tok/s | no disponible | 309,0 / 265,9 / 265,1 tok/s |
| Velocidad batch sin especulacion (29,9 GiB) | 171,8 (C=8: 382,2) | 526 s eval BF16 | 174,2 (C=16: 261,7; eval 130,5 s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 31,2 GiB en modo interactivo con MTP3 (C≤4); 29,9 GiB en batching sin especulacion (C≥8).
- GPU recomendada: una RTX 5090 de 32 GiB es el objetivo declarado; el BF16 completo requiere 96 GB (A100 80GB no basta, H100 80GB tampoco, se necesitan multiples GPU o H200).
- Cabe en GPU de consumo: si, en RTX 5090 (32 GiB). No cabe en RTX 4090 (24 GiB) segun los datos de VRAM indicados.
- Opciones de despliegue: SGLang (configuracion documentada con `--ple-offload-embedding --ple-offload-backend pinned --mem-fraction-static 0.91 --mamba-full-memory-ratio 0.50` y flags especulativos `--speculative-algorithm NEXTN --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`); compatible con transformers.
- Advertencia de despliegue: no establecer `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` en 32 GiB con MTP3.
- Latencia y throughput: 7,62 ms ITL y 309,0 tok/s p50 en GEC; 265,9 tok/s en JSON; 265,1 tok/s en traduccion automatica; 174,2 tok/s en batch sin especulacion (261,7 tok/s con C=16).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | EuroGEC F0.5 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-EuroGEC-QSA-NVFP4 | 56,8B | no disponible | 0,7282 | Apache 2.0 | Hugging Face, 1 GPU 32 GiB |
| Qwen4-35B-A3B-EuroGEC-QSA (BF16) | 56,8B | no disponible | 0,6975 | Apache 2.0 | Hugging Face, 96 GB |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | 56,8B | no disponible | 0,4375 | Apache 2.0 | Hugging Face, 32 GB |
| Qwen/Qwen4-35B-A3B (original) | 56,8B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros especialistas GEC comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en 12 lenguas europeas; el rendimiento fuera de ese conjunto no esta documentado y probablemente sea inferior.
- La retencion general es del 95,0% frente al base, lo que implica una perdida del 5% en capacidades generales tras el ajuste.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir correcciones o traducciones incorrectas con alta confianza.
- La validez JSON es del 98,3%, no del 100%; en produccion conviene validar y reintentar las salidas.
- La cuantizacion NVFP4 de los expertos enrutados puede introducir degradaciones no medidas en tareas fuera del benchmark bloqueado.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion sobre datos derivados.
- La configuracion de SGLang es sensible: no usar `expandable_segments:True` con MTP3 en 32 GiB; el rendimiento depende de la version de SGLang y del driver CUDA.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4
- Adaptador PEFT fuente: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Checkpoint NVFP4 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo, motor Rust+CUDA y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Dataset EuroGEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
