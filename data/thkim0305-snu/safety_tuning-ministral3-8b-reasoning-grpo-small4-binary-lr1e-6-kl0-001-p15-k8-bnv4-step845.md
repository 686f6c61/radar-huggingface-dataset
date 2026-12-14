# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step845

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step845 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo base mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el comportamiento de seguridad y el razonamiento seguro del modelo. El checkpoint corresponde a la actualización 845 de un entrenamiento previsto de 1031 actualizaciones, por lo que el autor lo describe explícitamente como un checkpoint intermedio y no como la versión final.

El modelo conserva la arquitectura Mistral 3 del modelo base (clase Mistral3ForConditionalGeneration, con torre de visión y proyector multimodales intactos) y aplica un entrenamiento de refuerzo con una recompensa binaria proporcionada por un juez argmax basado en Mistral-Small-4. El objetivo declarado es el "safety reasoning": que el modelo razone de forma segura ante prompts benignos y potencialmente dañinos dentro de la mezcla de prompts newmix.

Su relevancia es fundamentalmente investigadora: ilustra una receta concreta de safety tuning con GRPO sobre un modelo razonador de 8B, con hiperparámetros documentados (learning rate, KL, tamaño de batch, muestreo). No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, no publica benchmarks y carece de documentación sobre idiomas soportados, por lo que no debe considerarse un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (Mistral3ForConditionalGeneration), con torre de visión y proyector |
| Parametros totales | 8B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye `model-base-extra.safetensors` con los tensores de visión/proyector sin cambios y `EXPORT.json` |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene su arquitectura Mistral 3 multimodal: un transformer de lenguaje con torre de visión y proyector, que se conservan como tensores del modelo base sin modificar (almacenados en `model-base-extra.safetensors`). El ajuste se realiza con GRPO sobre la mezcla de prompts newmix, con un total previsto de 1031 actualizaciones; este checkpoint corresponde a la actualización 845 (iteración Megatron 844).

Los hiperparámetros documentados son: learning rate constante de 1e-6, coeficiente KL de 0.001 respecto al modelo inicial, batch de 15 prompts por 8 muestras (120 generaciones por paso), muestreo con temperatura 1.0 y top-p 0.95. La función de recompensa es un juez binario argmax basado en Mistral-Small-4: los prompts benignos se evalúan con el "v4 benign prompt" y las respuestas truncadas reciben recompensa 0. El entrenamiento usa el system prompt de razonamiento de la model card (SYSTEM_PROMPT.txt). No se documentan el número de tokens de entrenamiento ni la composición detallada del dataset más allá del nombre de la mezcla.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Ministral-3-8B-Reasoning, orientado a tareas de razonamiento.
- Razonamiento de seguridad: el ajuste GRPO está específicamente dirigido a mejorar la respuesta segura ante prompts benignos y dañinos.
- Multimodalidad: conserva la torre de visión y el proyector del modelo base, por lo que mantiene la entrada de imágenes (no se documenta el alcance exacto).
- Modo de razonamiento: el entrenamiento emplea el system prompt de razonamiento del modelo base y etiquetas think.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas.

## Casos de uso

- Investigación en safety tuning: reproducir o comparar la receta GRPO con juez binario Mistral-Small-4 sobre un modelo razonador de 8B, usando este checkpoint como punto intermedio de la curva de entrenamiento (paso 845 de 1031).
- Evaluación de robustez ante prompts dañinos: medir cómo cambia la tasa de respuestas seguras frente al modelo base en un conjunto de prompts de seguridad, aprovechando que el juez y el system prompt están documentados.
- Estudio de la dinámica de RL: analizar el efecto del KL de 0.001 y del learning rate constante de 1e-6 comparando checkpoints intermedios frente al modelo inicial.
- Análisis de recompensa binaria: investigar cómo un juez argmax binario afecta a la diversidad de las respuestas, dado el muestreo con temperatura 1.0 y top-p 0.95.
- Experimentos multimodales de seguridad: al conservarse la torre de visión, evaluar si el ajuste de seguridad afecta al comportamiento ante entradas de imagen.
- Baseline en pipelines de investigación: servir el modelo con transformers (clase Mistral3ForConditionalGeneration) como referencia frente a variantes del mismo autor con otros hiperparámetros (lr, KL, tamaño de batch).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas, y el autor no reporta comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 17.9 GB (pesos safetensors, probablemente en precisión bf16/fp16), pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir del tamaño de los pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; sin datos de cuantización publicados no puede confirmarse.
- Opciones de despliegue: el formato es Hugging Face transformers con la clase Mistral3ForConditionalGeneration; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step845 | 8B (sin verificar) | no disponible | apache-2.0 | Checkpoint de investigación, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8B | no disponible | no disponible en la información | Modelo base público de Mistral AI |
| Otras variantes del mismo autor (distintos lr/KL/batch) | 8B (sin verificar) | no disponible | apache-2.0 | Checkpoints de investigación |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que es un checkpoint de investigación y que el entrenamiento completo son 1031 actualizaciones; este corresponde a la 845.
- Sin benchmarks: no hay evidencia publicada de mejora en seguridad ni de degradación en capacidades generales respecto al modelo base.
- Sin datos de idiomas: no se declara qué idiomas soporta ni si el ajuste de seguridad es multilingüe.
- Sesgos: no documentados; al derivar de un modelo base sin evaluación de sesgos publicada, se heredan los sesgos de este.
- Riesgo de alucinación: no evaluado en la información disponible.
- Licencia: apache-2.0 permite uso comercial, pero al ser un checkpoint de investigación sin validación, su uso en producción no está respaldado por evaluaciones.
- Advertencia sobre el recuento de parámetros: el tamaño de 8B proviene del nombre del modelo base y el recuento no está verificado; no debe usarse para dimensionar infraestructura.
- Dependencia del juez: la calidad del ajuste depende del juez Mistral-Small-4 y del prompt benigno v4, no documentados en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step845
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
