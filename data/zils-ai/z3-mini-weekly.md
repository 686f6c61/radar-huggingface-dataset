# zils-ai/z3-mini-weekly

## Resumen

z3-mini-weekly es un modelo de extracción de características publicado por zils-ai bajo licencia Apache-2.0, con arquitectura basada en Qwen 3.5 y 4.539.265.536 parámetros totales según los metadatos del Hub. No es un modelo de chat ni de generación de texto al uso: se trata de un "decision-model" resultante de un model soup, es decir, un promedio plano de pesos de dos modelos entrenados por mineros de la red zils y seleccionados por un validador sobre un conjunto privado sellado.

El repositorio concreto corresponde a la semana 2026-w51 del pool d3-mini, con hash de soup `8b4228b7906f59afe851c607740f386f335f3f2ebd1a902fc387fafd21771335` y round d3-mini-2026-12-14. Según la model card, el juez mantuvo el soup de 2026-w49, por lo que los pesos son idénticos a los de esa semana. Su relevancia es interna al ecosistema de minería: sirve como base de entrenamiento para mineros, no como modelo de producción para clientes.

La ficha se redacta a partir de la información disponible en el Hub y la model card; varios datos técnicos (idiomas, contexto, cuantizaciones) no están publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según tag de arquitectura del Hub) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Tamano del repositorio | 9.1 GB |
| Hash del soup | 8b4228b7906f59afe851c607740f386f335f3f2ebd1a902fc387fafd21771335 |
| Temperatura ajustada | 1.1220184543019638 |
| Round | d3-mini-2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen3_5, un transformer de aproximadamente 4.540 millones de parámetros, empaquetado con `custom_code` en la librería transformers. El modelo no se ha entrenado de forma convencional: es un model soup, un promedio aritmético plano de los pesos de dos cuerpos publicados por mineros:

| Ingrediente | Hash del cuerpo |
|---|---|
| malkolm777/zils-mini-m24-teacher-mlp @ `6d12f2c` | `56f2bdc1be7d` |
| joamCriff123/zils-mini-m1124a @ `aae5f87` | `cf8d8a557b13` |

El validador de la red zils exige que cada ingrediente tenga licencia permisiva (Apache-2.0, MIT o BSD) y selecciona el soup mediante un juez sobre un conjunto sellado privado. La temperatura de 1.1220184543019638 se ajustó sobre ese conjunto sellado y queda registrada en los metadatos. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del propio mecanismo de soup semanal.

## Capacidades

- Extracción de características (feature-extraction): es el pipeline declarado en el Hub.
- Modelo de decisión ("decision-model"): orientado a tareas de selección o puntuación dentro del flujo de validación de la red zils.
- Base de entrenamiento para mineros: la model card indica explícitamente que los mineros entrenan a partir de este modelo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Base de entrenamiento para mineros de la red zils: el caso de uso principal declarado en la model card; los mineros parten de estos pesos y publican nuevos cuerpos que el validador evalúa semanalmente.
- Reproducción de la ronda de validación: con `zils-miner weekly-base --pool d3-mini --week 2026-w51` se descarga la semana y se verifica el hash del soup, lo que permite auditar qué pesos se usaron en la ronda d3-mini-2026-12-14.
- Extracción de características en pipelines de clasificación: al estar etiquetado como feature-extraction, puede emplearse para generar representaciones vectoriales de entradas y alimentar clasificadores posteriores, aunque no se documentan dimensiones de salida ni contexto.
- Evaluación comparativa de ingredientes: el hash de cada cuerpo permite trazar qué modelos contribuyeron al soup y comparar su comportamiento frente a soups de semanas anteriores (por ejemplo, 2026-w49, con pesos idénticos).
- Investigación sobre model soups: el repositorio documenta un caso real de promedio plano de pesos con temperatura ajustada sobre un conjunto sellado, útil para estudiar el efecto del merging en modelos de ~4,5 B.
- Integración en endpoints compatibles: el tag `endpoints_compatible` indica que el repositorio está preparado para su despliegue en infraestructura de endpoints del Hub, aunque las tareas concretas soportadas no se detallan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.539.265.536 parámetros, en fp16 el peso ocupa aproximadamente 9,1 GB (coherente con el tamaño del repositorio), por lo que se necesitarían del orden de 10-12 GB de VRAM incluyendo overhead, y alrededor de 5-6 GB en cuantización de 8 bits o 3-4 GB en 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles; por tamaño, encajaría en GPUs de gama alta de consumo como RTX 4090 (24 GB) en fp16, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización, aunque no hay confirmación del autor.
- Opciones de despliegue: transformers con `trust_remote_code` (el repo usa `custom_code`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparativa rigurosa. Como referencia estructural, se compara con los ingredientes del propio soup y con la familia base:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| z3-mini-weekly (este) | 4.539.265.536 | no disponible | Apache-2.0 | Soup semanal, feature-extraction |
| malkolm777/zils-mini-m24-teacher-mlp | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) | Ingrediente del soup |
| joamCriff123/zils-mini-m1124a | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) | Ingrediente del soup |
| Modelo base qwen3_5 | no disponible | no disponible | no disponible | Arquitectura declarada |

## Limitaciones y advertencias

- No es un modelo de producción: la model card advierte explícitamente de que no es un release de z3-mini y de que el entrenamiento y el serving de clientes permanecen en el modelo publicado.
- Sesgos conocidos: no disponibles; no se documenta evaluación de sesgos.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión y extracción de características, la generación de texto libre no es su tarea declarada.
- Limitaciones de contexto e idioma: no disponibles; el campo de idiomas no está informado y no se publica longitud de contexto.
- Restricciones de licencia: el soup es Apache-2.0, pero cada ingrediente conserva su propia licencia permisiva (Apache-2.0, MIT o BSD) y debe consultarse en su repositorio.
- Dependencia de código personalizado: el repositorio requiere `custom_code` en transformers, lo que implica revisar el código remoto antes de ejecutarlo.
- Trazabilidad: los pesos son idénticos a los del soup de 2026-w49 según la model card, por lo que no hay mejora incremental respecto a esa semana.
- Estado del repositorio: 65 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho con poca validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zils-ai/z3-mini-weekly
- Ingrediente 1: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp/tree/6d12f2c7adfd868707000c650dca22b723613d91
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-mini-m1124a/tree/aae5f87d7686546495f7fef09a8046bba2bab83f
- Repositorio semanal (tags por semana): https://huggingface.co/zils-ai/z3-mini-weekly
