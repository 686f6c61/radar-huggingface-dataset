# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, especializado en correccion gramatical y traduccion entre las 12 lenguas europeas principales. Lo desarrolla RheinIndustries como parte de un estudio de investigacion sobre colocacion de tablas N-gram (qwen4-ngram-placement-study) y combina una receta de merge quirurgico de solo 97 MB (QSA + Shared Expert + Router + Gentle Layer-1 PLE, sin DeltaNet) sobre la base NVFP4 de RadixArk.

El modelo parte de una arquitectura MoE con 56.800 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion 35B-A3B), e incorpora una tabla N-gram de 20.500 millones de parametros en FP8, ademas de pesos MTP (Multi-Token Prediction) oficiales de Alibaba para decodificacion especulativa. Esta disenado para ejecutarse en una unica GPU de consumo RTX 5090 de 32 GiB, ocupando unos 29,9 GiB de VRAM.

Su relevancia actual radica en que demuestra que es posible obtener resultados de calidad cercanos al modelo completo en BF16 (F0.5 de 0.7319 frente a 0.7201) manteniendo cero error de cuantizacion en los tensores adaptados, gracias a que los tensores QSA, Shared Expert, Router y PLE del modelo base estan almacenados en BF16 puro. El checkpoint esta marcado como archivado por el autor, que recomienda migrar a su release SOTA posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla N-gram (PLE) y MTP; base qwen4_moe |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | Aproximadamente 3 B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla N-gram de 20,5 B), BF16 (QSA, Shared Expert, Router, PLE Layer-1) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas europeas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 53,3 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 56,8 B de parametros totales y unos 3 B activos, sobre el que se ha realizado un merge quirurgico de un adaptador PEFT de 97 MB. La receta combina QSA (Query-Sparse Attention), Shared Expert, Router y un ajuste "Gentle Layer-1 PLE" sin DeltaNet. Los 40 bloques de expertos enrutados en NVFP4 y la tabla N-gram de 20,5 B en FP8 permanecen byte-identicos (SHA-256) al modelo RadixArk/Qwen4-35B-A3B-NVFP4, ya que los tensores adaptados estaban almacenados en BF16 puro, lo que elimina el error de cuantizacion en las 256 partes adaptadas.

El entrenamiento se realizo sobre los datasets propios RheinIndustries/EuroGEC-Real-12L (correccion gramatical real en 12 lenguas) y RheinIndustries/EuroMT-Clean-12L (traduccion en 66 pares de idiomas, 132 direcciones). Se incorporaron los pesos MTP oficiales de Alibaba (31 tensores mtp.*) injertados desde RadixArk/Qwen4-35B-A3B-NVFP4, lo que aporta entre un 15 y un 20 por ciento de mejora en velocidad de decodificacion especulativa. La co-adaptacion PLE mantiene el Stream 0 sellado (0.0006) y el Stream 2 sin secuestrar (0.0150). El merge modifico 170 tensores LoRA BF16 y reemplazo 86 modulos BF16 completos, sin tocar ninguno de los 41 grupos cuantizados.

## Capacidades

- Generacion de texto y razonamiento general, con retencion del 95 por ciento en el conjunto Public General Retention 40 (100 por ciento en hechos y logica).
- Correccion gramatical multilingue en 12 lenguas europeas, con salida JSON explicada (99,2 por ciento de validez JSON).
- Traduccion directa entre pares no ingleses (X<->Y) en 66 pares y 132 direcciones, con chrF++ de 61,36 en pares directos.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidades multimodales heredadas del modelo base.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con pesos oficiales de Alibaba.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a las 12 lenguas europeas declaradas (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Correccion gramatical en produccion editorial: el modelo devuelve JSON explicado con las correcciones aplicadas, lo que permite integrarlo en pipelines de revision de textos en checo, aleman, griego, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano con una tasa de sobre-edicion del 6,1 por ciento.
- Traduccion automatica entre lenguas europeas sin pivote por ingles: con chrF++ de 61,36 en pares directos X<->Y, es adecuado para localizacion de documentacion tecnica y legal entre los 12 idiomas soportados.
- Asistente de escritura multilingue en herramientas ofimaticas: la validez JSON del 99,2 por ciento permite integrarlo como servicio de correccion dentro de editores de texto sin necesidad de post-procesado robusto.
- Despliegue en estacion de trabajo con GPU de consumo: al ocupar 29,9 GiB en una RTX 5090 de 32 GiB, permite ofrecer correccion y traduccion en local sin depender de la nube, util para entornos con requisitos de privacidad.
- Servicio de traduccion de bajo coste con SGLang: con 341,5 tok/s a concurrencia 16 y 265-309 tok/s por usuario a concurrencia baja, es viable para servir a pequenos equipos desde una sola GPU.
- Filtrado y normalizacion de corpus multilingues: la combinacion de GEC y traduccion con salida JSON estructurada facilita la limpieza y armonizacion de datasets en las 12 lenguas.
- Reproduccion de investigacion: sirve como referencia reproducible del estudio de colocacion de tablas N-gram, util para investigadores que quieran replicar los resultados del paper o del repositorio asociado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 1.036 filas de test publico bloqueado:

| Benchmark | Base NVFP4 (32 GB) | P1 Full BF16 (96 GB) | P1-NVFP4 (1x RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 (12 lenguas) | 0,4375 | 0,7201 | 0,7319 |
| Over-Edit Rate en limpio | 40,6 % | 7,2 % | 6,1 % |
| JSON explicado F0.5 | 0,5405 | 0,6977 | 0,7260 |
| Validez JSON | 83,3 % | 93,3 % | 99,2 % |
| EuroMT chrF++ (66 pares) | 60,59 | 62,50 | 62,17 |
| EuroMT chrF++ X<->Y / EN<->X | 59,59 / 65,81 | 61,22 / 69,21 | 60,89 / 68,88 |
| Retencion general (40 items) | 77,5 % | 95,0 % | 95,0 % |
| Velocidad RTX 5090 (NoSpec) | 171,8 tok/s (C=8: 382,2) | 585 s eval BF16 | 177,9 tok/s (C=16: 341,5) |

El model-index oficial declara valores ligeramente distintos en algunos campos (Edit F0.5 de 0,7341, Clean Over-Edit Rate de 0,0556, Explained JSON F0.5 de 0,6988, chrF++ de 62,57 y 61,36, retencion del 95 por ciento), probablemente por diferencias de evaluacion entre la model card y el model-index.

## Requisitos de hardware

- VRAM estimada: 29,9 GiB en NVFP4 sobre RTX 5090; el checkpoint BF16 completo requiere 96 GB.
- GPU recomendadas: RTX 5090 (32 GiB, sm120, arquitectura Blackwell) como objetivo principal; A100 y H100 no estan mencionadas en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GiB. Otras GPU de consumo no estan confirmadas.
- Opciones de despliegue: SGLang (recomendado por el autor, con soporte para NVFP4 y Blackwell), transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: 177,9 tok/s sin especulacion a concurrencia por defecto; 341,5 tok/s a concurrencia 16; 382,2 tok/s a concurrencia 8 en el modelo base; 265-309 tok/s por usuario a concurrencia baja (C <= 4).
- Latencia: evaluacion completa de 1.036 filas en 139,8 s (unos 7,4 filas por segundo).
- Nota del autor: no configurar PYTORCH_CUDA_ALLOC (la model card aparece truncada en ese punto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EuroGEC F0.5 | EuroMT chrF++ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4 | 56,8 B (3 B activos) | no disponible | 0,7319 | 62,17 | Apache 2.0 | Hugging Face (archivado) |
| Qwen4-35B-A3B (base) | 35 B nominales | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8 B | no disponible | 0,4375 | 60,59 | Apache 2.0 | Hugging Face |
| RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4 | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (SOTA recomendado) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint archivado: el autor lo marca como estudio superado y recomienda usar RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4 para produccion.
- Resultados no verificados: todas las metricas del model-index tienen verified: false y proceden del propio autor.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado explicitamente; la retencion general del 95 por ciento sugiere cierta preservacion, pero no se aportan metricas de factualidad.
- Limitaciones de idioma: solo cubre 12 lenguas europeas; no se garantiza comportamiento en otras.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y del checkpoint NVFP4 de RadixArk del que deriva.
- Dependencia de hardware: el checkpoint NVFP4 esta optimizado para Blackwell (sm120) y RTX 5090; en arquitecturas anteriores puede no ejecutarse o requerir conversion.
- La model card aparece truncada en la seccion de despliegue SGLang, por lo que las instrucciones completas de serving no estan disponibles.
- El pipeline declarado es image-text-to-text, pero no se detallan capacidades de vision en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Adaptador PEFT fuente: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Release SOTA recomendado: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo, motor Rust+CUDA y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
