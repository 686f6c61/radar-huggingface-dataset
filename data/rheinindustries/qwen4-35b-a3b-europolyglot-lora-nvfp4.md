# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4

## Resumen

Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4 es un checkpoint cuantizado en NVFP4 del adaptador LoRA EuroPolyglot, un ajuste fino en 12 idiomas europeos orientado a correccion gramatical (GEC) y traduccion automatica (MT) sobre el modelo base Qwen4-35B-A3B de Qwen. Lo desarrolla RheinIndustries y su proposito es permitir servir un modelo MoE de gran tamano en una unica GPU de consumo RTX 5090 con 32 GiB de VRAM, manteniendo una calidad muy proxima a la version BF16 completa de 96 GB.

El modelo combina una arquitectura MoE con atencion hibrida (DeltaNet), una tabla N-gram de 20.5B parametros en FP8 y 40 bloques de expertos enrutados en NVFP4. El adaptador LoRA original (41.2 MB) se ha fusionado de forma quirurgica sobre el checkpoint NVFP4 sin modificar ningun grupo cuantizado, de modo que 6 de las 11 shards permanecen byte-identicas al modelo base de RadixArk.

Es relevante ahora porque demuestra que un MoE de ~56.8B parametros totales puede desplegarse en hardware de consumo con velocidades de 265-307 tok/s por usuario (con decodificacion especulativa MTP3) y con perdidas de calidad minimas frente a BF16 (0.7216 vs 0.7224 en GEC). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida DeltaNet, tabla N-gram (PLE) de 20.5B en FP8 y expertos enrutados en NVFP4 |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 35B-A3B (3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla N-gram), BF16 (tensores LoRA fusionados) |
| Idiomas soportados | 12 idiomas europeos (conjunto EuroGEC-Real-12L y EuroMT-Clean-12L); lista exacta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con SGLang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion hibrida basada en DeltaNet, con 3B parametros activos por token sobre un total de ~56.8B. Sobre esa base, el adaptador EuroPolyglot introduce un ajuste LoRA de 41.2 MB que afecta a QSA (query self-attention), al experto compartido y a DeltaNet con un factor de escala limitado a 5e-5 (3x-capped). El checkpoint final fusiona esos 320 tensores LoRA en BF16 sobre el modelo RadixArk/Qwen4-35B-A3B-NVFP4 sin tocar ningun grupo cuantizado: los 41 grupos NVFP4 de expertos enrutados y la tabla N-gram FP8 de 20.5B permanecen intactos (6 de 11 shards con SHA-256 identico).

El entrenamiento del adaptador se realizo exclusivamente sobre los splits publicos de train de los datasets RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (CC BY-SA 4.0), orientados a correccion gramatical y traduccion en 12 idiomas europeos. No se detalla el numero de tokens ni si hubo RLHF o DPO. La innovacion tecnica destacable es la fusion quirurgica con error de cuantizacion cero y el uso nativo de decodificacion especulativa MTP3 (NEXTN en SGLang) que alcanza 307 tok/s por usuario en una RTX 5090.

## Capacidades

- Generacion de texto y traduccion automatica en 66 pares de idiomas europeos (EuroMT).
- Correccion gramatical y ortografica multilingue (EuroGEC) en 12 idiomas.
- Generacion de JSON estructurado y explicado (benchmark Explained JSON con 98.3% de validez).
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text en los tags del modelo).
- Decodificacion especulativa nativa MTP3 para baja latencia en un solo usuario.
- Servicio con SGLang, incluyendo offload de embeddings PLE y batching de alta concurrencia.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, agentes multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Traduccion automatica europea en produccion: el modelo cubre 66 pares de idiomas con chrF++ de 62.19, adecuado para pipelines de localizacion de contenido entre lenguas europeas.
- Correccion gramatical y de estilo en herramientas de escritura: con F0.5 de 0.7216 en 12 idiomas, puede integrarse en editores o correctores para revisar textos de usuarios no nativos.
- Generacion de JSON estructurado en servicios backend: el 98.3% de validez en JSON permite usarlo para extraccion de datos y respuestas de API con formato garantizado.
- Despliegue en estacion de trabajo con una sola RTX 5090: su huella de ~31.4 GiB en inferencia interactiva permite servir el modelo localmente sin infraestructura de datacenter.
- Servicio de baja concurrencia con alta interactividad: los 265-307 tok/s por usuario con MTP3 lo hacen apto para asistentes de traduccion en tiempo real.
- Batching de alta concurrencia: con 340.3 tok/s agregados a C=8 y ~29.9 GiB de VRAM, sirve para procesar lotes de documentos o memorias de traduccion.
- Evaluacion de calidad linguistica a escala: los 1,036 casos de test se evaluan en 101.9 s, 7.5x mas rapido que BF16, util para ciclos de validacion continuos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1,036 filas de test publicas bloqueadas:

| Benchmark | Base NVFP4 (32 GB) | P2 Full BF16 (96 GB) | P2-NVFP4 (1x RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 12 idiomas (Clean OE) | 0.4375 (40.6%) | 0.7224 (6.7%) | 0.7216 (7.8%) |
| Explained JSON F0.5 (JSON valido) | 0.5405 (83.3%) | 0.7106 (95.0%) | 0.7757 (98.3%) |
| EuroMT chrF++ 66 pares (X-Y / EN-X) | 60.59 (59.59 / 65.81) | 62.27 (61.21 / 67.85) | 62.19 (60.99 / 68.46) |
| Retencion general (40 items) | 77.5% | 95.0% | 97.5% |
| Velocidad 1 usuario C=1, MTP3, 31.4 GiB | 303.0 / 278.5 / 245.5 tok/s | no disponible | 307.0 / 265.2 / 255.5 tok/s |
| Velocidad batch NoSpec, 29.9 GiB | 171.8 (C=8: 382.2) | 766 s evaluacion BF16 | 176.5 (C=8: 340.3, 101.9 s) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~31.4 GiB en inferencia interactiva con MTP3; ~29.9 GiB en batching sin especulacion; el repo pesa 46.9 GB.
- GPU recomendada: una RTX 5090 de 32 GiB es el objetivo declarado. Para BF16 completo se requieren ~96 GB (A100 80 GB no basta; H100 80 GB tampoco; seria necesario H200 o multi-GPU).
- Cabe en GPU de consumo: si, en RTX 5090 (32 GiB); en GPUs de 24 GiB no cabe sin cuantizacion adicional.
- Despliegue: SGLang (recomendado, con `--ple-offload-embedding`, `--mamba-full-memory-ratio 0.50`, `--mem-fraction-static 0.91` y flags especulativos NEXTN); compatible con transformers. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: 307.0 tok/s (GEC), 265.2 tok/s (JSON) y 255.5 tok/s (MT) a C=1; 281.2 tok/s con prefijo caliente de 7.3K; 340.3 tok/s agregados a C=8 sin especulacion.
- Advertencia de despliegue: no usar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` en 32 GiB con MTP3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad GEC/MT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4 | 56.8B totales / 3B activos | no disponible | GEC 0.7216, MT 62.19 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56.8B totales / 3B activos | no disponible | GEC 0.4375, MT 60.59 (NVFP4) | Apache 2.0 (base) | Hugging Face |
| Qwen4-35B-A3B-EuroPolyglot-LoRA (BF16) | 56.8B totales / 3B activos | no disponible | GEC 0.7224, MT 62.27 | Apache 2.0 | Hugging Face (96 GB) |

No se dispone de datos de modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- La cobertura linguistica se limita a 12 idiomas europeos; el rendimiento en otras lenguas no esta evaluado.
- La retencion general es del 97.5%, por debajo del 95.0% de BF16 en algunos ejes (GEC -0.0008, MT -0.08): existe una perdida marginal frente a la version completa.
- El despliegue esta optimizado para una RTX 5090 con 32 GiB; requiere SGLang y flags concretos. En otras GPUs el rendimiento puede degradarse.
- La tabla N-gram FP8 de 20.5B y los expertos NVFP4 no se pueden re-cuantizar sin romper la integridad del checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion sobre datos derivados.
- No se documenta soporte de tool calling, agentes ni modo thinking; verificar antes de usarlo en pipelines agenticos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4
- Adaptador LoRA origen: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Modelo base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Companion DFlash2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DFlash2-EuroPolyglot
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y motor Rust+CUDA: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
