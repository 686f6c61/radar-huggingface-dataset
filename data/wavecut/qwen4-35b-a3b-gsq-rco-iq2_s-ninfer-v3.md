# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros desarrollado por Qwen (Alibaba), con aproximadamente 3.000 millones de parámetros activos por token. Esta ficha corresponde a un artefacto cuantizado publicado por WaveCut en formato GGUF con precisión mixta de 2,75 bits por peso, derivado del trabajo de cuantización GSQ-RCO de ISTA-DASLab, y diseñado para ejecutarse en el motor de inferencia NInfer-all (un fork de NInfer).

El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados con 8 activos más un experto compartido, un tower de visión, un bloque MTP (multi-token prediction) con cabeza de propuesta y un drafter DFlash2 de RadixArk. Está pensado para ejecutarse en GPUs de consumo como la RTX 3090, lo que lo hace relevante para quienes quieren inferencia de un MoE grande en hardware asequible.

La cuantización GSQ asigna a cada tensor su tipo ggml bajo un presupuesto de tamaño, y RCO se encarga de esa asignación; el artefacto conserva los bloques ggml byte a byte (salvo las matrices de hyper-connection, requantizadas a Q8_0), y el motor multiplica los bloques in situ.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet, 10 atención dispersa QSA), 256 expertos enrutados, 8 activos + 1 experto compartido, tower de visión, bloque MTP |
| Parámetros totales | 35B (aproximado, nombre del modelo) |
| Parámetros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16, FP32 (precisión mixta; 2,75 bits por peso de media) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, librería `ninfer`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido con dos tipos de capa: 30 capas de Gated DeltaNet (un mecanismo de estado lineal) y 10 capas de atención dispersa QSA. Cada capa tiene 256 expertos enrutados, de los que se activan 8 por token más un experto compartido, lo que da unos 3B parámetros activos sobre 35B totales. Incluye un tower de visión (pipeline `image-text-to-text`), un bloque MTP con cabeza de propuesta (131.072 filas de la cabeza de salida en bloques Q5_K, correspondientes a los tokens más frecuentes del corpus de ranking del repositorio), un drafter DFlash2 de RadixArk y proyecciones n-gram (PLE) en BF16.

La cuantización GSQ cuantiza cada tensor y RCO le asigna su tipo ggml bajo un presupuesto de tamaño. Los expertos enrutados se almacenan en orden expert-major (un experto es un rango contiguo de bytes), con tipos por capa y proyección: gate y up en IQ1_S (3 capas), IQ1_M (3), IQ2_XXS (15), IQ2_XS (9), IQ2_S (3), IQ3_S (7); down en IQ2_XXS (3), IQ2_XS (10), IQ2_S (9), IQ3_XXS (2), IQ3_S (16). Los expertos compartidos van en Q8_0. Los routers están en BF16 (valores F32 del GGUF, cada uno exactamente representable en BF16). Las matrices de hyper-connection se requantizaron a Q8_0 con el redondeo de referencia de ggml. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias al tower de visión incluido en el artefacto.
- Decodificación especulativa mediante el bloque MTP y el drafter DFlash2, que aceleran la generación.
- Predicción multi-token (MTP) con cabeza de propuesta para borradores de tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en RTX 3090: el artefacto está etiquetado para RTX 3090 y pesa 44,4 GB en el repo, con 2,75 bits por peso, lo que permite ejecutar un MoE de 35B en una GPU de consumo de 24 GB si el motor NInfer-all gestiona la memoria por bloques.
- Despliegue con decodificación especulativa: el bloque MTP y el drafter DFlash2 incluidos permiten generar borradores de tokens y verificarlos con la cabeza completa, reduciendo la latencia en cargas de generación larga.
- Aplicaciones de imagen y texto: el pipeline `image-text-to-text` y el tower de visión permiten tareas de descripción de imágenes, VQA o extracción de información de documentos escaneados.
- Experimentación con cuantización extrema: el artefacto sirve para investigar el impacto de precisión mixta de 2,75 bits por peso en un MoE grande, comparando tipos por capa y proyección.
- Evaluación de motores de inferencia: al requerir NInfer-all (commit `bd95713857` o release `2026-12-06.2`), es útil para probar el fork y su soporte de formatos `gguf_*` y de la familia Qwen4.
- Investigación en arquitecturas híbridas: las 30 capas Gated DeltaNet y las 10 QSA permiten estudiar el equilibrio entre estado lineal y atención dispersa en modelos MoE.
- Prototipado de asistentes con contexto multimodal: combinando el tower de visión y la generación de texto, se pueden montar demos de asistente que respondan sobre imágenes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 44,4 GB; con 2,75 bits por peso y ~35B parámetros, los pesos rondan los 12 GB teóricos, pero el artefacto incluye tower de visión, MTP, drafter y cabezas, por lo que el tamaño real en disco es de 44,4 GB.
- GPU recomendada: RTX 3090 (etiqueta explícita del autor), con 24 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 3090 según el autor; no hay datos para otras consumer GPUs.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto) | 35B | ~3B | no disponible | apache-2.0 | GGUF NInfer v3, solo NInfer-all |
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | no disponible | apache-2.0 | GGUF estándar (modelo base de este artefacto) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: el artefacto solo funciona en NInfer-all; las builds estándar de NInfer lo rechazan porque la familia Qwen4 y los formatos `gguf_*` existen únicamente en el fork.
- Versión de motor mínima: requiere NInfer-all desde el commit `bd95713857` (release `2026-12-06.2`).
- Actualización del bloque MTP: el 7 de diciembre de 2026 se actualizaron los pesos del MTP; los archivos descargados antes contienen el bloque antiguo y deben volver a descargarse. El id del artefacto es nuevo, por lo que las cachés de contexto en disco o los perfiles de expertos previos no son reutilizables.
- Cuantización extrema: 2,75 bits por peso con tipos IQ1_S e IQ2_XXS en varios expertos puede degradar la calidad respecto al modelo original; no hay benchmarks publicados que cuantifiquen esa pérdida.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Sesgos y alucinación: no hay información publicada en la model card sobre sesgos conocidos ni tasas de alucinación.
- Licencia: apache-2.0, permisiva para uso comercial, pero el modelo base y el artefacto deben respetar las condiciones de sus respectivos autores.
- Contexto: no se ha especificado la longitud de contexto soportada, lo que impide planificar cargas de contexto largo con seguridad.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- Commit bd95713857: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Commit del MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
- Papers referenciados: arXiv:2604.18556, arXiv:2605.00649
