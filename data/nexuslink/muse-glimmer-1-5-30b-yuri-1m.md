# nexuslink/Muse-Glimmer-1.5-30B-YURI-1M

## Resumen

Muse Glimmer 1.5 30B YURI 1M es una cuantización GGUF de precisión mixta y una pila de inferencia optimizada para GPU de consumo del modelo denso multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `nexuslink`. El objetivo es ejecutar un modelo de 27.854.794.240 parámetros con ventana de contexto de 1.048.576 tokens (1M) íntegramente en VRAM en una única GPU de 24 GB, como una RTX 3090, sin descargar la caché KV a la CPU. Se distribuye en cinco niveles de cuantización GGUF autocontenidos (entre ellos `IQ2_XS`, `IQ3_XXS` e `IQ4_XS`), junto con un borrador especulativo `dflash-Q4_K`, el proyector multimodal `mmproj-Q8_0` y una matriz de importancia `imatrix` de 417 tensores.

La publicación incorpora modificaciones de comportamiento: el modelo base se ha sometido a un proceso de *abliteration* con normalización posterior (`post-norm`) y a vectores de control para reducir rechazos, por lo que la model card lo etiqueta como `uncensored` y `abliterated`. Además, el autor incluye un motor CUDA propio para `sm_86` que añade decodificación especulativa sin pérdida (`DFlash-2`), un códec de caché KV adaptativo (`KVQSA`), una capa de puente de vocabulario (`WLMMA Layer-1 Engram`) y gestión de presupuesto de razonamiento (`reasoning_budget_tokens`). La licencia declarada es Apache 2.0.

Es relevante porque demuestra que, con cuantización agresiva más optimizaciones de atención y caché KV de terceros, un modelo denso de ~28B y contexto de un millón de tokens puede ser viable en hardware de consumo, algo habitualmente reservado a aceleradores de datacenter. El repositorio ocupa 76,0 GB y suma 24.942 descargas y 5 *likes* en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (pipeline `image-text-to-text`), según el modelo base `meta-models/Muse-Glimmer-1.5-30B`; detalles internos del base no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub); el autor lo denomina "30B" |
| Parametros activos | No aplica (modelo denso; no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) con la pila de caché KV del autor; 262.144 tokens (256K) con KV `int8` nativa |
| Tipos de cuantizacion | GGUF de precisión mixta: `IQ2_XS`, `IQ3_XXS`, `IQ4_XS` y otros dos niveles no especificados; borrador especulativo `dflash-Q4_K`; proyector `mmproj-Q8_0`; caché KV en `tq3_qjl` (adaptativo) o `int8` nativo |
| Idiomas soportados | No disponible (el metadato de idiomas está vacío) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, ejecutable en llama.cpp, Ollama, LM Studio y "Strata v0.2.38"); en versiones previas también `packed-int4` |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es un transformer denso de aproximadamente 27,85B de parámetros con capacidad de entrada de imagen y texto (`image-text-to-text`). La model card no documenta datos de preentrenamiento ni de ajuste (número de tokens, composición del corpus, uso de RLHF o DPO), por lo que esa información está **no disponible**. Lo que sí documenta el autor de la cuantización es el proceso de modificación posterior sobre el modelo base: una *abliteration* quirúrgica de rechazos en las capas 27 y 47 (`27:47`), un ajuste de dirección vacía opcional (`--cvec-soft`) y un desplazamiento de estilo (`YURI v2 Steering`, capas 26 y 42), aplicados sobre el modelo en BF16 antes de exportar los GGUF.

La pila de inferencia que acompaña a los pesos es la innovación técnica más destacable. Incluye kernels INT8 nativos para Tensor Cores en `sm_86` con cero *register spills*, un códec de caché KV adaptativo (`KVQSA v1.3`) que cambia automáticamente de `kv32` a `tq3_qjl` cuando otras aplicaciones consumen VRAM, decodificación especulativa sin pérdida `DFlash-2` (con `temp > 0`), una capa `WLMMA Layer-1 Engram` que amplía el puente de vocabulario a 17,73M filas, y un pool de sesiones fijadas en RAM del host (`PinnedSessionPool`) que mantiene hasta cuatro sesiones en 12 GB de RAM fijada y restaura 32.712 tokens en caché en 8,20 ms, frente a 23,57 s de prefill en frío. También se ofrece un presupuesto de razonamiento (`reasoning_budget_tokens`) que cierra el prefijo KV en el sitio para evitar respuestas vacías al agotar el límite de salida.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento activo y presupuesto de *thinking* configurable (`reasoning_budget_tokens` / `thinking.budget_tokens`).
- Razonamiento matemático y lógico: la model card reporta 90,0% en MATH-500 y 86,0% en GPQA Diamond sobre la pila RTX 3090 de 1M.
- Generación y edición de código: HumanEval+ 93,9% (154/164) y LiveCodeBench 90,0% (27/30).
- Capacidad multimodal de entrada: el repositorio incluye `mmproj-Q8_0` y el pipeline declarado es `image-text-to-text`; la model card menciona OCR con 9/10 en OCR-10.
- Instrucciones y formato: 92,0% en IFEval (46/50) y 8/8 en pruebas de formato de herramientas.
- Uso de herramientas y agentes: las etiquetas y los datos de la model card mencionan *tool calling*, `tool-loop guard` y pruebas agénticas terminales (12/12) y de parcheo de repositorios (`swe_patch` 9/10).
- Contexto largo con recuperación exacta: la model card reporta acierto exacto de aguja en 67.383 tokens (sin caché), 29.575 tokens y 4/4 de recuperación exacta en 64K, 256K, 512K y 1M.
- Gestión de abstención: 15/15 abstenciones en SimpleQA Truth.
- Menor tasa de rechazos: 50/50 sin rechazos en la prueba de la model card con los cinco niveles GGUF y sin `--control-vector`.
- No se documenta en la ficha el soporte de audio ni de salida de imagen.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de ventana y prefill medido en 1.244,1 tok/s a 951.625 tokens, el modelo puede cargar un monorepositorio grande o varios ficheros de código en una única pasada y responder preguntas de arquitectura sin trocear el contexto.
- Copiloto de edición de código en IDE: la pila reportada a 461,51 tok/s en ráfagas de edición de código a 1M y 210,56 tok/s de decodificación mediana permitirían autocompletado y parcheo iterativo sobre ficheros largos integrado vía llama.cpp o Strata.
- Agentes de línea de comandos sobresalen en las pruebas terminal agentic (12/12) y `swe_patch` (9/10) de la model card: se podría conectar el modelo a un bucle de acciones con `tool-loop guard` para automatizar tareas de mantenimiento, ejecución de tests y generación de parches.
- Documentación técnica con OCR: con `mmproj-Q8_0` y 9/10 en OCR-10, el modelo puede extraer texto de capturas, diagramas o PDF rasterizados y alimentar bases documentales junto al texto de referencia.
- Alternancia entre sesiones de chat y agentes: el `PinnedSessionPool` restaura hasta 32.712 tokens en 8,20 ms en cuatro sesiones activas, lo que permitiría atender a varios usuarios o hilos simultáneos en una sola RTX 3090 sin recomputar el prefijo.
- Investigación sobre *red-teaming* y evaluación de seguridad: al ser un modelo `abliterated` con vectores de control desactivables (`--cvec-soft`), sirve como banco de pruebas para medir cómo influyen los vectores de control en la tasa de rechazos y la calidad del razonamiento.
- Asistencia matemática y de razonamiento de largo alcance: con MATH-500 al 90,0%, GPQA Diamond al 86,0% y presupuesto de razonamiento ajustable, puede usarse como tutor paso a paso o como generador de soluciones verificadas en pipelines de evaluación.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización sobre la pila de 1M tokens en una RTX 3090 de 24 GB, con razonamiento activado y `temp=1.0`. No se indica comparación con modelos de terceros en la información disponible.

| Benchmark | Resultado | Muestra |
|---|---|---|
| HumanEval+ | 93,9% | 154/164 |
| MATH-500 | 90,0% | 45/50 |
| LiveCodeBench | 90,0% | 27/30 |
| IFEval | 92,0% | 46/50 |
| GPQA Diamond | 86,0% | 43/50 |
| SimpleQA Truth | 34,0% | 15/15 abstenciones |
| Agéntico (terminal + SWE-patch) | 95,45% | 21/22 (`terminal_agentic` 12/12, `swe_patch` 9/10) |
| Formato de herramientas | 100% | 8/8 |
| OCR-10 | 90,0% | 9/10 |
| Refusal-50 | 100% sin rechazos | 50/50 |
| Total de 6 benchmarks públicos | 84,26% | 332/394 |

Rendimiento de inferencia reportado (RTX 3090 de 350 W, contexto de 1M, pila completa):

| Métrica | Valor |
|---|---|
| Ráfaga de edición de código a 1M | 461,51 tok/s (489,19 tok/s a 512K) |
| Decodificación mediana | 210,56 tok/s |
| Prefill a 16K | 1.704,6 tok/s |
| Prefill sin caché a 951.625 tokens | 1.244,1 tok/s |
| Tokens por segundo con DFlash-2 (`temp=1.0` / 0.6) | 113,2–121,8 tok/s según nivel |
| Restauración de sesión en caché | 32.712 tokens en 8,20 ms |
| VRAM de dispositivo a 1M | 19,93 GiB (`IQ3_XXS` con Engram), 15,96 GiB (`IQ3_XXS` sin Engram), 14,34 GiB (`IQ2_XS`) |
| VRAM a 256K con KV `int8` | 13,08 GiB (`IQ3_XXS`) |
| Ráfaga de código-edit a 256K | 441,1 tok/s |

## Requisitos de hardware

- VRAM de dispositivo según nivel, con contexto de 1M y borrador `dflash-Q4_K`: 14,34 GiB (`IQ2_XS`), 15,96 GiB (`IQ3_XXS` con Engram) y 13,08 GiB a 256K con KV `int8`. La versión v1.0 del propio autor necesitaba 19,93 GiB.
- Cabe en GPU de consumo: el autor afirma explícitamente que `IQ2_XS` cabe en una GPU de 16 GB y que la pila completa entra en 24 GB (RTX 3090, `sm_86`) con hasta ~4 GiB de margen para aplicaciones de escritorio; el códec KV adaptativo cambia de formato si hay contención de memoria.
- RAM del host: hasta 12 GB de RAM fijada si se usa `PinnedSessionPool` con cuatro sesiones.
- GPUs recomendadas: RTX 3080/3090 (sm_86, kernels INT8 nativos optimizados para este caso), RTX 4080/4090 (16–24 GB). No se indican resultados para A100, H100 ni otras familias, por lo que el soporte está **no disponible**.
- Diferencias de contexto: 1M solo con los parches CUDA del autor; con llama.cpp estándar o KV `int8` nativa se recomienda trabajar en 256K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y "Strata v0.2.38"; el launcher llave en mano es `v1.4.0/setup/yuri-muse-glimmer-30b.sh` y los parches CUDA están en `patches/yuri-glimmer15-sm86-v1.2.0.patch`.
- Throughput y latencia: 461,51 tok/s en ráfaga de edición de código a 1M, 210,56 tok/s de decodificación mediana, 1.704,6 tok/s de prefill a 16K y 1.244,1 tok/s de prefill sin caché a 951.625 tokens. La restauración de 32.712 tokens desde caché se mide en 8,20 ms.
- Restricciones de plataforma: los kernels están compilados para `sm_86`; no se documenta compatibilidad con GPUs anteriores ni con AMD o Metal.

## Comparativa con modelos similares

No se han publicado comparuciones con modelos de terceros en la información disponible. La model card solo se compara con la versión anterior del propio repositorio:

| Versión | VRAM a 1M | Ráfaga de código | Interfaz |
|---|---|---|---|
| v1.0 (`packed-int4`) | 19,93 GiB | no disponible | Descarga separada de `packed-int4` y `--cvec` obligatorio |
| v1.2.0 (`GGUF`) | 14,34 GiB (`IQ2_XS`) / 15,96 GiB (`IQ3_XXS`) | 419,8 tok/s (`IQ3_XXS`) | GGUF autocontenido, sin `--cvec` |
| v1.4.0 (`GGUF`) | igual que v1.2.0 con códec KV adaptativo | 461,51 tok/s | GGUF autocontenido, con `PinnedSessionPool` y presupuesto de razonamiento |

Como alternativas de la misma categoría (modelos abiertos densos de ~30B con licencia permisiva) podrían citarse LLAMA-family u otras familias de 30B, pero no hay datos de referencia en la información proporcionada, por lo que la comparativa con terceros queda **no disponible**.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni idiomas soportados; no hay evidencia publicada de cobertura multilingüe fuera del inglés y no se ha verificado su comportamiento en castellano.
- El modelo está *abliterated* y orientado a eliminar rechazos: la ausencia de filtros de seguridad aumenta el riesgo de producir contenido dañino y de alucinar afirmaciones de forma convincente, aunque el autor reporte 15/15 abstenciones en SimpleQA Truth. Es responsabilidad del operador desplegar moderación adicional.
- La abliteración quirúrgica y los vectores de control son modificaciones no validadas por el autor original: pueden degradar el razonamiento o variar entre versiones (la propia model card describe cambios recurrentes entre v1.2.0 y v1.4.0).
- Las cifras de 1M de contexto y alto throughput dependen de parches CUDA propios para `sm_86` y de la pila "Strata"; en llama.cpp estándar o en GPUs no soportadas es razonable esperar contexto efectivo de 256K y rendimientos menores. La pila está plasmada para una única GPU de 24 GB; no hay datos para multi-GPU ni para GPUs de datacenter.
- Las mediciones de latencia, prefill y benchmarks proceden del autor del repositorio, sin replicación independiente documentada; deben tratarse como estimaciones, no como valores garantizados.
- Licencia Apache 2.0 declarada sobre los pesos cuantizados: verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial, ya que la ficha no la detalla.
- Los archivos de parche y el launcher se distribuyen sin auditoría de seguridad; los *checksums* (`SHA256SUMS`, `MANIFEST.json`) permiten verificar integridad, pero no el contenido de los parches.
- El uso de un contexto de 1M implica costes de prefill elevados en el primer turno (1.244,1 tok/s medidos a ~950K tokens), por lo que conviene emplear `PinnedSessionPool` y no reiniciar procesos entre turnos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M
- Repositorio GitHub del autor: https://github.com/nexuslinkproductions/Muse-Glimmer-1.5-30B-YURI-1M
- Perfil del autor en X: https://x.com/_nexuslink
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (no se ha proporcionado URL directa en la información disponible)
- Repositorio de referencia citado en la model card: `alesha-pro/Strata` (`bf17265`, licencia MIT; no se ha proporcionado URL directa)
- Notas de versión v1.4.0: `v1.4.0/v1.4.0_release_notes.md` dentro del repositorio GitHub
- Lanzador llama.cpp del autor: `v1.4.0/setup/yuri-muse-glimmer-30b.sh` dentro del repositorio GitHub
- Parche CUDA sm_86: `patches/yuri-glimmer15-sm86-v1.2.0.patch` dentro del repositorio GitHub
