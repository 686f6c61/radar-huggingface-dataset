# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.7GB es una version cuantizada del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen. La cuantizacion ha sido realizada por el usuario shinmegamiboson mediante la herramienta LookAtMyQuant, un compilador de cuantizacion post-entrenamiento que reduce los pesos originales de 69,0 GB (solo transformer, 111,0 GB incluyendo la tabla n-gram de 160 millones de filas y el embedding de entrada) hasta 14,7 GB en memoria y 21,69 GB en disco, sin reentrenamiento ni fine-tuning.

El modelo esta disenado para ejecutarse en equipos con 24 GB de RAM (Macs Apple Silicon) o GPUs NVIDIA de 16 a 24 GB de VRAM, ofreciendo un punto de equilibrio entre precision y huella de memoria. Segun la model card, alcanza un 88,59% de precision combinada en un benchmark de razonamiento largo de 263 items, comparable al 87,07% del modelo original en 16 bits, y genera 67,78 tokens por segundo en una NVIDIA H100.

La relevancia actual radica en que permite desplegar un modelo MoE de 35 mil millones de parametros en hardware de consumo, con soporte para runtime MLX (Apple Silicon) y CUDA (NVIDIA), incluyendo un drafter especulativo de 51,9 MB para decodificacion acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 35B (segun nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant mixed-precision (compilador de cuantizacion post-entrenamiento); builds disponibles de 19,1 GB, 14,7 GB, 11,4 GB, 5,3-13,5 GB split, 3,5-10,6 GB mobile split |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | Formato propietario LookAtMyQuant (runtime trellis); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35 mil millones de parametros totales y 3 mil millones activos por token. La cuantizacion se ha realizado con LookAtMyQuant, un compilador de cuantizacion post-entrenamiento que aplica un planificador de precision mixta guiado por sensibilidad sobre las 40 capas del transformer. El proceso no implica reentrenamiento ni fine-tuning: se comprime directamente el modelo original.

La innovacion tecnica principal es el uso de una tabla n-gram en disco de 7,07 GB (v2, con 100 millones de tokens contados) que ocupa 0 MB adicionales de RAM y mejora el recuerdo factual en tareas como PopQA y SimpleQA. El modelo tambien soporta decodificacion especulativa mediante un drafter de 51,9 MB en 4 bits, que segun la model card es lossless y alcanza 1,87 tokens por paso de verificacion. La divergencia KL de siguiente token frente al original en trazas de razonamiento de 0 a 16K tokens es de 0,0495 nats por token.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Razonamiento matematico: la model card reporta resultados en AIME 2024+2025 (80,00%) y MATH-500 Level 5 (98,51%).
- Razonamiento cientifico: GPQA Diamond con 75,00% de acierto.
- Razonamiento de largo contexto: auditoria y seguimiento multi-hop en ventanas de 8K a 32K tokens (98,61%).
- Modo de pensamiento (thinking mode) con presupuesto de razonamiento configurable (14.336 tokens en las evaluaciones).
- Recuerdo factual mejorado mediante tabla n-gram en disco (PopQA y SimpleQA).
- Decodificacion especulativa con drafter de 4 bits para acelerar la generacion.
- Soporte de runtime MLX (Apple Silicon) y CUDA (NVIDIA).
- No se menciona soporte de tool calling, function calling, vision, audio ni capacidades de agentes en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido en entornos educativos o de investigacion: el modelo obtiene un 80,00% en AIME 2024+2025 y un 98,51% en MATH-500 Level 5, lo que lo hace adecuado para resolver problemas de competicion y explicar pasos intermedios con modo thinking.
- Analisis de documentos largos con razonamiento multi-hop: su rendimiento del 98,61% en auditoria y seguimiento de 8K a 32K tokens permite tareas de verificacion de consistencia en contratos, informes o articulos extensos.
- Despliegue en estaciones de trabajo con GPU de consumo: con 14,7 GB en memoria cabe en GPUs NVIDIA de 16 a 24 GB (por ejemplo, RTX 4090) y en Macs de 24 GB, lo que facilita prototipado local sin infraestructura cloud.
- Generacion de texto conversacional en ingles: el modelo esta orientado a text-generation y conversational, adecuado para asistentes de chat en ingles con contexto de razonamiento largo.
- Aceleracion de inferencia mediante decodificacion especulativa: el drafter de 51,9 MB permite reducir latencia en produccion sin perdida de precision (lossless segun la model card).
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece multiples builds (19,1 GB, 14,7 GB, 11,4 GB, splits) con metricas de precision y divergencia KL, util para investigadores que estudian el trade-off entre memoria y calidad.
- Recuerdo factual en dominios especificos: la tabla n-gram en disco mejora PopQA (26,7% en entidades raras) y SimpleQA (29,0% combinado), util para tareas de recuperacion de hechos en ingles.

## Benchmarks y rendimiento

Evaluacion en el suite de razonamiento largo de 263 items (reasoning_effort="high", presupuesto de thinking de 14.336 tokens):

| Benchmark | Este build (14,7 GB RAM) | Unsloth UD-Q2_K_XL (16,16 GB RAM) | Original 16-bit (69,0 GB RAM) |
|---|---:|---:|---:|
| AIME 2024 + 2025 (60 problemas, % correcto) | 80,00% | 78,33% | 78,33% |
| MATH-500 Level 5 (67 problemas, % correcto) | 98,51% | 100,00% | 97,01% |
| GPQA Diamond (64 problemas, % correcto) | 75,00% | 70,31% | 71,88% |
| 8K-32K Multi-Hop Audit & Tracking (72 items, % correcto) | 98,61% | 98,61% | 98,61% |
| Combined 263-item score (% correcto) | 88,59% | 87,45% | 87,07% |

Otras metricas reportadas:

| Metrica | Valor |
|---|---:|
| Divergencia KL siguiente token (0-16K, nats/token) | 0,0495 |
| PopQA + SimpleQA (300 items held-out) | 29,0% |
| PopQA entidades raras | 26,7% |
| Velocidad en NVIDIA H100 (512 tokens) | 67,78 tokens/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 14,7 GB en memoria (21,69 GB en disco, incluyendo 7,07 GB de tablas n-gram y embedding en disco).
- GPU recomendadas: NVIDIA H100 (80 GB) reportada con 67,78 tokens/s; el modelo esta indicado para GPUs NVIDIA de 16 a 24 GB.
- Cabe en GPU de consumo: si, en GPUs de 16 a 24 GB (por ejemplo, RTX 4090) y en Macs Apple Silicon de 24 GB.
- Opciones de despliegue: runtime LookAtMyQuant (libreria trellis) con soporte para Apple Silicon MLX y NVIDIA CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 67,78 tokens/s en NVIDIA H100 con 512 tokens generados, sin draft model, tras warmup; con el drafter de 51,9 MB se reportan 1,87 tokens por paso de verificacion (lossless).

## Comparativa con modelos similares

| Modelo | Parametros | Memoria | Precision combinada (263 items) | Divergencia KL (nats/token) | Licencia |
|---|---|---:|---:|---:|---|
| Este build (14,7 GB) | 35B totales / 3B activos | 14,7 GB | 88,59% | 0,0495 | no disponible |
| LookAtMyQuant 19,1 GB | 35B totales / 3B activos | 19,1 GB | 90,11% | 0,0206 | no disponible |
| LookAtMyQuant 11,4 GB | 35B totales / 3B activos | 11,4 GB | 85,17% | 0,0922 | no disponible |
| Unsloth UD-Q2_K_XL (GGUF) | 35B totales / 3B activos | 16,16 GB | 87,45% | no disponible | no disponible |
| Original 16-bit | 35B totales / 3B activos | 69,0 GB | 87,07% | 0,0000 (referencia) | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (idiomas: en); no se reporta soporte multilingue.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial.
- El formato de pesos es propietario (runtime trellis de LookAtMyQuant), lo que limita la portabilidad a otros ecosistemas de inferencia como llama.cpp, vLLM u Ollama.
- La cuantizacion introduce divergencia respecto al original (0,0495 nats/token en 0-16K), con posible degradacion en tareas fuera de los benchmarks evaluados.
- El rendimiento en PopQA y SimpleQA es bajo en terminos absolutos (29,0% combinado, 26,7% en entidades raras), lo que indica riesgo de alucinacion en recuerdo factual.
- La longitud de contexto no esta especificada en la informacion disponible; los benchmarks cubren hasta 32K tokens, pero no se confirma el maximo soportado.
- El modelo depende de una tabla n-gram en disco de 7,07 GB; el despliegue requiere gestionar ese almacenamiento adicional.
- No se mencionan capacidades de tool calling, agentes, vision ni audio; no deben asumirse en produccion.
- Los datos de velocidad (67,78 tokens/s) corresponden a una H100; el rendimiento en GPUs de consumo o Macs no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Comparativa de builds: https://lookatmyquant.com/qwen4/
- Build 14,0 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Build 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Build 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Build split 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Build mobile split 3,5-10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo 4-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
