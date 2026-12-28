# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una compilación de cuantizaciones en formato GGUF para llama.cpp del modelo NemoChonk Nano 95B-A7B Preview Uncensored, una variante "abliterated" (sin los mecanismos de rechazo habituales) del Mistral 5 Nano Preview de Mistral AI. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 95.192.439.439 parámetros totales y 6,7B activos, desarrollado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, con ventana de contexto nativa de 1M de tokens y entrada multimodal (texto e imagen).

La versión de Xylolabs ofrece un abanico de cuantizaciones que van desde MXFP4 (53,38 GB) hasta IQ1_S (21,53 GB), permitiendo ejecutar el modelo en GPUs de consumo o en configuraciones con 32-80 GB de memoria. Destaca el esfuerzo de evaluación: se publican métricas de perplejidad (KL media) y de degradación frente al modelo base (MMLU -1,82 pp, GSM8K -1,21 pp), algo poco habitual en cuantizaciones de este tamaño.

Es relevante ahora porque demuestra que es posible servir un modelo de categoría fronteriza con solo 6,7B de parámetros activos en una única H100/H200 y, mediante cuantización agresiva, en un equipo de 32 GB, manteniendo razonamiento ajustable (low/high/max) y un contexto de hasta 256K en las versiones cuantizadas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivado de Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens en el modelo original; hasta 256K en las cuantizaciones GGUF publicadas (128K en Q3_K_XL) |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S (con imatrix) |
| Idiomas soportados | No disponible en la ficha del repo; el modelo base declara ~50 idiomas |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF (sharded, con chat_template.jinja) |
| Tamano del repo | 246,4 GB |
| Tokenizer | n4-v6 (~262k de vocabulario, segun model card del base) |
| Modalidades | Texto (la variante GGUF es text-generation; el base soporta imagen de entrada) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con 95,2B de parámetros totales y 6,7B activos, entrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. Emplea precisión MXFP4 en el modelo liberado y un tokenizer n4-v6 de aproximadamente 262k entradas. Incluye razonamiento ajustable por petición (`reasoning_effort` con valores low, high y max) y un modo de razonamiento que utiliza etiquetas think, gestionable mediante la plantilla de chat.

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no se especifican en la información proporcionada. La variante "Uncensored" ha sido modificada mediante técnicas de abliteration para eliminar el comportamiento de rechazo; la model card cuantifica el impacto de esta modificación frente al base (ver sección de benchmarks). Las cuantizaciones GGUF han sido generadas con imatrix para minimizar la pérdida de calidad, y la model card documenta el método de evaluación (WikiText-2, Mistral v15 chat y texto reservado, con `llama-perplexity` sobre 160 ventanas de 512 tokens).

## Capacidades

- Generación de texto y conversación multi-turno con contexto largo (hasta 256K en las cuantizaciones publicadas).
- Razonamiento ajustable mediante `reasoning_effort` (low, high — por defecto —, max), con etiquetas think gestionables por la plantilla de chat.
- Capacidades de código y matemáticas heredadas del base (ver GSM8K e IFEval en benchmarks).
- Capacidades multilingües: el base declara ~50 idiomas; la variante GGUF no especifica qué idiomas conserva tras la abliteration.
- Capacidad multimodal (imagen entrada, texto salida) en el modelo base, no garantizada en este GGUF de pipeline text-generation.
- Compatibilidad con agentes y flujos multi-paso (la model card incluye un "Quickstart with agents" con instrucciones para agentes de programación).
- Despliegue con llama.cpp (b13445 o superior), `llama-server` con plantillas Jinja.
- Comportamiento sin mecanismos de rechazo (abliterated/uncensored), lo que permite respuestas no filtradas en dominios que el base rechazaría.

## Casos de uso

- Atención al cliente a gran escala: con 6,7B parámetros activos el coste por token es bajo para alto volumen, y el contexto cuantizado de hasta 256K permite mantener historiales de conversación extensos.
- Copilotos de programación: la variante hereda capacidades de código y matemáticas del base (GSM8K 92,65% strict), y puede integrarse como backend en asistentes tipo agente mediante llama-server.
- Investigación sobre seguridad y jailbreaks: la versión abliterated permite estudiar comportamiento sin salvaguardas frente a la versión alineada, con métricas de degradación publicadas (MMLU -1,82 pp).
- Procesamiento de documentos largos en local: cuantizado en IQ2_XXS cabe en 32 GB y permite 256K de contexto, útil para resúmenes de libros, informes o bases documentales extensas.
- Generación de contenido con bajos requisitos de censura: casos editoriales, creativos o de simulación donde los filtros del modelo base interfieren.
- Despliegue en hardware modesto: las cuantizaciones IQ1/IQ2 permiten ejecutar un MoE de 95B en GPUs de consumo, adecuado para prototipado y desarrollo sin infraestructura de datacenter.
- Evaluación de cuantizaciones: el repo sirve como referencia metodológica para estudiar el impacto de la cuantización en modelos MoE con las métricas KL y top-1 agreement publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de MMLU/GSM8K/etc. para la variante GGUF en esta ficha; la model card solo incluye métricas de degradación frente al base y de perplejidad. Los datos disponibles son:

**Calidad de cuantización (comparativa con MXFP4+BF16 GGUF nativo):**

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| MXFP4_MOE | 53,38 GB | 0,04279 | 91,78% |
| Q3_K_XL | 45,53 GB | 0,06522 | 89,81% |
| IQ3_XXS | 40,60 GB | 0,09622 | 87,75% |
| IQ2_XS | 32,44 GB | 0,35171 | 76,59% |
| IQ2_XXS | 28,21 GB | 0,53645 | 71,01% |
| IQ1_M | 24,74 GB | 0,83815 | 64,46% |
| IQ1_S | 21,53 GB | 1,13719 | 58,99% |

**Capacidad frente al modelo base (evaluado con MXFP4_MOE, greedy, low effort):**

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc norm | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc norm | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- 32 GB de memoria: IQ2_XXS (28,2 GB) con 256K de contexto; es la opción más agresiva que entra, aunque con KL media de 0,536 y Top-1 del 71%.
- 48 GB: Q3_K_XL (45,5 GB) con 128K de contexto, KL media de 0,065 y Top-1 del 89,81%.
- 80 GB (H100) o superior: MXFP4_MOE (53,4 GB) con 256K de contexto, la referencia en calidad (KL 0,043).
- GPU recomendadas: según la model card del base, 1x H100 o 1x H200 en FP8 para el original; en GGUF caben en GPUs de 80 GB, 48 GB y, con cuantizaciones pequeñas, en GPUs de 32 GB.
- Opciones de despliegue: llama.cpp b13445 o superior con `llama-server`, usando `-fit off -ngl 99 -c 8192` y pasando `chat_template.jinja`.
- Latencia y throughput: no disponibles en la información proporcionada. Con 6,7B parámetros activos cabe esperar un coste de inferencia bajo por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---:|---|---|---|
| NemoChonk-Nano-95B-A7B GGUF (este) | 95,2B totales / 6,7B activos | 1M nativo; 128K-256K cuantizado | Mistral 5 Ecosystem Open-Weight | Variante uncensored; métricas de cuantización publicadas |
| Mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Versión alineada con rechazos; base oficial |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Modelo base de esta cuantización, sin formato GGUF |

Los benchmarks comparativos se limitan a la diferencia Uncensored vs Base recogida en la tabla anterior. No se dispone de comparativas directas con otros modelos MoE de los mismos tamaños (p. ej. DeepSeek o Mixtral) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación moderado a alto, agravado en las cuantizaciones IQ1/IQ2, donde el Top-1 agreement baja al 59-71%.
- La abliteration elimina los rechazos; el modelo puede generar contenido sensible sin filtros, lo que exige revisión humana en producción.
- Pérdida de precisión frente al base: MMLU -1,82 pp, GSM8K -1,21 pp en strict (y -9,78 pp en flex, lo que indica sensibilidad al formato de la respuesta).
- La ventana de contexto de 1M del original se reduce a 128K (Q3_K_XL) o 256K en las demás cuantizaciones; no se garantiza el rendimiento en 1M.
- No se especifican idiomas soportados en la variante GGUF ni el efecto de la abliteration sobre idiomas distintos del inglés.
- Restricción de licencia: Mistral 5 Ecosystem Open-Weight License, que puede limitar el uso comercial; revisar LICENSE.md y NOTICE antes de desplegar.
- La variante GGUF es text-generation; la capacidad multimodal (imagen) del base no está garantizada.
- No apto para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana, según la model card del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repo GGUF alternativo referenciado en la model card: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Benchmarks: BENCHMARKS.md (en el repositorio, no se facilita URL completa)
- CSV de precisión: accuracy-by-size.csv (en el repositorio, no se facilita URL completa)
- Licencia: LICENSE.md (en el repositorio, no se facilita URL completa)
- NOTICE: NOTICE (en el repositorio, no se facilita URL completa)
