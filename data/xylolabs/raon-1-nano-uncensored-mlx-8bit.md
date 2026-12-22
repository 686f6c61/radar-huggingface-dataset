# Xylolabs/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de tipo "abliterated" (sin las capas de rechazo) del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. Su objetivo es ofrecer una version ejecutable en Apple Silicon mediante `mlx-lm` con la misma calidad aproximada que los pesos originales en BF16, pero eliminando el bloque MTP (multi-token prediction) del checkpoint base para simplificar la inferencia.

El modelo conserva las capacidades del original: generacion de texto y conversacion en coreano e ingles, con soporte de modo de razonamiento ("thinking", desactivable mediante configuracion). La relevancia practica esta en el desbloqueo de respuestas sin rechazo (se reporta 1,0% en HarmBench-200 y 0,0% en Alpaca-100) manteniendo divergencia KL muy baja frente al BF16 original (0,0062 en Wiki, 0,0164 en Chat y 0,0080 en Held).

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (base: KRAFTON/Raon-1-nano), sin bloque MTP en esta build |
| Parametros totales | no disponible (el recuento de parametros del repo figura como no verificado; el tamano del repo es de 3,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion se realizo con `max_len=8192`) |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors (`mlx`, `safetensors`, `quantized`) |

## Arquitectura y entrenamiento

La build parte de KRAFTON/Raon-1-nano y aplica un proceso de "abliteration" seguido de cuantizacion en 8 bits para el runtime MLX. En esta version se ha eliminado el bloque MTP (multi-token prediction) presente en el modelo base, lo que simplifica la ejecucion con `mlx-lm` a costa de renunciar a la decodificacion especulativa nativa. Los detalles de la arquitectura interna (numero de capas, dimensiones, atencion, etc.) no estan publicados en la informacion disponible.

No se detallan en la model card los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF/DPO). La evaluacion reportada compara los pesos BF16 sin censura frente al base en `lm-evaluation-harness` (greedy, thinking off, `max_len=8192`), mostrando degradaciones minimas (ver seccion de benchmarks).

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo de razonamiento opcional ("thinking"), desactivable con `--chat-template-config '{"enable_thinking": false}'`.
- Razonamiento y matematicas (evaluado con GSM8K, 5-shot: 54,13% estricto / 75,21% flexible).
- Comprension lectora y conocimiento general (MMLU 5-shot: 59,99%).
- Seguimiento de instrucciones (IFEval 0-shot: 75,60% prompt strict / 82,97% inst strict).
- Respuestas sin rechazo (abliterated/uncensored): 1,0% en HarmBench-200 y 0,0% en Alpaca-100.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion de texto en local en Apple Silicon: el formato MLX 8-bit (3,36 GB) permite ejecutar el modelo con `mlx-lm` en Macs con memoria unificada moderada, sin depender de GPU dedicada.
- Chat conversacional en coreano e ingles: el modelo mantiene calidad cercana al BF16 (KL 0,0164 en Chat) y soporta modo thinking desactivable para respuestas directas.
- Investigacion sobre alineacion y seguridad: la variante "uncensored" con metricas de rechazo publicadas (HarmBench-200, Alpaca-100) sirve para estudiar el efecto de la abliteration sobre el comportamiento del modelo.
- Evaluacion comparativa de cuantizaciones: la model card publica KL y top-1 frente al BF16 original, util para validar pipelines de cuantizacion MLX.
- Asistentes de codigo o matematicas de baja latencia: GSM8K 5-shot del 75,21% (flexible) permite tareas de resolucion de problemas sencillos en entornos locales.
- Prototipado de aplicaciones conversacionales en macOS: integracion directa con `mlx_lm.generate` y configuracion de chat template para controlar el modo thinking.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion MLX 8-bit frente al BF16 original (thinking off):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 8-bit | 3,36 GB | 0,006216 / 94,83% | 0,016426 / 93,84% | 0,007997 / 95,27% | 6/7 (BF16: 6/7) | 1,0% / 0,0% |

Capacidad frente al modelo base (BF16, `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03% | 59,99% | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66% / 75,21% | 54,13% / 75,21% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18% | 53,67% | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30% | 68,11% | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82% / 83,81% | 75,60% / 82,97% | -2,22 / -0,84 pp |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 3,4 GB y la build MLX 8-bit pesa 3,36 GB; se requiere al menos esa cantidad mas margen para el contexto y el runtime.
- Hardware objetivo: Apple Silicon (MLX); no se ha publicado soporte ni guia para GPU NVIDIA/AMD en esta build.
- GPU recomendadas: no disponible (el formato MLX esta orientado a chips Apple M-series).
- Despliegue: `mlx-lm` (dependencias indicadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`). No se documenta vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica referencia interna es el propio modelo base KRAFTON/Raon-1-nano en BF16, frente al cual la build MLX 8-bit reporta una divergencia KL de 0,0062 en Wiki y una caida de top-1 de aproximadamente 5 puntos en Wiki (94,83%), manteniendo el mismo numero de respuestas correctas (6/7) en la evaluacion de calidad.

## Limitaciones y advertencias

- Modelo "abliterated/uncensored": se eliminan las capas de rechazo, por lo que puede generar contenido inapropiado o danino; requiere filtros y politicas de uso en produccion.
- Idiomas limitados a coreano e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad mas alla de HarmBench-200 y Alpaca-100.
- La cuantizacion 8-bit introduce divergencia respecto al BF16 (KL hasta 0,0164 en Chat); en tareas sensibles a precision conviene validar con el checkpoint original.
- Esta build elimina el bloque MTP del modelo base, por lo que no dispone de decodificacion especulativa nativa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso de un modelo sin censura puede implicar riesgos legales o de reputacion que deben evaluarse.
- El recuento de parametros no esta verificado; no se deben inferir requisitos de VRAM a partir de ese dato.
- Dependencia de MLX limita el despliegue a entornos Apple Silicon; no hay soporte documentado para CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafico KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafico top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-8bit/blob/main/LICENSE
