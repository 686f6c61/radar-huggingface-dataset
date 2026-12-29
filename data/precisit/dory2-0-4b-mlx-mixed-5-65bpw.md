# precisit/Dory2.0-4B-MLX-Mixed-5.65bpw

## Resumen

Dory2.0-4B-MLX-Mixed-5.65bpw es una cuantizacion mixta de precision en formato MLX del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario precisit el 26 de diciembre de 2026 y orientada a ejecucion en Apple Silicon mediante la libreria mlx-vlm. El modelo base es un hibrido con arquitectura de transformer recurrente ("looped"): 14 capas de entrada, 24 capas recurrentes compartidas que se ejecutan entre 1 y 4 veces por token (k = 1..4) y 14 capas de salida, con un total de aproximadamente 4.116 millones de parametros.

La cuantizacion concreta de esta ficha emplea la metodologia SegKGB v2.5 con conciencia del bucle (loop-aware) y precision mixta: 263 modulos cuantizables asignados entre 3 y 8 bits (mas una capa mxfp4), manteniendo en BF16 los tensores estructurales y las proyecciones de control/gating sensibles. El resultado es un payload de 2.905.606.784 bytes (2,71 GiB, 5,65 bits efectivos por peso) que cabe en un Mac de 8 GB o superior y que, segun la model card, reduce la divergencia KL a 16K tokens de 0,08349 (cuantizacion uniforme de 4 bits) a 0,03730, acercandose al modelo NVFP4 de NVIDIA (0,03534) con 550 MiB menos de tamano.

Su relevancia radica en ofrecer una alternativa de cuantizacion para un modelo cuya arquitectura recurrente penaliza especialmente la cuantizacion ingenua: al ejecutarse el nucleo recurrente cuatro veces por token, los errores de cuantizacion se acumulan de forma recursiva, por lo que proteger los modulos recurrentes con bits intermedios (5 y 6 bits) resulta mas eficiente que saltar de 4 a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido recurrente ("looped"): 14 capas de entrada, 24 capas recurrentes compartidas ejecutadas k = 1..4 veces, 14 capas de salida; Householder-3 Gated DeltaProduct, NoPE GQA y MLP con activacion relu² |
| Parametros totales | 4.116.202.816 (segun la model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE; la ejecucion variada es por numero de bucles, no por expertos) |
| Longitud de contexto | no disponible de forma explicita (la evaluacion de fidelidad se realiza a 16.352 tokens; NoPE en la atencion) |
| Tipos de cuantizacion | Cuantizacion mixta MLX (SegKGB v2.5, k = 4 loop-aware) con asignaciones 3@128, 3@64, 4@128, 4@64, 5@64, 6@64, 8@64 y mxfp4@32; 5,65 bits efectivos por peso; tensores de control y estructurales en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (declarada como "other" en los metadatos; enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | MLX safetensors (2,71 GiB de payload; repositorio de 2,9 GB) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-Labs-Dory2.0-4B, es un transformer hibrido con nucleo recurrente: 14 capas de entrada seguidas de 24 capas compartidas que se aplican k veces por token (de 1 a 4) y 14 capas de salida. Combina modulos Householder-3 Gated DeltaProduct en el mixer, atencion NoPE con GQA y un MLP con activacion relu². La consecuencia de este diseno es que la capacidad de razonamiento escala de forma elastica en tiempo de inferencia sin anadir parametros: aumentar k implica mas computo por token, no mas pesos. Existen componentes adicionales de condicionamiento del bucle (loop_conditioning, loop_conditioner, loop_seam) y proyecciones de gating (adapter_gate, beta_head, gamma_head, gate_head) que se mantienen en BF16 en esta cuantizacion.

Esta ficha no es el modelo base, sino una cuantizacion realizada por precisit con su herramienta smt para mlx-vlm (>= 0.8.6). El proceso calibro los 263 modulos cuantizables con reproduccion exacta de prefijos multi-bucle a k = 4 sobre datos de ingles, codigo y matematicas, y asigno los bits mediante programacion dinamica GCD exacta y busqueda minimax en tres ejes. Se mantuvieron en BF16 205 proyecciones de control/gating y 306 tensores estructurales (23 conv1d de rango 3, 77 RMSNorms, 47 vectores 1D y 159 sesgos). La distribucion resultante por bloque es 5,51 bits efectivos en entrada (1x), 5,60 en el nucleo recurrente compartido (4x) y 5,45 en salida (1x). No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento elastico en inferencia: el coste por token puede ajustarse variando el numero de bucles k entre 1 y 4, de modo que mas bucles implican mayor precision a cambio de menor velocidad.
- Capacidad de codigo y matematicas, segun la calibracion del proceso de cuantizacion (dominios incluidos en la evaluacion: ingles, codigo, recent2026 y sv).
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-vlm.
- Soporte en la arquitectura base de modulos de condicionamiento de bucle y gating.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Multilingue limitado al ingles segun los metadatos del repositorio.

## Casos de uso

- Despliegue local en portatiles Apple Silicon de gama media: con 2,71 GiB de payload y 4,09 GiB de RAM maxima a k = 4 (medido en M5 Pro de 64 GB), el modelo cabe en un Mac de 8 GB o superior, lo que permite prototipado de asistentes conversacionales sin GPU dedicada.
- Razonamiento con presupuesto de computo variable: en una app de analisis o resolucion de problemas, se puede usar k = 1 para consultas rapidas (mayor throughput) y k = 4 para consultas complejas, aprovechando la elasticidad del nucleo recurrente sin cambiar de modelo.
- Generacion de codigo asistida en local: la model card reporta una fidelidad Top-1 del 94,55% en el dominio de codigo frente a BF16 (KLD 0,01775), lo que lo hace adecuado para autocompletado y explicacion de fragmentos en entornos de desarrollo sin conexion.
- Evaluacion e investigacion de tecnicas de cuantizacion: al publicarse toda la familia de tiers (4,70, 5,65, 6,80 y 8,76 bpw) con metricas KLD, P99, Top-1 y throughput, sirve como banco de pruebas reproducible para comparar estrategias de precision mixta sobre arquitecturas recurrentes.
- Reduccion de memoria en pipelines de inferencia MLX: frente a la version BF16 (7,67 GiB, 15,7 tok/s a k = 4), este tier ofrece 35,2 tok/s y 4,09 GiB de pico, por lo que duplica aproximadamente el throughput con menos de la mitad de memoria.
- Servicio conversacional de baja latencia en un unico dispositivo: con 975 tok/s de prefill y 35,2 tok/s de decodificacion a k = 4 en M5 Pro, es viable para chatbots locales de un usuario con respuestas en streaming.
- Sustituto de una cuantizacion uniforme de 4 bits: tiene practicamente el mismo tamano (2.905.606.784 B frente a 2.905.508.480 B) pero 2,24 veces menos KLD a 16K tokens, por lo que es una sustitucion directa sin coste extra de memoria.

## Benchmarks y rendimiento

Datos de fidelidad a 16.352 tokens frente a BF16, con k = 4, medidos en Apple M5 Pro de 64 GB (fuente: model card):

| Metric | Valor |
|---|---|
| Mean KLD | 0,03730 |
| P50 KLD | 0,01214 |
| P99 KLD | 0,4011 |
| P99.9 KLD | 1,3469 |
| Top-1 | 90,87% |
| PPL | 10,6632 |

Por dominio: ingles KLD 0,02415 (Top-1 91,78%); codigo 0,01775 (94,55%); recent2026 0,03203 (92,69%); sv 0,07528 (84,47%). El tokenizer mantiene un round-trip exacto de 20/20.

Rendimiento elastico (prompt de 1078 tokens, 128 tokens generados, temperatura 0,0, mediana de 3, M5 Pro):

| k | Prefill | Decode |
|---|---|---|
| 1 | no disponible | no disponible |
| 2 | no disponible | no disponible |
| 3 | no disponible | no disponible |
| 4 | 975 tok/s | 35,2 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Payload de pesos: 2,71 GiB (2.905.606.784 bytes). Pico de RAM medido a k = 4: 4,09 GiB en M5 Pro, frente a 8,76 GiB de la version BF16.
- Segun la model card, cabe en un Mac de 8 GB o superior; no esta pensado para GPU CUDA.
- Librerias requeridas: mlx 0.33.0 y mlx-vlm >= 0.8.6 (con el soporte nativo del modelo Dory2.0-4B en mlx-vlm).
- No hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el formato MLX es especifico de Apple Silicon.
- Throughput medido en Apple M5 Pro (64 GB) a k = 4: 975 tok/s de prefill y 35,2 tok/s de decodificacion. La version BF16 obtiene 961 tok/s de prefill y 15,7 tok/s de decode, y la cuantizacion uniforme de 4 bits 1004 tok/s y 36,3 tok/s.
- Para latencia o throughput en otros chips (M1-M4, etc.) no hay datos disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa de la familia de cuantizaciones sobre el mismo modelo base, a 16K tokens y k = 4, con referencia BF16:

| Modelo | Payload | BPW efectivo | KLD medio | KLD P99 | Top-1 | Prefill / Decode | RAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVIDIA Dory2.0-4B-BF16 (referencia) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00% | 961 / 15,7 tok/s | 8,76 GiB |
| nativ-community 4-bit uniforme | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55% | 1004 / 36,3 tok/s | 4,08 GiB |
| NVIDIA Dory2.0-4B-NVFP4 | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26% | no nativo en mlx-vlm | no disponible |
| Precisit MLX Mixed 4,70bpw | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02% | 978 / 40,6 tok/s | 3,67 GiB |
| Precisit MLX Mixed 5,65bpw (esta ficha) | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87% | 975 / 35,2 tok/s | 4,09 GiB |
| Precisit MLX Mixed 6,80bpw | 3,26 GiB | 6,80 | 0,00758 | 0,0764 | 95,65% | 1000 / 30,8 tok/s | 4,64 GiB |
| Precisit MLX Mixed 8,76bpw | 4,20 GiB | 8,76 | 0,00141 | 0,0107 | 97,97% | 1037 / 25,5 tok/s | 5,52 GiB |

La comparativa con modelos de otros desarrolladores del mismo tamano (por ejemplo, otros modelos de 4B en MLX) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo idioma ingles: no hay evidencia de soporte multilingue; el dominio "sv" (sueco) de la evaluacion muestra la fidelidad mas baja (Top-1 84,47%, KLD 0,07528), lo que sugiere peor comportamiento fuera de ingles.
- Arquitectura experimental: el transformer recurrente ("looped") con condicionamiento de bucle es poco comun; la cuantizacion solo es fiable con el calibrado a k = 4, y no se garantiza que el rendimiento se mantenga a otros valores de k o con prompts muy distintos a los de calibracion.
- Riesgo de alucinacion no cuantificado: la model card no publica evaluaciones de veracidad ni tasas de alucinacion; la perdida de fidelidad (KLD y P99) implica divergencias frente a BF16, especialmente en el percentil 99 (0,4011).
- Licencia openmdw-1.1: incluye restricciones de uso que no se detallan en la informacion disponible; es necesario revisar el texto completo antes de uso comercial.
- Dependencia fuerte del ecosistema Apple: el formato es MLX y requiere mlx-vlm >= 0.8.6; no hay conversiones GGUF ni soporte documentado en vLLM, llama.cpp u otros motores, lo que limita el despliegue a macOS con chip Apple Silicon.
- El recuento de parametros (4.116.202.816) no esta verificado por la plataforma; el rendimiento medido procede de un unico hardware (M5 Pro de 64 GB).
- El modo "thinking" o cualquier etiqueta think no aparece documentado en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-5.65bpw
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Coleccion de cuantizaciones Dory2.0-4B MLX (SegKGB): https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Version 4,70bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-4.70bpw
- Version 6,80bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-6.80bpw
- Version 8,76bpw: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-8.76bpw
- Cuantizacion uniforme 4-bit de la comunidad: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit
- Modelo NVFP4 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
