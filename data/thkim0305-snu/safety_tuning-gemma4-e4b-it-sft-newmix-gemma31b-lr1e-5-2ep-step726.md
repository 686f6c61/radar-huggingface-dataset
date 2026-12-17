# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step726

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step726 es un checkpoint intermedio de ajuste supervisado (SFT) del modelo google/gemma-4-E4B-it, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado sobre un conjunto de datos de seguridad y razonamiento ("newmix") con trayectorias generadas por el profesor Gemma-4-31B-it, compuesto por 61.863 ejemplos, durante 2 épocas con una tasa de aprendizaje de 1e-5.

Se trata de un checkpoint de investigación correspondiente al paso 726 de 968 (iteración Megatron 725, época 1,50 de 2), no al checkpoint final. El entrenamiento se realizó con slime Megatron y ajustó específicamente los parámetros PLE (Per-Layer Embeddings). El objetivo es el ajuste de seguridad y razonamiento sobre el modelo base, manteniendo el resto de tensores del modelo original sin cambios.

Con aproximadamente 8.000 millones de parámetros totales y un tamaño de repositorio de 16 GB, este checkpoint está pensado para investigación en alineación de seguridad y no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4, según tags del Hub) |
| Parámetros totales | 7.996.156.490 (~8B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y aplica un ajuste supervisado (SFT) sobre datos de seguridad y razonamiento. El entrenamiento se realizó con el framework slime Megatron, ajustando los parámetros PLE (Per-Layer Embeddings) del modelo base. Según la model card, los tensores que el entrenamiento no produjo (torres de visión y audio, claves/valores de las capas con KV compartido) permanecen como los tensores originales del modelo base, con la misma forma y tipo de dato, exportados mediante gemma4_export_hf.py.

El conjunto de datos de entrenamiento ("newmix") contiene 61.863 ejemplos de seguridad y razonamiento con trayectorias generadas por el modelo profesor Gemma-4-31B-it. Se entrenó durante 2 épocas con una tasa de aprendizaje de 1e-5. Este checkpoint corresponde al paso 726 de 968 (iteración Megatron 725, época 1,50 de 2), y pertenece a la misma ejecución que el checkpoint final "...-2ep-step968". No se proporcionan detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base google/gemma-4-E4B-it.
- Ajuste específico en seguridad (safety tuning) y razonamiento (reasoning), según los tags del Hub.
- Capacidades multimodales heredadas del modelo base (torres de visión y audio presentes como tensores sin modificar), aunque el entrenamiento SFT no las ajustó.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (thinking) y etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite estudiar cómo evoluciona el comportamiento de seguridad a lo largo del entrenamiento SFT (paso 726 de 968), comparándolo con el checkpoint final y con el modelo base.
- Evaluación de destilación de profesor a alumno: al haberse entrenado con trayectorias de Gemma-4-31B-it, sirve para analizar la eficacia de la destilación de razonamiento y seguridad hacia un modelo de ~8B.
- Análisis de ajuste selectivo de parámetros PLE: al entrenarse solo los parámetros PLE, es un caso de estudio para investigar el impacto de este tipo de ajuste parcial en el rendimiento de seguridad.
- Experimentos de ablación sobre checkpoints intermedios: permite comparar el estado del modelo en la época 1,50 frente a la época 2 completa para estudiar dinámicas de entrenamiento.
- Reproducción de experimentos: al documentarse el framework (slime Megatron), la tasa de aprendizaje y el número de ejemplos, facilita la replicación de la configuración de entrenamiento.
- Base para experimentos posteriores de SFT o DPO: el checkpoint puede servir como punto de partida para continuar el ajuste en tareas de seguridad o razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~8B parámetros, en precisión completa (fp16/bf16) se estiman aproximadamente 16 GB de VRAM, y en cuantización de 8 bits unos 8-9 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el formato es Hugging Face transformers (safetensors); no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step726 | ~8B | no disponible | gemma | Hugging Face |
| google/gemma-4-E4B-it (modelo base) | ~8B | no disponible | gemma | Hugging Face |
| Checkpoint final "...-2ep-step968" (misma ejecución) | ~8B | no disponible | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 726 de 968, época 1,50 de 2), no el checkpoint final; su comportamiento puede diferir del modelo completamente entrenado.
- El entrenamiento solo ajustó los parámetros PLE; el resto de tensores (incluidas las torres de visión y audio y las claves/valores de las capas con KV compartido) son los del modelo base sin modificar, por lo que las capacidades multimodales no se han ajustado.
- La licencia "gemma" impone restricciones de uso comercial según los términos de la licencia de Gemma; es necesario revisar dichos términos antes de cualquier uso en producción.
- No se proporcionan datos sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora en seguridad o razonamiento frente al modelo base.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.
- No se especifica el pipeline de inferencia ni el formato de prompt esperado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step726
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card; no se proporciona URL directa en la información disponible)
