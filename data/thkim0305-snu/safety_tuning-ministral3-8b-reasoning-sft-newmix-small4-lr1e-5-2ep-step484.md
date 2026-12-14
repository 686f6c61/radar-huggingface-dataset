# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step484

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step484 es un checkpoint intermedio de ajuste fino supervisado (SFT) publicado por thkim0305-SNU sobre el modelo base mistralai/Ministral-3-8B-Reasoning-2512. El ajuste se realizó con datos de seguridad y razonamiento ("newmix") y trayectorias generadas por un profesor Mistral-Small-4, con un ritmo de aprendizaje de 1e-5, secuencia máxima de 16.000 tokens y entrenamiento en 2 épocas con el framework slime sobre Megatron. Corresponde al paso 484 de 968 (iteración Megatron 483, época 1,00 de 2), por lo que se trata de un estado intermedio del mismo run que el checkpoint final ...-2ep-step968.

El modelo conserva la arquitectura Mistral3 (clase Mistral3ForConditionalGeneration en Hugging Face transformers), con 8.918.026.240 parámetros totales y una torre de visión sin modificar respecto al modelo base. Se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia es limitada y de carácter experimental: es un checkpoint de investigación con muy pocas descargas (7) y sin métricas publicadas, útil únicamente como referencia para estudios de SFT en seguridad y razonamiento o para reproducir el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (clase Mistral3ForConditionalGeneration en transformers) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.000 tokens durante el entrenamiento (secuencia máxima); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (consolidated.safetensors, model-base-extra.safetensors, EXPORT.json) |

## Arquitectura y entrenamiento

El modelo es un ajuste SFT del checkpoint mistralai/Ministral-3-8B-Reasoning-2512 (revisión f92c85ca). La arquitectura subyacente es Mistral3, con torre de visión y proyector que se mantienen sin cambios respecto al modelo base (los tensores de visión se almacenan aparte en model-base-extra.safetensors). El entrenamiento se llevó a cabo con el framework slime sobre Megatron, con una tasa de aprendizaje de 1e-5, secuencia máxima de 16.000 tokens, 2 épocas y un total de 968 pasos; el checkpoint publicado corresponde al paso 484 (época 1,00 de 2).

Los datos de entrenamiento consisten en el conjunto "newmix" de seguridad y razonamiento, con trayectorias generadas por un profesor Mistral-Small-4. El prompt de sistema de razonamiento del modelo base (SYSTEM_PROMPT.txt) se utilizó durante el entrenamiento. No se especifica en la información proporcionada el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO posteriores a este SFT. La evaluación se realizó sirviendo el modelo en formato Mistral nativo (consolidated.safetensors convertido desde esta exportación).

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades de razonamiento del modelo base Ministral-3-8B-Reasoning, con etiquetas think según la model card del modelo base.
- Ajuste orientado a seguridad: el SFT se realizó sobre datos de seguridad y razonamiento, por lo que se espera un comportamiento más alineado en dominios sensibles, aunque no se publican métricas que lo confirmen.
- Capacidad multimodal: la arquitectura Mistral3 incluye torre de visión y proyector (sin modificar respecto al base), por lo que el modelo es del tipo conditional generation con soporte de visión, aunque no se detallan las tareas visuales concretas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; el modelo base es de tipo reasoning.
- Capacidades multilingües: no disponibles (idiomas no especificados en el Hub).
- Capacidades especiales: formato de razonamiento con etiquetas think heredado del modelo base; no se mencionan audio ni otras modalidades.

## Casos de uso

- Investigación en alineación y seguridad: el checkpoint permite estudiar el efecto del SFT con datos de seguridad y razonamiento sobre un modelo base de 8B, comparando el paso 484 con el checkpoint final ...-2ep-step968 del mismo run.
- Reproducción de experimentos de entrenamiento: al documentarse el framework (slime/Megatron), la tasa de aprendizaje (1e-5), la secuencia máxima (16.000 tokens) y las épocas (2), sirve como referencia para replicar el pipeline de SFT.
- Evaluación de checkpoints intermedios: útil para analizar la evolución de la calidad y la alineación a lo largo del entrenamiento (época 1,00 de 2) y decidir si continuar o ajustar hiperparámetros.
- Generación de texto con razonamiento en entornos de investigación: el modelo puede emplearse en tareas de razonamiento de dominio general heredadas del base, siempre que se acepte su carácter experimental.
- Experimentos multimodales: al conservar la torre de visión del modelo base, puede utilizarse en pruebas de conditional generation con imágenes, aunque sin garantías de rendimiento tras el SFT.
- Base para ajustes posteriores: como punto de partida para SFT adicional o técnicas de preferencia (DPO/RLHF) en proyectos de seguridad, dado que la licencia Apache 2.0 lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por el tamaño de parámetros (8.918.026.240), en precisión completa (bf16/fp16) se requerirían aproximadamente 18 GB solo para pesos, más memoria para KV cache y activaciones; en cuantización de 8 bits rondaría los 9 GB y en 4 bits unos 5 GB. Estos cálculos son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de 24 GB (por ejemplo, RTX 4090) en cuantización de 8 o 4 bits, y en A100/H100 en precisión completa; no obstante, el autor no publica requisitos.
- Cabe en consumer GPU: previsiblemente sí en GPUs de 24 GB con cuantización, pero no confirmado en la información disponible.
- Opciones de despliegue: el autor indica evaluación servida en formato Mistral nativo (consolidated.safetensors); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step484 | 8.918.026.240 | 16.000 tokens de entrenamiento (contexto nativo no disponible) | apache-2.0 | Hugging Face (7 descargas) | Checkpoint SFT intermedio de investigación |
| mistralai/Ministral-3-8B-Reasoning-2512 (modelo base) | no disponible en la información proporcionada | no disponible | no disponible en la información proporcionada | Hugging Face | Modelo base del que deriva este checkpoint |
| ...-2ep-step968 (checkpoint final del mismo run) | no disponible en la información proporcionada | no disponible | apache-2.0 (según el run) | Hugging Face | Estado final del mismo entrenamiento (paso 968 de 968) |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 484 de 968 (época 1,00 de 2), por lo que no representa el estado final del entrenamiento; el autor lo etiqueta explícitamente como "Research checkpoint".
- Sin métricas publicadas: no hay resultados de benchmarks ni evaluaciones de seguridad que respalden el efecto del SFT.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo base de 8B, es previsible que herede los sesgos del base, pero no se documentan.
- Riesgo de alucinación: no cuantificado; los modelos de razonamiento de este tamaño pueden generar cadenas de razonamiento plausibles pero incorrectas.
- Limitaciones de contexto e idioma: el entrenamiento usó secuencias de hasta 16.000 tokens; los idiomas soportados no están especificados en el Hub.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (trayectorias de un profesor Mistral-Small-4) pueden tener condiciones adicionales que no se detallan.
- Caveat para producción: con 7 descargas, 0 likes y sin pipeline declarado, no es un modelo validado para despliegue en producción; su uso recomendado es experimental.
- Dependencia del prompt de sistema: el entrenamiento utilizó el prompt de sistema de razonamiento del modelo base (SYSTEM_PROMPT.txt), por lo que el comportamiento puede degradarse si no se emplea un prompt equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step484
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
