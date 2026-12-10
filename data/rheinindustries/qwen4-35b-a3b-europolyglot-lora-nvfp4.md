# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4

## Resumen

Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4 es un checkpoint cuantizado en NVFP4 publicado por RheinIndustries a partir del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE de Alibaba, 35B parámetros nominales con 3B activos). Sobre ese backbone se ha injertado quirúrgicamente un adaptador LoRA de 41,2 MB entrenado para corrección gramatical y traducción entre doce lenguas europeas (checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano). El resultado es un modelo especializado en GEC (grammar error correction) y traducción multilingüe europea que mantiene buena parte de las capacidades generales del modelo original.

La relevancia técnica del checkpoint está en su proceso de cuantización y fusión: RheinIndustries parte de RadixArk/Qwen4-35B-A3B-NVFP4 y aplica una fusión "surgical" que preserva byte a byte los bloques NVFP4 de expertos enrutados y la tabla N-gram FP8 de 20.5B, garantizando cero error de cuantización en las 320 capas LoRA fusionadas. Además incorpora los pesos oficiales de Multi-Token Prediction (MTP) de Alibaba (31 tensores mtp.*), lo que habilita decodificación especulativa nativa y un rendimiento de hasta 307 tok/s en una única RTX 5090 de 32 GiB.

El modelo está pensado para despliegue en hardware Blackwell (sm120) con SGLang, y su licencia Apache 2.0 facilita el uso comercial. El repositorio ocupa 53,3 GB y declara 56.823.261.843 parámetros reales en safetensors, coherentes con un MoE de gran tamaño cuantizado a 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y N-gram embedding table FP8; multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 (según safetensors); nomenclatura comercial 35B-A3B |
| Parámetros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (FP4), FP8 (tabla N-gram), BF16 para módulos no cuantizados; 8-bit según tags |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con SGLang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 3B parámetros activos por token, al que se le ha añadido una tabla de embeddings N-gram en FP8 de 20.5B parámetros y pesos de Multi-Token Prediction (MTP) para decodificación especulativa. La cuantización NVFP4 se aplica a los 40 bloques de expertos enrutados, mientras que la tabla N-gram se mantiene en FP8. El checkpoint final conserva 6 de 11 shards byte-idénticos al NVFP4 de RadixArk (verificación SHA-256).

El adaptador LoRA original (41,2 MB, repositorio RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA) fue entrenado con una receta descrita como "QSA + Shared Expert + 3×-capped 5e-5 DeltaNet", entrenamiento supervisado sobre los datasets EuroGEC-Real-12L y EuroMT-Clean-12L. La fusión se realizó de forma quirúrgica: se fusionaron 320 tensores LoRA BF16 sin reemplazar módulos BF16 completos ni modificar grupos cuantizados, preservando la integridad numérica del backbone. Posteriormente se injertaron los 31 tensores MTP oficiales de Alibaba (commit 1207) desde RadixArk/Qwen4-35B-A3B-NVFP4, lo que aporta entre un 15 y un 20 % de mejora en decodificación especulativa. No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, con retención del 97,5 % en pruebas de código, hechos, lógica y matemáticas.
- Corrección gramatical multilingüe (GEC) en 12 lenguas europeas, con salida en JSON explicado que detalla cada corrección.
- Traducción directa entre 66 pares de lenguas europeas (132 direcciones), incluyendo pares sin pasar por inglés.
- Capacidades multimodales de entrada image-text-to-text (pipeline declarado en Hugging Face).
- Decodificación especulativa nativa mediante MTP (MTP3), con aceleración de 15 a 20 %.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a las 12 lenguas europeas listadas; no se declaran otras.

## Casos de uso

- Corrección gramatical en producción editorial: el modelo devuelve JSON explicado con cada edición y su justificación, lo que permite integrarlo en flujos de revisión de textos en checo, alemán, griego, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano con una tasa de sobre-edición del 7,8 %.
- Traducción directa entre lenguas europeas sin pivote por inglés: con 62,02 chrF++ en 66 pares, es adecuado para localización de documentación técnica o jurídica dentro de la UE, reduciendo errores de traducción en cadena.
- Servicio de traducción y corrección en una sola RTX 5090: con 31,4 GiB de VRAM y 307 tok/s en decodificación especulativa, permite desplegar un endpoint de corrección o traducción de baja latencia en hardware consumer Blackwell.
- Preprocesado de corpus multilingües: la velocidad de evaluación (1.036 filas en 101,9 s) lo hace útil para limpiar y normalizar grandes volúmenes de texto en 12 lenguas antes de entrenar otros modelos.
- Asistente de escritura multilingüe para atención al cliente: puede corregir y adaptar respuestas en las 12 lenguas soportadas, manteniendo el JSON estructurado para integración con CRM.
- Evaluación de calidad lingüística automatizada: el formato JSON explicado permite auditar las correcciones y construir métricas de calidad sobre textos generados por otros sistemas.
- Traducción de documentación de producto en pipelines CI/CD: al ser compatible con SGLang y Apache 2.0, puede integrarse en flujos de publicación multilingüe sin coste de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 1.036 filas de test público bloqueadas:

| Benchmark | Base NVFP4 (32 GB) | P2 BF16 (96 GB) | P2-NVFP4 (1× RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 (menor over-edit mejor) | 0,4375 (40,6 %) | 0,7224 (6,7 %) | 0,7216 (7,8 %) |
| Explained JSON F0.5 (JSON válido) | 0,5405 (83,3 %) | 0,7106 (95,0 %) | 0,7757 (98,3 %) |
| EuroMT chrF++ 66 pares | 60,59 | 62,27 | 62,19 |
| Retención general (40 ítems) | 77,5 % | 95,0 % | 97,5 % |
| Velocidad single-user C=1 (tok/s) | 303,0 / 278,5 / 245,5 | — | 307,0 / 265,2 / 255,5 |
| Velocidad batch NoSpec (tok/s) | 171,8 (C=8: 382,2) | evaluación BF16 766 s | 176,5 (C=8: 340,3; 101,9 s) |

Métricas adicionales declaradas en model-index: Edit F0.5 de 0,722, Clean Over-Edit Rate de 0,0778, Explained JSON Corrected F0.5 de 0,7757, chrF++ de 62,02 en 66 pares, chrF++ de 60,96 en pares directos no ingleses y accuracy de 0,975 en retención general.

## Requisitos de hardware

- VRAM estimada para inferencia: 31,4 GiB con MTP3 en decodificación especulativa single-user; 29,9 GiB en modo batch sin especulación.
- GPU recomendadas: RTX 5090 (32 GiB, sm120, Blackwell) como plataforma objetivo validada; GPUs Blackwell de mayor VRAM para mayor concurrencia.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GiB con la configuración SGLang indicada.
- Opciones de despliegue: SGLang (validado por el autor, con flags `--ple-offload-embedding --ple-offload-backend pinned --mem-fraction-static 0.91 --mamba-full-memory-ratio 0.50 --speculative-algorithm` y MTP); transformers como librería declarada. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 307,0 tok/s en GEC, 265,2 tok/s en JSON y 255,5 tok/s en traducción con C=1 y MTP3; 340,3 tok/s con C=8 en modo sin especulación.
- Advertencia del autor: no configurar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` en 32 GiB con MTP3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4 (este) | 56,8B reales / 3B activos | no disponible | GEC y traducción 12 lenguas europeas, NVFP4 | Apache 2.0 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | no disponible | Base NVFP4 sin especialización | no disponible |
| RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA | 35B-A3B | no disponible | Misma especialización en BF16 (96 GB) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | Modelo base generalista | no disponible |

No se dispone de comparación con modelos de la misma categoría fuera de la familia Qwen4 en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en model-index).
- La especialización cubre solo 12 lenguas europeas; el rendimiento en otras lenguas no está documentado.
- El modelo está cuantizado en NVFP4 y depende de hardware Blackwell (sm120); puede no funcionar en GPUs Ampere o anteriores sin reconversión.
- La configuración de despliegue validada es SGLang con flags específicos; otros motores no están documentados.
- La tasa de sobre-edición del 7,8 % implica que el modelo puede introducir cambios innecesarios en texto ya correcto.
- Riesgo de alucinación en tareas generales no evaluado de forma independiente; la retención del 97,5 % procede de solo 40 ítems.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no detalladas en la información disponible.
- No se dispone de información sobre sesgos, longitud de contexto ni composición exacta del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4
- Adaptador LoRA origen: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Modelo base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compañero DFlash2: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DFlash2-EuroPolyglot
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Código, motor Rust+CUDA y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Dataset GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset MT: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
