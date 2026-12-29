# zenvex-hf/modernbert-vocab-transplant

## Resumen

`zenvex-hf/modernbert-vocab-transplant` es un conjunto de artefactos de cirugía de vocabulario derivado de `answerdotai/ModernBERT-base`. Su propósito es reducir el vocabulario del modelo original de 50.368 tokens a un subconjunto compacto orientado a un dominio concreto, con 16.384 tokens como valor por defecto, y exportar tanto las filas de embeddings recortadas (`sliced_embeddings.pt`) como un mapa de remapeo de identificadores (`vocab_map.json`). El autor es `zenvex-hf` y el repositorio se publica bajo licencia Apache 2.0.

El problema que aborda es el coste computacional y de memoria asociado a vocabularios grandes en modelos encoder: la matriz de embeddings y la capa de proyección final dominan el consumo de parámetros en la parte inicial y final de la red. Recortar filas de embedding permite reducir esa huella cuando el vocabulario generalista de ModernBERT contiene muchos tokens irrelevantes para el corpus objetivo.

Es relevante para desarrolladores que quieran reutilizar el backbone de ModernBERT con un vocabulario adaptado sin reentrenar el modelo completo, aplicando un remapeo determinista de identificadores y ajustando después la cabeza de clasificación o las capas de salida. El repositorio no publica métricas de rendimiento ni pesos completos del modelo en formato estándar, sino los artefactos de la operación de recorte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base de `answerdotai/ModernBERT-base` |
| Parametros totales | no disponible (el repositorio describe artefactos de recorte, no un recuento del modelo resultante) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`sliced_embeddings.pt`) y JSON (`vocab_map.json`) |

Otros parámetros declarados en la model card:

| Parametro | Valor |
|---|---|
| `base_model` | `answerdotai/ModernBERT-base` |
| `old_vocab` | 50368 |
| `new_vocab` | 16384 |
| `dim` | 768 |
| Libreria | pytorch |
| Tags | vocab-pruning, model-surgery, embeddings, modernbert |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: toma la de `answerdotai/ModernBERT-base`, un encoder transformer, y opera únicamente sobre la matriz de embeddings del vocabulario. La operación consiste en seleccionar un subconjunto de filas de la matriz de 50.368 entradas y dimensión 768, reduciéndola a 16.384 entradas, y exportar un `vocab_map.json` que permite remapear de forma determinista los identificadores antiguos a los nuevos.

No se documenta ningún proceso de entrenamiento, ajuste fino, RLHF ni DPO. Tampoco se especifica la composición del corpus utilizado para elegir los 16.384 tokens supervivientes. La model card indica que los artefactos se generan con los scripts `vocab_transplant/train.py` y `vocab_transplant/test.py`, pero no describe el criterio de selección de tokens ni si las filas restantes se conservan sin modificar.

## Capacidades

- Recorte de vocabulario: selecciona un subconjunto de filas de la matriz de embeddings de ModernBERT-base y genera `sliced_embeddings.pt`.
- Remapeo determinista de identificadores mediante `vocab_map.json`, del vocabulario original de 50.368 tokens a 16.384.
- Reutilización del backbone de `answerdotai/ModernBERT-base` para tareas de encoder (clasificación, retrieval, embeddings de frases) tras ajustar las capas dependientes del tamaño de vocabulario.
- Flujo reproducible mediante los scripts incluidos (`train.py`, `test.py`) y descarga con `hf download`.
- Generación de texto, razonamiento, matemáticas, visión, tool calling, agentes y capacidades multilingüísticas: no disponible en la informacion proporcionada; el repositorio no documenta esas capacidades.

## Casos de uso

- Reducción de huella en encoders de clasificación: sustituir la matriz de embeddings de 50.368 x 768 por una de 16.384 x 768 para disminuir el número de parámetros en la entrada y la salida de la red, útil cuando el dominio cuenta con un vocabulario acotado.
- Adaptación de ModernBERT a un dominio específico: aplicar el vocabulario recortado y el `vocab_map.json` para remapear identificadores en un pipeline de tokenización propio, y después ajustar la cabeza de clasificación sobre etiquetas del dominio.
- Búsqueda semántica y retrieval en dominios cerrados: reutilizar el encoder con el vocabulario reducido para indexar documentos donde los tokens generalistas son poco frecuentes, con menos consumo de memoria en la capa de embeddings.
- Despliegue en entornos con memoria limitada: el recorte de filas reduce el tamaño de los artefactos de embedding, lo que facilita cargar el modelo en instancias pequeñas tras reconstruir los pesos completos.
- Investigación en cirugía de modelos: usar el repositorio como referencia para experimentos de poda de vocabulario, comparando el rendimiento del modelo con 16.384 tokens frente al de 50.368.
- Integración en pipelines de formación de modelos: el mapa determinista de identificadores permite reproducir exactamente la tokenización en entrenamiento e inferencia, lo que simplifica la depuración de discrepancias de vocabulario.
- Experimentos de destilación o compresión: emplear la matriz recortada como base para inicializar un modelo más pequeño con un vocabulario adaptado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no publica el tamaño del modelo reconstruido; como referencia, el backbone ModernBERT-base con 16.384 tokens de vocabulario tiene una matriz de embeddings de 16.384 x 768, pero el total de parámetros no se detalla.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: el repositorio usa PyTorch y los scripts `train.py` y `test.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zenvex-hf/modernbert-vocab-transplant` | Artefactos de recorte de vocabulario sobre ModernBERT-base | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` | Modelo base original | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa que se puede establecer con los datos proporcionados es frente a `answerdotai/ModernBERT-base`, del que se diferencia por el tamaño de vocabulario: 16.384 tokens frente a 50.368, con dimensión de embedding de 768 en ambos casos y bajo la misma licencia Apache 2.0.

## Limitaciones y advertencias

- El repositorio no publica el modelo completo en formato estándar (safetensors o GGUF), sino artefactos de recorte (`sliced_embeddings.pt` y `vocab_map.json`); es necesario reconstruir los pesos antes de usarlo.
- No se documenta el criterio de selección de los 16.384 tokens: el rendimiento del modelo puede degradarse en dominios distintos del corpus usado para el recorte.
- Cualquier token del vocabulario original fuera del subconjunto seleccionado se pierde y no puede representarse sin remapeo previo.
- El repositorio no registra descargas ni likes, y no hay evidencia de validación por parte de terceros.
- No se especifican sesgos, tasas de alucinación ni limitaciones de idioma; al tratarse de un encoder, la generación de texto libre no es su caso de uso principal.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la compatibilidad con la licencia del modelo base y de los datos usados para el recorte, no documentados aquí.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/modernbert-vocab-transplant
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
