# phungthanhtu/semeval2027-task3-subtask2-ft

## Resumen

`semeval2027-task3-subtask2-ft` es un modelo de clasificacion de texto obtenido mediante ajuste fino completo de `microsoft/mdeberta-v3-base` (`DebertaV2ForSequenceClassification`), publicado por el usuario `phungthanhtu`. Su tarea es la clasificacion binaria de coincidencia uso-definicion y la clasificacion de mismo sentido al estilo Word-in-Context (WiC), dentro de la Subtarea 2 de SemEval-2027 Task 3.

El modelo actua como componente del ensemble cross-encoder de respaldo de la Subtarea 2, combinado con `wic_mdeberta_def_aug2` mediante media de probabilidades y un umbral global de 0,20, con un macro F1 oficial de 0,5802. El sistema principal del autor emplea en su lugar un juez basado en LLM con un macro F1 oficial de 0,8164, de modo que este modelo queda como alternativa secundaria y ligera.

La relevancia practica es limitada: se trata de un modelo de investigacion para tareas de cambio semantico lexico y desambiguacion de sentidos, con 278.810.882 parametros, licencia MIT y soporte de `transformers` y `text-embeddings-inference`. El autor declara explicitamente que no es para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 / mDeBERTa-v3 (`DebertaV2ForSequenceClassification`, encoder transformer con atencion desenredada) |
| Parametros totales | 278.810.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible en metadatos del Hub (el backbone mDeBERTa-v3 es multilingue con vocabulario de 251.000 tokens) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder transformer DeBERTa-v2/v3 con atencion desenredada y un vocabulario de 251.000 tokens. Sobre ese backbone se ha realizado un ajuste fino completo de la cabeza de clasificacion de secuencias (`DebertaV2ForSequenceClassification`) para producir una probabilidad binaria a partir de pares de entrada del tipo `sentence [SEP] definition`, truncados a 256 tokens.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La unica informacion de entrenamiento disponible es la tarea objetivo (coincidencia uso-definicion y clasificacion WiC de mismo sentido) y el papel del modelo como miembro de un ensemble cross-encoder con media de probabilidades y umbral global de 0,20.

## Capacidades

- Clasificacion binaria de texto para verificar si un uso de palabra se corresponde con una definicion dada.
- Clasificacion Word-in-Context (mismo sentido o sentidos distintos entre dos usos).
- Procesamiento de pares de secuencias mediante la convencion `[SEP]` del tokenizador.
- Soporte de inferencia con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- Capacidad multilingue potencial heredada del vocabulario de mDeBERTa-v3, aunque no documentada en los metadatos.
- No dispone de tool calling, modo de razonamiento explicito, capacidades de agente, vision ni audio.

## Casos de uso

- Desambiguacion de sentidos en corpus historicos: el modelo asigna una probabilidad de coincidencia uso-definicion a pares extraidos de corpus diacronicos, util para estudios de cambio semantico lexico.
- Anotacion asistida en tareas SemEval: permite precategorizar pares candidatos y reducir el trabajo manual de anotadores en la Subtarea 2.
- Deteccion de sentidos equivalentes entre frases: al clasificar pares de usos de una misma palabra como mismo sentido o sentidos distintos, sirve para agrupar ocurrencias en estudios lexicograficos.
- Filtrado previo en pipelines de desambiguacion: actua como primera etapa de bajo coste antes de un juez LLM mas caro, descartando pares con probabilidad muy baja.
- Componente de ensemble cross-encoder: se combina con `wic_mdeberta_def_aug2` mediante media de probabilidades y umbral de 0,20 para obtener el macro F1 de 0,5802 reportado.
- Evaluacion comparativa de modelos ligeros frente a jueces LLM: sirve de linea base reproducible para medir la ganancia de un juez LLM (0,8164 de macro F1 oficial frente a 0,5802 del ensemble de respaldo).

## Benchmarks y rendimiento

| Sistema | Tarea | Macro F1 oficial |
|---|---|---|
| Ensemble de respaldo (`subtask2_ft` + `wic_mdeberta_def_aug2`, media de probabilidades, umbral 0,20) | SemEval-2027 Task 3, Subtarea 2 | 0,5802 |
| Sistema principal (juez LLM) | SemEval-2027 Task 3, Subtarea 2 | 0,8164 |

No se han publicado resultados individuales por benchmark (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 a 1,2 GB en precision completa (fp32) segun los 278,8 millones de parametros y el tamano de repo de 1,1 GB; aproximadamente 0,6 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM en fp16; encaja con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, incluidas GPU de gama media y baja con 4 GB o mas.
- Opciones de despliegue: `transformers` (integracion de referencia), `text-embeddings-inference` y endpoints compatibles; el autor no documenta configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phungthanhtu/semeval2027-task3-subtask2-ft` | 278,8 M | no disponible (ejemplo a 256 tokens) | Macro F1 0,5802 en ensemble de respaldo (Subtask 2) | MIT | Hugging Face |
| `phungthanhtu/wic_mdeberta_def_aug2` | no disponible | no disponible | Macro F1 0,5802 en ensemble con el modelo descrito | no disponible | mencionado en la model card |
| `microsoft/mdeberta-v3-base` | no disponible en esta ficha | no disponible | no disponible (backbone base sin ajuste a la tarea) | MIT | Hugging Face |

No se dispone de otros modelos comparables evaluados en SemEval-2027 Task 3, Subtarea 2 con datos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que es un modelo de investigacion para tareas de cambio semantico lexico y desambiguacion de sentidos, y que no es apto para produccion.
- Riesgo de alucinacion y errores de clasificacion no cuantificado; el macro F1 de 0,5802 en el ensemble de respaldo queda muy por debajo del sistema principal basado en juez LLM (0,8164).
- El modelo depende de un umbral global calibrado (0,20) y de la media de probabilidades con otro modelo; fuera de esa configuracion no hay garantia de calibracion.
- No se documentan sesgos, idiomas soportados ni evaluaciones por subgrupo.
- Longitud de entrada limitada en la practica por truncado a 256 tokens en el ejemplo de uso, lo que excluye pares de definicion y contexto largos.
- Falta de documentacion sobre datos de entrenamiento, posible contaminacion del conjunto de evaluacion y reproducibilidad del ajuste fino.
- Licencia MIT: permite uso comercial y modificacion, pero el autor desaconseja el uso productivo.

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/semeval2027-task3-subtask2-ft
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Repositorio oficial de DeBERTa (referencia del backbone): https://github.com/microsoft/DeBERTa
