# tablinum/cowork-companion-1.2b

## Resumen

Cowork Companion 1.2B es un modelo de generacion de texto para automatizacion de ofimatica en local, desarrollado por Tablinum como version "quality-max" de su anterior Cowork Companion de 354M. Se construye sobre el modelo base LiquidAI/LFM2.5-1.2B-Instruct mediante un ajuste LoRA con 3.258 filas de datos sinteticos, trazas destiladas de un profesor de 2.6B y ejemplares de un selector, todos orientados a un contrato de salida en JSON para tareas de documentos de oficina.

El modelo resuelve un nicho concreto: edicion y procesamiento de ficheros reales (docx, xlsx, pptx) en entornos sin conexion, con generacion anclada al documento de entrada y capacidad de rechazo cuando la peticion no esta respaldada. Su relevancia radica en que el aumento de parametros respecto al 354M cierra la debilidad principal de aquel modelo, la renovacion completa de documentos docx, manteniendo el despliegue en equipo modesto mediante GGUF cuantizado y llama.cpp.

La distribucion se realiza exclusivamente en formato GGUF cuantizado (Q8_0, Q6_K y Q5_K_M), con evaluacion publicada en cada rung de cuantizacion. El modelo esta orientado a un unico idioma, ingles, y su licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.2B (etiqueta del autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan un presupuesto de 1024 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo base LFM2.5-1.2B-Instruct en la informacion proporcionada. El ajuste del autor consiste en un LoRA con rango 8 y alpha 16 aplicado sobre el modelo base, entrenado con una mezcla de 3.258 filas (version v10) compuesta por 2.100 ejemplos sinteticos, 658 trazas de un profesor de 2.6B filtradas por un oraculo, 400 ejemplos de replay y 100 ejemplos de selector derivados de 10 hechos de Qwen/RationaleRM bajo licencia CC-BY-4.0. El corpus SFT esta publicado como tablinum/cowork-companion-sft.

La receta es identica a la del modelo hermano de 354M, con 3,4 veces mas parametros. El autor documenta la motivacion en el trabajo "The Dose-Window Hypothesis". No se mencionan tecnicas de RLHF ni DPO; el entrenamiento es de tipo SFT con destilacion. El autor indica que el modelo base sin ajustar obtiene puntuaciones cercanas al azar en los mismos instrumentos (0,239 / 0,167 / 0,172), de modo que las habilidades no proceden del modelo base sino del ajuste.

## Capacidades

- Generacion de texto con contrato de salida en JSON (sobre JSON-envelope) para tareas ofimaticas.
- Edicion y renovacion completa de documentos docx reales, incluido intercambio de cifras y eliminacion de valores obsoletos.
- Creacion de presentaciones pptx.
- Construccion de hojas de calculo xlsx.
- Ingesta de documentos (clasificacion de tipo de artefacto y respuesta exacta).
- Resolucion de conflictos entre documentos.
- Rechazo anclado (grounded refusal): el modelo declina peticiones no respaldadas por el contexto.
- Agregacion sobre tablas, aunque con rendimiento limitado (0,550 en la familia table_aggregation).
- Capacidad multilingue: no disponible; solo ingles.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Renovacion de documentos Word en lote: el modelo recibe el docx y un memo de cambios (por ejemplo, actualizacion de cifras monetarias) y devuelve el documento completo con las cifras sustituidas y los valores obsoletos eliminados. Es el caso para el que se aumento el tamano respecto al 354M.
- Generacion automatica de presentaciones: a partir de datos estructurados, el modelo produce un pptx con la estructura solicitada (familia pptx_create, 1,000 en evaluacion).
- Construccion de hojas de calculo: creacion de xlsx con celdas y estructura definidas (familia xlsx_build, 1,000). Los totales aritmeticos deben delegarse al harness mediante la opcion --compute.
- Ingesta y clasificacion de documentos: determinar el tipo de artefacto y responder preguntas exactas sobre el contenido; util en pipelines de gestion documental.
- Deteccion de conflictos entre documentos: comparar dos o mas documentos y senalar discrepancias (familia cross_doc_conflict, 1,000), aplicable a revision de contratos o informes.
- Asistente con rechazo controlado: en entornos donde no se puede permitir que el modelo invente informacion, el rechazo anclado (1,000) permite devolver una negativa cuando la peticion no esta respaldada por el documento.
- Despliegue en puesto de trabajo sin conexion: con ficheros GGUF de 843 a 1246 MB y llama.cpp, puede ejecutarse en portatiles sin GPU dedicada, lo que encaja en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

| Instrumento | Puntuacion |
|---|---|
| eval.v1 (60 items, congelado) | 1,000 |
| eval.v2 (180 items, variantes no vistas) | 1,000 |
| eval.v8 (210 items, 7 familias) | 0,9357 |
| eval.v1 en Q8 mediante llama.cpp | 1,000 |
| Modelo base LFM2.5-1.2B-Instruct (mismos instrumentos) | 0,239 / 0,167 / 0,172 |

Desglose por familia en eval.v8:

| Familia | Puntuacion |
|---|---|
| pptx_create | 1,000 |
| xlsx_build | 1,000 |
| docx_edit | 1,000 |
| doc_ingest | 1,000 |
| cross_doc_conflict | 1,000 |
| grounded_refusal | 1,000 |
| table_aggregation | 0,550 |

Rendimiento por cuantizacion (motor GGUF, presupuesto de 1024 tokens, decodificacion greedy, eval.v8 de 210 items):

| Rung | Fichero | Tamano | eval.v8 |
|---|---|---|---|
| Q8_0 | cowork-companion-1.2B-Q8_0.gguf | 1246 MB | 0,9190 |
| Q6_K | cowork-companion-1.2B-Q6_K.gguf | 963 MB | 0,9238 |
| Q5_K_M | cowork-companion-1.2B-Q5_K_M.gguf | 843 MB | 0,9181 |

Pruebas con ficheros reales en Q8: renovacion de docx con memo de dolares (PASS, documentos completos con cifras sustituidas), addendum de pptx (PASS), rechazo (PASS), ingesta (respuesta exacta, con un defecto documentado: el tipo de artefacto devuelto es docx_patch en lugar de null) y totales xlsx (tipo correcto, pero la aritmetica de una sola pasada falla: 102.000 frente al valor exacto 15.834,36).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los ficheros GGUF miden 843 MB (Q5_K_M), 963 MB (Q6_K) y 1246 MB (Q8_0), por lo que la inferencia cabe en menos de 2 GB de memoria aproximadamente.
- El modelo esta pensado para edge y on-premise; el autor no publica una lista de GPU recomendadas.
- Por su tamano, cabe en GPU de consumo (cualquier GPU con 2-4 GB de VRAM libre), aunque no se documenta ningun modelo concreto.
- Opciones de despliegue: llama.cpp es la libreria declarada; el tag endpoints_compatible sugiere compatibilidad con endpoints estilo API. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las evaluaciones se realizaron con decodificacion greedy y presupuesto de 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cowork Companion 1.2B | 1.2B (etiqueta del autor) | no disponible | LFM Open v1.0 | GGUF en HF |
| Cowork Companion 354M (tablinum) | 354M | no disponible | no disponible | HF |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | LFM Open v1.0 | HF |

Frente a su hermano de 354M, la diferencia clave es la capacidad de renovar documentos docx completos (el 354M solo aplica parches parciales), con una mejora en eval.v8 (0,9357 frente a la puntuacion del 354M, no disponible en esta ficha). Frente al modelo base LFM2.5-1.2B-Instruct, que puntua 0,239 / 0,167 / 0,172 en los mismos instrumentos, la mejora procede del ajuste LoRA. No se dispone de comparativas con otros modelos de 1.2B orientados a ofimatica.

## Limitaciones y advertencias

- Aritmetica: los totales sobre tablas fallan en una sola pasada tanto a 1.2B como a 354M; la familia table_aggregation obtiene 0,550. El autor recomienda derivar la aritmetica al harness con --compute.
- Defecto documentado: en tareas de ingesta el tipo de artefacto devuelto es docx_patch en lugar de null.
- Idioma: solo ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Contexto: no se publica la longitud de contexto maxima; las evaluaciones usan 1024 tokens, por lo que documentos muy extensos pueden quedar fuera.
- Licencia: LFM Open License v1.0 (etiquetada como "other"); deben revisarse las condiciones de uso comercial antes de produccion.
- Recuento de parametros sin verificar segun la propia informacion de la ficha; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- Riesgo de alucinacion no cuantificado fuera del conjunto de evaluacion; el modelo incorpora rechazo anclado, pero no se publican tasas de falsos rechazos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/cowork-companion-1.2b
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo hermano 354M: https://huggingface.co/tablinum/cowork-companion
- Corpus SFT: https://huggingface.co/datasets/tablinum/cowork-companion-sft
- Trabajo de referencia "The Dose-Window Hypothesis": https://huggingface.co/spaces/tablinum/dose-window-hypothesis
