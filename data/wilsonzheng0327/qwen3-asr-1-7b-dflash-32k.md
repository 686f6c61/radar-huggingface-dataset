# wilsonzheng0327/Qwen3-ASR-1.7B-dflash-32k

## Resumen

Qwen3-ASR-1.7B-dflash-32k es un modelo borrador (draft model) para decodificacion especulativa greedy sobre el modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Alibaba Qwen. No es un modelo autonomo: se usa como acelerador de inferencia que propone tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de decodificacion necesarios. Lo publica el usuario wilsonzheng0327 bajo licencia Apache 2.0 y la libreria `speculators` (formato DFlash).

El checkpoint contiene 329.986.944 parametros (unos 330 M), muy por debajo de los 1.700 M del modelo objetivo, y se compone de cinco capas Qwen3, una cabeza de salida con vocabulario reducido y modulos de proyeccion. Esta entrenado sobre audio en ingles, chino y japones (unas 1.600 horas) y emplea una ventana deslizante de 32.768 tokens, lo que le permite trabajar sobre grabaciones de hasta 240 segundos.

Su relevancia es practica: la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia de modelos ASR en produccion, y este borrador mantiene una longitud de aceptacion alta incluso en grabaciones largas, donde otros borradores publicos se degradan notablemente. La variante `-32k` reduce el vocabulario del borrador de 48.000 a 32.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft para decodificacion especulativa (DFlash, libreria `speculators`); 5 capas Qwen3 |
| Parametros totales | 329.986.944 (aproximadamente 330 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 32.768 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | ingles, chino y japones (entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |
| Modelo base / objetivo | Qwen/Qwen3-ASR-1.7B (y Qwen/Qwen3-ASR-1.7B-hf) |
| Capas del borrador | 5 (hidden 2048, intermediate 6144, 16 cabezas de atencion / 8 KV, head_dim 128) |
| Capas auxiliares del objetivo | 2, 14 y 25 |
| Tamano de bloque | 8 (7 propuestas por ronda, ancla = ultimo token confirmado) |
| Token de mascara | 151705 |
| Vocabulario del borrador | 32.000 (variante `-32k`); 48.000 en el checkpoint principal |
| Precision | bf16 |
| Tamano del repositorio | 0,7 GB |
| Descargas | 65 |

## Arquitectura y entrenamiento

El borrador sigue el diseno DFlash de la libreria `speculators`: cinco capas Qwen3 que consumen los estados ocultos de las capas 2, 14 y 25 del modelo objetivo, mas modulos `fc`, `hidden_norm` y `norm`, y una cabeza de salida (`lm_head`) con vocabulario reducido construida con filas congeladas del embedding atado del objetivo y mapeos `d2t`/`t2d`. La decodificacion es causal dentro de cada bloque de 8 posiciones, con 7 propuestas por ronda y el ultimo token confirmado como ancla.

El entrenamiento se hizo en dos fases. La fase 1 uso aproximadamente 1.600 horas de audio (LibriSpeech train-clean-360, People's Speech limpio, VoxPopuli en, Emilia-YODAS en/zh/ja sin la parte CC BY-NC, AISHELL-1, Common Voice 17 ja y FLEURS en/zh/ja train), con un 51 % de ingles, 28 % de chino y 21 % de japones por clip. Las etiquetas son las transcripciones greedy del propio modelo objetivo generadas con vLLM, de modo que se conserva el prefijo `language X<asr_text>`. La fase 1 entreno 10 epocas (33.920 pasos) sobre 591.765 clips de 0,5 a 30 s, con AdamW, lr 6e-4, warmup del 4 % y coseno, en lotes empaquetados de 16k tokens sobre dos H200. La fase 2 anadio 23.938 grabaciones largas (tramos de 30 a 240 s) mas 150.000 clips cortos, 8 epocas adicionales (21.864 pasos) con lr 3e-4, y elevo la ventana a 32.768. El checkpoint publicado corresponde al paso 21.864 de la fase 2.

## Capacidades

- Propuesta de tokens para decodificacion especulativa greedy sobre Qwen3-ASR-1.7B, con 7 candidatos por ronda.
- Aceleracion de transcripcion ASR multilingue en ingles, chino y japones.
- Manejo de audio corto (0,5-30 s) y de grabaciones largas de hasta 240 s gracias a la ventana de 32.768 tokens.
- Preservacion del formato de salida del objetivo, incluido el prefijo de idioma `language X<asr_text>`.
- No realiza reconocimiento del habla de forma autonoma: depende siempre del modelo objetivo para verificar y confirmar tokens.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada directo: su unica funcion es la propuesta de tokens de texto.

## Casos de uso

- Transcripcion por lotes de audio multilingue: integrado en un servidor vLLM con Qwen3-ASR-1.7B, reduce el numero de rondas de verificacion por token generado, lo que abarata el procesamiento de grandes volumenes de audio en ingles, chino y japones.
- Subtitulado en tiempo casi real: al disminuir la latencia por token, permite generar subtitulos con menor retardo en emisiones o reuniones, especialmente en tramos de hasta varios minutos.
- Servicio de dictado y notas de voz: para aplicaciones que transcriben grabaciones de usuarios de hasta 240 s, el borrador mantiene una aceptacion alta sin degradarse en los tramos largos.
- Atencion al cliente con transcripcion de llamadas: permite transcribir conversaciones grabadas en ingles, chino o japones con menor coste de GPU que la decodificacion autoregresiva pura del objetivo.
- Pipeline de generacion de actas y resumenes: la transcripcion acelerada alimenta etapas posteriores de resumen o analisis, reduciendo el cuello de botella del ASR.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia para medir la longitud de aceptacion frente a otros borradores DFlash sobre el mismo objetivo y los mismos conjuntos de validacion.
- Despliegue en entornos con GPU limitada: al ser un borrador de unos 330 M en bf16, el coste adicional de memoria es pequeno frente al objetivo de 1,7 B, lo que facilita incorporar aceleracion en infraestructuras ya existentes.

## Benchmarks y rendimiento

Los datos publicados miden la longitud de aceptacion (tokens generados por ronda) en decodificacion especulativa greedy simulada sobre CUDA con objetivo en bf16, sobre clips no vistos. No se han medido en un runtime de servicio (vLLM, MLX) ni con objetivo cuantizado.

| Borrador | Libri clean | Libri other | FLEURS en | Emilia en | FLEURS zh | Emilia zh | CV ja | FLEURS ja | Emilia ja | media en | media zh | media ja | global |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| este borrador (vocab 48k) | 6,43 | 5,87 | 5,79 | 6,13 | 5,62 | 5,60 | 4,51 | 4,99 | 4,31 | 6,09 | 5,61 | 4,60 | 5,43 |
| este borrador, variante 32k | 6,17 | 5,68 | 5,32 | 5,90 | 5,05 | 5,44 | 4,49 | 4,98 | 4,28 | 5,81 | 5,27 | 4,58 | 5,24 |
| solo fase 1 (clips cortos) | 6,45 | 5,99 | 5,82 | 6,09 | 5,55 | 5,66 | 4,57 | 5,05 | 4,33 | 6,12 | 5,62 | 4,64 | 5,46 |
| referencia mattymchen/Qwen3-ASR-1.7B-speculator.dflash | 6,22 | 5,94 | 4,72 | 5,08 | 5,04 | 4,35 | 2,11 | 2,09 | 2,09 | 5,46 | 4,60 | 2,09 | 3,51 |

| Borrador | 60 s en | 60 s zh | 60 s ja | 180 s en | 180 s zh | 180 s ja |
|---|---|---|---|---|---|---|
| este borrador (vocab 48k) | 6,25 | 5,75 | 4,75 | 6,15 | 5,64 | 4,70 |
| este borrador, variante 32k | 5,98 | 5,41 | 4,74 | 5,89 | 5,36 | 4,69 |
| solo fase 1 (clips cortos) | 1,48 | 1,57 | 1,49 | 1,25 | 1,29 | 1,24 |
| referencia mattymchen/Qwen3-ASR-1.7B-speculator.dflash | 5,46 | 4,75 | 1,87 | 2,94 | 2,96 | 1,54 |

## Requisitos de hardware

- VRAM para el borrador: unos 0,66 GB en bf16 (330 M parametros); en fp16 practicamente identico.
- VRAM total del sistema: el borrador se suma al objetivo Qwen3-ASR-1.7B, que en bf16 ocupa aproximadamente 3,4 GB de pesos, mas cache KV y activaciones.
- GPU recomendadas: H200 (usadas en el entrenamiento), A100 y H100 para servicio de alta concurrencia; RTX 4090 y RTX 3090 son viables para inferencia con el objetivo en bf16 o cuantizado.
- Cabe en GPU de consumo: si, el borrador por si solo ocupa menos de 1 GB y el conjunto con el objetivo de 1,7 B cabe en tarjetas de 8-12 GB en cuantizacion.
- Opciones de despliegue: la model card indica que la decodificacion especulativa no se ha medido en vLLM ni MLX; el formato DFlash de `speculators` requiere el runtime compatible con el modelo objetivo. No se documenta soporte para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en un runtime real; solo se publican longitudes de aceptacion simuladas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceptacion global (simulada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wilsonzheng0327/Qwen3-ASR-1.7B-dflash-32k (este) | 330 M | 32.768 | 5,24 | Apache 2.0 | Hugging Face |
| wilsonzheng0327/Qwen3-ASR-1.7B-dflash (48k) | 330 M | 32.768 | 5,43 | Apache 2.0 | Hugging Face |
| mattymchen/Qwen3-ASR-1.7B-speculator.dflash | no disponible | no disponible | 3,51 | no disponible | Hugging Face |
| Qwen3-ASR-1.7B (objetivo, sin borrador) | 1,7 B | no disponible | 1,00 (sin aceleracion) | Apache 2.0 | Hugging Face |

La comparativa con otros borradores de la misma familia es limitada: solo se dispone de la referencia de mattymchen, que rinde peor en japones y en grabaciones largas, y de la variante de 48k del mismo autor, ligeramente superior en aceptacion media a costa de un vocabulario mayor.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen3-ASR-1.7B no produce transcripciones utiles.
- Solo cubre ingles, chino y japones; el rendimiento en otros idiomas no esta documentado y probablemente sea bajo.
- Las metricas de aceptacion son simuladas sobre CUDA con objetivo en bf16; no se han validado en vLLM, MLX ni con objetivo cuantizado, por lo que el rendimiento real puede diferir.
- La variante `-32k` sacrifica aceptacion (5,24 frente a 5,43 global) a cambio de un vocabulario menor; conviene medir el equilibrio en el caso de uso concreto.
- La ventana esta limitada a 32.768 tokens y el entrenamiento cubre grabaciones de hasta 240 s; audios mas largos requeriran troceado.
- Riesgo de alucinacion: como cualquier ASR, puede producir transcripciones erroneas en audio ruidoso, con acentos no vistos o con solapamiento de hablantes; el borrador no corrige este comportamiento, solo acelera.
- El checkpoint se entreno con etiquetas greedy del propio objetivo, por lo que hereda sus sesgos y errores sistematicos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo y los datasets de entrenamiento tienen sus propias condiciones (por ejemplo, Emilia CC BY-NC excluida del entrenamiento).
- El repositorio incluye `custom_code`, lo que exige confiar en el codigo del autor al cargar el modelo.
- Solo 65 descargas y ninguna valoracion: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wilsonzheng0327/Qwen3-ASR-1.7B-dflash-32k
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante HF del objetivo: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Borrador de referencia: https://huggingface.co/mattymchen/Qwen3-ASR-1.7B-speculator.dflash
- Libreria speculators: https://github.com/vllm-project/speculators
