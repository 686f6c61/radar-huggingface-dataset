# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step390

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step390 es un checkpoint intermedio de un proceso de ajuste fino por refuerzo (GRPO) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el comportamiento de seguridad del modelo base. Lo publica el usuario thkim0305-SNU en Hugging Face y forma parte de una campaña de entrenamiento de 1031 actualizaciones, de las cuales este checkpoint representa la actualización 390 (iteración 389 de Megatron). No se trata de un modelo final: el propio autor lo etiqueta como checkpoint de investigación e intermedio salvo que se use el paso 1031.

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer denso de aproximadamente 8.900 millones de parámetros, y conserva intactos los tensores del torre de visión y del proyector del modelo base, por lo que mantiene la interfaz multimodal Mistral3ForConditionalGeneration. El entrenamiento se realizó sobre una mezcla de prompts denominada "newmix", con una recompensa binaria proporcionada por un juez Mistral-Small-4 en modo argmax, learning rate constante de 1e-6, penalización KL de 0,001 respecto al modelo inicial y un batch de 15 prompts por 8 muestras.

Su relevancia es fundamentalmente metodológica: documenta con detalle una receta de safety tuning con GRPO sobre un modelo de razonamiento, incluyendo el uso de un juez externo como función de recompensa y la preservación de las capacidades multimodales del base. Para producción no es un artefacto recomendable, dado que es un checkpoint intermedio de una investigación y no se han publicado evaluaciones de rendimiento ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Mistral3ForConditionalGeneration), con torre de visión y proyector del modelo base |
| Parametros totales | 8.918.026.240 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal + `model-base-extra.safetensors` con torre de visión y proyector) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ministral-3-8B-Reasoning-2512: un transformer denso de unos 8.900 millones de parámetros con capacidad multimodal (visión y texto) a través de una torre de visión y un proyector que se mantienen sin cambios respecto al modelo base. El checkpoint se exporta en formato Hugging Face transformers bajo la clase Mistral3ForConditionalGeneration, y el repositorio incluye un archivo `EXPORT.json` que registra los detalles de la exportación.

El ajuste se realizó con GRPO (Group Relative Policy Optimization) sobre una mezcla de prompts llamada "newmix", con las siguientes hiperparámetros: learning rate constante de 1e-6, coeficiente KL de 0,001 frente al modelo inicial, batch de 15 prompts con 8 muestras por prompt, temperatura de muestreo 1,0 y top-p 0,95. La función de recompensa es un juez binario basado en Mistral-Small-4 en modo argmax; los prompts benignos se evalúan con el prompt benigno v4, y las respuestas truncadas reciben recompensa 0. El entrenamiento usó el system prompt de razonamiento del modelo base (documentado en `SYSTEM_PROMPT.txt`) y se ejecutó sobre infraestructura Megatron. Este checkpoint corresponde a la actualización 390 de un total de 1031.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Ministral-3-8B-Reasoning-2512, con modo de razonamiento explícito (etiquetas think).
- Procesamiento multimodal de imagen y texto, ya que la torre de visión y el proyector se conservan del modelo base.
- Comportamiento de seguridad reforzado mediante GRPO: el entrenamiento optimiza respuestas seguras ante prompts potencialmente dañinos según el juez binario.
- Generación de código y matemáticas: capacidad heredada del base, aunque no se documenta su magnitud tras el ajuste.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.

## Casos de uso

- Investigación en safety alignment: el checkpoint sirve como punto de comparación intermedio para estudiar la evolución del comportamiento seguro a lo largo de las 1031 actualizaciones de GRPO, comparando el paso 390 con el base y con el paso final.
- Estudio de funciones de recompensa con jueces LLM: permite analizar cómo un juez binario Mistral-Small-4 en modo argmax moldea la política del modelo, incluyendo el efecto de penalizar respuestas truncadas con recompensa 0.
- Reproducción de recetas GRPO: los hiperparámetros documentados (lr 1e-6, KL 0,001, batch 15x8, temperatura 1,0, top-p 0,95) permiten replicar el experimento sobre el mismo modelo base.
- Evaluación de la preservación de capacidades multimodales tras RL: al mantener intactos los tensores de visión y proyector, se puede medir si el ajuste de seguridad degrada o no el rendimiento en tareas de imagen.
- Análisis de trade-off seguridad-utilidad: útil para cuantificar si el refuerzo de seguridad reduce la calidad en tareas benignas, usando el prompt benigno v4 como referencia.
- Docencia y formación: como ejemplo didáctico de pipeline completo de safety tuning con GRPO, exportación a transformers y gestión de checkpoints intermedios en Megatron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 17,9 GB en safetensors.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB para pesos; en 4 bits, en torno a 5-6 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas para fp16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, ajustado pero viable para contexto moderado).
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en fp16 con contexto limitado; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers (formato nativo Mistral3ForConditionalGeneration); vLLM y TGI si soportan la arquitectura Mistral3; llama.cpp/Ollama solo si se generan pesos GGUF, no incluidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Ministral3-8B-Reasoning-GRPO, step 390) | 8,9 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8,9 B | no disponible | Apache 2.0 (según modelo base) | Hugging Face, modelo oficial | Modelo base sin ajuste de seguridad GRPO |
| Mistral-Small-4 | no disponible | no disponible | no disponible | Usado como juez en este entrenamiento | Empleado como evaluador binario, no como modelo comparable directo |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que es un checkpoint de investigación y que debe considerarse intermedio salvo que se use el paso 1031; no es un modelo final validado.
- Ausencia de evaluaciones: no se publican benchmarks de seguridad, utilidad ni capacidades, por lo que no hay evidencia cuantitativa de mejora o regresión.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documenta mitigación específica.
- Sesgos: no documentados; el ajuste con un juez binario puede introducir sesgos del propio juez (Mistral-Small-4) en la política aprendida.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe.
- Contexto: no se documenta la longitud de contexto efectiva de este checkpoint.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin validación, su uso en producción conlleva riesgo no cuantificado.
- Respuestas truncadas: durante el entrenamiento recibían recompensa 0, lo que puede haber sesgado el modelo hacia respuestas más cortas o truncadas de forma atípica.
- Repositorio prácticamente sin uso: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que valide su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step390
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
