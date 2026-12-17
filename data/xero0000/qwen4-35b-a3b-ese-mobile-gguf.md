# xero0000/Qwen4-35B-A3B-ESE-Mobile-GGUF

## Resumen

Qwen4-35B-A3B-ESE-Mobile-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B (35 000 millones de parámetros totales, 3 000 millones activos, 256 expertos enrutados), publicada por el usuario xero0000 y pensada para ejecutarse en dispositivos con poca memoria, como móviles Android de gama alta (12-16 GB de RAM) o GPU de escritorio con poca VRAM. El modelo base combina una arquitectura híbrida Gated DeltaNet con atención dispersa QSA, Hyper-Connections, Engram PLE y una cabeza de borrador MTP para decodificación especulativa.

La ficha se centra en la variante recomendada `Qwen4-35B-A3B-ESE-SOTA-IQ1_KT-JCD5.gguf` (9,46 GiB), que emplea cuantización Trellis `IQ1_KT`/`IQ2_KT` con una asignación de precisión consciente de la arquitectura (F16 para indexadores QSA y matrices Engram, Q8_0 para puertas DeltaNet y Hyper-Connections, Q3_K para la capa MTP). Su valor diferencial es que reduce la perplejidad en 0,1556 puntos frente a una cuantización `IQ1_KT` estándar sin aumentar el tamaño de archivo ni añadir sobrecarga en inferencia.

El repositorio está diseñado para el motor Expert Streaming Engine (ESE) v2.4.0 y requiere una tabla Engram externa (`Qwen4-35B-A3B-engram-IQ4_NL.gguf_file`, 10,7 GiB) cargada de forma perezosa. Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse en un móvil o en una RTX 3080 de 10 GB con velocidades de generación superiores a 100 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + QSA (atención dispersa) + Hyper-Connections + Engram PLE + cabeza MTP; MoE con 256 expertos enrutados |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | No disponible (los benchmarks se midieron con n_ctx=512 y 4K) |
| Tipos de cuantizacion | IQ1_KT, IQ2_KT (Trellis), Q3_K, Q4_K, Q5_K, Q6_K, Q8_0, IQ4_NL, F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE híbrido con 256 expertos enrutados y 3B parámetros activos por token. Combina capas Gated DeltaNet (una arquitectura de espacio de estados) con atención dispersa QSA, Hyper-Connections para el flujo residual, una tabla Engram PLE para recuperación de conocimiento y una cabeza MTP (Multi-Token Prediction) que actúa como borrador para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La cuantización `ESE-JCD5` aplica cinco pasadas alternas de descenso coordinado en GPU que buscan conjuntamente las escalas de bloque discretas `iq4k` y los codewords Trellis, con reajuste exacto de escalas por fila ponderado por la importance matrix. La asignación de precisión es específica por tipo de tensor: matrices Engram e indexadores QSA en F16, puertas DeltaNet y Hyper-Connections en Q8_0, 56 tensores de expertos en IQ2_KT (capa `ffn_down_exps` de las 40 capas y `ffn_gate_exps`/`ffn_up_exps` de las capas 32-39) y 64 tensores en IQ1_KT (capas 0-31). La capa MTP (blk.40) mantiene sus expertos en Q3_K, con una tasa de aceptación de borradores del 64,7 % en dispositivo.

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con 3B parámetros activos.
- Decodificación especulativa mediante cabeza MTP integrada (hasta 64,7 % de aceptación de tokens borrador).
- Atención dispersa de largo contexto mediante indexadores QSA preservados en F16.
- Recuperación de conocimiento mediante la tabla Engram PLE externa cargada de forma perezosa.
- Ejecución en dispositivos con poca memoria mediante streaming de expertos (Expert Streaming Engine).
- Compatibilidad con llama.cpp e ik_llama.cpp (formato GGUF estándar, sin metadatos personalizados).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia local en móvil Android de gama alta: el archivo de 9,46 GiB cabe en dispositivos con 12-16 GB de RAM (Snapdragon 8 Elite, Galaxy S25 Ultra) usando ESE con carga perezosa de la tabla Engram.
- Asistente personal offline en portátil con GPU de 10 GB: en una RTX 3080 con `--auto-vram` y contexto de 4K alcanza 104-125 tokens/s, suficiente para chat interactivo sin conexión.
- Servidor de bajo coste con streaming de expertos: en CPU o GPU de poca VRAM, ESE gestiona los expertos en RAM del host (RSS de 9,2-9,7 GiB), permitiendo servir un MoE de 35B en hardware modesto.
- Evaluación de cuantizaciones extremas: la ablation incluida (perplejidad por variante) sirve de referencia para investigadores que comparan Trellis IQ1_KT/IQ2_KT frente a métodos de baja precisión como LittleBit-2 o NanoQuant.
- Prototipado de decodificación especulativa: la cabeza MTP con expertos en Q3_K permite medir tasas de aceptación y ganancias de throughput en distintos entornos.
- Despliegue en clúster multi-GPU pequeño: con `-ngl 99` repartido entre tres GPU (3060 Ti, 2080 Super, 3080) se obtienen 859 tokens/s de prefill y generación acelerada por MTP.

## Benchmarks y rendimiento

Ablation de cuantización (60 chunks, n_ctx=512, +Engram):

| Variante | Tamaño | PPL (60 chunks) | Δ PPL vs IQ1_KT estándar |
|---|---:|---:|---:|
| IQ1_KT estándar (Q4_K_M denso + IQ1_KT MoE) | 8,90 GiB | 2,8058 ± 0,0417 | 0,0000 |
| ESE-JCD3 (3 pasadas) | 8,90 GiB | 2,7783 ± 0,0411 | -0,0275 |
| ESE-HTQ64 + JCD3 (Hadamard bloque 64) | 8,90 GiB | 2,9823 (20 chunks) | +0,0003 |
| ESE-AutoMix + JCD5 (26 IQ2_KT) | 9,20 GiB | 2,7371 ± 0,0403 | -0,0687 |
| ESE-SOTA-IQ1_KT-JCD5 (elegida) | 9,46 GiB | 2,6502 ± 0,0383 | -0,1556 |

Rendimiento por hardware (variante elegida + tabla Engram, ESE v2.4.0):

| Hardware | Modo y contexto | RSS máximo | Prefill (tok/s) | Generación (tok/s) |
|---|---|---:|---:|---:|
| RTX 3080 (10 GB) | 4K + MTP Spec (n_max=2), --auto-vram | 9,67 GiB | 561,60 | 125,33 |
| RTX 3080 (10 GB) | 4K plano, --auto-vram | 9,20 GiB | 561,60 | 104,16 |
| 3 GPU (3060 Ti + 2080 Super + 3080) | 4K, -ngl 99 | 9,58 GiB | 859,61 | No disponible |

Tasa de aceptación MTP: 61,4 % (45/57 borradores) en RTX 3080 y 64,7 % en dispositivo móvil.

## Requisitos de hardware

- VRAM/RAM: el archivo principal ocupa 9,46 GiB y la tabla Engram 10,7 GiB (cargada de forma perezosa con `--defer-ple`); el RSS máximo medido en escritorio es de 9,2-9,7 GiB.
- GPU de escritorio: funciona en una RTX 3080 de 10 GB con `--auto-vram`; también se probó en un clúster de 3060 Ti + 2080 Super + 3080 con `-ngl 99`.
- Móvil: diseñado para Android de gama alta con 12-16 GB de RAM (Snapdragon 8 Elite, Galaxy S25 Ultra).
- Despliegue: Expert Streaming Engine (ESE) v2.4.0 sobre llama.cpp / ik_llama.cpp; formato GGUF estándar compatible con `IQ1_KT`/`IQ2_KT`.
- Throughput: 104-125 tok/s de generación y 561 tok/s de prefill en una RTX 3080; 859 tok/s de prefill en configuración multi-GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-ESE-Mobile-GGUF (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face |
| LittleBit-2 / NanoQuant sobre Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Métodos de cuantización baja precisión |

La comparativa con LittleBit-2 y NanoQuant proviene de la propia model card: en matrices de expertos de 256 expertos `[512, 2048]`, la truncación de rango a r=256 (0,67 bpw) reduce el SNR ponderado a 2,55 dB (coseno 0,651), mientras que Trellis VQ con ESE-JCD5 conserva el rango completo. No se dispone de comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización de precisión muy baja (1,75-2 bits en expertos): la perplejidad es de 2,6502 frente a 2,8058 del estándar, pero no hay datos de degradación en tareas de razonamiento o código.
- Requiere el motor ESE v2.4.0 y un runtime compatible con Trellis `_KT`; no es un GGUF estándar de llama.cpp sin ese soporte.
- Necesita la tabla Engram externa (`Qwen4-35B-A3B-engram-IQ4_NL.gguf_file`) y los flags `--ngram-file ... --defer-ple`; sin ella el modelo pierde capacidades de recuperación.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: no hay validación comunitaria ni soporte.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- La licencia Apache 2.0 del repositorio no cubre necesariamente los términos del modelo base; conviene verificar la licencia de Qwen/Qwen4-35B-A3B antes de uso comercial.
- El contexto máximo no está documentado; los benchmarks se limitaron a 512 y 4K tokens.

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-A3B-ESE-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Expert Streaming Engine (ESE) v2.4.0: https://github.com/xero00000/expert-streaming-engine
