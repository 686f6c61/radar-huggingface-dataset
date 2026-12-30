# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-5.40bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-v2-5.40bpw es una cuantizacion EXL3 de Qwen4-35B-A3B, un modelo MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos. La cuantizacion la publica el usuario spiritbuun bajo la serie EXL3-KFC v2 (Kronecker-Fisher Calibrated EXL3, generacion 2), disenada para reducir el consumo de VRAM manteniendo la fidelidad en tareas agenticas y de tool calling. El checkpoint usa 5,40 bits por peso (bpw), ocupa 22,52 GiB de VRAM en el decodificador de texto y 24,56 GiB incluyendo embeddings, vision encoder y cabeza especulativa MTP.

Es relevante porque el autor reporta que esta cuantizacion iguala o supera al checkpoint oficial Qwen4-35B-A3B-FP8 (34,32 GiB de VRAM) con unos 11,8 GiB menos de VRAM en el mismo rango de metricas de divergencia KL. El modelo esta pensado para despliegue local en GPUs de consumo y semi-profesionales mediante motores EXL3 compatibles con expertos MoE de bits medios y mixtos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4), con MTP (multi-token prediction) y PLE (ngram embedding) |
| Parametros totales | 35B (nominal); 13.176.971.155 parametros en los tensores del repo segun metadatos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con trellis `mul1`, K mixto por experto y expertos MoE de bits medios (2,5 / 3,5 bpw); este repo a 5,40 bpw; lm_head a K=8; embed_tokens y vision encoder en BF16; PLE en ng8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 40 capas, con 35B parametros totales y 3B activos por token. La cuantizacion EXL3-KFC v2 aplica calibracion Kronecker-Fisher sobre los tensores trellis de EXL3, con K mixto por experto y soporte de expertos MoE en bits medios (2,5 y 3,5 bpw). El checkpoint conserva un lm_head de alta precision con K=8, embed_tokens en BF16, el encoder de vision en BF16 (model.visual, 0,83 GiB) y una tabla PLE (ngram_embedding.safetensors) de 20,80 GB en RAM de host, cuantizada en ng8 (19,37 GiB, aproximadamente la mitad que en BF16).

La version v2 amplia el pipeline de calibracion a cargas agenticas multi-turno y de tool calling sin penalizar el dominio general. Segun el autor, con la misma VRAM de nucleo que v1 (14,86 GiB en el tier 3,50 bpw) se obtiene un 21,9% menos de KLD medio en un panel agentico fuera de distribucion (48 trazas de Claude Code, OpenHands y APIGen-MT), un 20,5% menos en KLD de las etiquetas think de tool call y un 34,3% menos en trazas de Claude Code; en el conjunto sealed_v3_140 de siete dominios generales mejora un 3,4% la KLD mediana, un 4,7% la KLD media y reduce un 15,6% los flips severos (m>2). Cada tier incluye una cabeza de borrador especulativo MTP destilada on-policy de 254 MiB, con una tasa de aceptacion alfa(T=0,6) del 74,5-75,0%.

## Capacidades

- Generacion de texto conversacional en pipeline text-generation.
- Razonamiento y tool calling: el modelo base esta etiquetado como agentic y tool-calling, con etiquetas think en las trazas de tool call evaluadas por el autor.
- Soporte de agentes y razonamiento multi-paso, con fidelidad calibrada especificamente sobre trazas de Claude Code, OpenHands y APIGen-MT.
- Vision: el checkpoint incluye el encoder de vision BF16 (model.visual) del modelo base.
- Decodificacion especulativa MTP integrada en motores compatibles (buun-llama-cpp, llamAmpere, REXL3).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion locales: el modelo puede ejecutar ciclos multi-paso de edicion de codigo y llamadas a herramientas en entornos tipo Claude Code u OpenHands; la calibracion v2 reduce un 34,3% la KLD en trazas de Claude Code respecto a v1, lo que lo hace adecuado para pipelines agenticos en estacion de trabajo con 24,56 GiB de VRAM.
- Servidor de tool calling en produccion interna: con soporte de function calling y etiquetas think, puede gestionar peticiones estructuradas desde una API compatible con llama-server (`--jinja`) en GPUs de 24-32 GB.
- Asistente de codigo con vision: al conservar el encoder de vision en BF16, puede procesar capturas de pantalla o diagramas junto con texto para tareas de depuracion o documentacion.
- Inferencia de bajo coste en GPU de consumo: el tier 5,40 bpw cabe en una RTX 4090 de 24 GB (24,56 GiB completos) y permite servir un MoE de 35B con 3B activos, con throughput alto gracias a la decodificacion especulativa MTP.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas de KLD, flips y SLQ EAR@10 frente a FP8 oficial y otras cuantizaciones (EXLR8 v3, FITQ 2.0, Unsloth UD), util para decidir el tier adecuado en un despliegue.
- Despliegue en servidores con RAM de host abundante: la tabla PLE de 20,80 GB reside en RAM del host (0 VRAM), lo que permite liberar VRAM para el decodificador y el contexto en maquinas con ~21 GiB de RAM libre.

## Benchmarks y rendimiento

Datos publicados por el autor para el tier 5,40 bpw (este repo) y comparacion con el checkpoint oficial FP8:

| Metrica | EXL3-KFC v2 5.40 bpw (22,52 GiB core) | Qwen4-35B-A3B-FP8 oficial (34,32 GiB core) |
|---|---|---|
| sealed140 KLD mediana (↓) | 0,004964 | 0,00779 |
| sealed140 KLD media (↓) | 0,01969 | 0,02840 |
| Flips p>=0,90 (↓) | 0,020% | 0,039% |
| OOD Agentic KLD (↓) | 0,02889 | no disponible |
| SLQ EAR@10 (↑) | 95,98% | no disponible |

Segun el autor, el tier 5,40 bpw reduce la KLD mediana del FP8 oficial un 36,3% y los flips p>=0,90 un factor 2,0 con 11,8 GiB menos de VRAM de nucleo. El conjunto de evaluacion sealed_v3_140 usa 140 documentos retenidos de 2.048 tokens (286.580 tokens en total). No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de nucleo (decodificador de texto de 40 capas + lm_head): 22,52 GiB.
- VRAM completa: 24,56 GiB, incluyendo embed_tokens BF16 (0,95 GiB), model.visual BF16 (0,83 GiB) y MTP destilado (0,25 GiB).
- RAM de host: aproximadamente 21 GiB para la tabla PLE ng8 (ngram_embedding.safetensors, 20,80 GB) fuera de GPU.
- GPU recomendadas: RTX 4090 (24 GB) al limite con 24,56 GiB completos; A100 40/80 GB, H100, RTX 6000 Ada y GPUs de 32 GB con margen. En GPUs de 24 GB puede requerirse offload parcial de embed_tokens o vision.
- Opciones de despliegue: buun-llama-cpp (llama-server con `-ngl 99 -fa on --jinja --spec-type draft-mtp`), llamAmpere y REXL3; todos con soporte de K mixto por experto y expertos MoE de bits medios.
- Latencia y throughput: no disponible como cifra absoluta; el autor reporta una tasa de aceptacion MTP alfa(T=0,6) del 74,5-75,0% en el tier, lo que reduce el numero de pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD mediana sealed140) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXL3-KFC v2 5.40 bpw (este repo) | 35B totales / 3B activos | no disponible | 0,004964 | Apache 2.0 | Hugging Face, 22,52 GiB core |
| EXL3-KFC v2 4.50 bpw | 35B / 3B | no disponible | 0,006052 | Apache 2.0 | Hugging Face, 18,72 GiB core |
| Qwen4-35B-A3B-FP8 oficial | 35B / 3B | no disponible | 0,00779 | Apache 2.0 | Hugging Face, 34,32 GiB core |
| EXL3-KFC v2 6.25 bpw | 35B / 3B | no disponible | 0,004553 | Apache 2.0 | Hugging Face, 26,52 GiB core |

El tier 4,50 bpw supera al FP8 oficial en todas las metricas reportadas con 15,6 GiB menos de VRAM de nucleo; el tier 5,40 bpw anade margen de fidelidad con 22,52 GiB. Otras cuantizaciones mencionadas por el autor (EXLR8 v3, FITQ 2.0, Unsloth UD) no tienen cifras detalladas en la informacion disponible.

## Limitaciones y advertencias

- La evaluacion de calidad se basa en metricas de divergencia KL y flips sobre conjuntos retenidos del autor, no en benchmarks estandar de razonamiento o codigo; no hay datos de MMLU, HumanEval ni GSM8K.
- La cuantizacion a 5,40 bpw introduce perdida respecto al modelo base en BF16; el autor reporta un 0,020% de flips p>=0,90 en sealed140, pero no se cuantifica el impacto en tareas fuera de ese conjunto.
- Requiere motores EXL3 especificos (buun-llama-cpp, llamAmpere, REXL3) con soporte de K mixto por experto y bits medios; no es compatible con llama.cpp estandar, vLLM ni Ollama sin soporte EXL3.
- La tabla PLE de 20,80 GB debe residir en RAM de host; maquinas con menos de ~21 GiB de RAM libre no podran cargarla.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-30; no hay validacion independiente de la comunidad.
- Idiomas soportados y longitud de contexto no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos del modelo base Qwen4-35B-A3B no estan cuantificados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse en su repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-5.40bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 2.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-2.50bpw
- Tier 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw
- Tier 4.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw
- Tier 6.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
