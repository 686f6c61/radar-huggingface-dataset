# precisit/Dory2.0-4B-MLX-Mixed-6.80bpw

## Resumen

Dory2.0-4B-MLX-Mixed-6.80bpw es una cuantificación de precisión mixta en formato MLX del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por precisit con su método propietario SegKGB v2.5 (loop-aware, k = 4). El modelo base es una arquitectura híbrida de tipo looped transformer de NVIDIA con 4B parámetros y 4.116.202.816 parámetros contabilizados en esta cuantización, diseñada para escalar la precisión del razonamiento en inferencia ejecutando un núcleo recurrente compartido entre 1 y 4 veces sin añadir parámetros.

El problema que resuelve esta versión concreta es la cuantización uniforme agresiva sobre un núcleo recurrente que se ejecuta 4 veces por token: la cuantización uniforme a 4 bits degrada significativamente la fidelidad (KLD de 0,08349 a 16K frente a BF16), mientras que este checkpoint de 6,80 bpw efectivos reduce el KLD a 0,00758 (4,66 veces menor que el presupuesto oficial NVFP4 de NVIDIA) manteniendo un payload de 3,26 GiB.

Es relevante ahora porque habilita la inferencia nativa en Apple Silicon mediante mlx-vlm (>= 0.8.6) dentro de un presupuesto de memoria de 8-16 GB, con un equilibrio fidelidad/velocidad que compite directamente con el checkpoint NVFP4 oficial de NVIDIA, que no es nativo en mlx-vlm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer híbrido (14 capas de entrada → 24 capas recurrentes compartidas ejecutadas k = 1..4 veces → 14 capas de salida; Householder-3 Gated DeltaProduct, NoPE GQA, MLP relu²) |
| Parámetros totales | 4B (4.116.202.816 parámetros sobre los que se calcula el bpw efectivo) |
| Parámetros activos | No aplica (no es MoE; el núcleo recurrente se ejecuta 4 veces por token con k = 4) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks de fidelidad se evalúan a 16K tokens (16.352 tokens) |
| Tipos de cuantización | Precisión mixta MLX: histograma de 263 módulos candidatos con 4@64 (1), 6@64 (118), 8@32 (6), 8@64 (138); 306 tensores estructurales y 205 proyecciones sensibles de control/gating permanecen en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el campo license con license_name openmdw-1.1) |
| Formato de pesos | MLX safetensors (librería mlx, pipeline mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Dory2.0-4B presenta una arquitectura looped hybrid: 14 capas de entrada, un núcleo de 24 capas recurrentes compartidas que se ejecuta de k = 1 a k = 4 veces por token, y 14 capas de salida. Dentro del núcleo se combinan Householder-3 Gated DeltaProduct, atención NoPE GQA y MLP con activación relu². Esta configuración permite escalar el cómputo de razonamiento en tiempo de inferencia de forma elástica sin incrementar el número de parámetros.

La cuantización se realizó con Precisit SegKGB v2.5 (k = 4 loop-aware) usando la herramienta smt (precisit/smt-poc @ a6f60382), calibrando los 263 módulos cuantizables (incluidos embed_tokens, lm_head, mixer.z_proj y loop_conditioning.{down_proj,up_proj}) con repetición exacta de prefijos multi-loop en inglés, código y matemáticas. La asignación de bits se optimizó con programación dinámica GCD sin engrosar escalas y búsqueda minimax de 3 ejes, con ratio competitivo minimax en el peor eje de 1,0237 (en: 1,0051, code: 1,0237, math: 1,0045). No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la model card proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con cómputo escalable en inferencia mediante el parámetro de bucle k (k = 1..4), que multiplica la profundidad efectiva del núcleo recurrente sin añadir parámetros.
- Rendimiento evaluado en cuatro dominios: inglés, código, matemáticas (denominado "recent2026" en los benchmarks) y "sv".
- Compatibilidad nativa con mlx-vlm (>= 0.8.6) en Apple Silicon.
- Fidelidad frente a BF16 del 95,65% de top-1 agreement a 16K tokens con k = 4.
- Identidad de tokenizer verificada: 20/20 (100,0%) round-trip exacto.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento extendido más allá del escalado por bucle.

## Casos de uso

- Inferencia local en Mac con 8-16 GB de RAM: el payload de 3,26 GiB y un pico de memoria de 4,64 GiB con k = 4 permiten ejecutar el modelo en Apple Silicon de gama media, manteniendo una fidelidad del 95,65% frente a BF16.
- Aplicaciones conversacionales en inglés con requisitos de latencia moderados: con k = 4 se obtienen 30,8 tokens/s de decodificación y 1000 tokens/s de prefill en un M5 Pro, adecuado para chat interactivo.
- Razonamiento con presupuesto de cómputo ajustable: el parámetro k permite reducir a k = 1 o 2 en tareas simples para aumentar el throughput, y subir a k = 4 en tareas de código o matemáticas donde la precisión importa.
- Evaluación de técnicas de cuantización loop-aware: este checkpoint sirve como referencia reproducible para comparar métodos de cuantización sobre arquitecturas con capas recurrentes compartidas.
- Despliegue de prototipos en entornos de desarrollo con mlx-vlm: la integración nativa con la librería mlx-vlm (>= 0.8.6) facilita la carga sin de-cuantización en memoria, a diferencia del checkpoint NVFP4 oficial.
- Generación de código asistida en local: el dominio "code" muestra un KLD de 0,00453 y un 97,48% de top-1 agreement, el mejor de los cuatro dominios evaluados, lo que lo hace adecuado para autocompletado y generación de fragmentos de código en inglés.

## Benchmarks y rendimiento

Fidelidad a 16K tokens (16.352 tokens) frente a BF16 con k = 4, medido en Apple M5 Pro de 64 GB:

| Modelo | Payload | BPW efectivo | KLD medio 16K ↓ | KLD P99 ↓ | Top-1 ↑ | Prefill / Decode 1K (k = 4) | RAM pico (k = 4) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (ref.) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00% | 961 / 15,7 tok/s | 8,76 GiB |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-4bit (uniforme 4-bit) | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55% | 1004 / 36,3 tok/s | 4,08 GiB |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 (dequant en memoria) | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26% | no nativo en mlx-vlm | no disponible |
| Dory2.0-4B-MLX-Mixed-4.70bpw | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02% | 978 / 40,6 tok/s | 3,67 GiB |
| Dory2.0-4B-MLX-Mixed-5.65bpw | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87% | 975 / 35,2 tok/s | 4,09 GiB |
| Dory2.0-4B-MLX-Mixed-6.80bpw (este repo) | 3,26 GiB | 6,80 | 0,00758 | 0,0764 | 95,65% | 1000 / 30,8 tok/s | 4,64 GiB |
| Dory2.0-4B-MLX-Mixed-8.76bpw | 4,20 GiB | 8,76 | 0,00141 | 0,0107 | 97,97% | 1037 / 25,5 tok/s | 5,52 GiB |

Desglose por dominio del checkpoint 6.80bpw a 16K y k = 4 (KLD medio y top-1): inglés 0,00497 (96,38%), código 0,00453 (97,48%), recent2026 0,00666 (96,01%), sv 0,01416 (92,71%). Percentiles globales: P50 0,00289, P99,9 0,3780, PPL 10,5973.

## Requisitos de hardware

- VRAM/RAM estimada: payload de tensor exacto 3.499.952.768 bytes (3,26 GiB); pico de memoria medido de 4,64 GiB con k = 4. Encaja en Mac de 8-16 GB o superiores.
- GPU recomendadas: Apple Silicon con mlx-vlm (>= 0.8.6); las mediciones se hicieron en Apple M5 Pro de 64 GB con mlx 0.33.0. No hay datos de VRAM en GPUs NVIDIA.
- Cabe en GPU consumer: sí, en Apple Silicon de 8 GB o más; para GPUs NVIDIA consumer no hay información disponible sobre compatibilidad nativa en este formato.
- Opciones de despliegue: mlx y mlx-vlm (>= 0.8.6) son las vías nativas documentadas. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos están en formato MLX safetensors.
- Latencia y throughput medidos en M5 Pro (prompt de 1078 tokens, 128 tokens de salida, temperatura 0,0, mediana de 3): 1000 tok/s de prefill y 30,8 tok/s de decodificación con k = 4. El rendimiento escala con k = 1..4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-MLX-Mixed-6.80bpw (este) | 4B (4.116.202.816) | no disponible (evaluado a 16K) | KLD 0,00758, top-1 95,65%, 30,8 tok/s decode | OpenMDW 1.1 | Hugging Face, nativo en mlx-vlm |
| Dory2.0-4B-BF16 (ref.) | 4B | no disponible (evaluado a 16K) | KLD 0,00000, top-1 100%, 15,7 tok/s decode | OpenMDW 1.1 (según base) | Hugging Face |
| Dory2.0-4B-NVFP4 | 4B | no disponible (evaluado a 16K) | KLD 0,03534, top-1 91,26%, no nativo en mlx-vlm | OpenMDW 1.1 | Hugging Face |
| Dory2.0-4B-MLX-Mixed-5.65bpw | 4B | no disponible (evaluado a 16K) | KLD 0,03730, top-1 90,87%, 35,2 tok/s decode | OpenMDW 1.1 | Hugging Face, nativo en mlx-vlm |

Los cuatro checkpoints comparten arquitectura y tamaño; las diferencias son el equilibrio entre fidelidad y memoria, y la disponibilidad nativa en mlx-vlm. No se dispone de comparativa con modelos de otras familias de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés; no hay datos de rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; los benchmarks miden fidelidad frente a BF16, no veracidad de las salidas.
- Sesgos: no documentados en la model card.
- Licencia: OpenMDW 1.1; es necesario revisar los términos del texto completo en https://openmdw.ai/license/1-1/ para uso comercial, ya que el campo "license" aparece como "other".
- Precisión: aunque el KLD es bajo (0,00758), el top-1 agreement es del 95,65%, por lo que aproximadamente 4 de cada 100 predicciones de token difieren del modelo sin cuantizar en la evaluación a 16K.
- Formato restringido: los pesos están en MLX safetensors, no en GGUF, lo que impide su uso directo en llama.cpp, Ollama o vLLM en GPUs NVIDIA.
- El modelo base tiene una arquitectura looped, por lo que el comportamiento y la calidad pueden variar según el valor de k; los datos de fidelidad se miden con k = 4 y no se reportan con k = 1, 2 o 3.
- Repo pequeño y con solo 1 like en el momento de la consulta; conviene validar el checkpoint en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-6.80bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección Dory2.0-4B MLX (SegKGB): https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Herramienta smt (precisit/smt-poc): https://huggingface.co/precisit/smt-poc
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
