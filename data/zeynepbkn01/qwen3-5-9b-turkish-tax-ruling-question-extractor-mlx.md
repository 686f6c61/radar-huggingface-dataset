# zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx

## Resumen

Qwen3.5-9B Turkish Tax Ruling Question Extractor (MLX) es un modelo de generacion de texto afinado a partir de `mlx-community/Qwen3.5-9B-OptiQ-4bit`, una conversion a formato MLX con cuantizacion OptiQ de 4 bits del modelo Qwen3.5 de 9B parametros. Lo desarrolla la usuaria de Hugging Face zeynepbkn01 y su proposito es muy concreto: extraer la pregunta o preguntas originales del solicitante a partir de textos de respuestas de consultas tributarias turcas (vergi ozelgeleri), devolviendo un JSON con el esquema `{"soru_sayisi": 1, "sorular": ["..."]}`.

El modelo parte de un transformer denso de aproximadamente 8.950 millones de parametros y ha sido ajustado mediante LoRA sobre 2.000 documentos tributarios turcos, con un proceso de anotacion humana y control de calidad asistido por un LLM juez (Gemma-4-31B-it). El checkpoint LoRA seleccionado (paso 1.500) esta fusionado en los pesos base, por lo que no requiere cargar un adaptador separado.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo completo de destilacion de tareas legales especializadas sobre un modelo cuantizado para Apple Silicon, con evaluacion sobre un conjunto de test fijo de 200 documentos y mejoras medibles frente al modelo base sin ajustar (de 67,80 a 94,35 en la metrica COMPOSITE definida por el proyecto). No es un modelo de proposito general, sino una herramienta de extraccion estructurada para un dominio juridico-tributario y un idioma concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), conversion y cuantizacion MLX (OptiQ) |
| Parametros totales | 8.953.801.728 (~8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (OptiQ); pesos publicados en 4 bits |
| Idiomas soportados | Turco (entrenado y evaluado en turco); lista oficial de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); pensado para `mlx-lm` en Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con aproximadamente 8,95B parametros, convertido a MLX y cuantizado a 4 bits con el esquema OptiQ por `mlx-community`. Sobre esa base se aplico un ajuste fino con LoRA cuyo checkpoint final (paso 1.500) se fusiono en los pesos del modelo base. El resultado es un unico artefacto MLX listo para cargar con `mlx-lm`, sin adaptador separado.

El entrenamiento se realizo sobre 2.000 documentos de consultas tributarias turcas. El proceso comenzo con 500 ejemplos etiquetados manualmente como ground truth y continuo con seis lotes secuenciales de 250 documentos cada uno. En cada lote, un modelo de la ronda anterior generaba preetiquetas y anotadores humanos producian etiquetas; despues, Gemma-4-31B-it actuaba como juez (LLM-as-a-judge) para marcar posibles errores en ambos lados, y un revisor humano inspeccionaba los 250 documentos, corregia errores confirmados, descartaba falsas alarmas y finalizaba las etiquetas. La innovacion tecnica destacable no esta en la arquitectura, sino en el pipeline de anotacion iterativa con auditoria humana y juez LLM, que permitio escalar de 500 a 2.000 documentos manteniendo control de calidad.

## Capacidades

- Extraccion estructurada de preguntas del solicitante a partir de textos de respuestas de consultas tributarias turcas.
- Generacion de JSON en turco con el esquema `{"soru_sayisi": <int>, "sorular": ["..."]}`.
- Conteo de preguntas juridicas distintas dentro de un mismo documento.
- Preservacion del contexto relevante del solicitante y distincion entre preguntas reales y citas de legislacion.
- Generacion de texto conversacional (heredada del modelo base Qwen3.5), aunque el ajuste esta orientado a la tarea de extraccion.
- Capacidades multilingues del modelo base no documentadas para este ajuste; el uso previsto es exclusivamente en turco.
- Soporte de tool calling, agentes, vision o audio: no documentado en la informacion disponible.

## Casos de uso

- Extraccion de preguntas en corpus de consultas tributarias: procesar lotes de vergi ozelgeleri y obtener para cada documento su lista de preguntas en JSON, listo para indexacion o analisis posterior.
- Preparacion de colecciones documentales juridico-tributarias: normalizar y estructurar documentos antes de incorporarlos a un repositorio o base de datos de consulta.
- Revision y control de calidad de anotaciones: usar las extracciones como preetiquetas para revisores humanos en flujos de anotacion, tal como se hizo en el propio entrenamiento.
- Busqueda y triaje de documentos fiscales: alimentar un motor de busqueda con las preguntas extraidas para mejorar la recuperacion por intencion del solicitante.
- Asistencia a la anotacion en equipos legales: generar borradores de preguntas que un profesional revisa y corrige antes de su uso definitivo.
- Investigacion sobre extraccion de informacion juridica: servir como referencia de un pipeline de ajuste fino con auditoria humana y juez LLM en un dominio especializado y de bajo recurso.
- Prototipado local en Apple Silicon: desplegar la extraccion en un Mac con `mlx-lm` para pruebas o flujos internos sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados sobre un conjunto de test fijo de 200 documentos sin solapamiento con el entrenamiento. La metrica COMPOSITE es una suma ponderada definida por el proyecto: M1 ratio de numero de preguntas (10%), M2 token F1 (15%), M3 ROUGE-L (25%) y M4 similitud semantica (50%). Un JSON invalido recibe cero.

| Modelo / ronda | Documentos de entrenamiento | COMPOSITE | Cambio vs. base |
|---|---:|---:|---:|
| Qwen3.5-9B-OptiQ-4bit (zero-shot) | 0 | 67,80 | — |
| T00 | 500 | 92,73 | +24,93 |
| T01 | 750 | 93,87 | +26,07 |
| T02 | 1.000 | 92,55 | +24,75 |
| T03 | 1.250 | 93,70 | +25,90 |
| T04 | 1.500 | 93,86 | +26,06 |
| T05 | 1.750 | 94,10 | +26,30 |
| T06 (modelo publicado) | 2.000 | 94,35 | +26,55 |

Auditoria por lote (250 documentos): la precision a nivel de pregunta tras revision humana fue del 81,1% para las preetiquetas del modelo y del 69,2% para las etiquetas de los anotadores; la concordancia global de Gemma-4-31B-it con el revisor fue del 94,9% considerando ambos lados. Estas cifras son descriptivas: las mezclas de anotadores varian y el lote G01 uso una version distinta del juez (v6) frente a los lotes G02-G06 (v8).

No se han publicado resultados en benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos en 4 bits con un tamano de repositorio de 7,1 GB; se recomienda al menos 8-10 GB de memoria unificada libre para cargar el modelo y el tokenizador.
- Entorno objetivo: Apple Silicon (M1/M2/M3/M4) con `mlx-lm`; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs consumer con 16 GB de memoria unificada o superior; en equipos de 8 GB el margen es muy ajustado.
- Despliegue mediante `mlx-lm` (`mlx_lm.load` y `mlx_lm.generate`); no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B Turkish Tax Ruling Question Extractor (MLX) | ~8,95B | No disponible | COMPOSITE 94,35 (test propio de 200 docs) | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-9B-OptiQ-4bit (base sin ajustar) | ~8,95B | No disponible | COMPOSITE 67,80 (mismo test) | Apache 2.0 | Hugging Face (MLX) |
| Gemma-4-31B-it (usado como juez en el pipeline) | 31B (aprox.) | No disponible | No evaluado como extractor; usado como juez | No disponible | No disponible |

No se dispone de comparaciones con otros modelos especializados en extraccion de preguntas de consultas tributarias turcas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la extraccion de preguntas de consultas tributarias turcas; su rendimiento fuera de ese dominio o idioma no esta documentado.
- La metrica COMPOSITE es una definicion del proyecto, no un benchmark estandarizado, por lo que no es directamente comparable con resultados de otros modelos.
- La salida es una extraccion generada por maquina y no constituye asesoramiento legal o fiscal; requiere revision por una persona cualificada antes de usarse en decisiones legales, fiscales o de alto impacto.
- Riesgo de alucinacion y de generar JSON invalido (que en la evaluacion recibe cero); conviene validar el esquema de salida en produccion.
- La precision a nivel de pregunta de las preetiquetas del modelo fue del 81,1% tras auditoria, lo que indica un margen de error no despreciable en casos dificiles.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y de los datos de entrenamiento, no detalladas.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no hay pesos en otros formatos (GGUF, safetensors genericos para CUDA) en este repositorio.
- Longitud de contexto no documentada; documentos muy largos podrian truncarse o degradar la extraccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeynepbkn01/qwen3.5-9b-turkish-tax-ruling-question-extractor-mlx
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-9B-OptiQ-4bit
- Repositorio de `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
