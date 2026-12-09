# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step30

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step30 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino del modelo mistralai/Ministral-3-8B-Reasoning-2512, entrenado con GRPO (Group Relative Policy Optimization) para reforzar el razonamiento orientado a seguridad. El checkpoint corresponde a la actualización número 30 de un total previsto de 1031, por lo que es un estado intermedio del entrenamiento y no un modelo final.

El modelo hereda la arquitectura Mistral 3 multimodal del modelo base (clase Mistral3ForConditionalGeneration en transformers), con 8.918.026.240 parámetros totales y un repositorio de 17,9 GB en safetensors. La torre de visión y el proyector permanecen sin cambios respecto al modelo base, según indica la model card, y el ajuste se aplica exclusivamente sobre el comportamiento de razonamiento y seguridad.

La relevancia de esta ficha es limitada en términos prácticos: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados, sin idiomas declarados y sin pipeline definido. Resulta útil como referencia metodológica para quienes estudien técnicas de safety tuning con GRPO y jueces binarios, pero no está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (clase Mistral3ForConditionalGeneration); torre de visión y proyector sin cambios respecto al base |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye model-base-extra.safetensors para visión y proyector |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y conserva su arquitectura multimodal: un núcleo transformer de lenguaje junto con una torre de visión y un proyector que, según la model card, permanecen como tensores base sin modificar. El ajuste se realiza mediante GRPO con un juez binario basado en Mistral-Small-4 en modo argmax, que asigna recompensa a las respuestas generadas; las respuestas truncadas reciben recompensa 0. El entrenamiento usa un lote de 15 prompts con 8 muestras por prompt, temperatura 1.0 y top-p 0.95, con un learning rate constante de 1e-6 y una penalización KL de 0.001 respecto al modelo inicial.

El checkpoint publicado corresponde a la actualización 30 de un total de 1031 (iteración 29 de Megatron), por lo que representa un estado intermedio del proceso. El prompt de sistema empleado es el "thinking system prompt" del modelo base, recogido en SYSTEM_PROMPT.txt, y el proceso de exportación queda registrado en EXPORT.json. No se detalla la composición del dataset "newmix" ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) heredado del modelo base.
- Razonamiento orientado a seguridad: el ajuste GRPO busca mejorar la calidad de las respuestas en escenarios sensibles mediante un juez binario.
- Capacidades multimodales heredadas del modelo base (torre de visión intacta), aunque no se documenta su comportamiento tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidad especial de seguridad alineada: sí, es el objetivo declarado del entrenamiento.

## Casos de uso

- Investigación en safety tuning: el checkpoint sirve para estudiar la evolución de las respuestas de seguridad a lo largo de las actualizaciones GRPO, comparando el estado 30 con el base y con el estado final (1031).
- Reproducción de experimentos con GRPO: permite replicar la configuración (lr 1e-6, KL 0.001, lote 15x8, juez binario Mistral-Small-4) y analizar su efecto sobre el razonamiento.
- Evaluación de jueces binarios como recompensa: útil para medir cómo un juez argmax de Mistral-Small-4 moldea el comportamiento del modelo ajustado.
- Análisis de truncamiento: dado que las respuestas truncadas reciben recompensa 0, el checkpoint permite estudiar la relación entre longitud de respuesta y recompensa.
- Estudio de la preservación de capacidades multimodales: al mantener la torre de visión sin cambios, se puede evaluar si el ajuste de lenguaje degrada o no las capacidades visuales.
- Docencia y formación: ejemplo didáctico de un pipeline de RLHF/GRPO con checkpoint intermedio y metadatos de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8.918 millones de parámetros, en fp16 se requieren aproximadamente 17-18 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible; por tamaño, encajaría en A100 40/80 GB, H100 o RTX 4090 (24 GB) en fp16 con margen ajustado.
- ¿Cabe en consumer GPU? Probablemente en RTX 4090 (24 GB) en fp16, y en GPUs de 16 GB solo con cuantización, aunque no se documentan formatos GGUF ni cuantizaciones oficiales.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration) es el único formato documentado; vLLM, llama.cpp, Ollama o TGI no están confirmados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step30 | 8,918 M | no disponible | sin benchmarks publicados | apache-2.0 | checkpoint de investigación, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | ~8,9 B | no disponible | no disponible en esta ficha | apache-2.0 | modelo base público |
| Ministral-3-8B (versión estándar) | ~8 B | no disponible | no disponible en esta ficha | apache-2.0 | público |

La comparativa se limita al modelo base y a la variante estándar de la familia Ministral-3; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 30 de 1031 actualizaciones, por lo que el ajuste de seguridad está incompleto y el comportamiento puede ser inestable.
- Sin benchmarks ni métricas de seguridad publicadas: no hay evidencia cuantitativa de mejora respecto al modelo base.
- Sin idiomas declarados: se desconoce el soporte multilingüe real tras el ajuste.
- Riesgo de alucinación: inherente a los modelos de razonamiento; no se documenta mitigación específica.
- Sesgos: no se documentan análisis de sesgo; el juez binario Mistral-Small-4 puede introducir sesgos en la recompensa.
- Licencia apache-2.0 permite uso comercial, pero al ser un artefacto de investigación sin validación, no se recomienda su uso en producción.
- Las respuestas truncadas reciben recompensa 0, lo que puede haber sesgado el modelo hacia respuestas más cortas o hacia el truncamiento.
- Sin pipeline definido ni formatos de cuantización: el despliegue requiere transformers y conocimientos técnicos.
- Cero descargas y cero likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step30
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
