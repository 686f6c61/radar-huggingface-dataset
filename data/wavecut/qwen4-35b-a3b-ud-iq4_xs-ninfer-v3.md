# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, desarrollado por Qwen. Emplea una arquitectura híbrida con 40 capas: 30 capas Gated DeltaNet y 10 capas de atención dispersa (QSA), 256 expertos enrutados por capa (8 activos más un experto compartido), un embedding de n-gramas con hashing, una torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa. Soporta entrada de imagen y texto (pipeline `image-text-to-text`).

La ficha que nos ocupa, `WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3`, no es el modelo original sino un artefacto de cuantización mixta en formato GGUF generado por WaveCut para NInfer-all, un fork del motor de inferencia NInfer. Mantiene los bloques ggml del GGUF de Unsloth (UD-IQ4_XS) byte a byte en los expertos enrutados, re-cuantiza las matrices de hiper-conexión a Q8_0 e incorpora la torre de visión en BF16 (0,9 GB) y el bloque MTP actualizado el 7 de diciembre de 2026. Es relevante porque permite ejecutar un MoE multimodal de este tamaño en una RTX 3090 con cuantización de 4 bits y decodificación especulativa por MTP, algo que el NInfer upstream no soporta y que exige este fork concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa (8 activos + 1 compartido), embedding de n-gramas hasheado, torre de visión y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q8_0 (expertos compartidos, proyecciones QSA, salida GDN, hiper-conexiones), Q5_K (query/key/value/gate de GDN, token table), Q6_K (output head, matrices up re-cuantizadas a Q8_0), BF16/FP32 (routers, normas, controles GDN, torre de visión) |
| Idiomas soportados | No disponible (el ranking del proposal head incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `ninfer`, motor NInfer-all) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros con 3B activos, 40 capas y 256 expertos enrutados por capa con 8 activos más un compartido. Diez de las capas emplean atención dispersa QSA (con indexador BF16) y las otras treinta Gated DeltaNet (Q5_K en query, key, value y gate `z`; Q8_0 en output y proyecciones `a` y `b`). Incluye un embedding de n-gramas con hashing, una torre de visión y un bloque MTP que se usa para generar borradores de decodificación especulativa; el proposal head proyecta 131.072 filas del output head (los tokens más frecuentes del corpus de ranking del repositorio, incluidos 1.024 tokens rusos frecuentes).

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Esta ficha es un artefacto de cuantización, no de entrenamiento: los expertos enrutados conservan en la cuantización los bloques del GGUF de Unsloth (gate y up IQ4_XS, down Q4_K en las 40 capas), en disposición expert-major (un experto ocupa un rango contiguo de bytes). Las 80 matrices up de hiper-conexión se re-cuantizaron de Q6_K a Q8_0 con redondeo de referencia de ggml, y el motor multiplica los bloques en su sitio. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día; el resto de pesos no cambió, pero los ficheros descargados antes deben volver a descargarse.

## Capacidades

- Generación de texto y razonamiento multilingüe (idiomas concretos no especificados).
- Comprensión de imagen y texto (pipeline `image-text-to-text`, torre de visión BF16 de 0,9 GB).
- Generación de código y matemáticas mediante el bloque base Qwen4-35B-A3B (no hay benchmarks específicos publicados para este artefacto).
- Decodificación especulativa por MTP: el bloque propone borradores y el output head completo los verifica.
- Soporte de llamada a herramientas y agentes: no disponible en la información proporcionada.
- Capacidad multimodal con preprocesador de imagen y vídeo del release.
- Ejecución pensada para una RTX 3090 mediante NInfer-all (cuantización IQ4_XS mixta).

## Casos de uso

- Inferencia local multimodal en una RTX 3090: el artefacto está diseñado para esa GPU; los ~3B activos del MoE reducen la cómputo por token y la torre de visión cabe en 0,9 GB en BF16.
- Despliegue de un asistente de imagen y texto en equipos con memoria limitada: usar `image-text-to-text` con la torre de visión y el preprocesador de vídeo incluidos.
- Servidores de chat con cuantización de 4 bits: el repo pesa 21,6 GB, cabe en VRAM de 24 GB con NInfer-all y permite servir el modelo sin GPU de clase datos-centro.
- Experimentación en decodificación especulativa: el bloque MTP y su proposal head de 131.072 filas permiten medir aceleración con borradores; útil en investigación de técnicas de draft-and-verify.
- Evaluación de MoE híbrido Gated DeltaNet/QSA en producción: 30 capas GDN y 10 QSA permiten estudiar el equilibrio cómputo-calidad frente a transformers densos de 35B.
- Benchmarking de motores de inferencia: comparar NInfer-all (que multiplica bloques in-place) con llama.cpp u otros motores que requieran re-cuantizar; útil para investigadores de kernels.
- Generación de código en local: con 3B activos y 4 bits, es viable en estaciones de trabajo individuales para autocompletado y revisión de código (requiere herramientas de agente, no documentadas aquí).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,6 GB; con 4 bits y 8 expertos activos de 256, un despliegue práctico cabe en 24 GB de VRAM (RTX 3090 / RTX 4090) más overhead de contexto; la torre de visión añade 0,9 GB en BF16.
- GPU recomendadas: RTX 3090 (objetivo declarado del artefacto) y RTX 4090 para uso consumer; A100/H100 solo si se necesita throughput alto o contexto muy largo (no especificado).
- Consumer GPU: sí, según los tags `rtx-3090`; Pascal y Volta requieren la imagen Docker `cuda12.9` de NInfer-all.
- Opciones de despliegue: solo NInfer-all (fork de NInfer, commit `e626020593` o posterior), desde GitHub releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal/Volta). Stock NInfer rechaza el fichero; vLLM, llama.cpp, Ollama o TGI no soportan estos formatos `gguf_*` ni la familia Qwen4 según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 | 35B / 3B | No disponible | Apache 2.0 | Sin benchmarks publicados | Requiere NInfer-all (fork) |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | No disponible | Apache 2.0 | Sin datos en esta ficha | Formato original, motor estándar |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B / 3B | No disponible | Apache 2.0 | Sin datos en esta ficha | GGUF estándar (llama.cpp y otros) |

Comparativa amplia con modelos de otra familia: no disponible. La diferencia práctica entre las tres variantes es el motor y el formato; el artefacto de WaveCut conserva los bloques GGUF en lugar de re-cuantizar y añade el bloque MTP actualizado, pero no hay métricas de rendimiento publicadas para verificarlo.

## Limitaciones y advertencias

- No funciona con NInfer stock ni con motores GGUF convencionales (llama.cpp, Ollama, vLLM); solo NInfer-all desde el commit `e626020593`.
- Los ficheros descargados antes del 7 de diciembre de 2026 tienen el bloque MTP antiguo y deben volver a descargarse; una caché de contexto en disco o perfil de expertos previos no se reutilizan con el nuevo artefacto.
- La re-cuantización de las matrices up de hiper-conexión de Q6_K a Q8_0 introduce un cambio respecto al GGUF original (los expertos y expertos compartidos se conservan byte a byte).
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización de 4 bits cabe esperar degradación frente al modelo en BF16.
- Idiomas soportados no especificados; el proposal head incluye 1.024 tokens rusos frecuentes, lo que sugiere sesgo hacia ese idioma en los borradores MTP.
- Licencia Apache 2.0 permisiva para uso comercial, pero el despliegue real depende del fork NInfer-all, mantenido por un particular que solicita patrocinios para pagar sus alquileres de GPU; riesgo de mantenimiento y continuidad.
- Longitud de contexto y prestaciones en contexto largo no disponibles; no se puede garantizar el comportamiento de la atención dispersa QSA más allá de lo que documente el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base con pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de referencia `e626020593`: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto/patrocinio del autor: https://selit.ski/#contact
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta)
