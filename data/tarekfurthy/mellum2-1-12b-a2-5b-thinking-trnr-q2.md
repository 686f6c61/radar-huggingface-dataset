# tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2

## Resumen

Este repositorio contiene una cuantización GGUF del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de arquitectura mixta de expertos (MoE) de 12.155.231.488 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token. El autor del artefacto es el usuario de Hugging Face tarekfurthy, que lo publicó como parte de un experimento de cuantización con rotación de pesos (denominado "trnr"). La licencia declarada es Apache 2.0, heredada del modelo base de JetBrains.

El artefacto está explícitamente marcado por su propio autor como roto e inutilizable: las etiquetas incluyen "broken" y "do-not-use", y la model card advierte de que, aunque el archivo carga y genera texto aparentemente fluido, su perplejidad medida es de aproximadamente 10⁵ frente a un valor sano de en torno a 11. El defecto principal es que la rotación de los pesos de los expertos se almacenó transpuesta (se guardó A donde el runtime necesita Aᵀ), lo que produce un conjunto de expertos top-8 completamente distinto en cada token.

El interés de esta ficha es, por tanto, documental y de advertencia: sirve para identificar un artefacto defectuoso, entender el fallo técnico concreto y dirigir al reemplazo correcto, tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K (5,202 GB, perplejidad medida de 11,4998 en wikitext-2 con llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; pesos de expertos en base rotada (block-Hadamard con permutación de filas) |
| Parametros totales | 12.155.231.488 |
| Parametros activos | aproximadamente 2.500 millones (según el nombre A2.5B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (contenedor GGUF con tensores ffn_gate_exps/ffn_up_exps en Q2_0, tipo ggml 42); el resto de tensores en tipos estándar de GGML |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (340 tensores, 47 key-values); repositorio de 21,2 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 12.155 millones de parámetros totales con unos 2.500 millones activos por token, según la nomenclatura del nombre. La particularidad técnica de esta cuantización es que los pesos de los expertos se almacenan en una base rotada: el runtime debe aplicar la misma transformación A a la entrada de los expertos. Esa transformación es una block-Hadamard con una permutación de filas superpuesta, de modo que no es simétrica (max|A − Aᵀ| = 0,125) y A @ A no se cancela.

El fallo del artefacto es de convención: PyTorch aplica la rotación como x @ A (vector fila multiplicado por la derecha), mientras que ggml_mul_mat(A_stored, cur) calcula A_stored @ cur, por lo que el archivo debería almacenar Aᵀ y almacena A. Medido sobre un experto de forma real, guardar A produce un error relativo de 1,416 en la salida del experto y de 1,760 en los logits del router, con un conjunto top-8 de expertos distinto en cada token. El segundo defecto afecta al contenedor Q2_0 de los tensores gate_up; la investigación original que concluyó que la ruta matmul de Q2_0 en llama.cpp está rota ya no se considera fiable, porque se realizó sin haber detectado el defecto de rotación. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el artefacto carga y produce texto aparentemente fluido, pero su salida es semánticamente inválida por la corrupción de los pesos de los expertos.
- Razonamiento en modo thinking: el modelo base incorpora un modo de razonamiento (sufijo Thinking en el nombre), no verificable en este artefacto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Ninguno en producción: el propio autor etiqueta el artefacto como "do-not-use" y su perplejidad de aproximadamente 10⁵ lo invalida para cualquier tarea generativa.
- Referencia técnica para desarrolladores de runtimes GGUF: el análisis del defecto de rotación transpuesta documenta un error de convención reproducible al integrar transformaciones lineales en ggml.
- Auditoría de artefactos publicados en Hugging Face: sirve como caso de estudio de un repositorio que carga y genera texto plausible pero cuyos pesos están corruptos, y de por qué conviene medir perplejidad antes de adoptar una cuantización.
- Reproducción de la medición de perplejidad: permite replicar la comparación entre Q2_0 y Q2_K sobre un modelo stock y confirmar el impacto del defecto.
- Formación y docencia sobre cuantización: ilustra la diferencia entre un contenedor GGUF correcto (340 tensores, 47 key-values, contabilidad de bytes exacta) y unos pesos mal transformados.
- Punto de partida para el reemplazo: dirige a tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K, que es el artefacto que debería usarse en cualquier evaluación real del modelo.

## Benchmarks y rendimiento

| Metrica | Este artefacto | Referencia sana |
|---|---|---|
| Perplejidad (wikitext-2, llama.cpp) | aproximadamente 10⁵ | aproximadamente 11 |
| Error relativo en salida de experto (guardar A) | 1,416 | no aplica |
| Error relativo en logits del router (guardar A) | 1,760 | no aplica |
| Perplejidad de un Mellum stock cuantizado a Q2_0 | 6.559.486 | no aplica |
| Perplejidad de un Mellum stock cuantizado a Q2_K | no disponible | 11-15 |
| Perplejidad del reemplazo Q2K | no disponible | 11,4998 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 21,2 GB, por lo que la carga completa requiere al menos ese espacio en memoria o VRAM, más overhead del runtime.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs de 24 GB o más (RTX 4090, A100 40 GB, H100) si el runtime soportara la rotación.
- GPU de consumo: no cabe en GPUs de 8-16 GB en esta cuantización Q2 tal como está empaquetada; el reemplazo Q2K de 5,202 GB sí sería apto para GPUs de consumo.
- Opciones de despliegue: llama.cpp con un fork que implemente el mecanismo de rotación; el parche del fork está en tarekfurthy/trnr-v15-state. El artefacto está marcado como endpoints_compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Estado |
|---|---|---|---|---|---|
| Este artefacto (trnr-Q2) | 12,15B totales / ~2,5B activos | no disponible | ~10⁵ | Apache 2.0 | Roto, no usar |
| tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K | 12,15B totales / ~2,5B activos | no disponible | 11,4998 | Apache 2.0 | Verificado, requiere fork |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (oficial) | 12,15B totales / ~2,5B activos | no disponible | no disponible | Apache 2.0 | Referencia oficial |

## Limitaciones y advertencias

- Artefacto explícitamente roto: las etiquetas del repositorio incluyen "broken" y "do-not-use"; no debe emplearse en producción ni en evaluación.
- Defecto fatal de rotación: los pesos de los expertos se almacenan como A en lugar de Aᵀ, lo que cambia el conjunto top-8 de expertos en cada token y eleva la perplejidad a aproximadamente 10⁵.
- Segundo defecto en Q2_0: los tensores ffn_gate_exps/ffn_up_exps usan el tipo ggml 42, cuyo estado en el runtime de llama.cpp está sin verificar tras invalidarse la investigación original.
- Riesgo de alucinación extrema: la salida es fluida en apariencia pero semánticamente incoherente, lo que dificulta la detección del fallo por inspección superficial.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia no mitiga el defecto técnico del artefacto.
- Dependencia de un fork: incluso el reemplazo Q2K requiere un fork de llama.cpp con el mecanismo de rotación, lo que limita su integración en pipelines estándar.
- Idiomas y contexto: sin datos publicados en la información disponible.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2
- Reemplazo recomendado: https://huggingface.co/tarekfurthy/Mellum2.1-12B-A2.5B-Thinking-trnr-Q2K
- Parche del fork (estado trnr v15): https://huggingface.co/datasets/tarekfurthy/trnr-v15-state
- Modelo base oficial: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
