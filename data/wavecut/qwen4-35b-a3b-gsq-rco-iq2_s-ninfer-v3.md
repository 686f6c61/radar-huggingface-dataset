# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, desarrollado por Qwen (Alibaba). Esta ficha describe el artefacto **Qwen4-35B-A3B GSQ-RCO IQ2_S-NInfer-v3**, publicado por WaveCut: una cuantización mixta a 2,75 bits por peso (formato IQ2_S en media global) derivada del GGUF de ISTA-DASLab y empaquetada específicamente para el motor de inferencia NInfer-all, un fork de NInfer.

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa con 8 activos más un experto compartido, un *embedding* de n-gramas con hash (PLE), una torre de visión y un bloque MTP (multi-token prediction) con cabeza de propuesta. El objetivo del artefacto es ejecutar un modelo multimodal de 35B en GPUs de consumo como la RTX 3090 gracias a la cuantización agresiva y a la decodificación especulativa que aporta el bloque MTP junto con el drafter DFlash2 de RadixArk.

Es relevante ahora porque demuestra que la cuantización extrema por tensor (GSQ + RCO) permite servir modelos MoE grandes en hardware asequible, aunque con una dependencia fuerte de un motor concreto (NInfer-all) y de un formato propietario del fork.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, bloque MTP, torre de visión, embedding de n-gramas (PLE) |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta GSQ-RCO a 2,75 bits/peso: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 según tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; bloques ggml preservados byte a byte salvo matrices de hiperconexión re-cuantizadas a Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es una MoE híbrida con dos tipos de capa: 30 capas Gated DeltaNet (atención lineal recurrente con compuertas) y 10 capas de atención dispersa QSA (query sparse attention). Cada capa enruta tokens entre 256 expertos, activando 8 más un experto compartido, lo que da los ~3B parámetros activos. Se añaden un *embedding* de n-gramas con hash (PLE) para memorizar patrones locales, una torre de visión para entrada imagen-texto y un bloque MTP con cabeza de propuesta para decodificación especulativa. Los routers se almacenan en BF16 (valores F32 originales exactamente representables en BF16) y los expertos compartidos en Q8_0.

La cuantización GSQ (Global Scale Quantization o similar, según la model card) cuantiza cada tensor individualmente y RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño. Los expertos enrutados se almacenan en formato *expert-major* (un experto es un rango contiguo de bytes) con tipos por capa y proyección: gate/up desde IQ1_S (3 capas) e IQ1_M (3 capas) hasta IQ3_S (7 capas); down desde IQ2_XXS (3 capas) hasta IQ3_S (16 capas). Las capas QSA usan IQ4_XS, Q4_K, Q5_K y Q6_K en query/output, con key/value en BF16. Las capas Gated DeltaNet usan IQ4_XS, Q4_K y Q5_K en query-key-value-gate y output, con proyecciones a/b en BF16. La cabeza de salida y la tabla de tokens están en Q5_K/BF16, y la cabeza de propuesta contiene 131.072 filas de la cabeza de salida (los tokens más frecuentes del corpus de ranking del repositorio).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados del GGUF actualizado de ISTA-DASLab (revisión `cd2fc3d8`); el resto de pesos no cambia byte a byte.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de ~3B parámetros activos.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`, torre de visión incluida en el artefacto).
- Decodificación especulativa mediante bloque MTP con cabeza de propuesta y drafter DFlash2 de RadixArk.
- Atención híbrida: capas Gated DeltaNet para contexto largo eficiente y capas QSA para atención dispersa.
- Memoria de n-gramas con hash (PLE) para patrones locales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo *thinking*: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local en RTX 3090**: el artefacto está diseñado y etiquetado para RTX 3090; con 2,75 bits/peso y ~3B parámetros activos, permite ejecutar un modelo de 35B en 24 GB de VRAM usando NInfer-all, útil para prototipado y desarrollo sin GPU de centro de datos.
- **Asistentes multimodales en el borde**: la torre de visión incluida permite tareas de descripción de imágenes, OCR o pregunta-respuesta visual en despliegues con hardware de consumo, siempre que se use NInfer-all.
- **Generación de texto con decodificación especulativa**: el bloque MTP y el drafter DFlash2 aceleran la generación en entornos donde la latencia importa, como chat interactivo o autocompletado.
- **Investigación en cuantización extrema**: el artefacto sirve como referencia reproducible para estudiar el impacto de GSQ-RCO a 2,75 bits/peso en calidad y velocidad, comparando con el GGUF base de ISTA-DASLab.
- **Evaluación de arquitecturas híbridas Gated DeltaNet + QSA**: útil para investigadores que quieran medir el comportamiento de atención lineal y dispersa en un MoE de 35B.
- **Procesamiento de documentos con contexto largo**: las 30 capas Gated DeltaNet están pensadas para secuencias largas; se usaría para resumir o extraer información de documentos extensos, aunque la longitud de contexto exacta no está disponible.
- **Pipelines de visión por computador con LLM**: clasificación y descripción de imágenes en flujos batch donde el coste por token es crítico, aprovechando los ~3B parámetros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 44,4 GB en disco, pero el artefacto está cuantizado a 2,75 bits/peso; el tamaño en memoria de los pesos de 35B a esa tasa ronda los 12-13 GB, más overhead de KV cache, torre de visión y buffers del motor. No se proporciona una cifra oficial de VRAM.
- **GPU recomendadas**: RTX 3090 (etiqueta explícita del autor, 24 GB). No se indican A100, H100 ni otras.
- **GPU de consumo**: sí, diseñado para RTX 3090; no se confirma compatibilidad con GPUs de menos VRAM.
- **Opciones de despliegue**: exclusivamente NInfer-all (fork de iamwavecut), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el archivo; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El autor menciona decodificación especulativa vía MTP y DFlash2, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO IQ2_S-NInfer-v3 (este) | 35B totales / ~3B activos | no disponible | 2,75 bits/peso (GSQ-RCO) | Apache 2.0 | NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | GSQ-RCO GGUF | no disponible en la ficha | GGUF estándar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | pesos originales | no disponible en la ficha | múltiples |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia de motor**: el archivo solo funciona en NInfer-all (rama `master`), un fork mantenido por un único autor; las builds estándar de NInfer lo rechazan. Riesgo de mantenimiento y de continuidad del proyecto.
- **Formato no estándar**: los bloques ggml se preservan byte a byte salvo las matrices de hiperconexión re-cuantizadas a Q8_0; el motor multiplica los bloques *in place*. No es portable a llama.cpp ni a otros runners sin conversión.
- **Cuantización extrema**: 2,75 bits/peso con expertos en IQ1_S/IQ1_M/IQ2_XXS puede degradar la calidad respecto al modelo original; no hay benchmarks publicados que lo cuantifiquen.
- **Actualización del bloque MTP**: archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo; hay que volver a descargar. Las cachés de contexto en disco o perfiles de expertos del archivo anterior no son compatibles.
- **Idiomas**: no se especifican idiomas soportados.
- **Contexto**: no se especifica la longitud máxima de contexto.
- **Sesgos y alucinación**: no hay información sobre sesgos ni tasas de alucinación en la documentación proporcionada.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y el GGUF de origen tienen sus propias condiciones que conviene verificar.
- **Soporte del autor**: el autor solicita patrocinio para costear alquileres de GPU; el proyecto depende de financiación externa.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo original con MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Paper arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Paper arXiv 2605.00649: https://arxiv.org/abs/2605.00649
