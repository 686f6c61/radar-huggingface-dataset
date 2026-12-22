# twinfox-productions/Qloth-1-Aleph-GGUF

## Resumen

Qloth-1-Aleph-GGUF es la distribucion cuantizada en formato GGUF de Qloth-1-Aleph, el primer lanzamiento publico de la familia Qloth de TwinFox Productions. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de google/gemma-4-26B-A4B-it, con 25.233.142.046 parametros totales y aproximadamente 3.800 millones de parametros activos, disenado para inferencia local de alta velocidad y contexto largo en GPU de consumo de 12 GB, como una RTX 3060 12 GB.

El repositorio incluye el GGUF principal con cuantizacion mixta IQ2/Q8 (9.985 GiB, 660 tensores, plantilla Jinja de chat embebida) y un drafter especulativo MTP de Gemma 4 podado de vocabulario (de 262k a 48k tokens, 220 MiB) que reduce la latencia del lm_head de borrador en un 81,5 %. El modelo esta orientado a generacion de texto, codigo, razonamiento y uso conversacional, con soporte de japones, ingles y multilingue, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que combina un modelo MoE de 25B con un motor de inferencia propio (Qloth.cpp) que ofrece escalado elastico de contexto entre 0 y 512k tokens (hasta 1M con YaRN 4x) y 8 slots paralelos sobre una GPU de 12 GB, algo poco habitual en esta clase de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (Gemma 4 MoE, 128 expertos, top-8) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~3,8B (A4B) |
| Longitud de contexto | 0-512k por defecto; hasta 1.048.576 con YaRN 4x autoactivado en Qloth.cpp |
| Tipos de cuantizacion | Cuantizacion mixta IQ2/Q8 en el GGUF principal; drafter MTP en Q8_0 |
| Idiomas soportados | Japones (ja), ingles (en), multilingue |
| Licencia | Apache 2.0 (enlace a licencia Gemma 4) |
| Formato de pesos | GGUF (compatible con llama.cpp y Qloth.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts derivada de google/gemma-4-26B-A4B-it, con 128 expertos y top-8 activos por token, lo que da un total de 25,2B de parametros con aproximadamente 3,8B activos. El GGUF contiene 660 tensores en cuantizacion mixta IQ2/Q8 y una plantilla de chat Jinja endurecida embebida. La distribucion incluye un drafter especulativo MTP (Multi-Token Prediction) de Gemma 4 con el vocabulario podado de 262k a 48k tokens mediante masked_embd_ordering, que requiere Qloth.cpp o el parche qloth_drafter_vocab_prune.patch para llama.cpp.

TwinFox Productions ha realizado el post-entrenamiento, el refinamiento de cuantizacion, la poda del drafter MTP y el desarrollo del motor Qloth.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. Como innovaciones tecnicas destacables, el modelo soporta un canal de pensamiento nativo de Gemma 4 (etiquetas think) con control de esfuerzo de razonamiento mediante reasoning_budget_tokens, decodificacion especulativa con el drafter MTP, FlashAttention MMA Q4_0 para k_eq_v y un gobernador de VRAM seguro para juegos que ajusta dinamicamente el pool KV x MoE.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja embebida.
- Razonamiento con modo thinking configurable (off, low, medium, high, max) mediante reasoning_budget_tokens.
- Generacion de codigo: el autor reporta 149/164 (90,9 %) en HumanEval+.
- Matematicas y razonamiento de multiples pasos (soporte de agentes y OpenAI Agentic Harness, 17/17 PASS segun el autor).
- Capacidades multilingues con enfasis en japones (72/100 en MMLU-JA) e ingles.
- Recuperacion de informacion en contexto largo: needle retrieval PASS a 35k y 67k tokens.
- Decodificacion especulativa mediante drafter MTP podado para acelerar la generacion.
- Compatibilidad con endpoints OpenAI (endpoints_compatible) y control de esfuerzo de razonamiento al estilo OpenAI API.
- No se menciona soporte de vision, audio ni tool calling explicito en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: con 90,9 % en HumanEval+ y decodificacion especulativa de hasta 488 tok/s en codigo y matematicas, es adecuado para autocompletado y generacion de funciones en un flujo de desarrollo sobre una RTX 3060 12 GB.
- Atencion al cliente en japones: el modelo alcanza 72/100 en MMLU-JA y soporta conversaciones multi-turno con contexto de hasta 512k tokens, lo que permite mantener historiales largos de cliente en un unico contexto.
- Procesamiento de documentos largos: la ventana de hasta 1M tokens con YaRN 4x y needle retrieval PASS a 35k y 67k permite resumir o consultar contratos, manuales o bases de codigo extensas.
- Agentes autonomos multi-paso: el modo thinking con presupuesto de razonamiento y el OpenAI Agentic Harness (17/17 PASS) lo hacen apto para tareas encadenadas con planificacion y verificacion.
- Despliegue en estaciones de trabajo con GPU de consumo: el motor Qloth.cpp con escalado elastico 0-512k y 8 slots paralelos permite servir a varios usuarios simultaneamente en 12 GB de VRAM.
- Coexistencia con juegos y otras aplicaciones GPU: el gobernador de VRAM ajusta dinamicamente el pool KV x MoE, con un modo extra-gentil de 1,5 GiB de margen, adecuado para entornos de escritorio compartidos.
- Razonamiento con control de coste: los niveles de esfuerzo (none, 1024, 4096, 12288 tokens o ilimitado) permiten ajustar latencia y calidad segun la tarea, desde respuestas rapidas hasta analisis profundos.

## Benchmarks y rendimiento

| Benchmark | Qloth-1-Aleph | Referencia |
|---|---|---|
| Suite emparejada | 93/128 | 86/128 (Gemma 4 26B-A4B IQ2_M) |
| HumanEval+ | 149/164 (90,9 %) | no disponible |
| MMLU-JA | 72/100 | no disponible |
| OpenAI Agentic Harness | 17/17 PASS | no disponible |
| Needle retrieval 35k | PASS | no disponible |
| Needle retrieval 67k | PASS | no disponible |
| Decode speed (RTX 3060 12 GB, Qloth.cpp + vp48k + ngram-mod) | 117-240+ tok/s tipico; hasta 488 tok/s en codigo/matematicas | no disponible |

Los datos provienen de las mediciones publicadas por el autor en la model card; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF principal ocupa 9.985 GiB y el drafter 220 MiB; el objetivo declarado es una GPU de 12 GB (RTX 3060 12 GB) con margen para KV y pool MoE.
- GPU recomendadas: RTX 3060 12 GB (sm_86) como referencia medida; RTX 40xx (sm_89) soportada en la compilacion de Qloth.cpp. No se mencionan A100, H100 ni otras GPU de datacenter en la informacion disponible.
- Cabe en GPU de consumo: si, disenado especificamente para 12 GB.
- Opciones de despliegue: Qloth.cpp (recomendado, con escalado elastico y 8 slots paralelos) y llama.cpp estandar (compatible al 100 % con el GGUF principal; el drafter podado requiere Qloth.cpp o el parche qloth_drafter_vocab_prune.patch).
- Latencia y throughput estimados: 117-240+ tok/s tipicos y hasta 488 tok/s en codigo y matematicas en RTX 3060 12 GB con Qloth.cpp, drafter vp48k y ngram-mod.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qloth-1-Aleph | 25,2B totales / ~3,8B activos (MoE) | hasta 512k (1M con YaRN) | 93/128 suite emparejada; 90,9 % HumanEval+ | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it | 26B clase A4B (MoE) | no disponible en la informacion | 86/128 suite emparejada (IQ2_M) | licencia Gemma 4 | safetensors en Hugging Face |
| Gemma 4 26B-A4B IQ2_M (cuantizacion) | 26B clase A4B | no disponible | 86/128 suite emparejada | licencia Gemma 4 | GGUF |

La comparativa se limita al modelo base y su cuantizacion de referencia, ya que no se proporcionan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks y velocidades son mediciones del autor en una RTX 3060 12 GB; no hay verificacion independiente.
- El drafter MTP podado requiere Qloth.cpp o aplicar un parche a llama.cpp; sin el, la decodificacion especulativa no funciona en llama.cpp estandar.
- La cuantizacion mixta IQ2/Q8 implica perdida de precision frente al modelo en safetensors; el propio autor compara contra una referencia ya cuantizada (IQ2_M).
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas especificas.
- Cobertura multilingue documentada para japones e ingles; el resto de idiomas no esta cuantificado.
- La licencia es Apache 2.0 pero el modelo deriva de Gemma 4, con enlace a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial de la licencia base.
- El contexto de 1M tokens requiere YaRN 4x y puede degradar la calidad frente a contextos mas cortos; no se publican metricas a 1M.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion de la comunidad es practicamente inexistente.
- La informacion sobre datos de entrenamiento, composicion del dataset y fases de alineacion no esta disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/twinfox-productions/Qloth-1-Aleph-GGUF
- Modelo base (safetensors): https://huggingface.co/twinfox-productions/Qloth-1-Aleph
- Motor de inferencia Qloth.cpp: https://github.com/TwinFoxOrg/Qloth.cpp
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
