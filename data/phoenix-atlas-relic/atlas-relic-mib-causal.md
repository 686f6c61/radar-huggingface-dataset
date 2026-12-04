# Phoenix-ATLAS-RELIC/atlas-relic-mib-causal

## Resumen

ATLAS-RELIC es un artefacto de interpretabilidad mecanística publicado por el colectivo Phoenix-ATLAS-RELIC como envío al Track 2 del benchmark MIB (Mechanistic Interpretability Benchmark), centrado en la localización causal de variables. No es un modelo generativo entrenado, sino un conjunto de descomposiciones estructurales de los pesos nativos de varios modelos (Qwen2.5-0.5B, Gemma-2-2B, Llama-3.1-8B-Instruct y GPT-2 Small) que identifican, mediante un método determinista en forma cerrada, qué direcciones del espacio de activaciones codifican variables causales concretas como `answer`, `answer_pointer`, `ones_carry`, `Country`, `Continent` o `Language`.

El artefacto cubre 26 de 26 celdas del benchmark y se distribuye en formato nativo `CausalAbstraction` (módulos `SubspaceFeaturizerModule` con parametrización ortogonal o `IdentityFeaturizerModule`, junto con sus featurizers inversos, ficheros de índices y `ioi_linear_params.json` para las tareas IOI). El autor declara cero descenso de gradiente, cero modelos sustitutos aprendidos (sin SAEs, transcoders ni probes), cero semillas aleatorias y cero ajuste sobre el conjunto de validación.

La relevancia actual es doble: por un lado, ofrece una alternativa reproducible y verificable a los métodos habituales de interpretabilidad basados en entrenamiento (DAS, SAEs); por otro, el método de reconstrucción subyacente está retenido a la espera de revisión por expertos, lo que limita su reproducibilidad metodológica aunque no la verificación de los artefactos. El repositorio ocupa 13,4 GB y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal único; artefactos de interpretabilidad mecanística (featurizers ortogonales e identidad) sobre modelos causales de referencia: Qwen2ForCausalLM, Gemma2ForCausalLM, LlamaForCausalLM y GPT-2 Small |
| Parámetros totales | No disponible (depende del modelo subyacente: desde GPT-2 Small hasta Llama-3.1-8B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (módulos `SubspaceFeaturizerModule` / `IdentityFeaturizerModule` en formato `CausalAbstraction`), más ficheros JSON de índices y `ioi_linear_params.json` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo generativo. Aplica una descomposición estructural determinista y en forma cerrada sobre los pesos nativos de cada modelo evaluado, calculada sobre el split de entrenamiento de la tarea. El resultado se exporta como featurizers ortogonales (`SubspaceFeaturizerModule`) o identidad (`IdentityFeaturizerModule`) que seleccionan subespacios concretos del flujo residual o de las cabezas de atención, según la tarea. Cada checkpoint individual queda estrictamente por debajo del límite de 50 MB impuesto por la validación online de MIB.

La cobertura se divide en dos subcarpetas. `residual_stream_submission/` contiene 18 tríos tarea/modelo/variable sobre `4_answer_MCQA`, `ARC_easy`, `arithmetic` y `ravel_task`, evaluados con `evaluate_submission.py`. `ioi_submission/` contiene 8 tríos de cabezas de atención sobre `ioi_task` en GPT-2 Small, Qwen-2.5, Gemma-2 y Llama-3.1, más `ioi_linear_params.json`, evaluados con `ioi_evaluate_submission.py`. El autor declara que ambos subdirectorios pasan el `verify_submission.py` sin errores ni advertencias y que el round-trip `Featurizer.load_modules()` está verificado. No se requiere código Python personalizado en tiempo de evaluación. El método de reconstrucción subyacente está retenido y no se describe en la model card.

## Capacidades

- Localización causal de variables en el flujo residual de modelos causales: identifica subespacios que codifican variables como `answer`, `answer_pointer`, `ones_carry`, `Country`, `Continent` y `Language`.
- Localización causal en cabezas de atención para tareas IOI (Indirect Object Identification), con parámetros lineales exportados en `ioi_linear_params.json`.
- Exportación en formato nativo `CausalAbstraction`: featurizer, featurizer inverso e índices, con round-trip de carga verificado.
- Verificación con las herramientas oficiales de MIB sin modificaciones (`verify_submission.py`, `evaluate_submission.py`, `ioi_evaluate_submission.py`).
- Cobertura completa del benchmark: 26 de 26 celdas.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es un instrumento de análisis, no un modelo de propósito general.

## Casos de uso

- Auditoría de mecanismos internos en modelos de producción: aplicar los featurizers sobre las activaciones de Gemma-2-2B o Llama-3.1-8B-Instruct para comprobar en qué capa y subespacio se codifica la variable `answer` y detectar dependencias no deseadas antes de desplegar.
- Investigación en interpretabilidad comparada: reutilizar los 18 artefactos de flujo residual para contrastar cómo distintas familias (Qwen2.5, Gemma-2, Llama-3.1) representan la misma variable causal, con métricas estandarizadas del benchmark MIB.
- Análisis de circuitos de atención: usar los 8 artefactos IOI para estudiar las cabezas de atención implicadas en la tarea de identificación de objeto indirecto en GPT-2 Small y Qwen2.5-0.5B, con parámetros lineales listos para evaluar.
- Reproducción de resultados de benchmark: ejecutar `evaluate_submission.py` e `ioi_evaluate_submission.py` sobre los artefactos para verificar de forma independiente las cifras declaradas en el conjunto de test privado.
- Docencia y formación: emplear los featurizers como ejemplo canónico del formato `CausalAbstraction` en cursos sobre interpretabilidad mecanística, sin necesidad de escribir código Python adicional.
- Base para métodos de edición de modelos: los subespacios identificados pueden servir como punto de partida para intervenciones controladas (ablación o proyección) sobre variables específicas en modelos pequeños.
- Validación de pipelines de interpretabilidad: usar el envío como caso de prueba de herramientas propias de verificación, ya que cubre 26 celdas y pasa el verificador oficial sin advertencias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test público de MIB (26/26 celdas). La columna `full_vector` es la línea base; `ATLAS-RELIC (Averaged)` es la métrica del envío; `Prior Published #1` es el mejor resultado publicado previamente.

| Tarea | Modelo | Variable | Métrica | full_vector | ATLAS-RELIC | Prior #1 |
|---|---|---|---|---|---|---|
| 4_answer_MCQA | Qwen2.5-0.5B | answer_pointer | Acc ↑ | 0,4934 | 0,7940 | 0,808 |
| 4_answer_MCQA | Qwen2.5-0.5B | answer | Acc ↑ | 0,3513 | 0,9086 | 0,898 |
| 4_answer_MCQA | Gemma-2-2B | answer_pointer | Acc ↑ | 0,4395 | 0,7869 | 0,768 |
| 4_answer_MCQA | Gemma-2-2B | answer | Acc ↑ | 0,6056 | 0,9543 | 0,946 |
| 4_answer_MCQA | Llama-3.1-8B-Instruct | answer_pointer | Acc ↑ | 0,4645 | 0,8009 | 0,812 |
| 4_answer_MCQA | Llama-3.1-8B-Instruct | answer | Acc ↑ | 0,7655 | 0,9676 | 0,955 |
| ARC_easy | Gemma-2-2B | answer_pointer | Acc ↑ | 0,4189 | 0,7744 | 0,760 |
| ARC_easy | Gemma-2-2B | answer | Acc ↑ | 0,6432 | 0,9565 | 0,884 |
| ARC_easy | Llama-3.1-8B-Instruct | answer_pointer | Acc ↑ | 0,4652 | 0,7673 | 0,745 |
| ARC_easy | Llama-3.1-8B-Instruct | answer | Acc ↑ | 0,7206 | 0,9742 | 0,879 |
| arithmetic | Gemma-2-2B | ones_carry | Acc ↑ | 0,2410 | 0,4737 | 0,321 |
| arithmetic | Llama-3.1-8B-Instruct | ones_carry | Acc ↑ | 0,3412 | 0,5555 | 0,541 |
| ravel_task | Gemma-2-2B | Country | Acc ↑ | 0,4853 | 0,5781 | 0,569 |
| ravel_task | Gemma-2-2B | Continent | Acc ↑ | 0,4628 | 0,7727 | 0,755 |
| ravel_task | Gemma-2-2B | Language | Acc ↑ | 0,4427 | 0,6210 | 0,624 |
| ravel_task | Llama-3.1-8B-Instruct | Country | Acc ↑ | 0,4875 | 0,5826 | 0,705 |
| ravel_task | Llama-3.1-8B-Instruct | Continent | Acc ↑ | 0,5473 | 0,7735 | 0,837 |
| ravel_task | Llama-3.1-8B-Instruct | Language | Acc ↑ | 0,4744 | 0,6174 | 0,722 |
| ioi_task | GPT-2 Small | output_position | MSE ↓ | 3,4388 | 1,7325 | 2,198 |
| ioi_task | GPT-2 Small | output_token | MSE ↓ | 14,6731 | 1,9551 | 2,080 |
| ioi_task | Qwen2.5-0.5B | output_position | MSE ↓ | 3,2517 | 2,9326 | 5,138 |
| ioi_task | Qwen2.5-0.5B | output_token | MSE ↓ | 3,0022 | 2,7473 | 5,127 |
| ioi_task | Gemma-2-2B | output_position | MSE ↓ | 4,9967 | 3,4796 | — |
| ioi_task | Gemma-2-2B | output_token | MSE ↓ | 5,4898 | 2,2448 | — |
| ioi_task | Llama-3.1-8B-Instruct | output_position | MSE ↓ | 1,6368 | 1,5718 | — |
| ioi_task | Llama-3.1-8B-Instruct | output_token | MSE ↓ | 1,6650 | 1,5746 | — |

Resumen declarado por el autor: primer puesto en 16 de 22 celdas con línea base publicada, más 4 de 4 celdas IOI sin competencia; supera a DAS entrenado con SGD en 20 de 22 celdas publicadas sin usar SGD. En varias celdas el envío queda por debajo del mejor resultado previo (por ejemplo, `ravel_task` con Llama-3.1 en `Country`, `Continent` y `Language`, o `4_answer_MCQA` con Llama-3.1 en `answer_pointer`).

## Requisitos de hardware

- VRAM para inferencia: no disponible como modelo generativo. Para ejecutar los featurizers sobre activaciones hay que cargar el modelo subyacente correspondiente: GPT-2 Small (~0,5 GB en fp32), Qwen2.5-0.5B (~1 GB en bf16), Gemma-2-2B (~5 GB en bf16) y Llama-3.1-8B-Instruct (~16 GB en bf16).
- GPU recomendadas: RTX 4090 (24 GB) cubre todos los modelos subyacentes en bf16; A100 o H100 para evaluaciones por lotes sobre los cuatro modelos simultáneamente.
- Cabe en GPU de consumo: sí, cualquiera de los modelos subyacentes por separado; Llama-3.1-8B-Instruct requiere al menos 16 GB de VRAM en bf16.
- Opciones de despliegue: PyTorch nativo con `CausalAbstraction`; los scripts oficiales de MIB (`verify_submission.py`, `evaluate_submission.py`, `ioi_evaluate_submission.py`). No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles. El coste dominante es la carga del modelo subyacente y el forward pass para extraer activaciones; los featurizers en sí son proyecciones lineales de coste despreciable.

## Comparativa con modelos similares

| Artefacto / método | Tipo | Modelos cubiertos | Celdas MIB | Entrenamiento | Licencia |
|---|---|---|---|---|---|
| ATLAS-RELIC | Descomposición determinista en forma cerrada | Qwen2.5-0.5B, Gemma-2-2B, Llama-3.1-8B-Instruct, GPT-2 Small | 26/26 | Cero SGD, cero semillas | Apache 2.0 |
| DAS (Distributed Alignment Search) | Búsqueda de subespacios con SGD | Variable según implementación | No disponible | SGD supervisado | No disponible |
| SAEs / transcoders | Modelos sustitutos aprendidos | Variable | No disponible | Entrenamiento sobre activaciones | No disponible |
| Probes lineales | Clasificadores supervisados | Variable | No disponible | Entrenamiento supervisado | No disponible |

No se dispone de datos numéricos de los métodos alternativos en la información proporcionada, salvo la comparación agregada del autor (ATLAS-RELIC supera a DAS en 20 de 22 celdas publicadas y queda primero en 16 de 22).

## Limitaciones y advertencias

- El método de reconstrucción subyacente está retenido a la espera de revisión por expertos: los artefactos son verificables, pero el procedimiento no es reproducible a partir de la model card.
- Las cifras de rendimiento son declaraciones del autor sobre el test público; el test privado de MIB no está disponible en la información proporcionada.
- En varias celdas el envío no supera al mejor resultado publicado previamente (por ejemplo, `ravel_task` con Llama-3.1 en `Country`, `Continent` y `Language`; `4_answer_MCQA` con Llama-3.1 en `answer_pointer`).
- El artefacto no es un modelo generativo: no puede usarse para generación de texto, razonamiento, código ni ninguna tarea de inferencia directa.
- Dependencia estricta de las versiones de `CausalAbstraction` y de los scripts de MIB; cambios en esas herramientas pueden romper la carga de los featurizers.
- Cobertura limitada a las tareas y modelos del benchmark MIB Track 2; no hay evidencia de generalización a otras tareas o arquitecturas.
- Sin datos de sesgo, alucinación o multilingüismo, al no ser un modelo de lenguaje desplegable.
- Licencia Apache 2.0 permite uso comercial de los artefactos, pero el uso de los modelos subyacentes queda sujeto a sus propias licencias (Gemma-2 y Llama-3.1 tienen términos específicos).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoenix-ATLAS-RELIC/atlas-relic-mib-causal
- Paper de referencia citado en los tags: arXiv:2504.13151 (https://arxiv.org/abs/2504.13151)
- Repositorio de ejemplo oficial de MIB: https://github.com/atticusg/SampleSubmission (referenciado en la model card)
- No se han encontrado otros enlaces (blog, demo, repositorio propio) en la información disponible.
