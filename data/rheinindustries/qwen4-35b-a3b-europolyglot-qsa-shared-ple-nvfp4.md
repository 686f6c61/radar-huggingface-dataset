# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE, un ajuste fino de Qwen/Qwen4-35B-A3B orientado a correccion gramatical europea (GEC) y traduccion multilingue. Lo desarrolla RheinIndustries y se distribuye con licencia Apache 2.0. El resultado es un modelo que combina la arquitectura MoE de Qwen4 con un adaptador PEFT fusionado de forma quirurgica sobre una base ya cuantizada, preservando integridad byte a byte en los tensores no adaptados.

El modelo resuelve dos tareas concretas: correccion gramatical en 12 idiomas europeos (EuroGEC) y traduccion entre 66 pares de idiomas europeos (EuroMT), manteniendo ademas la retencion general del modelo base. Su relevancia practica radica en que todo el pipeline cabe en una unica GPU de consumo RTX 5090 de 32 GiB, con un consumo de VRAM de 29,9 GiB en modo de alta concurrencia y un throughput de hasta 341,5 tok/s con concurrencia 16.

La arquitectura es un transformer MoE con atencion lineal (QSA), expertos compartidos y tablas N-gram de 20,5B parametros en FP8, con un total de 56.823.261.843 parametros almacenados. El contexto maximo no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con QSA (atencion lineal), expertos compartidos, router y tabla N-gram; sin DeltaNet |
| Parametros totales | 56.823.261.843 (incluye tabla N-gram de 20,5B en FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla N-gram), BF16 (tensores adaptados y modulos reemplazados) |
| Idiomas soportados | 12 idiomas europeos (EuroGEC) y 66 pares de traduccion (EuroMT); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con atencion lineal QSA y expertos compartidos. Sobre esa base, RheinIndustries entreno un adaptador PEFT (LoRA) que se fusiono de forma quirurgica sobre el checkpoint RadixArk/Qwen4-35B-A3B-NVFP4. La fusion reemplazo 86 modulos completos en BF16 y fusiono 170 tensores LoRA adaptados, dejando intactos los 41 grupos cuantizados (40 bloques de expertos enrutados en NVFP4 y la tabla N-gram de 20,5B en FP8). Seis de los once shards permanecen byte-identicos (SHA-256) al checkpoint base, lo que garantiza cero error de cuantizacion en los 256 tensores adaptados.

El entrenamiento uso exclusivamente las particiones publicas `train` de los datasets RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (CC BY-SA 4.0). La co-adaptacion PLE (probablemente "Parameter-Level Embedding" o similar) se limita al Stream 1: el Stream 0 permanece sellado (0,0006) y el Stream 2 no se ve secuestrado (0,0150). No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La innovacion tecnica principal es la preservacion de integridad en la cuantizacion: el merge no toca ningun grupo cuantizado, de modo que el rendimiento del adaptador BF16 se traslada al checkpoint NVFP4 sin perdida medible.

## Capacidades

- Generacion de texto y correccion gramatical en 12 idiomas europeos (EuroGEC), con una tasa de sobre-edicion del 6,1% global y del 0,0% en frances, italiano, neerlandes, portugues y sueco.
- Traduccion automatica entre 66 pares de idiomas europeos (EuroMT), con chrF++ de 62,17 global y 68,88 en pares EN↔X.
- Salida JSON estructurada con un 99,2% de validez en el benchmark de JSON explicado.
- Razonamiento general y retencion de conocimiento: 95,0% en retencion general sobre 40 items, con 100% en hechos y logica.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun los tags del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Correccion gramatical en produccion editorial: el modelo puede revisar textos en 12 idiomas europeos con una tasa de sobre-edicion muy baja (0,0% en FR, IT, NL, PT y SV), lo que lo hace adecuado para pipelines de publicacion donde los falsos positivos son costosos.
- Traduccion automatica de documentacion tecnica: con 66 pares de idiomas y chrF++ de 68,88 en EN↔X, puede integrarse en flujos de localizacion de manuals y articulos, especialmente en combinacion con revision humana para los pares con menor cobertura.
- Generacion de JSON estructurado en pipelines de datos: el 99,2% de validez JSON permite usarlo como extractor o normalizador de campos en procesos ETL, con un formato de salida fiable sin post-procesado correctivo.
- Asistencia a la escritura multilingue en herramientas ofimaticas: el modelo cabe en una RTX 5090 de 32 GiB con 29,9 GiB de VRAM, por lo que puede desplegarse en estaciones de trabajo locales para sugerencias de estilo y correccion en tiempo real.
- Servicio de traduccion de bajo coste en una sola GPU: con 341,5 tok/s agregados a concurrencia 16 y SGLang, un unico servidor RTX 5090 puede atender cargas de traduccion de varios usuarios simultaneos sin infraestructura de centro de datos.
- Moderacion y normalizacion de texto multilingue: la combinacion de GEC y retencion general (95,0%) permite limpiar y normalizar entradas de usuario en 12 idiomas antes de pasarlas a otros sistemas.
- Evaluacion de calidad de traduccion interna: el modelo puede usarse como referencia para comparar salidas de otros sistemas de MT en los 66 pares cubiertos, dado su chrF++ documentado.

## Benchmarks y rendimiento

Los datos provienen de la model card y se midieron sobre 1.036 filas de test publicas bloqueadas.

| Benchmark | Base NVFP4 (32 GB) | P1 Full BF16 (96 GB) | P1-NVFP4 (1x RTX 5090) |
|---|---:|---:|---:|
| EuroGEC F0.5 12 idiomas (sobre-edicion limpia) | 0,4375 (40,6%) | 0,7201 (7,2%) | 0,7319 (6,1%) |
| JSON explicado F0.5 (JSON valido) | 0,5405 (83,3%) | 0,6977 (93,3%) | 0,7260 (99,2%) |
| EuroMT chrF++ 66 pares (X↔Y / EN↔X) | 60,59 (59,59 / 65,81) | 62,50 (61,22 / 69,21) | 62,17 (60,89 / 68,88) |
| Retencion general (40 items) | 77,5% | 95,0% | 95,0% (100% hechos/logica) |
| Velocidad RTX 5090 (NoSpec, 29,9 GiB) | 171,8 (C=8: 382,2) | 585 s eval BF16 | 177,9 / 174,5 / 176,6; C=16: 341,5 tok/s |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 29,9 GiB en modo de alta concurrencia (C >= 8) y aproximadamente 31,2 GiB en modo interactivo (C <= 4) con MTP3.
- GPU recomendada: NVIDIA RTX 5090 de 32 GiB (validada). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GiB. En GPUs con menos VRAM no esta validado.
- Despliegue: SGLang con `--ple-offload-embedding --ple-offload-backend pinned`. Para baja concurrencia, usar decodificacion especulativa NEXTN con 3 pasos y 4 tokens de borrador; para alta concurrencia, omitir las flags especulativas y fijar `--mem-fraction-static 0.87`.
- Advertencia de despliegue: no configurar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` en 32 GiB con MTP3.
- Throughput: 265-309 tok/s por usuario en baja concurrencia; 341,5 tok/s agregados a C=16; 382,2 tok/s con C=8 en el modelo base.
- Evaluacion completa de 1.036 filas: 139,8 s en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EuroGEC F0.5 | JSON valido | Licencia | Hardware |
|---|---|---|---|---|---|---|
| P1-NVFP4 (este) | 56,8B (incl. N-gram) | no disponible | 0,7319 | 99,2% | Apache 2.0 | 1x RTX 5090 32 GiB |
| P1 Full BF16 | no disponible | no disponible | 0,7201 | 93,3% | Apache 2.0 | 96 GB |
| Base NVFP4 (RadixArk) | no disponible | no disponible | 0,4375 | 83,3% | Apache 2.0 | 32 GB |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en GEC y traduccion europea; la retencion general es del 95,0%, por debajo del modelo BF16 completo en algunas metricas, lo que puede degradar tareas fuera de dominio.
- La cobertura linguistica se limita a 12 idiomas europeos y 66 pares de traduccion; no se documenta soporte para otras familias linguisticas.
- El riesgo de alucinacion no se ha cuantificado en la informacion disponible, pero es inherente a los modelos generativos y puede afectar a la salida JSON en dominios no vistos.
- La validacion de hardware se limita a una RTX 5090 de 32 GiB con SGLang; el comportamiento en otras GPU o backends (vLLM, llama.cpp, Ollama, TGI) no esta documentado.
- La configuracion de SGLang es sensible: el uso de `expandable_segments:True` con MTP3 en 32 GiB puede provocar fallos de memoria.
- El modelo base Qwen4-35B-A3B y los datasets de entrenamiento tienen sus propias condiciones (los datasets son CC BY-SA 4.0), que conviene revisar antes de un uso comercial.
- No se documentan sesgos conocidos en la informacion proporcionada.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE-NVFP4
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Adaptador PEFT fuente: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Dataset EuroGEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y motor Rust+CUDA: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
