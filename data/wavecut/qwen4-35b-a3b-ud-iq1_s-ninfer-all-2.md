# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all

## Resumen

WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all es un artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado específicamente para el motor de inferencia NInfer-all (un fork de NInfer mantenido por el propio autor, WaveCut). El modelo base es una mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, compuesta por 40 capas: 30 de Gated DeltaNet y 10 de atención dispersa (QSA), con 256 expertos enrutados por capa (8 activos más un experto compartido), un embedding de n-gramas con hashing, una torre de visión y un bloque MTP (multi-token prediction).

La relevancia de este artefacto radica en su agresiva cuantización mixta UD-IQ1_S de Unsloth, orientada a ejecutar un modelo multimodal de 35B en GPUs de consumo como la RTX 3090 o la RTX A6000. El autor conserva los bloques ggml originales del GGUF byte a byte (salvo las matrices de hiperconexión, requantizadas a Q8_0) y añade la torre de visión en BF16, el bloque MTP actualizado y una cabeza de propuesta de 131.072 filas para decodificación especulativa.

Es importante señalar que este artefacto solo funciona con NInfer-all: las builds estándar de NInfer lo rechazan porque la familia de modelos y los formatos `gguf_*` existen únicamente en el fork. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16, FP32 |
| Idiomas soportados | no disponible (el corpus de ranking de la cabeza de propuesta incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos con 40 capas: 30 capas de Gated DeltaNet (una arquitectura de atención lineal con estado recurrente) y 10 capas de atención dispersa QSA. Cada capa dispone de 256 expertos enrutados, de los que se activan 8 más un experto compartido por token, lo que da unos 3B de parámetros activos sobre 35B totales. Incluye además un embedding de n-gramas con hashing, una torre de visión para entrada de imagen y vídeo, y un bloque MTP (multi-token prediction) con su cabeza de propuesta.

En cuanto al artefacto cuantizado, el autor conserva los bloques ggml del GGUF de Unsloth byte a byte, con una excepción: las 80 matrices de hiperconexión "up" (atención y MLP de las 40 capas) se requantizan de Q4_K a Q8_0 usando el redondeo de referencia de ggml. Los expertos enrutados usan IQ1_S (24 capas de gate y up), IQ1_M (8), IQ2_XXS (8) e IQ2_XS/down IQ2_XXS (32) e IQ2_XS (8), almacenados en orden expert-major para que cada experto ocupe un rango contiguo de bytes. Los expertos compartidos y las proyecciones QSA usan Q5_K; las capas Gated DeltaNet usan Q4_K y Q8_0; los routers se guardan en BF16. La torre de visión es el `mmproj-BF16.gguf` de Unsloth (0,9 GB). El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran tamaño con solo ~3B de parámetros activos por token.
- Procesamiento de imagen y vídeo mediante la torre de visión incluida (pipeline `image-text-to-text`).
- Decodificación especulativa mediante el bloque MTP y la cabeza de propuesta de 131.072 filas, que acelera la generación verificando borradores contra la cabeza completa.
- Capacidades multilingües: no disponibles explícitamente, aunque la cabeza de propuesta incluye 1.024 tokens rusos frecuentes en su corpus de ranking.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: ejecutar un modelo de 35B con visión en una RTX 3090 o RTX A6000 gracias a la cuantización IQ1_S/IQ2_XXS, que reduce el peso del modelo a un tamaño manejable en VRAM de 24-48 GB.
- Generación de texto acelerada con decodificación especulativa: el bloque MTP y la cabeza de propuesta permiten generar varios tokens por paso de verificación, útil en aplicaciones interactivas donde la latencia importa.
- Análisis de imágenes y vídeo en local: la torre de visión en BF16 permite describir, clasificar o extraer información de contenido visual sin depender de APIs externas.
- Experimentación en investigación sobre arquitecturas híbridas: las 30 capas Gated DeltaNet y 10 QSA ofrecen un banco de pruebas para estudiar atención lineal y dispersa en un modelo real de 35B.
- Despliegue en entornos con presupuesto de VRAM limitado: la cuantización mixta por tensor permite ajustar el equilibrio entre calidad y memoria, con expertos en IQ1/IQ2 y proyecciones críticas en Q5_K/Q8_0.
- Evaluación de motores de inferencia alternativos: el artefacto está diseñado para NInfer-all y sirve para comparar el rendimiento de este fork frente a otras herramientas (llama.cpp, vLLM) en modelos MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,4 GB, de los cuales la torre de visión son 0,9 GB en BF16; la cuantización IQ1_S/IQ2_XXS de los expertos reduce el peso de los 35B a un rango compatible con GPUs de 24-48 GB.
- GPU recomendadas según las etiquetas del autor: RTX 3090 (24 GB) y RTX A6000 (48 GB).
- Cabe en GPU de consumo: sí, en RTX 3090 según las etiquetas del repositorio; no hay datos para GPUs de menos de 24 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), disponible en GitHub Releases o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, solo NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, GGUF estándar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, pesos originales |

El artefacto de WaveCut es una variante de inferencia del GGUF de Unsloth, orientada a un motor específico; el GGUF de Unsloth es la referencia estándar para llama.cpp y herramientas compatibles, y el modelo original de Qwen es la fuente sin cuantizar.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan.
- La cuantización IQ1_S/IQ2_XXS es extremadamente agresiva y previsiblemente degrada la calidad respecto al modelo original; no hay benchmarks publicados que cuantifiquen la pérdida.
- Riesgo de alucinación no evaluado en la información disponible.
- Idiomas soportados no documentados; la presencia de tokens rusos en la cabeza de propuesta sugiere sesgo hacia ese idioma en la decodificación especulativa.
- El bloque MTP se actualizó el 7 de diciembre de 2026; los archivos descargados antes tienen el bloque antiguo y deben volver a descargarse.
- El autor solicita patrocinio para financiar las GPUs de desarrollo; el proyecto depende de un único mantenedor.
- No se documentan restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Commit de Qwen con el MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
