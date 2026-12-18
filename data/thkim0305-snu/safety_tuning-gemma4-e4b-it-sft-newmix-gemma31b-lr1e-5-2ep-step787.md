# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step787

## Resumen

Checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo base `google/gemma-4-E4B-it`, desarrollado por el usuario `thkim0305-SNU`. Se trata de un experimento de investigación en el que se ha afinado el modelo con un conjunto de datos de razonamiento y seguridad ("newmix safety-reasoning") compuesto por 61.863 ejemplos, cuyas trayectorias fueron generadas por el modelo maestro `Gemma-4-31B-it`. El entrenamiento se realizó con el framework `slime` sobre Megatron, con una tasa de aprendizaje de 1e-5 durante 2 épocas; este checkpoint corresponde al paso 787 de 968 (iteración Megatron 786, época 1,63).

El modelo tiene 7.996.156.490 parámetros (aproximadamente 8.000 millones) y un tamaño de repositorio de 16,0 GB. Su relevancia radica en ser un ejemplo de destilación de trayectorias de razonamiento desde un modelo maestro de mayor tamaño (31B) hacia un modelo más pequeño (E4B), orientado a mejorar el comportamiento de seguridad y el razonamiento en un modelo compacto.

Es un checkpoint de carácter investigador, no un modelo final de producción; el autor indica que el checkpoint final de la misma ejecución es `...-2ep-step968`. Los tensores correspondientes a torres de visión y audio, así como las claves/valores de las capas con KV compartido, se mantienen sin cambios respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles no disponibles) |
| Parametros totales | 7.996.156.490 (≈8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors; cuantizaciones GGUF/otras no indicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors (Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (revisión `4ecc2ba6`), un transformer de la familia Gemma 4 con aproximadamente 8.000 millones de parámetros. El ajuste se realizó mediante SFT (supervisión de trayectorias) con el framework `slime` sobre Megatron, entrenando los embeddings posicionales aprendidos (PLE, *positional learned embeddings*) según indica la model card. La tasa de aprendizaje fue de 1e-5, con 2 épocas planificadas y un total de 968 pasos; este checkpoint corresponde al paso 787 (iteración Megatron 786, época 1,63).

Los datos de entrenamiento consisten en 61.863 ejemplos del conjunto "newmix safety-reasoning", con trayectorias generadas por el modelo maestro `Gemma-4-31B-it`. Se trata, por tanto, de un proceso de destilación de razonamiento desde un modelo de 31B hacia uno de ~8B. La model card menciona etiquetas *think* como parte del formato de razonamiento, pero no se proporcionan detalles sobre el proceso de generación de esas trayectorias ni sobre posibles etapas de RLHF o DPO posteriores. Los tensores no producidos durante el entrenamiento (torres de visión y audio, y claves/valores de las capas con KV compartido) se conservan tal cual del modelo base, con la forma y el tipo originales.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Gemma 4 E4B-it y reforzadas con trayectorias de razonamiento del maestro de 31B.
- Capacidades de seguridad y moderación, objetivo principal del ajuste ("safety-reasoning").
- Razonamiento de múltiples pasos mediante etiquetas *think* (formato de razonamiento).
- Capacidades multimodales potenciales (visión y audio) heredadas del modelo base, ya que las torres correspondientes se conservan sin cambios; no obstante, no se detalla su funcionamiento tras el SFT.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).

## Casos de uso

- Investigación en alineación y seguridad: el checkpoint permite evaluar cómo la destilación de trayectorias de un maestro de 31B afecta al comportamiento de seguridad de un modelo de ~8B, comparando el paso 787 con el checkpoint final (paso 968).
- Evaluación de razonamiento en modelos compactos: sirve para estudiar la transferencia de capacidades de razonamiento (etiquetas *think*) desde un modelo grande a uno pequeño en un dominio de seguridad.
- Moderación y filtrado de contenido: el ajuste sobre datos "safety-reasoning" lo hace adecuado para experimentos de clasificación y respuesta segura ante entradas sensibles, aunque requiere validación previa.
- Destilación de datos sintéticos: puede emplearse como referencia para generar trayectorias de razonamiento etiquetadas en pipelines de investigación sobre datasets de seguridad.
- Estudio de checkpoints intermedios: al ser un punto intermedio (época 1,63 de 2), permite analizar la evolución del rendimiento y del comportamiento durante el entrenamiento.
- Base para experimentos de ajuste posterior: al conservar los tensores multimodales del modelo base, puede servir como punto de partida para experimentos adicionales de SFT o RLHF en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~8.000 millones de parámetros, en precisión completa (fp32) requeriría aproximadamente 32 GB; en bf16/fp16, unos 16 GB; en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones orientativas, no proporcionadas por el autor).
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB en bf16) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 16-24 GB en bf16 o en GPUs con 8-12 GB mediante cuantización; no confirmado por el autor.
- Opciones de despliegue: formato Hugging Face transformers (indicado en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix (este) | ≈8B | no disponible | sin benchmarks publicados | Gemma | Hugging Face (checkpoint de investigación) |
| google/gemma-4-E4B-it (base) | ≈8B | no disponible | no disponible en la información | Gemma | Hugging Face |
| Gemma-4-31B-it (maestro) | 31B | no disponible | no disponible en la información | Gemma | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada; la comparativa se limita a los tres modelos mencionados en la model card.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (paso 787 de 968, época 1,63 de 2), no el modelo final; el autor remite al checkpoint `...-2ep-step968` como versión final de la misma ejecución.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento ni de su mejora frente al modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a los modelos de lenguaje y no se han aportado métricas de fiabilidad.
- Sesgos conocidos: no documentados; los sesgos del modelo base Gemma 4 E4B-it no se detallan en la información proporcionada.
- Idiomas soportados: no especificados; no se garantiza cobertura multilingüe.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que incluye condiciones y restricciones de uso; debe revisarse antes de cualquier despliegue en producción.
- Las torres de visión y audio y las claves/valores de las capas con KV compartido no fueron entrenadas en este SFT y se conservan del modelo base, por lo que su comportamiento multimodal no está validado tras el ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step787
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
