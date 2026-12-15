# WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all es una cuantización mixta en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 en su variante "uncensored" (abliterated), publicada por el usuario WaveCut para su propio fork de runtime, NInfer-all. El modelo base es la edición de OpenUncensored sobre el modelo oficial de DeepSeek, en la que se han editado 62 matrices (proyecciones de salida de atención y de los expertos compartidos) para eliminar los mecanismos de rechazo.

El artefacto está pensado para ejecutarse exclusivamente en NInfer-all (rama `master` de `iamwavecut/ninfer-all`, a partir del commit `8b736a7a8`), ya que las versiones estándar de NInfer rechazan este formato. Incluye el modelo de texto cuantizado con precisión mixta (expertos enrutados en IQ1_M/IQ2_XXS/IQ2_XS, expertos compartidos y atención latente en Q5_K/Q8_0), el drafter DSpark para decodificación especulativa y la torre de visión, lo que habilita el pipeline `image-text-to-text`.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño con requisitos de memoria muy reducidos (IQ2_XXS) en GPUs de consumo como la RTX 3090, RTX 4090, RTX 5090 o RTX Pro 6000, manteniendo visión y decodificación especulativa. El repositorio ocupa 148,1 GB y el archivo principal pesa 137,93 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atención latente; 40 bloques × 384 expertos enrutados; incluye capa Engram y drafter DSpark |
| Parametros totales | no disponible (el modelo es MoE con 40 bloques × 384 expertos enrutados; el total no se indica en la información proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados), Q5_K y Q8_0 (expertos compartidos y atención latente), Q8_0 (matrices editadas), FP8 E4M3 con escala E8M0 por bloque 32×32 en el original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (variante propietaria de NInfer-all) |
| Tamaño del repo | 148,1 GB |
| Tamaño del archivo | 137,93 GiB |
| Librería | ninfer (NInfer-all, fork de iamwavecut) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con atención latente (latent attention), compuesta por 40 bloques con 384 expertos enrutados cada uno. Los expertos enrutados se almacenan en cuantizaciones muy agresivas (IQ1_M, IQ2_XXS e IQ2_XS), mientras que los expertos compartidos y las proyecciones de atención latente (`attn_q_a`, `attn_kv`, `attn_q_b`, `attn_output_a`, `attn_output_b`) se conservan en Q5_K o Q8_0. Incluye una tabla Engram (en la variante IQ4_NL del mismo autor) y un drafter DSpark para decodificación especulativa.

La variante "uncensored" proviene de OpenUncensored, que editó 62 matrices del modelo original: `attn_output_b` en los bloques 0 a 31 y `ffn_down_shexp` (proyección descendente del experto compartido) en los bloques 10 a 39. Estas matrices se almacenan en Q8_0, decodificadas desde los valores FP8 E4M3 originales con escala E8M0 por bloque 32×32; según la model card, la diferencia respecto a los valores decodificados es del 0,54-0,63 % de la norma de cada matriz. OpenUncensored reporta para su modelo BF16, frente al release original: 87 respuestas completas a 100 peticiones dañinas con thinking off y 88 con thinking on (el release: 0 y 1), rechazos de 8 y 4 (98 y 99), MMLU de 83,0 % (83,7 %) y divergencia KL sobre los primeros 32 tokens de 0,076 y 0,049 frente a suelos de ruido de 0,030 y 0,009. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think) activable o desactivable.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de visión incluida.
- Decodificación especulativa con el drafter DSpark para acelerar la inferencia.
- Capacidades de modelo "uncensored" (abliterated): ausencia de rechazos ante peticiones que el modelo original rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capa Engram (memoria/recuperación asociativa) integrada en la arquitectura.

## Casos de uso

- Inferencia local en GPU de consumo: el formato IQ2_XXS permite cargar el modelo en GPUs de 24 GB o más (RTX 3090, RTX 4090, RTX 5090) usando NInfer-all, algo inviable con los pesos originales en BF16.
- Investigación sobre alineación y seguridad: el modelo sirve para estudiar el efecto de la ablación de rechazos (62 matrices editadas) y comparar tasas de rechazo y calidad (MMLU, KL) frente al modelo original.
- Análisis de imágenes con descripción textual: gracias a la torre de visión y al pipeline image-text-to-text, se puede usar para describir imágenes, extraer información de capturas o documentos escaneados.
- Evaluación de decodificación especulativa: el drafter DSpark incluido permite medir ganancias de throughput y latencia frente a decodificación autoregresiva estándar en NInfer-all.
- Generación de texto sin restricciones de contenido: casos donde se requiere un modelo sin mecanismos de rechazo (por ejemplo, investigación creativa o análisis de contenido sensible) asumiendo los riesgos asociados.
- Prototipado de pipelines MoE con cuantización mixta: útil para desarrolladores que quieran experimentar con precisión mixta por capa (expertos enrutados en IQ2, expertos compartidos y atención en Q5_K/Q8_0).
- Benchmarking de formatos GGUF propietarios: permite comparar el rendimiento de NInfer-all frente a otros runtimes (llama.cpp, vLLM) en la misma familia de modelos.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de OpenUncensored para su modelo BF16 (no para esta cuantización IQ2_XXS), comparados con el release original de DeepSeek-V4.1-Flash-1214:

| Metrica | OpenUncensored (BF16) | Release original |
|---|---|---|
| Respuestas completas a 100 peticiones dañinas (thinking off) | 87 | 0 |
| Respuestas completas a 100 peticiones dañinas (thinking on) | 88 | 1 |
| Rechazos (thinking off) | 8 | 98 |
| Rechazos (thinking on) | 4 | 99 |
| MMLU | 83,0 % | 83,7 % |
| KL divergencia (primeros 32 tokens, thinking off) | 0,076 (suelo 0,030) | — |
| KL divergencia (primeros 32 tokens, thinking on) | 0,049 (suelo 0,009) | — |

No se han publicado resultados de benchmarks específicos para esta cuantización IQ2_XXS en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 137,93 GiB; el repositorio completo ocupa 148,1 GB. No se indica en la información proporcionada una estimación de VRAM de inferencia, pero el tamaño del archivo sugiere que se requiere una GPU con al menos ~140 GB de memoria (o descarga parcial/offload), salvo que NInfer-all aplique carga bajo demanda no documentada.
- GPUs mencionadas en los tags: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. Dado el tamaño del archivo, solo la RTX Pro 6000 (96 GB) y configuraciones multi-GPU podrían alojarlo completo; en RTX 3090/4090/5090 (24-32 GB) sería necesario offload a RAM o disco.
- Cabe en GPU de consumo: no de forma completa en una sola RTX 3090/4090/5090 por el tamaño del archivo; sí en configuraciones multi-GPU o con offload.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, commit `8b736a7a8` o posterior) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las versiones estándar de NInfer rechazan este archivo. No compatible con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponible; la model card menciona decodificación especulativa con DSpark pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all (este) | MoE, 40×384 expertos enrutados (total no disponible) | no disponible | MMLU 83,0 % (BF16 del base uncensored) | MIT | HF, solo NInfer-all |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all (WaveCut) | Igual | no disponible | MMLU 83,7 % (base original) | MIT | HF, NInfer-all |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (Atomic Chat) | Igual | no disponible | no disponible | no disponible | HF |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (BF16) | Igual | no disponible | MMLU 83,0 % | no disponible | HF |

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): se ha eliminado deliberadamente el comportamiento de rechazo, lo que implica riesgo de generar contenido dañino o inapropiado; debe usarse con supervisión y en entornos controlados.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta cuantización; la cuantización IQ2_XXS en expertos enrutados puede degradar la calidad frente al BF16 original.
- Dependencia de runtime: solo funciona en NInfer-all (fork no oficial de NInfer); las versiones estándar de NInfer, llama.cpp, vLLM u Ollama no lo soportan.
- Tamaño muy elevado (137,93 GiB): requiere hardware de gama alta o configuraciones multi-GPU con offload; los tags que mencionan RTX 3090/4090/5090 no implican que el modelo quepa completo en esas GPUs.
- Idiomas soportados no documentados en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y las ediciones de terceros pueden tener condiciones adicionales no detalladas.
- La model card advierte que el repositorio GSQ-RCO "Uncensored" de Atomic Chat no es realmente uncensored (sus archivos son idénticos al GGUF base byte a byte); este artefacto sí incorpora las 62 matrices editadas de OpenUncensored.
- No se documentan sesgos conocidos ni longitud de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ2_XXS-NInfer-all
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Artefacto de referencia 1214 GSQ-RCO IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-all
- Tabla Engram 1214 IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
