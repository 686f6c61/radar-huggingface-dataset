# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen
Qwen3.8-Flash-Next-NInfer-v3 (IQ3_S) es una cuantización mixta en formato GGUF de un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros, unos 6.000 millones activos por token, publicada por WaveCut para el motor NInfer-all. El modelo base original pertenece a ISTA-DASLab, y esta publicación es un artefacto de inferencia orientado a GPU de consumo y estaciones de trabajo como la RTX 3090, la RTX 5090 o la RTX Pro 6000, con un peso medio de 3,50 bits por parámetro sobre los pesos del transformer.

La ficha no es un modelo nuevo sino una reelaboración técnica de la cuantización GSQ-RCO IQ3_S de ISTA-DASLab. WaveCut preserva byte a byte los bloques ggml de cada tensor del GGUF original, re-cuantiza algunas proyecciones de hiper-conexiones de BF16 a Q8_0 y añade el bloque MTP y el drafter DFlash2 para decodificación especulativa. El resultado se sirve únicamente con NInfer-all, un fork de NInfer mantenido por el autor, con soporte de hasta 64 peticiones concurrentes, reutilización de prefijo, salida estructurada y torre de visión.

El pipeline declarado es `image-text-to-text`, por lo que el artefacto incluye una torre de visión Qwen3.5/3.6 de 27 bloques y ancho 1152 en BF16 de 0,9 GB, que fusiona parches 2×2 sobre las 2560 dimensiones del modelo de texto. La licencia es la Qwen Community License 1.0, con restricciones de uso comercial que conviene revisar antes de producción.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 36 capas Gated DeltaNet (GDN) y 12 capas de atención dispersa (QSA), más bloque MTP y drafter DFlash2 |
| Parámetros totales | 125.000 millones (125B) |
| Parámetros activos | Aproximadamente 6.000 millones por token (10 expertos enrutados activos de 512) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta por tensor: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32; media de 3,50 bits por peso en los pesos del transformer |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other") |
| Formato de pesos | GGUF con cuantización mixta GSQ-RCO; torre de visión en mmproj BF16 |
| Tamaño del repositorio | 58,2 GB |
| Librería / motor | ninfer (solo NInfer-all, fork iamwavecut/ninfer-all) |
| Cuantización IQ3_S recomendada | Sí, es la versión recomendada por la ficha GSQ-RCO entre las cuatro disponibles |

## Arquitectura y entrenamiento
El modelo es un transformer MoE con 48 capas que alternan entre 36 capas Gated DeltaNet (un mecanismo de estado recurrente, tipo SSM lineal) y 12 capas de atención dispersa (QSA, Qwen Sparse Attention). Cada capa MoE contiene 512 expertos enrutados, de los que 10 se activan por token, más expertos compartidos. Activaciones con hiper-conexiones (hyper-connections) y proyecciones de control GDN, normalización, convolución, `A_log` y `dt_bias` en BF16/FP32. El router se mantiene en BF16.

La cuantización GSQ-RCO reparte tipos de cuantización por capa y proyección: las proyecciones gate y up de los expertos enrutados usan IQ2_S (20 capas), IQ3_XXS (17), IQ3_S (10) e IQ4_XS (1); las proyecciones down usan IQ4_NL (39) y Q2_0 (9); los expertos compartidos usan IQ4_NL/Q8_0 para down y Q4_K/Q5_K/Q6_K/IQ4_XS para gate y up; las 36 capas GDN y las 12 QSA usan de Q4_K a Q6_K e IQ4_XS. Los expertos están organizados por "expert-major", de modo que un experto ocupa un rango contiguo de bytes.

El entrenamiento original del Qwen3.8-Flash-Next (número de tokens, composición del dataset, uso de RLHF/DPO y detalles del pre-entrenamiento) no está disponible en la información proporcionada. El artefacto de WaveCut no es un modelo entrenado sino una reempaquetación con cuantización mixta y soporte de decodificación especulativa via MTP y DFlash2. La torre de visión corresponde a la de Qwen3.5/3.6 con 27 bloques de ancho 1152, fusión 2×2 de parches y configuración original de preprocesado de imagen y vídeo.

## Capacidades
- Generación de texto y razonamiento de largo alcance con un MoE de 125B y ~6B activos por token.
- Generación de código y matemáticas; el tag `mtp` y el drafter `dflash2` permiten decodificación especulativa que acelera la generación autoregresiva.
- Multimodalidad de entrada: `image-text-to-text` con torre de visión en BF16 (`mmproj-Qwen3.8-Flash-Next-BF16.gguf`), soporte de imagen y vídeo con el preprocesador configurado en el checkpoint.
- Soporte de salida estructurada (structured output) en NInfer.
- Reutilización de prefijo (prompt-prefix reuse) para conversaciones multi-turno y cachés compartidas.
- Hasta 64 peticiones concurrentes en el servidor NInfer.
- No se documenta explícitamente tool calling ni function calling en la información disponible; NInfer documenta salida estructurada, que puede usarse para AGENTS con JSON restringido.
- Idiomas: no disponibles explícitamente en la ficha, aunque se hereda de Qwen3.8-Flash-Next.

## Casos de uso
- Atención al cliente multi-turno: con prefijo reutilizado y hasta 64 peticiones concurrentes, el modelo puede atender sesiones largas manteniendo el historial en caché de prefijo y usando la ventana de contexto del modelo base.
- Generación de código en un IDE local: la combinación de un MoE de 125B con ~6B activos por token y decodificación especulativa MTP/DFlash2 permite generar código con calidad de un modelo grande en una GPU de consumo tipo RTX 5090 con un IQ3_S de 58 GB.
- Asistentes sobre documentos y capturas de pantalla: la torre de visión y el preprocesado de imagen/vídeo permiten hacer RAG multimodal sobre capturas de interfaz, extractos de documentos escaneados o frames de vídeo.
- Análisis de vídeo para control de calidad industrial: el preprocesado de vídeo del checkpoint y la torre 2×2 de 1152 permiten hacer descripciones y clasificación de frames en una RTX Pro 6000.
- Despliegue como servicio con salida estructurada: la salida estructurada de NInfer permite generar JSON o formatos restringidos para pipelines de extracción de datos y enrutamiento.
- Experimentación académica en universidades: por su licencia Qwen Community 1.0 y su disponibilidad pública en HF, es útil para investigar decodificación especulativa (MTP, DFlash2) sobre modelos MoE cuantizados.
- Evaluación de técnicas de cuantización mixta: el artefacto está pensado para reproducir y comparar curvas calidad/velocidad frente a IQ3_S, IQ2_S, IQ3_XXS e IQ4_XS del mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La ficha no reporta MMLU, HumanEval, GSM8K ni otros resultados propios, ni comparativas cuantitativas de calidad frente al modelo base BF16 o a otras cuantizaciones GSQ-RCO.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 58,2 GB; con KV cache y overhead del runtime NInfer, se recomienda un mínimo de 64 GB de VRAM.
- GPU recomendadas por el autor: RTX 3090, RTX 5090 y RTX Pro 6000. La RTX 3090 de 24 GB no puede cargar el modelo completo; requiere offload de expertos a host/RAM o configuraciones multi-GPU, como sugiere el tag `rtx-3090`.
- Cabe en consumer GPU solo la RTX 5090 de 32 GB si se combina con offload de expertos a RAM del host; en GPU profesional, la RTX Pro 6000 de 96 GB sí lo carga completo con 58,2 GB de pesos.
- Opciones de despliegue: exclusivamente NInfer-all (fork iamwavecut/ninfer-all, branch master desde el commit 5395ec30b), vía releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). No es compatible con llama.cpp, vLLM ni TGI: las builds estándar de NInfer rechazan estos ficheros.
- Dependencias: el archivo incluye la tabla n-gram separada `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all`; el servidor debe cargarla junto con el GGUF principal.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica "hasta 64 peticiones concurrentes" y "prompt-prefix reuse", pero no aporta cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares
| Modelo | Parámetros | Activos | Arquitectura | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-NInfer-v3 | 125B | ~6B | MoE híbrido GDN + QSA, MTP y DFlash2 | Qwen Community 1.0 | Hugging Face | Cuantización IQ3_S de 3,50 bits/parámetro; solo NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 125B | ~6B | MoE híbrido GDN + QSA | Qwen Community 1.0 | Hugging Face | Cuantizaciones GSQ-RCO de la misma familia; la ficha v3 recomienda IQ3_S |
| Qwen3.8-Flash-Next original (BF16) | 125B | ~6B | MoE híbrido GDN + QSA | Qwen Community 1.0 | Hugging Face | Referencia de calidad; el doble o triple de tamaño en disco que IQ3_S |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | no disponible | no disponible | Tabla n-gram | no disponible | Hugging Face | Dependencia compartida, no es un modelo comparable en parámetros |

No hay en la información disponible datos de benchmarks que permitan comparar el rendimiento de IQ3_S frente a IQ2_S, IQ3_XXS, IQ4_XS ni frente a las versiones BF16 del mismo modelo. Cualquier comparación de calidad sería especulativa.

## Limitaciones y advertencias
- Compatibilidad: el artefacto solo funciona con NInfer-all (fork `iamwavecut/ninfer-all`) desde el commit 5395ec30b. Las builds upstream de NInfer lo rechazan; llama.cpp, vLLM y TGI no lo soportan.
- Dependencia externa: el fichero principal no incluye la tabla n-gram; hay que descargar por separado `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all` y verificarla contra la SHA-256 indicada.
- Licencia: Qwen Community License 1.0 (etiquetada como "other"). Tiene restricciones de uso comercial y cláusulas de atribución; conviene revisar el texto completo antes de usar el modelo en productos. La ficha no aclara cuál es el uso permitido del fork ni si hereda restricciones adicionales.
- Cuantización agresiva: IQ3_S a 3,50 bits por parámetro introduce pérdida de calidad frente al BF16, especialmente en tareas de razonamiento largo y en idiomas de bajos recursos. No hay evaluación pública de esa pérdida.
- Idiomas: la model card no detalla el listado de idiomas; aunque el modelo base Qwen3.8 soporta varios idiomas, no se puede garantizar su calidad en castellano ni en lenguas minoritarias sin evaluación propia.
- Ventana de contexto: la longitud de contexto no está declarada; el cálculo de KV cache para 125B/6B activos en NInfer depende de este dato, así que conviene revisar el código o la ficha del modelo base antes de planificar despliegues.
- Riesgo de alucinación: no se ha publicado evaluación de alucinación ni de fidelidad en tareas de visión; no hay evidencia en la información disponible.
- Sesgos: no se han documentado sesgos en la ficha; la ausencia de datos no equivale a ausencia de sesgos.
- Estado del proyecto: el fork NInfer-all depende de un mantenedor individual que ha solicitado financiación para continuar; el soporte a largo plazo y el ritmo de actualizaciones no están garantizados.
- Los bench de hardware: no se ofrecen cifras concretas de latencia o throughput para las GPUs recomendadas; las estimaciones de VRAM son a partir del tamaño del repositorio y no de mediciones publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base (GGUF GSQ-RCO de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Dependencia de tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Repositorio NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo recomendado: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit de tabla n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4
- Repositorio NInfer original: https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y `cuda12.9` para Pascal/Volta)
- Contacto del autor y patrocinio: https://selit.ski/#contact
- Artículos referenciados por el etiquetado (no verificables en la información disponible): arxiv:2604.18556 y arxiv:2605.00649
