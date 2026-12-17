# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) de 35.000 millones de parámetros totales, con unos 3.000 millones activos por token, desarrollado por el equipo Qwen. Su arquitectura combina 40 capas (30 de tipo Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa (ocho activos más un experto compartido), un bloque MTP (multi-token prediction) para decodificación especulativa y una torre de visión, lo que lo convierte en un modelo multimodal de entrada imagen/texto.

El artefacto aquí descrito, `WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all`, es una cuantización GGUF de precisión mixta (UD-Q4_K_M de Unsloth) empaquetada específicamente para NInfer-all, un fork del motor de inferencia NInfer. No es un modelo nuevo: es un formato de pesos optimizado para ejecutarse en GPUs de consumo como la RTX 3090 o la RTX A6000, manteniendo los bloques ggml del GGUF original tensor a tensor y re-cuantizando únicamente las matrices de hiperconexión del bloque MTP a Q8_0.

Su relevancia práctica radica en que permite ejecutar un modelo MoE multimodal de 35B con solo 3B activos en hardware de gama alta para consumo, con decodificación especulativa integrada (bloque MTP) y soporte de visión, todo bajo licencia Apache 2.0. El repositorio acumula 35.487 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, con bloque MTP y torre de visión |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta (UD-Q4_K_M): gate/up Q4_K (24 capas), Q5_K (8), IQ4_XS (8); down Q5_K (32), Q6_K (8); shared experts Q8_0; capas QSA Q8_0 + indexador BF16; capas GDN Q8_0; output head Q8_0; token table Q5_K; routers BF16; torre de visión BF16 (0.9 GB); MTP Q5_K con matrices de hiperconexión re-cuantizadas a Q8_0 |
| Idiomas soportados | no disponibles (la tabla n-gram incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3, librería `ninfer`) |
| Tamano del repositorio | 74,1 GB |
| Modelo base | `unsloth/Qwen4-35B-A3B-GGUF` (relación: cuantizado) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE híbrida: de las 40 capas, 30 son Gated DeltaNet (una variante de atención lineal con estado recurrente) y 10 son de atención dispersa QSA. Cada capa enruta cada token a ocho de 256 expertos más un experto compartido, lo que resulta en aproximadamente 3.000 millones de parámetros activos sobre 35.000 millones totales. Incorpora además un bloque MTP (multi-token prediction) con cabecera de propuesta para decodificación especulativa, una tabla de embeddings de n-gramas con hash y una torre de visión que habilita la entrada de imagen y vídeo.

El artefacto de WaveCut no modifica el entrenamiento del modelo base: conserva byte a byte los bloques ggml de cada tensor del GGUF de Unsloth y solo re-cuantiza a Q8_0 las matrices de hiperconexión y del mezclador final del bloque MTP. La cabecera de propuesta cubre 131.072 filas del output head (los tokens más frecuentes del corpus de ranking del repositorio, incluidos 1.024 tokens rusos frecuentes), de modo que el bloque MTP proyecta borradores a través de esas filas y el head completo verifica cada borrador. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados del GGUF actualizado de Unsloth (revisión `400b9113`); el resto de pesos permanece sin cambios.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Generación y comprensión de código, matemáticas y tareas analíticas.
- Capacidades multimodales: entrada de imagen y vídeo mediante la torre de visión (pipeline image-text-to-text).
- Decodificación especulativa nativa mediante el bloque MTP con cabecera de propuesta, que acelera la generación al proponer varios tokens por paso.
- Soporte de tool calling y function calling (capacidad esperada de la familia Qwen4; no se detalla en la información disponible).
- Soporte de agentes y razonamiento multi-paso (capacidad esperada; no se detalla en la información disponible).
- Capacidades multilingües: no disponibles en la ficha; la tabla n-gram incluye tokens rusos frecuentes, lo que sugiere cobertura al menos parcial de ruso.
- Atención lineal (Gated DeltaNet) en 30 de las 40 capas, orientada a eficiencia en contextos largos.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una RTX 3090 o RTX A6000 con cuantización Q4_K_M (74,1 GB de repo, pero solo ~3B activos por token), lo que permite ejecutar un MoE multimodal de 35B en estaciones de trabajo sin clúster.
- Asistentes multimodales de imagen y texto: la torre de visión en BF16 (0,9 GB) permite describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre vídeo dentro del mismo pipeline image-text-to-text.
- Generación de código asistida con decodificación especulativa: el bloque MTP propone borradores que el head completo verifica, reduciendo la latencia por token en tareas de autocompletado y generación de código en IDE.
- Atención al cliente automatizada: conversaciones multi-turno con razonamiento y posible tool calling para consultar sistemas internos; la arquitectura híbrida con 30 capas de atención lineal reduce el coste de contexto largo (longitud exacta no disponible).
- Procesamiento de documentos con razonamiento: extracción de datos de PDFs e imágenes combinando visión y modo de pensamiento para tareas de matemáticas o análisis financiero.
- Investigación en eficiencia de inferencia: el artefacto sirve como banco de pruebas para medir el impacto del bloque MTP, la cuantización mixta por tensor y la atención lineal Gated DeltaNet en throughput real sobre RTX 3090/A6000.
- Despliegue en pipelines de agentes: con soporte de tool calling y razonamiento multi-paso, puede integrarse en flujos que requieran planificación y ejecución de acciones encadenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 74,1 GB en disco; con cuantización Q4_K_M de precisión mixta y ~3B parámetros activos, se espera que la inferencia requiera del orden de 20-24 GB de VRAM para los pesos activos más caché, aunque no se proporciona una cifra oficial.
- GPU recomendadas según los tags del repositorio: RTX 3090 y RTX A6000.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) según los tags del autor; también en RTX A6000 (48 GB).
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer-all`, rama `master`), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo porque la familia de modelo y los formatos `gguf_*` solo existen en NInfer-all. No es compatible con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Latencia y throughput estimados: no disponibles. El bloque MTP está diseñado para acelerar la generación mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (UD-Q4_K_M, NInfer-all) | 35B / ~3B | no disponible | Apache 2.0 | GGUF / NInfer-all | Multimodal con visión y MTP; requiere fork específico |
| Qwen4-35B-A3B (original, Qwen) | 35B / ~3B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar; referencia de pesos |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B / ~3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones UD estándar; compatible con llama.cpp |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros MoE comparables en la información proporcionada |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all (fork de iamwavecut), no en NInfer estándar ni en llama.cpp, vLLM, Ollama o TGI. Requiere la build compatible `2026-12-17.4` o el commit `e626020593` o posterior.
- El bloque MTP se actualizó el 7 de diciembre de 2026; las descargas anteriores contienen el bloque antiguo y deben repetirse. Además, el identificador del artefacto es nuevo, por lo que cachés de contexto en disco o perfiles de expertos grabados con el archivo anterior se reinician.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad en la información disponible; como todo modelo generativo, puede producir contenido incorrecto con apariencia de veracidad.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada en la ficha; los idiomas soportados no están listados, aunque la tabla n-gram incluye 1.024 tokens rusos frecuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones derivadas deben cumplir también las condiciones de sus respectivos autores (Qwen y Unsloth).
- Caveat de producción: el ecosistema NInfer-all es un fork mantenido por un único desarrollador que solicita patrocinio para costear alquileres de GPU; la sostenibilidad a largo plazo del motor es un riesgo operativo a considerar.
- El repositorio pesa 74,1 GB, lo que exige espacio en disco considerable aunque los parámetros activos sean solo ~3B.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- Contacto para patrocinio: https://selit.ski/#contact
