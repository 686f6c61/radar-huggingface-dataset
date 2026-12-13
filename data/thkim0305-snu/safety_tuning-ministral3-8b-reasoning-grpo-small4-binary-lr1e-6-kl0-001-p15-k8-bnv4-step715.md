# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step715

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step715 es un checkpoint de investigación derivado de mistralai/Ministral-3-8B-Reasoning-2512, publicado por el usuario thkim0305-SNU. El modelo aplica un ajuste fino con GRPO (Group Relative Policy Optimization) orientado a seguridad y razonamiento sobre una mezcla de prompts denominada "newmix", usando como juez de recompensa un modelo Mistral-Small-4 en modo argmax binario. Es, por tanto, un artefacto intermedio de un proceso de entrenamiento más amplio: el autor indica que el total previsto son 1031 actualizaciones y este checkpoint corresponde a la actualización 715 (iteración Megatron 714).

La relevancia del modelo es fundamentalmente metodológica: documenta un pipeline de alineación de seguridad sobre un modelo de razonamiento de 8.900 millones de parámetros, con hiperparámetros explícitos (learning rate constante de 1e-6, coeficiente KL de 0.001 respecto al modelo inicial, lote de 15 prompts por 8 muestras, temperatura 1.0 y top-p 0.95). No está pensado como modelo de producción, sino como evidencia reproducible de una técnica de safety tuning aplicada a un modelo con modo de razonamiento.

El modelo conserva la arquitectura multimodal Mistral 3 del modelo base, incluyendo el torre de visión y el proyector sin modificar, que se distribuyen en el fichero `model-base-extra.safetensors`. La licencia declarada es Apache 2.0, heredada del modelo base. El repositorio ocupa 17.9 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (Mistral3ForConditionalGeneration), con torre de visión y proyector |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); vision tower y proyector en `model-base-extra.safetensors` |
| Modelo base | mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) |
| Metodo de ajuste | GRPO con juez binario Mistral-Small-4 (argmax) |
| Checkpoint | Actualizacion 715 de 1031 previstas (iteracion Megatron 714) |
| Hiperparametros | LR 1e-6 constante, KL 0.001, lote 15x8, temperatura 1.0, top-p 0.95 |
| Tamano del repositorio | 17.9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Ministral-3-8B-Reasoning-2512, un transformer multimodal de la familia Mistral 3 que integra una torre de visión y un proyector para entrada de imágenes junto con el decodificador de lenguaje. El ajuste GRPO no modifica la arquitectura: los tensores de visión y proyector se conservan intactos y se distribuyen aparte en `model-base-extra.safetensors`, mientras que el resto de pesos reflejan las actualizaciones del entrenamiento por refuerzo.

El entrenamiento se realizó con GRPO sobre la mezcla de prompts "newmix", usando un juez binario basado en Mistral-Small-4 en modo argmax: las respuestas benignas se evalúan con un prompt específico (v4 benign prompt) y las respuestas truncadas reciben recompensa cero. Se aplicó una penalización KL de 0.001 respecto al modelo inicial para limitar la deriva, con learning rate constante de 1e-6 y muestreo a temperatura 1.0 con top-p 0.95. El autor especifica que se usa el system prompt de razonamiento de la model card original (`SYSTEM_PROMPT.txt`). El checkpoint publicado corresponde a la actualización 715 de un total previsto de 1031 y se etiqueta explícitamente como intermedio y de investigación.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking, heredado de Ministral-3-8B-Reasoning-2512.
- Procesamiento de imágenes mediante la torre de visión y el proyector del modelo base, conservados sin cambios.
- Razonamiento orientado a seguridad: el ajuste GRPO busca que el modelo responda de forma segura ante prompts sensibles, evaluado por un juez binario externo.
- Generación de código y matemáticas: capacidades propias del modelo base de razonamiento, no verificadas específicamente en este checkpoint.
- Tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes y multi-step reasoning: no disponible de forma específica; el modo thinking del base es el punto de partida.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint sirve para estudiar la evolución de las respuestas seguras a lo largo de las actualizaciones GRPO, comparando el paso 715 con el modelo inicial y con el checkpoint final (paso 1031).
- Reproducción de pipelines GRPO: los hiperparámetros documentados (LR, KL, tamaño de lote, muestreo, esquema de recompensa) permiten replicar el experimento sobre el mismo modelo base.
- Evaluación de jueces binarios como reward model: útil para analizar cómo un juez basado en Mistral-Small-4 en modo argmax moldea el comportamiento del modelo entrenado, incluyendo el tratamiento de respuestas truncadas con recompensa cero.
- Estudio de la tensión entre razonamiento y seguridad: al partir de un modelo con modo thinking, permite investigar si el ajuste de seguridad degrada la calidad del razonamiento o viceversa, mediante evaluaciones comparativas.
- Análisis de deriva respecto al modelo base: la penalización KL de 0.001 facilita medir cuánto se aleja el checkpoint del inicial en distribuciones de salida y en benchmarks de razonamiento.
- Base para experimentos de continuación del entrenamiento: el checkpoint puede reanudarse para completar las 1031 actualizaciones previstas, aunque requiere el mismo stack (Megatron, juez externo, system prompt específico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto corto.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs consumer de 12-16 GB con contexto limitado.
- Cuantización a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de 8 GB, aunque la torre de visión añade consumo adicional.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para inferencia en precisión completa con lotes; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Despliegue: transformers con `Mistral3ForConditionalGeneration` es el formato nativo; vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura multimodal concreta en la información proporcionada.
- Latencia y throughput: no disponibles; al ser un modelo de razonamiento con modo thinking, la latencia por respuesta es mayor que la de un modelo instructivo equivalente por la generación de tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8.918 M | no disponible | Safety tuning GRPO sobre base de razonamiento | Apache 2.0 | Hugging Face, checkpoint intermedio |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8.900 M | no disponible | Modelo base de razonamiento multimodal | Apache 2.0 | Hugging Face |
| Mistral-Small-4 | no disponible | no disponible | Juez de recompensa en este pipeline | no disponible | no disponible |

La comparación con alternativas de la misma categoría (modelos de razonamiento de ~8-9B con ajuste de seguridad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor lo etiqueta explícitamente como research checkpoint e intermedio (paso 715 de 1031), por lo que no representa el resultado final del entrenamiento.
- Riesgo de alucinación: inherente a los modelos de razonamiento; el ajuste GRPO con juez binario no elimina la generación de contenido factualmente incorrecto.
- Sesgos: no documentados en la información proporcionada; el juez de recompensa (Mistral-Small-4) puede introducir sesgos propios en el comportamiento aprendido.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingüe no está verificado.
- Contexto: la longitud de contexto no se especifica en la información disponible.
- Respuestas truncadas: el pipeline asigna recompensa cero a respuestas truncadas, lo que puede haber incentivado respuestas más cortas de lo deseable en el checkpoint.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un artefacto de investigación sin evaluaciones publicadas, no se recomienda su despliegue en producción sin una evaluación de seguridad propia.
- Dependencia del system prompt: el entrenamiento usó un system prompt de razonamiento específico (`SYSTEM_PROMPT.txt`); usarlo con otro system prompt puede alterar el comportamiento esperado.
- Repositorio sin adopción: cero descargas y cero likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step715
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Ficheros auxiliares del repositorio: `model-base-extra.safetensors` (torre de visión y proyector) y `EXPORT.json` (registro de exportación)
