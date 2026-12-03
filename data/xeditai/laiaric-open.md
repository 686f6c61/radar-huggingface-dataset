# xeditai/laiaric-open

## Resumen

`laiaric-open` es un modelo de pesos abiertos de 4.539 millones de parámetros (4.3B según el autor) desarrollado por xeditai, especializado en la conversión de texto no estructurado a JSON siguiendo un esquema proporcionado. Se posiciona como un modelo de "Sistema 1": un parser rápido y determinista que transforma entradas de texto en salidas JSON estrictas, calibradas y ancladas literalmente al texto original, sin generar cadenas de razonamiento extensas antes de la respuesta.

El modelo parte de los pesos de `numind/NuExtract3` y se ha afinado mediante QLoRA de 4 bits sobre un conjunto de datos centrado en ingeniería de software y flujos de trabajo agénticos: tickets de errores de SDK, especificaciones de aplicaciones, triaje de fallos a partir de logs, propuestas de optimización por refuerzo y configuraciones de ensembles de candidatos. La arquitectura base es `Qwen3_5ForConditionalGeneration`, un envoltorio multimodal que en este modelo opera exclusivamente en modo texto (sin tokens de imagen ni codificadores visuales).

Su relevancia actual reside en su papel como capa de percepción rápida dentro de sistemas agénticos: mientras un LLM de "Sistema 2" actúa como planificador, `laiaric-open` convierte salidas de herramientas no estructuradas (trazas de pila, payloads de API, diffs de código, issues de GitHub) en JSON validado en menos de un segundo, con evidencia literal por campo y confianza basada en logprobs. La licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF facilitan su despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (envoltorio multimodal, modo operativo solo texto) |
| Parametros totales | 4.539.265.536 (4.3B según el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (7.9 GB), Q8_0 (4.2 GB), Q4_K_M (2.6 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en `Qwen3_5ForConditionalGeneration`, un envoltorio multimodal que en `laiaric-open` se utiliza en modo estrictamente texto: no procesa tokens de imagen ni emplea codificadores visuales, lo que maximiza la velocidad de generación y reduce el uso de memoria. Los pesos de partida son `numind/NuExtract3` (4.3B parámetros), sobre los que se aplicó un ajuste fino mediante QLoRA de 4 bits con rango `r=16`, `lora_alpha=32` y módulos objetivo `all-linear`.

El entrenamiento se realizó en 942 pasos a lo largo de 2 épocas completas, con una pérdida final de entrenamiento de `0.006272` y una precisión de tokens en evaluación del `99.97%`. El conjunto de datos se centró en dominios de ingeniería de software y operaciones agénticas: extracción de trazas de pila y códigos de error de tickets de bugs de SDK, análisis de nombres de servicio y requisitos de base de datos en especificaciones de aplicaciones, clasificación de causas raíz y dominios de fallo en logs de servidor, estructuración de objetivos de optimización y pesos de recompensa en propuestas de RL, y formateo de configuraciones multi-candidato para evaluación de selectores. La innovación técnica principal es el anclaje literal: el modelo copia valores directamente del texto de entrada y emite un substring exacto como `evidence` para cada campo, escribiendo `null` cuando el valor no está presente.

## Capacidades

- Extracción estructurada de texto a JSON siguiendo un esquema JSON proporcionado, con salida estricta y validada.
- Anclaje literal (verbatim grounding): cada campo incluye evidencia como substring exacto del texto de entrada.
- Calibración de confianza mediante logprobs (el autor reporta valores de 0.999 en el ejemplo de la model card).
- Manejo explícito de valores ausentes: emite `null` cuando el texto no contiene el dato solicitado.
- Enfoque en dominios de software: extracción de trazas de pila, códigos de error, pasos de reproducción, nombres de servicio, requisitos de base de datos, perfiles de contenedor, causas raíz, dominios de fallo y pasos de remediación.
- Soporte para flujos agénticos y de tool calling como capa de percepción (parser de salidas de herramientas).
- Operación como "Sistema 1": respuesta inmediata sin cadena de razonamiento extensa.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan visión ni audio; el modelo es solo texto.

## Casos de uso

- Triaje automático de fallos en producción: el modelo recibe logs de servidor y un esquema de triaje (causa raíz, dominio de fallo, pasos de remediación) y devuelve JSON validado con evidencia literal de cada campo, lo que permite enrutar alertas a los equipos correctos sin intervención humana.
- Extracción de datos de tickets de bugs: a partir de un issue de GitHub o un ticket de soporte, extrae trazas de pila, códigos de error y pasos de reproducción en un esquema fijo, facilitando la creación automática de entradas en sistemas de seguimiento.
- Parseo de payloads de API en pipelines de integración: convierte respuestas de API no estructuradas o semiestructuradas en JSON conforme a un esquema, con validación de esquema al 100% reportada, adecuado para ETL y sincronización de datos.
- Capa de percepción en agentes autónomos: actúa como parser rápido (46 tok/s en RTX 3060) que transforma salidas de herramientas en acciones deterministas para un planificador de Sistema 2, reduciendo la latencia del bucle agéntico.
- Análisis de diffs de código y revisiones: extrae metadatos estructurados de parches (archivos afectados, funciones modificadas, tipo de cambio) para alimentar sistemas de revisión automática o de documentación de cambios.
- Estructuración de propuestas de optimización por refuerzo: convierte descripciones en lenguaje natural de objetivos, pesos de recompensa y estrategias candidatas en configuraciones JSON listas para un selector de ensembles.
- Normalización de especificaciones de aplicaciones: a partir de documentos de diseño, extrae nombres de servicio, requisitos de base de datos y perfiles de contenedor para generar manifiestos de despliegue.

## Benchmarks y rendimiento

El autor reporta resultados sobre un benchmark congelado denominado S2 (300 documentos de test en 6 dominios empresariales), comparando el modelo base `NuExtract3-Q8_0` con `laiaric-open-Q8_0`:

| Métrica | NuExtract3-Q8_0 (base) | laiaric-open-Q8_0 | Delta |
|---|---|---|---|
| Field Exact F1 | 0.9459 | 0.9739 | +2.8% |
| Schema Valid Rate | 1.0000 | 1.0000 | exacto |
| Null Recall | 0.9036 | 0.9639 | +6.0% |
| Null Precision | 1.0000 | 1.0000 | exacto |
| Null F1 | 0.9494 | 0.9816 | +3.2% |
| Evidence Accuracy | 0.9915 | 1.0000 | +0.85% |

El autor reporta además un throughput de 45.97 tokens por segundo en una NVIDIA RTX 3060. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.6 GB en Q4_K_M, 4.2 GB en Q8_0 y 7.9 GB en BF16 (tamaños de archivo reportados por el autor).
- GPU recomendadas: el autor valida el rendimiento en NVIDIA RTX 3060; por tamaño, cabe en cualquier GPU consumer con al menos 4 GB de VRAM en Q4_K_M (RTX 3060, RTX 4060, RTX 4090, etc.).
- Cabe en GPU consumer: sí, en cuantizaciones Q4_K_M y Q8_0; BF16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: llama.cpp y Ollama a través de los GGUF publicados (`xeditai/laiaric-open-GGUF`); vLLM y TGI para los pesos safetensors (no confirmado explícitamente en la model card).
- Latencia y throughput: 45.97 tok/s en RTX 3060 según el autor; el modelo está diseñado para responder en menos de un segundo en el caso de uso de parseo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `laiaric-open` | 4.539B | no disponible | Texto a JSON con anclaje literal | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `numind/NuExtract3` (base) | 4.3B | no disponible | Extracción estructurada | no disponible en la información proporcionada | Hugging Face |
| Cloudflare Clairic | no disponible | no disponible | Texto a JSON (referencia citada por el autor) | no disponible | no disponible |

La model card cita a Cloudflare Clairic como referencia de filosofía de diseño, pero no se proporcionan datos de parámetros, contexto ni licencia de ese modelo en la información disponible. No se dispone de comparativas con otros modelos de extracción estructurada en la documentación facilitada.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se documenta soporte multilingüe.
- El modelo es solo texto: no procesa imágenes ni audio, a pesar de la arquitectura base multimodal.
- Está especializado en extracción estructurada y dominios de software; su rendimiento en otras tareas generativas (razonamiento abierto, matemáticas, conversación general) no está documentado.
- Riesgo de alucinación mitigado por diseño (anclaje literal y `null` para valores ausentes), pero no eliminado; la evidencia reportada es del 100% en el benchmark del autor, no una garantía universal.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegues con documentos largos.
- Los benchmarks reportados son internos del autor (benchmark S2 con 300 documentos); no hay validación independiente ni resultados en benchmarks estándar.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base `numind/NuExtract3`.
- El throughput reportado (46 tok/s) corresponde a una RTX 3060; el rendimiento en otras GPU puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xeditai/laiaric-open
- GGUF en Hugging Face: https://huggingface.co/xeditai/laiaric-open-GGUF
- Demo en Hugging Face Space: https://huggingface.co/spaces/xeditai/laiaric-demo
- Repositorio GitHub: https://github.com/raycollabs/laiaric
- Skill en Agensi: https://agensi.io/skills/grounded-text-to-json-extractor
- Modelo base: https://huggingface.co/numind/NuExtract3
