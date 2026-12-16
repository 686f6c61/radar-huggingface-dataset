# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw es una cuantización de precisión mixta ultracompacta del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por TensorFold el 16 de diciembre de 2026. El modelo emplea el esquema de cuantización propietario TFQ6 (TFP6 v6), con un rango de precisión de 0,50 a 4,50 bits por peso (bpw) y una media efectiva de 1,1497 bpw en los pesos de los expertos enrutados del bloque MoE. El objetivo declarado es hacer viable la inferencia de un modelo MoE de gran tamaño en máquinas con 128 GB de memoria unificada, como Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X/GB10 y AMD Strix Halo.

La cuantización reduce los pesos MoE enrutados (`moe_L00..L39.tffp6`) a 73,46 GiB, mientras que los componentes densos, de atención, expertos compartidos y DSpark se mantienen en FP8/BF16 nativo con MXFP4 en el módulo DSpark, sumando 17,17 GiB. El total de pesos activos en RAM/VRAM es de aproximadamente 90,6 GiB, con 94,7 GiB fijados en una Apple M5 Ultra. El módulo Engram (186,6 GiB) se transmite directamente desde NVMe mediante `O_DIRECT`/mmap, sin ocupar RAM.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE de gran escala en hardware de consumo de gama alta con memoria unificada, manteniendo una fidelidad de distribución (KL de 0,3192 en la evaluación FP64 de 48×1024 con 49.104 tokens) y un rendimiento de decodificación de entre 71 y 137 tok/s según la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención densa y expertos compartidos; módulo DSpark (MXFP4) y módulo Engram |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (contexto de inferencia reportado en las pruebas de rendimiento) |
| Tipos de cuantizacion | TFQ6 (TFP6 v6) de precisión mixta, rango 0,50–4,50 bpw, media 1,1497 bpw en MoE enrutado; FP8/BF16 nativo en componentes densos; MXFP4 en DSpark; A8 Hadamard; HDLQ-H + MCKP; Metal 4 Q4a/Q5 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio); ficheros `.tffp6` para el MoE enrutado; FP8/BF16 nativo y MXFP4 para componentes no MoE |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 40 capas de expertos enrutados (`moe_L00..L39`) y componentes densos separados (atención, expertos compartidos y DSpark). La cuantización TFQ6 aplica precisión mixta con un rango de 0,50 a 4,50 bpw, utilizando transformadas Hadamard A8, cuantización LDLQ-H y asignación de precisión mediante MCKP (Multiple-Choice Knapsack Problem). Los ficheros MoE están verificados con XXH64 en 40 de 40 capas. El módulo DSpark (multi-token prediction, `mtp.0..2`) se mantiene en MXFP4, y el módulo Engram (`model-00047/00048`, 186,6 GiB) se transmite desde NVMe sin cargarse en RAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La evaluación de fidelidad se realizó con una métrica KL en FP64 de 48×1024 sobre 49.104 tokens y un vocabulario de 129.280 entradas, comparando las variantes A8, A16 y Metal 4 Q4a/Q5 frente a una perplejidad de referencia de 2,8082.

## Capacidades

- Generación de texto en modo prosa (decodificación de 71,0 tok/s con 1,15 bpw y 78,0 tok/s con 1,00 bpw en M5 Ultra).
- Razonamiento matemático: la prueba con la consulta `311` pasa con 118,8 tok/s (1,15 bpw) y 121,6 tok/s (1,00 bpw).
- Generación de código: decodificación de 124,7 tok/s (1,15 bpw) y 136,9 tok/s (1,00 bpw); KL de código de 0,1186 con Top-1 del 92,53 % (A8).
- Recuperación de contexto largo: prueba needle de 11,5k tokens (`ORBIT-7492-SIGMA`) superada con 94,9 tok/s (1,15 bpw) y 93,9 tok/s (1,00 bpw).
- Prefill de 11,5k tokens a 2.550–2.565 tok/s.
- Soporte de decodificación especulativa mediante el módulo DSpark (multi-token prediction).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local de un MoE de gran escala en estaciones de trabajo con 128 GB de memoria unificada: el modelo cabe en Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X/GB10 y AMD Strix Halo, con 94,7 GiB fijados en M5 Ultra y más de 30 GiB libres, lo que permite ejecutar el modelo sin depender de la nube.
- Asistencia de código en IDE local: con 124,7 tok/s de decodificación de código y un KL de código de 0,1186 (Top-1 del 92,53 %), el modelo es adecuado para autocompletado y generación de funciones en entornos de desarrollo con privacidad de datos.
- Razonamiento matemático y resolución de problemas: la prueba matemática pasa con 118,8 tok/s y un KL de matemáticas de 0,1129 (Top-1 del 93,80 %), lo que lo hace viable para tutores o asistentes de cálculo en local.
- Procesamiento de documentos largos con contexto de 32K: la prueba needle de 11,5k tokens se supera con 94,9 tok/s, permitiendo resumir o consultar documentos extensos sin truncar.
- Despliegue en portátiles de gama alta con 128 GB: la variante de 1,00 bpw ocupa 85,2 GiB fijados y alcanza 136,9 tok/s en código, lo que deja margen para el sistema operativo y otras aplicaciones.
- Evaluación e investigación de técnicas de cuantización extrema: el modelo sirve como referencia reproducible para estudiar el impacto de 1,00–1,15 bpw en la fidelidad KL, la perplejidad y el rendimiento de decodificación en arquitecturas MoE.
- Servicio de generación de texto en estaciones de trabajo compartidas: con prefill de 2.550 tok/s para 11,5k tokens, es adecuado para cargas de trabajo interactivas con prompts largos en entornos de investigación.

## Benchmarks y rendimiento

Evaluación KL en FP64 de 48×1024 (49.104 tokens, vocabulario de 129.280 entradas; perplejidad de referencia 2,8082):

| Modelo | RAM activa | MoE bpw | KL global ↓ | KL código / Top-1 | KL matemáticas / Top-1 | Top-1 ↑ | Top-5 ↑ | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1.15bpw (A8) | ~90,6 GiB | 1,1500 | 0,3192 | 0,1186 / 92,53 % | 0,1129 / 93,80 % | 85,32 % | 97,26 % | 3,3559 (+19,50 %) |
| TFQ Micro 1.15bpw (A16) | ~90,6 GiB | 1,1500 | 0,3206 | 0,1199 / 92,54 % | 0,1154 / 93,62 % | 85,25 % | 97,19 % | 3,3563 (+19,52 %) |
| TFQ Micro 1.15bpw (Metal 4 Q4a/Q5) | 94,7 GiB fijados | 1,1500 | 0,3384 | 0,1231 / 92,42 % | 0,1367 / 93,24 % | 84,72 % | 97,08 % | 3,4061 (+21,29 %) |
| TFQ Micro 1.00bpw (A16) | ~81,2 GiB | 1,0000 | 0,4080 | 0,1516 / 91,01 % | 0,1534 / 92,77 % | 82,74 % | 96,30 % | 3,5824 (+27,57 %) |
| TFQ Micro 1.00bpw (A8) | ~81,2 GiB | 1,0000 | 0,4086 | 0,1520 / 90,96 % | 0,1504 / 92,82 % | 82,82 % | 96,27 % | 3,5858 (+27,69 %) |
| TFQ Micro 1.00bpw (Metal 4 Q4a/Q5) | 85,2 GiB fijados | 1,0000 | 0,4278 | 0,1610 / 90,69 % | 0,1684 / 92,22 % | 82,33 % | 96,09 % | 3,6352 (+29,45 %) |

Rendimiento en vivo en Apple M5 Ultra (TensorFold Metal 4 + DSpark, contexto de 32K):

| Cuantización | RAM fijada | Prefill 11,5k | Decodificación código | Matemáticas (`311`) | Needle 11,5k (`ORBIT-7492-SIGMA`) | Decodificación prosa |
|---|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1.00bpw | 85,2 GiB | 2.565 tok/s (4,48 s) | 136,9 tok/s | 121,6 tok/s (PASS) | 93,9 tok/s (PASS) | 78,0 tok/s |
| TFQ Micro 1.15bpw | 94,7 GiB | 2.550 tok/s (4,51 s) | 124,7 tok/s | 118,8 tok/s (PASS) | 94,9 tok/s (PASS) | 71,0 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~90,6 GiB de pesos activos para la variante de 1,15 bpw; ~81,2 GiB para la variante de 1,00 bpw. En M5 Ultra, la variante de 1,15 bpw fija 94,7 GiB y la de 1,00 bpw fija 85,2 GiB.
- Hardware objetivo declarado: máquinas con 128 GB de memoria unificada, incluyendo Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X/GB10 128 GB y AMD Strix Halo 128 GB.
- El módulo Engram (186,6 GiB) se transmite desde NVMe con `O_DIRECT`/mmap, por lo que se requiere almacenamiento NVMe rápido y suficiente espacio en disco (el repositorio ocupa 300,4 GB).
- GPU de consumo: no cabe en GPU de consumo con 24 GB o menos; requiere memoria unificada de 128 GB o un sistema con suficiente RAM y almacenamiento NVMe.
- Opciones de despliegue: TensorFold (librería `tensorfold`), TensorFold Metal 4 con DSpark en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill de 11,5k tokens a 2.550–2.565 tok/s (4,48–4,51 s); decodificación de 71,0–136,9 tok/s según tarea y cuantización en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw | no disponible | 32K (inferencia) | KL 0,3192; Top-1 85,32 %; 71–125 tok/s en M5 Ultra | MIT | Hugging Face (TensorFold) |
| DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw | no disponible | 32K (inferencia) | KL 0,4080; Top-1 82,74 %; 78–137 tok/s en M5 Ultra | MIT | Hugging Face (TensorFold) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos; los datos de parámetros totales y activos no están disponibles.
- La cuantización a 1,15 bpw introduce una degradación medible: la perplejidad aumenta un 19,50 % respecto a la referencia (2,8082 → 3,3559) y el KL global es de 0,3192; en la variante de 1,00 bpw el aumento de perplejidad es del 27,57 %.
- El módulo Engram (186,6 GiB) requiere transmisión continua desde NVMe, lo que introduce dependencia del rendimiento del almacenamiento y puede afectar a la latencia en cargas que lo invoquen con frecuencia.
- El contexto de inferencia reportado es de 32K; no se dispone de información sobre ventanas de contexto mayores.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- La licencia es MIT, lo que permite uso comercial, pero se recomienda verificar las condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- El modelo está diseñado para hardware con 128 GB de memoria unificada; no es viable en GPU de consumo con 24 GB o menos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
