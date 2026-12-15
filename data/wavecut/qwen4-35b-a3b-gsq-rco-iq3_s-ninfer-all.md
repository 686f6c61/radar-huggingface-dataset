# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen. Este artefacto concreto, publicado por WaveCut, es una cuantización IQ3_S (3,50 bits por peso) del GGUF GSQ-RCO de IST Austria DASLab, empaquetada en el formato propietario NInfer v3 para el fork NInfer-all. Incluye la torre de visión, el bloque MTP con su cabeza de propuesta y el drafter DFlash2 de RadixArk.

El modelo resulta relevante porque demuestra que un MoE de 35B puede ejecutarse en una GPU de consumo como la RTX 3090 gracias a la combinación de activación dispersa (8 de 256 expertos enrutados más un experto compartido por token), cuantización mixta agresiva por tensor y un motor de inferencia especializado que multiplica los bloques ggml en su sitio. La arquitectura híbrida de 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA) más un embedding de n-gramas con hash reduce el coste de atención en contextos largos.

La licencia Apache 2.0 y el pipeline image-text-to-text lo sitúan como una opción práctica para despliegues multimodales en hardware modesto, aunque el artefacto solo funciona con NInfer-all y no con NInfer estándar ni con llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados, 8 activos + 1 compartido por token, bloque MTP y torre de visión |
| Parámetros totales | 35B |
| Parámetros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_S global (3,50 bits/peso); por tensor: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato NInfer v3, con bloques ggml propietarios `gguf_*`) |
| Tamaño del repositorio | 54,2 GB |
| Modelo base | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Librería | ninfer |
| Pipeline | image-text-to-text |
| Descargas / likes | 25.143 / 12 |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en 40 capas: 30 capas Gated DeltaNet (un modelo de estado lineal con compuertas) y 10 capas de atención dispersa QSA. El bloque MoE tiene 256 expertos enrutados por capa, de los que se activan 8 más un experto compartido, lo que da unos 3B de parámetros activos sobre 35B totales. Se añade un embedding de n-gramas con hash (proyecciones PLE), una torre de visión para entrada image-text-to-text, un bloque MTP (multi-token prediction) con cabeza de propuesta y el drafter DFlash2 de RadixArk para decodificación especulativa.

La cuantización GSQ cuantiza cada tensor y RCO le asigna un tipo ggml bajo un presupuesto de tamaño. En este artefacto los bloques ggml se conservan byte a byte, salvo las matrices de hyper-connection, que se recuantizan a Q8_0. Los expertos enrutados usan tipos entre IQ1_M e IQ3_S según capa y proyección (gate y up: IQ1_M en 1 capa, IQ3_S en 27; down: IQ3_S en 37); los expertos compartidos van en Q8_0. Las capas QSA usan query IQ4_XS a Q6_K, key y value en BF16 e indexer BF16. Las capas GDN usan proyecciones query-key-value-gate de IQ4_XS a Q6_K y proyecciones a/b en BF16. La cabeza de salida va en Q6_K, la tabla de tokens en BF16 y la cabeza de propuesta contiene 131.072 filas de la cabeza de salida en sus bloques Q6_K. Los routers son BF16 (los valores F32 del GGUF son exactos en BF16).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados del GGUF actualizado de ISTA-DASLab (revisión `cd2fc3d8`).

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con ~3B activos.
- Procesamiento multimodal image-text-to-text mediante la torre de visión incluida en el artefacto.
- Decodificación especulativa con bloque MTP y drafter DFlash2, que acelera la generación al proponer varios tokens por paso.
- Embedding de n-gramas con hash (PLE) para mejorar la representación de secuencias.
- Atención híbrida (Gated DeltaNet + QSA dispersa) orientada a contextos largos con coste reducido.
- Cabeza de propuesta con 131.072 filas de la cabeza de salida para verificar borradores del MTP.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: el artefacto está pensado para ejecutarse en una RTX 3090 con NInfer-all, lo que permite desplegar un modelo de visión y lenguaje de 35B en hardware de gama alta consumer.
- Generación de texto acelerada con decodificación especulativa: el bloque MTP y el drafter DFlash2 proponen tokens que la cabeza completa verifica, reduciendo la latencia por token en comparación con la generación autoregresiva clásica.
- Asistentes con contexto largo: las 30 capas Gated DeltaNet y las 10 capas QSA dispersa están diseñadas para manejar secuencias extensas con menor coste que una atención completa, adecuadas para resúmenes de documentos largos.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, formularios o diagramas combinados con instrucciones textuales.
- Investigación en cuantización extrema: el artefacto sirve como referencia reproducible de cuantización mixta por tensor (GSQ-RCO) con tipos desde IQ1_M hasta Q8_0, útil para estudiar el impacto de cada tipo en la calidad.
- Evaluación de motores de inferencia: al requerir NInfer-all desde el commit `bd95713857` (release 2026-12-06.2), es un caso de prueba para validar el soporte de formatos `gguf_*` propietarios y la multiplicación de bloques ggml en su sitio.
- Despliegue en contenedor: la imagen Docker `ghcr.io/iamwavecut/ninfer-all` permite ejecutar el artefacto sin compilar el motor manualmente, útil en entornos de CI o servidores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 54,2 GB en disco; con cuantización IQ3_S (3,50 bits/peso) el peso en memoria ronda los 15-16 GB para los 35B, más overhead de KV cache, torre de visión y drafter. No se proporciona una cifra oficial de VRAM.
- GPU recomendadas: el tag `rtx-3090` indica que el artefacto está probado para RTX 3090 (24 GB). No se especifican otras GPU.
- Cabe en GPU consumer: sí, al menos en RTX 3090 según el tag del autor; no se confirma para modelos con menos VRAM.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama `master` de `iamwavecut/ninfer-all`), desde sus releases o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar rechaza el archivo; llama.cpp, vLLM, Ollama y TGI no están soportados según la model card.
- Latencia y throughput estimados: no disponible. La decodificación especulativa con MTP y DFlash2 está orientada a reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | no disponible en la información | pesos originales de Qwen |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | ~3B | no disponible | Apache 2.0 (según este artefacto) | GGUF estándar (llama.cpp) |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all | 35B | ~3B | no disponible | Apache 2.0 | GGUF NInfer v3 (solo NInfer-all) |

El artefacto de WaveCut es una variante de ejecución del GGUF de ISTA-DASLab: conserva los bloques ggml byte a byte (salvo hyper-connection recuantizadas a Q8_0) y añade el bloque MTP actualizado, la torre de visión y el drafter DFlash2 en un único archivo. Frente al GGUF estándar, gana el soporte de decodificación especulativa integrada pero pierde portabilidad al requerir un fork concreto del motor. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all (rama `master`, commit `bd95713857` o posterior, release 2026-12-06.2). NInfer estándar lo rechaza y llama.cpp, vLLM, Ollama y TGI no lo soportan.
- La cuantización IQ3_S (3,50 bits/peso) con tipos tan agresivos como IQ1_M e IQ2_XXS en algunas capas puede degradar la calidad frente al modelo original; no se publican evaluaciones que cuantifiquen la pérdida.
- El bloque MTP se actualizó el 7 de diciembre de 2026; las descargas anteriores contienen el bloque antiguo y deben repetirse. El identificador del artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos previos no son reutilizables.
- Los archivos descargados antes de esa fecha producen el mismo texto sin borradores, pero distinto comportamiento con decodificación especulativa.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo multimodal de propósito general, son esperables los sesgos típicos de los datos de entrenamiento, pero no se documentan.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto: no disponible; aunque la arquitectura híbrida está orientada a contextos largos, no se especifica la ventana máxima.
- La licencia Apache 2.0 permite uso comercial, pero el motor NInfer-all es un fork mantenido por un particular que solicita patrocinio para costear las GPU; la continuidad del soporte no está garantizada.
- El tamaño del repositorio (54,2 GB) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- Commit `bd95713857`: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Artículos referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (no se proporcionan URL directas en la información disponible)
