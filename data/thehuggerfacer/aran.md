# TheHuggerFacer/Aran

## Resumen

Aran-1 es un modelo de decisión de 395,5 millones de parámetros desarrollado por el usuario TheHuggerFacer, publicado en Hugging Face bajo el identificador TheHuggerFacer/Aran. No es un modelo generativo al uso: su tarea es seleccionar la respuesta correcta entre un conjunto de opciones proporcionadas por el usuario, empleando un encoder bidireccional combinado con una cabeza de flow matching inicializada de forma gaussiana. Deriva del modelo base tardellirs/crivo-400m mediante ajuste fino.

El modelo se enmarca en la categoría de clasificación de texto y decisión de opción múltiple, con soporte declarado para zero-shot classification. Su relevancia radica en que aborda un problema distinto al de los LLM generativos: en lugar de producir texto libre, puntúa y elige entre alternativas ya dadas, lo que lo hace adecuado para sistemas de enrutamiento, evaluación automática o selección de respuestas en pipelines.

El checkpoint publicado es la versión original de decisión, previa a una extensión experimental de "slots de razonamiento". Cuenta con 90 descargas y 1 like en el momento de la consulta, y su model card incluye resultados de evaluación autoinformados sobre benchmarks propios (JevBench y DecideBench) que no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional con cabeza de flow matching (Gaussian-initialized flow head) |
| Parametros totales | 395.497.964 (395,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | tardellirs/crivo-400m |
| Pipeline | text-classification |
| Libreria | transformers (requiere transformers==5.22.1 y torch>=2.6) |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

Aran-1 emplea un encoder bidireccional que codifica conjuntamente el contexto y las opciones candidatas, seguido de una cabeza de flow matching inicializada con una distribución gaussiana. La decisión se obtiene mediante actualizaciones de flujo: la model card distingue entre configuraciones de un paso ("one step") y de ocho pasos ("eight steps") de actualización del flujo. Adicionalmente, existe un modo de poda ("pruning") que elimina las opciones débiles, recodifica las supervivientes y reinicia el proceso desde ruido gaussiano, usando un margen coseno de 0,15.

El modelo parte del checkpoint tardellirs/crivo-400m y se ajusta para la tarea de selección entre opciones. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es precisamente el uso de flow matching para la selección entre alternativas, en lugar de una simple capa de clasificación softmax, lo que permite iterar la decisión mediante pasos de flujo.

## Capacidades

- Selección de respuesta entre opciones múltiples proporcionadas por el usuario.
- Clasificación de texto y zero-shot classification.
- Decisión iterativa mediante flow matching (configuraciones de uno y ocho pasos).
- Modo de poda de opciones débiles con recodificación de las supervivientes.
- Puntuación de selección sobre las opciones retenidas (no calibrada como probabilidad).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en este checkpoint.

## Casos de uso

- Enrutamiento de consultas: dado un conjunto de categorías o intenciones predefinidas, el modelo selecciona la más adecuada para cada entrada, aprovechando su naturaleza de clasificador de opción múltiple.
- Evaluación automática de respuestas: comparar varias respuestas candidatas generadas por otro sistema y seleccionar la más plausible según el contexto, usando la puntuación de selección del modelo.
- Selección de candidatos en pipelines de recuperación: ordenar y elegir entre fragmentos recuperados o hipótesis generadas antes de pasarlas a un LLM generativo.
- Clasificación zero-shot de tickets o documentos: asignar etiquetas definidas en tiempo de inferencia sin reentrenamiento, gracias al soporte declarado de zero-shot classification.
- Filtrado de opciones en sistemas de decisión: aplicar el modo de poda para descartar alternativas débiles antes de una fase de decisión más costosa.
- Investigación en métodos de decisión: servir como referencia reproducible para estudiar flow matching aplicado a selección entre alternativas, dado que la model card documenta configuraciones de pasos y poda.
- Moderación o triaje binario: elegir entre opciones del tipo "permitir/bloquear" o "relevante/irrelevante" en flujos de preprocesado.

## Benchmarks y rendimiento

Resultados autoinformados por el autor sobre el checkpoint publicado, no verificados de forma independiente. JevBench se usó repetidamente durante el desarrollo, por lo que no debe interpretarse como un test final intacto.

| Evaluacion | Preguntas | Un paso | Ocho pasos | Poda |
|---|---:|---:|---:|---:|
| jevbench easy | 48 | 97,92% | 97,92% | 97,92% |
| jevbench standard | 72 | 88,89% | 88,89% | 90,28% |
| jevbench hard | 111 | 54,05% | 54,95% | 53,15% |
| jevbench overall | 231 | 74,03% | 74,46% | 74,03% |
| decidebench v1 | 400 | 85,50% | 85,00% | 83,50% |
| decidebench v2 | 450 | 65,33% | 65,11% | 64,67% |

| DecideBench | Un paso | Ocho pasos | Poda |
|---|---:|---:|---:|
| v1 — ambos correctos en el par | 72,50% | 71,50% | 68,50% |
| v2 — ambos correctos en el par | 36,00% | 36,00% | 36,00% |

Comparativa en JevBench (subconjunto público, 231 preguntas):

| Modelo / lectura | Parametros | JevBench overall | Hard |
|---|---:|---:|---:|
| Aran-1 — un paso | 395,5M | 74,03% | 54,05% |
| Aran-1 — ocho pasos | 395,5M | 74,46% | 54,95% |
| Aran-1 — poda | 395,5M | 74,03% | 53,15% |
| Crivo-400M | 395,8M | 66,23% | 39,64% |
| GLiDE-0.4B | 394,8M | 77,92% | 58,56% |
| GLiClass-v4-edge | 439,8M | 80,52% | 63,96% |

Comparativa en DecideBench (mismos ítems v1/v2 fijados):

| Modelo / lectura | Parametros | v1 acc. | v1 pares | v2 acc. | v2 pares |
|---|---:|---:|---:|---:|---:|
| Aran-1 — un paso | 395,5M | 85,50% | 72,50% | 65,33% | 36,00% |
| Aran-1 — ocho pasos | 395,5M | 85,00% | 71,50% | 65,11% | 36,00% |
| Aran-1 — poda | 395,5M | 83,50% | 68,50% | 64,67% | 36,00% |
| Crivo-400M | 395,8M | 73,75% | 52,50% | 55,78% | 28,00% |
| GLiDE-0.4B | 394,8M | 84,75% | 70,50% | 65,33% | 40,44% |
| GLiClass-v4-edge | 439,8M | 86,25% | 74,00% | 66,89% | 42,67% |
| Vela3-fast | 380,4M | 79,25% | 60,50% | 58,00% | 28,44% |

Decision Index público (resultados de model cards de terceros, recuperados el 20 de noviembre de 2026; Aran-1 no medido para este checkpoint):

| Modelo | Decision Index público | Kit |
|---|---:|---|
| Aran-1 | No medido para este checkpoint | — |
| Crivo-400M | 39,79 | 0.3 |
| GLiDE-0.4B | 51,10 | 0.3.1 |
| GLiClass-v4-edge | 47,49 | 0.3 |
| Vela3-fast | 50,36 | 0.3 |

Nota: Crivo-400M reporta además 22,96 en Decision Index 0.4 (Full score) y Vela3-fast 29,27 en el tablero 0.4.1; son métricas de test privado distintas del índice público.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 395,5M de parámetros en fp32 serían aproximadamente 1,6 GB de pesos, y en fp16/bf16 alrededor de 0,8 GB, más memoria para activaciones y el encoder de opciones.
- GPU recomendadas: no especificadas en la model card; por tamaño, cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) debería acomodar el modelo en precisión reducida.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 395,5M de parámetros, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: la model card documenta uso con Transformers (`transformers==5.22.1`, `torch>=2.6`, `safetensors>=0.4`); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag `custom_code` implica que se requiere `trust_remote_code` o código propio del repositorio.
- Latencia y throughput: no disponibles. La model card advierte que las comparativas de precisión no establecen un ranking controlado de latencia, ya que las plantillas de entrada, límites de contexto y batching difieren entre modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench overall | DecideBench v1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Aran-1 | 395,5M | no disponible | 74,03% (1 paso) | 85,50% | no disponible | Hugging Face |
| Crivo-400M | 395,8M | no disponible | 66,23% | 73,75% | no disponible | Hugging Face (modelo base) |
| GLiDE-0.4B | 394,8M | no disponible | 77,92% | 84,75% | no disponible | Hugging Face |
| GLiClass-v4-edge | 439,8M | no disponible | 80,52% | 86,25% | no disponible | Hugging Face |
| Vela3-fast | 380,4M | no disponible | no medido | 79,25% | no disponible | Hugging Face |

Aran-1 supera a su modelo base Crivo-400M en ambos benchmarks, queda por debajo de GLiDE-0.4B y GLiClass-v4-edge en JevBench y DecideBench v1, y por encima de Vela3-fast en DecideBench v1. En DecideBench v2, GLiClass-v4-edge y GLiDE-0.4B obtienen mejor precisión por pares (42,67% y 40,44% frente a 36,00% de Aran-1).

## Limitaciones y advertencias

- Resultados autoinformados y no verificados de forma independiente; el propio autor lo indica en la model card.
- JevBench se usó repetidamente durante el desarrollo, por lo que sus cifras no constituyen una evaluación final limpia.
- El modelo está limitado al inglés según los metadatos.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- Las salidas de poda son puntuaciones de selección, no probabilidades calibradas; no deben interpretarse como confianza.
- No se documenta longitud de contexto, lo que limita la planificación de despliegues con entradas largas.
- Requiere código personalizado (`custom_code`) y versiones específicas de Transformers, lo que puede complicar la integración en stacks existentes.
- No hay datos sobre sesgos, alucinación (en el sentido generativo) ni robustez frente a entradas adversarias.
- Aran-1 no ha sido medido en Decision Index para este checkpoint, por lo que no es comparable directamente con las cifras públicas de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheHuggerFacer/Aran
- Modelo base Crivo-400M: https://huggingface.co/tardellirs/crivo-400m
- Model card de Crivo-400M (referencia Decision Index): https://huggingface.co/tardellirs/crivo-400m/blob/1620098013c2dd8bb9763e79a76740a2d278ee0e/README.md
- Model card de GLiDE-0.4B: https://huggingface.co/fastino/GLiDE-0.4B/blob/16fb9d63cc34d1b4b5a1fb7cbf2d9d4a3dd5ad71/README.md
- Model card de GLiClass-v4-edge: https://huggingface.co/knowledgator/gliclass-v4-edge/blob/885af1af8a07edf4ed34df83ca0d995ed8201283/README.md
- Model card de Vela3-fast: https://huggingface.co/vllm-sr/vela3-fast/blob/fa60e3aa41132c60bf05a84cabfdced39cb6d4f7/README.md
- Resultados de evaluación detallados: `evaluation_results.json` (en el repositorio del modelo)
- Resultados comparativos detallados: `comparison_results.json` (en el repositorio del modelo)
