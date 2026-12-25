# Soulfate24/LFM3-Audio-2B-DSpark-Paretrix-GGUF

## Resumen

LFM3-Audio-2B-DSpark-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo LiquidAI/LFM3-Audio-2B, publicada por el usuario Soulfate24 bajo el marco Paretrix Quantization Suite. El modelo base es un modelo multimodal any-to-any (texto y audio) de LiquidAI con 1.728.801.600 parametros, disenado para despliegue en el borde (edge) y conversacion multilingue. Esta publicacion no crea un modelo nuevo, sino que reempaqueta los pesos en cuantizaciones optimizadas para llama.cpp con el objetivo de reducir el uso de memoria y acelerar la inferencia.

La aportacion tecnica clave es la planificacion de cuantizacion activacion-consciente por clase de tensor (knapsack exacto a partir de mediciones de perplejidad, KLD y divergencia top-p frente a los logits BF16), lo que produce una escalera de 13 niveles de calidad que va de 1761 MiB a 738 MiB. Ademas, el repositorio incluye un draft de decodificacion especulativa DSpark (`dspark-lite32K`), de 142 MiB, entrenado sobre el propio modelo, con ganancias medidas de entre 1,78x y 1,95x.

Es relevante ahora porque permite ejecutar un modelo de audio conversacional de ~1,7B en GPUs de consumo (por ejemplo, una RTX 4060 de 8 GB) manteniendo un control cuantitativo del degradado de calidad, algo necesario para prototipado e investigacion sobre modelos speech-to-speech en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base se etiqueta como `liquid`, `lfm3`, `custom_code`; no se especifica la arquitectura interna) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el draft DSpark usa una ventana de 32.768 tokens segun el autor) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx y niveles Paretrix Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc |
| Idiomas soportados | en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh |
| Licencia | lfm1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (libreria declarada: transformers) |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM3-Audio-2B, pertenece a la familia LFM3 de LiquidAI y se presenta con etiquetas `liquid`, `lfm3`, `audio`, `speech`, `edge` y `conversational`. No se proporcionan detalles en la informacion disponible sobre la arquitectura interna (transformer, hibrida o MoE), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. El repositorio se marca con `custom_code`, lo que indica que requiere codigo personalizado del modelo base para su carga en transformers.

Lo que si esta documentado es el proceso de cuantizacion y el modulo especulativo. Paretrix parte de cuatro configuraciones base (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, mide el impacto de moverla a cada tipo frente a los logits BF16; despues planifica cada nivel mediante un knapsack exacto y decide si el plan sustituye al nivel vigente segun un duelo en el regimen de veredicto (contexto 4096 x 8). La medicion de los niveles se resume en la siguiente tabla, reproducida de la model card:

| Modelo | MiB | PPL | Delta PPL | KLD | RMS delta p | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 11.1795 | +0.0080 | 0.0009 | 0.77% | 98.1% |
| Fidelity-48pc | 1594 | 11.2026 | +0.0310 | 0.0014 | 0.94% | 97.7% |
| Precision-42pc | 1397 | 11.2078 | +0.0362 | 0.0027 | 1.30% | 96.9% |
| Q6_K-imx (stock) | 1362 | 11.2022 | +0.0306 | 0.0031 | 1.39% | 96.7% |
| Quality-36pc | 1210 | 11.2291 | +0.0576 | 0.0061 | 1.98% | 95.9% |
| Q5_K_M-imx (stock) | 1200 | 11.2530 | +0.0815 | 0.0072 | 2.14% | 95.3% |
| Compact-33pc | 1115 | 11.2956 | +0.1240 | 0.0114 | 2.70% | 93.9% |
| Mini-30pc (recomendado) | 1021 | 11.3771 | +0.2055 | 0.0187 | 3.52% | 92.5% |
| IQ4_XS-imx (stock) | 957 | 11.6529 | +0.4813 | 0.0361 | 4.85% | 90.0% |
| Nano-27pc | 927 | 11.5574 | +0.3858 | 0.0324 | 4.73% | 90.1% |
| Pico-24pc | 833 | 11.6893 | +0.5177 | 0.0584 | 6.18% | 86.9% |
| IQ3_M-imx (stock) | 829 | 11.7742 | +0.6026 | 0.0832 | 7.40% | 85.1% |
| Femto-21pc | 738 | 12.2673 | +1.0958 | 0.1082 | 8.66% | 83.4% |

El draft DSpark (`dspark-lite32K-Paretrix-Balanced.gguf`, 142 MiB) se genero con `16_dspark-generator.py` a traves del modulo de lenguaje del modelo, partiendo del draft Lite de LFM3-1.7B y entrenando sobre las propias respuestas del modelo a prompts de texto, con un readout sobre los 32.768 tokens mas escritos (`d2t`). Su fuente es `dspark-lite32K-BF16.gguf`. El autor indica que LiquidAI no publica un draft DSpark para este modelo.

## Capacidades

- Generacion de texto y conversacion de extremo a extremo (pipeline `any-to-any`, con audio y texto).
- Procesamiento de habla: el modelo esta etiquetado como `audio`, `speech` y `conversational`, orientado a interaccion conversacional.
- Capacidades multilingues: 18 idiomas (en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh).
- Decodificacion especulativa: el repositorio incluye un draft entrenado por el propio autor, que funciona con llama.cpp mediante `--spec-type draft-dspark`.
- Compatibilidad con llama.cpp y cuantizacion GGUF (etiqueta `endpoints_compatible`).
- No disponible: soporte de tool calling, function calling, agentes o modo thinking no se documenta en la informacion proporcionada.
- No disponible: capacidades de vision, codigo o matematicas no se documentan.

## Casos de uso

- Atencion al cliente conversacional en el borde: el modelo Cabe en GPUs de consumo en niveles como Mini-30pc (1021 MiB) o Nano-27pc (927 MiB), lo que permite desplegar asistencia de voz en una estacion local o en un portatil con GPU.
- Prototipado de asistentes de voz multilingues: con 18 idiomas soportados, sirve para validar conversaciones habladas en estudios de investigacion sin depender de APIs en la nube.
- Servicios de reconocimiento y respuesta de audio (speech-to-speech) en entornos con elixir de baja latencia: la decodificacion especulativa con el draft DSpark reduce el tiempo por token, relevante para conversacion interactiva.
- Generacion de texto en ingles y otros idiomas en aplicaciones de borde: el modelo puede usarse como base para tareas de texto cuando el audio no es el foco, eligiendo un nivel de cuantizacion segun la memoria disponible.
- Evaluacion comparativa de cuantizaciones: la escalera Paretrix permite a investigadores medir el degradado real de perplejidad, KLD y divergencia top-p entre niveles, util para estudiar cuantizacion activacion-consciente.
- Inferencia local en CI o entornos sin GPU dedicada: niveles como Femto-21pc (738 MiB) permiten ejecutar el modelo en hardware modesto para pruebas de humo y validacion de pipelines.
- Despliegue con llama.cpp en produccion: `llama-server` con el draft y KV q8_0 o q5_1 ofrece throughput de entre 225 y 252 t/s medido en RTX 4060 (ver Benchmarks).

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) sino metricas de fidelidad de cuantizacion y throughput. No se han publicado resultados de benchmarks de tareas estandar en la informacion disponible.

Mediciones de fidelidad (reproducidas de la model card):

| Version | MiB | PPL | KLD | RMS delta p | top-p |
|---|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 11.1795 | 0.0009 | 0.77% | 98.1% |
| Mini-30pc (recomendado) | 1021 | 11.3771 | 0.0187 | 3.52% | 92.5% |
| IQ4_XS-imx (stock) | 957 | 11.6529 | 0.0361 | 4.85% | 90.0% |
| Nano-27pc | 927 | 11.5574 | 0.0324 | 4.73% | 90.1% |
| Femto-21pc | 738 | 12.2673 | 0.1082 | 8.66% | 83.4% |

Rendimiento del draft DSpark frente a Mini-30pc, medido en RTX 4060 8 GB con llama.cpp build 13415, prefijo de 16.000 tokens (`-c 16384`), chat template activo y `--spec-draft-n-max 5`:

| Objetivo | Draft | Modulo | KV q8_0 | KV q5_1 |
|---|---|---:|---:|---:|
| LFM3-Audio-2B Mini-30pc | dspark-lite32K | 142 MiB | 252,7 t/s (x1,78) | 225,8 t/s (x1,95) |

El autor advierte que estas mediciones corresponden a prompts de texto y que se realizo un sweep por celda.

## Requisitos de hardware

- VRAM estimada (solo pesos, segun nivel de cuantizacion): desde 738 MiB (Femto-21pc) hasta 1761 MiB (Q8_0); el repositorio completo ocupa 10,2 GB.
- Draft DSpark: 142 MiB adicionales en el nivel Paretrix-Balanced.
- GPUs recomendadas: no disponible como recomendacion explicita; el autor mide sobre una RTX 4060 de 8 GB.
- Cabe en GPU de consumo: si; los niveles Mini-30pc (1021 MiB), Nano-27pc (927 MiB), Pico-24pc (833 MiB) y Femto-21pc (738 MiB) sumados al draft de 142 MiB y a la cache KV caben holgadamente en una RTX 4060 de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y ecosistema GGUF; el repo declara `endpoints_compatible`. No se documenta compatibilidad con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 252,7 t/s con KV q8_0 (x1,78) y 225,8 t/s con KV q5_1 (x1,95) usando Mini-30pc mas el draft en RTX 4060 8 GB a prefijo de 16.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LiquidAI/LFM3-Audio-2B | 1.728.801.600 | No disponible | Perplejidad BF16 de referencia (no publicada) | lfm1.0 | Hugging Face (modelo base) |
| Este repo (Mini-30pc) | 1.728.801.600 | No disponible | PPL 11,3771; KLD 0,0187; 252,7 t/s con draft en RTX 4060 | lfm1.0 | Hugging Face (GGUF, 10,2 GB) |
| IQ4_XS-imx (stock) | 1.728.801.600 | No disponible | PPL 11,6529; KLD 0,0361 | lfm1.0 | Incluido en el mismo repo |

La comparativa con modelos externos de la misma categoria no esta disponible en la informacion proporcionada. El dato relevante es que, a igualdad de presupuesto de archivo, los niveles Paretrix superan a las cuantizaciones stock equivalentes: por ejemplo, Mini-30pc (1021 MiB, PPL 11,3771, KLD 0,0187) domina a IQ4_XS-imx (957 MiB, PPL 11,6529, KLD 0,0361) con solo 64 MiB mas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un modelo conversacional de texto y audio, el riesgo existe y debe evaluarse en produccion.
- Longitud de contexto: no disponible para el modelo principal; el draft se entrena sobre una ventana de 32.768 tokens, lo que no garantiza que el modelo objetivo soporte ese contexto.
- Idiomas: los 18 idiomas listados no implican igual calidad; la model card no ofrece evaluaciones por idioma.
- Licencia: lfm1.0 (etiquetada como `other`); las restricciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el archivo LICENSE antes de desplegar.
- Dependencia de codigo personalizado: el modelo base sta etiquetado como `custom_code`, por lo que la carga en transformers puede requerir codigo especifico y no garantiza portabilidad directa.
- El draft DSpark solo se ha evaluado con prompts de texto y una unica pasada por celda; no hay garantia de las ganancias en audio.
- Los niveles por debajo de Nano-27pc (Pico-24pc, IQ3_M-imx, Femto-21pc) presentan degradados notables (KLD de 0,058 a 0,108, RMS delta p de 6,18% a 8,66%), por lo que no son adecuados para tareas sensibles a la fidelidad.
- El repo no documenta evaluaciones de calidad de audio (WER, MOS) ni de tareas de habla.

## Enlaces

- Repositorio HF: https://huggingface.co/Soulfate24/LFM3-Audio-2B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Script del draft: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite (archivo `16_dspark-generator.py`)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE del repositorio de LiquidAI/LFM3-Audio-2B
