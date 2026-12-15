# tekosML/DeepSeek-V4.1-Flash-1214-EXL3-1.60bpw

## Resumen

`tekosML/DeepSeek-V4.1-Flash-1214-EXL3-1.60bpw` es una cuantización EXL3 de precisión mixta del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario tekosML con la librería ExLlamaV3. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) multimodal (pipeline `image-text-to-text`) con una torre de visión en BF16 sin pérdida, pensado para ejecutarse en una única NVIDIA DGX Spark de 128 GiB de memoria unificada.

El checkpoint reduce el tronco de texto a unos 1,58 bits por peso efectivos (1,60 bpw nominales), con un peso residente en GPU de 110,20 GiB, y deja las tablas Engram en FP8 (188,83 GiB) para streaming desde NVMe. La cuantización se generó con `exl3-next` v2 e incluye calibración específica sobre tokens de decisión (etiquetas think, llamadas a herramientas DSML, EOS/EOT y delimitadores de código) y alineación secuencial de `lm_head` y de las tres capas DSpark MTP.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño con decodificación especulativa (131,6 tok/s medidos, 64,0 % de tokens aceptados) en hardware de memoria unificada de 128 GiB, manteniendo una fidelidad alta frente al profesor FP8/FP4 en dominios de razonamiento, código y matemáticas (93,25 % de acuerdo Top-1 en tokens de asistente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión, capas DSpark MTP y tablas Engram |
| Parametros totales | No disponible (el recuento del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; la configuración de ejemplo usa una caché KV de 16.384 tokens |
| Tipos de cuantizacion | EXL3 de precisión mixta (mul1, 47.894 tensores trellis), 1,60 bpw nominales / 1,58 bpw efectivos en el tronco; torre de visión en BF16; tablas Engram en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 20 shards; librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas en el tronco (`layers.0`–`39`) más 3 capas DSpark MTP (`mtp.0`–`2`), 43 capas MoE en total, torre de visión y tablas Engram externas. La cuantización emplea una receta de asignación convexa asimétrica 2D SwiGLU `(K_gu, K_down)` que reparte bits entre `w1`/`w3` (gate/up) y `w2` (down_proj): `(2,2)` en capas 0–3, `(1.5,2.5)` en 4–6, `(1.5,2)` en 7–14 y 37–39, y `(1,2)` en 15–36. La optimización combina Schur-Kronecker `ldlq_2hess` de dos lados con SwiGLU-GPTAQ amortiguado, con acumulación FP32 completa (`allow_tf32=False`).

La calibración se realizó sobre 154 conversaciones coherentes de 4.096 tokens (539.663 tokens) de múltiples dominios, con ponderación RTAQ de tokens de decisión (etiquetas think, llamadas a herramientas DSML, EOS/EOT y delimitadores de código). Se calibró `lm_head` a 6 bits (43,49 dB SQNR), `mtp.0.main_proj` a 4 bits sobre los taps cuantizados del tronco (capas 36–38) y las tres capas DSpark a 3 bits en MoE y 5 bits en atención. Se mantienen sin pérdida routers, RMSNorms, hiperconexiones mHC, embeddings, torre de visión BF16, cabezas Markov/confianza y tablas Engram FP8; atención (K entero de 5–6 bits), compresores, indexadores dispersos y expertos compartidos quedan en 6 bits. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) y ponderación específica de tokens de decisión.
- Generación de código y matemáticas: los dominios `code_swe` y `math_stem` muestran el mayor acuerdo con el profesor (92,45 % y 94,51 % Top-1).
- Capacidades multimodales de imagen a texto mediante la torre de visión en BF16.
- Soporte de tool calling / function calling con el formato DSML del modelo base.
- Flujos de agente con llamadas a herramientas encadenadas, gracias a la preservación de tokens DSML en la calibración.
- Decodificación especulativa nativa con 3 capas DSpark MTP (64,0 % de tokens aceptados en la verificación).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de razonamiento en local sobre DGX Spark: el checkpoint cabe en 110,20 GiB de los 128 GiB de memoria unificada, dejando unos 17,8 GiB para caché KV y sistema operativo, lo que permite ejecutar un MoE grande sin clúster.
- Agentes con tool calling: la calibración con ponderación RTAQ sobre tokens DSML (90,34 % de acuerdo Top-1 en el subconjunto `tools_dsml`) lo hace adecuado para pipelines de agentes que emiten llamadas a funciones de forma fiable.
- Generación de código en producción: con 92,45 % de acuerdo Top-1 en `code_swe` frente al profesor FP8/FP4, es viable como backend de autocompletado o revisión de código en entornos con memoria unificada.
- Razonamiento matemático con trazas largas: el subconjunto `reasoning_think` (19.842 tokens evaluados) alcanza 94,25 % de acuerdo Top-1, útil para resolución de problemas con cadena de pensamiento.
- Procesamiento de documentos con imagen: la torre de visión en BF16 sin pérdida permite tareas image-text-to-text (OCR, extracción de tablas, preguntas sobre capturas) sin degradación adicional por cuantización.
- Servicio de chat multi-turno con contexto largo: la configuración de ejemplo usa 16.384 tokens de caché KV, adecuada para conversaciones extensas con historial.
- Despliegue con streaming de pesos desde NVMe: las tablas Engram en FP8 (188,83 GiB) se transmiten desde disco, lo que permite servir el modelo en máquinas con almacenamiento rápido y memoria unificada limitada.

## Benchmarks y rendimiento

Panel de evaluación disjunto de múltiples dominios (48 conversaciones, 40.600 tokens), frente al profesor nativo `deepseek-ai/DeepSeek-V4.1-Flash-1214`:

| Subconjunto | Tokens | KLD medio | KLD mediana (p50) | Acuerdo Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| Asistente (global) | 29.913 | 0,04489 | 0,00764 | 93,25 % | 99,86 % |
| Tokens de decisión (etiquetas think, DSML, EOS) | — | 0,38312 | — | 81,19 % | — |
| Todos los tokens (incl. prompts) | 40.600 | 0,11774 | 0,00988 | 90,71 % | 99,22 % |
| Dominio `code_swe` | 4.318 | 0,06240 | — | 92,45 % | — |
| Dominio `general_long` | 2.214 | 0,15690 | — | 86,04 % | — |
| Dominio `math_stem` | 2.349 | 0,03946 | — | 94,51 % | — |
| Dominio `reasoning_think` | 19.842 | 0,02705 | — | 94,25 % | — |
| Dominio `tools_dsml` | 1.190 | 0,08113 | — | 90,34 % | — |

WikiText-2 (16 × 2048 = 32.768 tokens sin formato de chat):

| Métrica | Profesor FP8/FP4 nativo | Este checkpoint (1,58 bpw) |
|---|---:|---:|
| Perplejidad (PPL) | 3,2113 | 5,1160 (+1,9047) |
| KLD medio / mediana | 0,00000 | 0,55898 / 0,21038 |
| Top-1 / Top-5 | 100,00 % | 74,17 % / 94,30 % |

Verificación en runtime ExLlamaV3 1.7.4: tiempo de carga de 20,6 s, 43/43 capas MoE con kernels CUDA fusionados (`support_fused == True`), VRAM medida de 110,21 GiB (modelo + MTP + caché KV de 4K) y 131,6 tok/s en decodificación especulativa sobre 4.608 tokens generados, con 2.950/4.608 (64,0 %) aceptados de los borradores DSpark.

## Requisitos de hardware

- VRAM residente en GPU: 110,20 GiB (109,29 GiB tronco + atención + compartidos + 3 capas DSpark MTP; 0,90 GiB torre de visión).
- Almacenamiento adicional: 188,83 GiB de tablas Engram FP8 para streaming desde NVMe.
- GPU recomendada: NVIDIA DGX Spark con 128 GiB de memoria unificada (unos 17,8 GiB de margen para caché KV y sistema operativo). No cabe en GPUs de consumo (24 GiB) ni en A100/H100 de 80 GiB por el tamaño del peso residente.
- Opciones de despliegue: ExLlamaV3 >= 1.7.4 con `model_init` y soporte de modelo borrador (`-mtp`), caché KV configurable (`-cs`). No hay formatos GGUF, vLLM, TGI ni Ollama publicados para este checkpoint.
- Latencia y throughput: carga en 20,6 s; 131,6 tok/s con decodificación especulativa de 3 capas DSpark (64,0 % de aceptación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tekosML/DeepSeek-V4.1-Flash-1214-EXL3-1.60bpw` | No disponible (MoE, 43 capas MoE) | No disponible (ejemplo con 16K KV) | 93,25 % Top-1 vs profesor; PPL 5,116 en WikiText-2 | MIT | Hugging Face, librería exllamav3 |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (profesor) | No disponible | No disponible | Referencia (PPL 3,2113, Top-1 100 %) | No disponible en la información | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,58 bpw degrada notablemente el texto sin formato de chat: en WikiText-2 la perplejidad sube de 3,2113 a 5,1160 y el acuerdo Top-1 cae al 74,17 %. Está optimizada para conversaciones con formato de asistente.
- Los tokens de decisión (etiquetas think, DSML, EOS) tienen un KLD medio de 0,38312 y un acuerdo Top-1 del 81,19 %, inferior al global; errores en estos tokens pueden romper flujos de agentes o tool calling.
- El dominio `general_long` es el peor evaluado (86,04 % Top-1, KLD 0,15690), por lo que la generación de prosa larga es menos fiable que el código o las matemáticas.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de veracidad.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe concreto.
- La licencia MIT se aplica al checkpoint, pero no se especifican restricciones del modelo base en la información disponible; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- Requiere ExLlamaV3 >= 1.7.4 y hardware con al menos 110 GiB de memoria GPU/unificada más 188,83 GiB de almacenamiento NVMe; no es desplegable en GPUs de consumo.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño o VRAM.
- El checkpoint se publicó el 15 de diciembre de 2026 con 0 descargas y 0 likes; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tekosML/DeepSeek-V4.1-Flash-1214-EXL3-1.60bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
