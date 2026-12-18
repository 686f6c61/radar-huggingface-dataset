# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen (Alibaba). Emplea una arquitectura híbrida de 40 capas: 30 capas Gated DeltaNet (atención lineal) y 10 capas de atención dispersa (QSA), con 256 expertos enrutados por capa, de los cuales se activan ocho más un experto compartido. Incluye además una torre de visión y un bloque MTP (multi-token prediction).

Esta ficha concreta, publicada por WaveCut, es un artefacto en formato NInfer v3 (librería `ninfer`) construido a partir de la cuantización dinámica UD-IQ1_S de Unsloth del GGUF original. No es un modelo nuevo: es una reempaquetado del GGUF de Unsloth con todos los bloques ggml preservados byte a byte (salvo las matrices de hiper-conexión, requantizadas de Q4_K a Q8_0) para su uso exclusivo en NInfer-all, un fork de NInfer que añade soporte para esta familia de modelos y los formatos `gguf_*`. El artefacto incluye la torre de visión en BF16, el bloque MTP actualizado y una cabeza de propuesta de 131.072 filas.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de 35B con cuantización IQ1_S (muy agresiva) en GPU de consumo como la RTX 3090 o la RTX A6000, gracias a una representación mixta por tensor y a un motor de inferencia que multiplica los bloques ggml in place. Es, sin embargo, un artefacto altamente especializado: solo funciona con NInfer-all desde el commit `e626020593` o builds posteriores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados, 8 activos + 1 compartido, torre de visión, bloque MTP |
| Parámetros totales | 35B |
| Parámetros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta por tensor: IQ1_S (24 capas gate/up), IQ1_M (8), IQ2_XXS (8 gate/up, 32 down), IQ2_XS (8 down), Q5_K (expertos compartidos y proyecciones QSA), Q4_K (GDN q/k/v/z/o, output head), Q8_0 (GDN a/b, hiper-conexión), BF16 (routers, indexer QSA, torre de visión, MTP), IQ4_NL (token table), FP32 (controles GDN, normas) |
| Idiomas soportados | no disponible (la cabeza de propuesta incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (bloques ggml preservados del GGUF, con torre de visión en BF16 y bloque MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención en una arquitectura de 40 capas: 30 capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) y 10 capas de atención dispersa QSA con un indexer en BF16. Sobre esa columna vertebral se aplica un bloque MoE con 256 expertos enrutados por capa, de los que se activan 8 más un experto compartido por token, lo que da lugar a unos 3B de parámetros activos sobre 35B totales. El modelo incorpora además un hashed n-gram embedding, una torre de visión para entrada image-text-to-text y un bloque MTP (multi-token prediction) con su propia cabeza de propuesta.

El artefacto de WaveCut no reentrena nada: reempaqueta el GGUF UD-IQ1_S de Unsloth conservando los bloques ggml de cada tensor byte a byte, con la excepción de las 80 matrices de hiper-conexión (up de atención y MLP de las 40 capas), que se requantizan de Q4_K a Q8_0 con el redondeo de referencia de ggml. La cabeza de propuesta del MTP usa 131.072 filas de la output head en sus bloques Q4_K, correspondientes a los tokens más frecuentes del corpus de ranking del repositorio. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados del GGUF actualizado de Unsloth (revisión `400b9113`); el resto de pesos permanece idéntico byte a byte. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado del modelo base Qwen4.
- Comprensión de imagen y vídeo: pipeline `image-text-to-text` con torre de visión en BF16 (0,9 GB) y preprocesadores de imagen y vídeo incluidos.
- Generación de código y matemáticas (capacidades estándar de la familia Qwen4, aunque no se publican benchmarks en esta ficha).
- Decodificación especulativa mediante el bloque MTP y su cabeza de propuesta de 131.072 filas, que permite proyectar borradores y verificarlos con la cabeza completa.
- Capacidades multilingües: el modelo base Qwen4 es multilingüe, pero la model card no detalla la lista de idiomas; la cabeza de propuesta incluye 1.024 tokens rusos frecuentes.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes: no disponible explícitamente en la información proporcionada.
- Eficiencia de memoria: cuantización mixta IQ1_S/IQ1_M/IQ2_XXS/IQ2_XS en expertos enrutados, con expertos compartidos y proyecciones QSA en Q5_K, orientada a GPU de consumo.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un MoE de 35B con ~3B activos en una RTX 3090 o RTX A6000 gracias a la cuantización IQ1_S y a la representación mixta por tensor, que reduce el peso en disco y en VRAM respecto a cuantizaciones uniformes.
- Asistentes multimodales en local: el artefacto incluye la torre de visión en BF16 y los preprocesadores de imagen y vídeo, por lo que puede usarse para descripción de imágenes, VQA y resumen de vídeo sin depender de APIs externas.
- Decodificación especulativa con MTP: integrar el bloque MTP y la cabeza de propuesta para acelerar la generación en NInfer-all, verificando cada borrador con la cabeza completa de 131.072 filas.
- Experimentación con arquitecturas híbridas: evaluar el comportamiento de las 30 capas Gated DeltaNet frente a las 10 capas QSA en tareas de contexto largo, aprovechando que el artefacto preserva los bloques ggml originales.
- Investigación sobre cuantización extrema: comparar el impacto de IQ1_S/IQ1_M/IQ2_XXS en expertos enrutados frente a Q5_K en expertos compartidos, usando el artefacto como referencia reproducible byte a byte.
- Despliegue en entornos con VRAM limitada: usar la cuantización mixta para servir el modelo en una sola GPU de 24 GB (RTX 3090) o 48 GB (RTX A6000) con el motor NInfer-all, que multiplica los bloques ggml in place.
- Reproducción de resultados con MTP actualizado: el artefacto fija el bloque MTP de diciembre de 2026 y permite reproducir exactamente la generación con borradores, siempre que se use la misma revisión de NInfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 32,4 GB; con cuantización IQ1_S/IQ1_M/IQ2_XXS/IQ2_XS en expertos y Q5_K/Q4_K/Q8_0 en el resto, el peso en VRAM ronda los 32 GB, más overhead del motor y de la torre de visión (0,9 GB en BF16).
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB) son las mencionadas en los tags del artefacto; en 24 GB habría que descargar parte de los expertos a CPU o usar offloading, mientras que en 48 GB cabe el artefacto completo con margen.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) con offloading parcial; en RTX A6000 (48 GB) cabe completo.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer) desde el commit `e626020593` o builds posteriores; también existe la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream rechaza el archivo, y llama.cpp, vLLM, Ollama o TGI no soportan el formato NInfer v3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors / transformers | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B UD-IQ1_S (Unsloth) | 35B | ~3B | no disponible | Apache 2.0 | GGUF / llama.cpp, NInfer-all | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Este artefacto (WaveCut) | 35B | ~3B | no disponible | Apache 2.0 | NInfer v3 / NInfer-all | Hugging Face (WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3) |

La comparativa se limita a las tres variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos de la misma categoría. La diferencia clave entre ellas es el motor de inferencia y el formato: el base usa transformers, el de Unsloth usa GGUF estándar y este artefacto usa NInfer v3 con soporte exclusivo en NInfer-all.

## Limitaciones y advertencias

- Exclusividad de motor: el artefacto solo funciona con NInfer-all desde el commit `e626020593`; NInfer upstream lo rechaza y no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Cuantización extrema: los expertos enrutados usan IQ1_S, IQ1_M, IQ2_XXS e IQ2_XS, lo que degrada la calidad respecto al modelo en BF16 o a cuantizaciones Q4/Q5; el impacto exacto no está cuantificado en la información disponible.
- Requantización de hiper-conexión: las 80 matrices up se requantizan de Q4_K a Q8_0 con el redondeo de referencia de ggml, lo que introduce una diferencia respecto al GGUF original.
- Bloque MTP actualizado: si se descargó el archivo antes del 7 de diciembre de 2026, contiene el bloque MTP antiguo y debe descargarse de nuevo; la caché de contexto en disco o el perfil de expertos registrados con el archivo anterior no son reutilizables.
- Idiomas: la model card no detalla la lista de idiomas soportados; la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere un sesgo hacia ese idioma en la decodificación especulativa.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero la dependencia de NInfer-all (fork mantenido por un particular que solicita patrocinio) introduce un riesgo de mantenimiento para producción.
- Longitud de contexto: no disponible en la información proporcionada.
- Tool calling y agentes: no se documenta soporte explícito en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Commit compatible: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor (patrocinio): https://selit.ski/#contact
