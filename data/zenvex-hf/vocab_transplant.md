# zenvex-hf/vocab_transplant

## Resumen

`zenvex-hf/vocab_transplant` es un conjunto de artefactos de cirugía de modelos (model surgery) publicado por zenvex-hf que recorta la matriz de embeddings de `answerdotai/ModernBERT-base` de un vocabulario de 50.368 tokens a un subconjunto específico de dominio de 16.384 tokens. El paquete incluye `sliced_embeddings.pt` y `vocab_map.json`, lo que permite un remapeo determinista de identificadores de token.

No es un modelo entrenado desde cero ni un checkpoint listo para inferencia en texto: es un material auxiliar para reducir la huella del vocabulario de un encoder BERT moderno y adaptarlo a un dominio concreto. Resulta relevante para equipos que despliegan ModernBERT en entornos con memoria limitada o que necesitan minimizar el coste de la capa de embeddings en modelos de clasificación y extracción de información.

El repositorio ocupa 0,1 GB y está etiquetado con `pytorch`, `vocab-pruning`, `model-surgery`, `embeddings` y `modernbert`, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Capa de embeddings derivada de ModernBERT (encoder transformer con atención lineal y RoPE en el modelo base); el artefacto en sí es un recorte de la matriz de embeddings |
| Parámetros totales | No disponible (el artefacto contiene embeddings recortados: 16.384 x 768, aproximadamente 12,6 M de parámetros) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en el repositorio; heredada de ModernBERT-base si se reinyecta en el modelo base |
| Tipos de cuantización | No disponible (los pesos se distribuyen en `sliced_embeddings.pt`, formato PyTorch) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), más `vocab_map.json` para el remapeo de IDs |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: realiza una operación de recorte sobre la matriz de embeddings del vocabulario de 50.368 tokens de `answerdotai/ModernBERT-base`, conservando un subconjunto de 16.384 filas de dimensión 768. El resultado se exporta como `sliced_embeddings.pt` junto con `vocab_map.json`, que documenta la correspondencia entre los IDs originales y los nuevos IDs para que la tokenización y la decodificación sean deterministas.

No se documenta en la model card información sobre datos de entrenamiento, número de tokens, proceso de selección del subconjunto de vocabulario (criterio de frecuencia, dominio o cobertura), ni si hubo ajuste posterior (fine-tuning, RLHF o DPO) tras el recorte. La única innovación técnica descrita es el propio flujo de vocab pruning y el remapeo determinista de IDs.

## Capacidades

- Recorte de la matriz de embeddings de ModernBERT de 50.368 a 16.384 tokens.
- Exportación de `sliced_embeddings.pt` con las filas seleccionadas.
- Exportación de `vocab_map.json` para remapear IDs de token de forma determinista.
- Integración con el flujo de trabajo de `answerdotai/ModernBERT-base` mediante los scripts `vocab_transplant/train.py` y `vocab_transplant/test.py`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: el artefacto es un componente de cirugía de modelos, no un modelo de propósito general.

## Casos de uso

- Reducción de memoria en despliegues de ModernBERT: recortar el vocabulario de 50.368 a 16.384 tokens reduce la matriz de embeddings de aproximadamente 38,7 M a 12,6 M de parámetros, lo que alivia la presión de VRAM en GPUs de gama media para tareas de clasificación.
- Adaptación a dominios con vocabulario cerrado: en entornos como informes clínicos, documentos legales o registros industriales, se puede conservar solo el subconjunto de tokens relevante para el dominio y descartar el resto del vocabulario multilingüe.
- Investigación en eficiencia de tokenizadores: el par `sliced_embeddings.pt` y `vocab_map.json` permite comparar el impacto de reducir el vocabulario en precisión y latencia sin reentrenar desde cero.
- Experimentos de destilación de vocabulario: usar el mapeo determinista para alinear un tokenizador reducido con los embeddings originales y medir la degradación en tareas downstream.
- Prototipado de modelos ligeros en CPU: al disminuir el tamaño de la capa de embeddings, el modelo base puede ejecutarse en entornos con menos memoria para pruebas de clasificación y extracción de entidades.
- Reproducibilidad de experimentos de model surgery: el `vocab_map.json` permite reconstruir exactamente qué tokens se conservaron, lo que facilita auditar y replicar resultados en publicaciones o pipelines internos.
- Integración en pipelines de compresión de modelos: combinar este recorte con cuantización posterior (por ejemplo, INT8) para reducir aún más la huella en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el artefacto de embeddings: aproximadamente 50 MB en FP32 (16.384 x 768 x 4 bytes), alrededor de 25 MB en FP16.
- VRAM estimada para el modelo ModernBERT-base completo tras el recorte: no disponible en la información proporcionada; el modelo base sin recortar ronda los 149 M de parámetros.
- GPU recomendadas: no disponibles; el artefacto de embeddings es lo bastante pequeño para ejecutarse en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: sí, el artefacto de embeddings ocupa decenas de MB; el modelo completo depende de la configuración de despliegue.
- Opciones de despliegue: los scripts proporcionados (`vocab_transplant/train.py` y `vocab_transplant/test.py`) usan PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zenvex-hf/vocab_transplant` | Embeddings recortados de 16.384 x 768 (aprox. 12,6 M) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` | Aproximadamente 149 M | 8.192 tokens (modelo base) | Benchmarks publicados por el autor del modelo base | Apache 2.0 | Hugging Face |
| `google-bert/bert-base-uncased` | Aproximadamente 110 M | 512 tokens | Benchmarks GLUE publicados | Apache 2.0 | Hugging Face |
| `microsoft/deberta-v3-base` | Aproximadamente 184 M | 512 tokens | Benchmarks GLUE y SuperGLUE publicados | MIT | Hugging Face |

La comparativa con modelos completos no es directa: `vocab_transplant` es un artefacto de cirugía de embeddings, no un modelo entrenado con benchmarks propios.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere reinyectar los embeddings recortados en la arquitectura de ModernBERT-base y ajustar el tokenizador para que use el nuevo vocabulario.
- No se documenta el criterio de selección del subconjunto de 16.384 tokens, por lo que se desconoce qué cobertura lingüística o de dominio se pierde.
- Los idiomas soportados no están disponibles; el recorte puede degradar el rendimiento en idiomas distintos del dominio objetivo.
- No hay benchmarks publicados que permitan estimar la pérdida de precisión tras el recorte.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (`answerdotai/ModernBERT-base`, también Apache 2.0) y de los datos usados para seleccionar el vocabulario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Riesgo de alucinación: no aplica directamente al artefacto, pero sí al modelo base si se usa para generación; ModernBERT está orientado a comprensión y clasificación, no a generación abierta.
- El tamaño del repo es de 0,1 GB; el contenido exacto de los artefactos más allá de `sliced_embeddings.pt` y `vocab_map.json` no está detallado.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/vocab_transplant
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
