# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step195

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step195 es un checkpoint de investigación derivado de mistralai/Ministral-3-8B-Reasoning-2512, publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) orientado a alineamiento de seguridad y razonamiento, entrenado sobre una mezcla de prompts denominada "newmix" y evaluado con un juez binario basado en Mistral-Small-4. El modelo conserva la arquitectura Mistral3 multimodal del modelo base, con 8.918.026.240 parámetros totales y pesos en formato safetensors.

El checkpoint corresponde a la actualización 195 de un total previsto de 1031, por lo que el propio autor lo etiqueta como intermedio y de carácter investigador. El entrenamiento aplica una penalización KL de 0,001 respecto al modelo inicial, con learning rate constante de 1e-6, lotes de 15 prompts por 8 muestras y muestreo con temperatura 1,0 y top-p 0,95. Las respuestas truncadas reciben recompensa cero, lo que condiciona el comportamiento del modelo hacia salidas completas dentro del límite de tokens.

Su relevancia es acotada: no es un modelo de producción, sino un artefacto de investigación para estudiar dinámicas de safety tuning con GRPO sobre un modelo de razonamiento de 8B. No se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento más allá de la mezcla de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye `model-base-extra.safetensors` con torre de visión y proyector sin modificar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mistral3 del base Ministral-3-8B-Reasoning-2512, un transformer multimodal con torre de visión y proyector que se mantienen intactos respecto al modelo original (los tensores correspondientes se distribuyen en `model-base-extra.safetensors`). El ajuste se realiza con GRPO sobre la mezcla de prompts "newmix", con un juez binario basado en Mistral-Small-4 en modo argmax como función de recompensa. Las respuestas truncadas se penalizan con recompensa cero.

Los hiperparámetros documentados son: learning rate constante de 1e-6, coeficiente KL de 0,001 respecto al checkpoint inicial (f92c85ca), lotes de 15 prompts con 8 muestras cada uno, temperatura 1,0 y top-p 0,95. El entrenamiento se ejecutó en Megatron y el checkpoint publicado corresponde a la iteración 194 (actualización 195) de un total de 1031. Se emplea el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del GRPO descrito.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Ministral-3-8B-Reasoning.
- Razonamiento de seguridad: el ajuste GRPO busca mejorar la calidad de las respuestas en escenarios sensibles mediante un juez binario.
- Capacidades multimodales (visión) preservadas del modelo base, ya que la torre de visión y el proyector no se modifican.
- Soporte de etiquetas think para modos de razonamiento explícito, según el system prompt del modelo base.
- Generación de código y matemáticas: capacidades del modelo base, no verificadas de forma específica en este checkpoint.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y multi-step reasoning: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite analizar cómo evoluciona el comportamiento de un modelo de razonamiento de 8B bajo GRPO con un juez binario, comparando la actualización 195 con el modelo inicial y con checkpoints posteriores.
- Evaluación de dinámicas de recompensa: útil para estudiar el efecto del truncamiento (recompensa cero) en la longitud y completitud de las respuestas generadas.
- Estudio de la penalización KL: con KL 0,001 frente al modelo inicial, sirve para medir la deriva de comportamiento respecto al base en tareas sensibles.
- Reproducción de pipelines GRPO: el EXPORT.json y la configuración documentada permiten replicar el proceso de entrenamiento en Megatron con Mistral3ForConditionalGeneration.
- Análisis de robustez multimodal: al conservar la torre de visión, se puede comprobar si el ajuste de seguridad afecta a respuestas que combinan imagen y texto.
- Baseline para comparaciones de safety tuning: punto de referencia intermedio para investigaciones que comparen distintas estrategias de alineamiento sobre Ministral-3-8B-Reasoning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits, unos 5-6 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto limitado, o en GPUs de 16 GB si se cuantiza a 8 bits.
- Opciones de despliegue: transformers con Mistral3ForConditionalGeneration; vLLM y TGI si soportan la arquitectura Mistral3; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Ministral3-8B-Reasoning-GRPO) | 8,9B | no disponible | apache-2.0 | Checkpoint intermedio de investigación (paso 195 de 1031) |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9B | no disponible | apache-2.0 | Modelo base sin ajuste de seguridad GRPO |
| Mistral-Small-4 | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento; no comparable directamente en tamaño |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 195 de 1031; el autor lo califica de investigación y no de modelo final.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de posibles regresiones en capacidades generales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha evaluado específicamente en este checkpoint.
- Sesgos: no documentados; el ajuste con un juez binario puede introducir sesgos derivados de los criterios del juez Mistral-Small-4.
- Idiomas y contexto: no se especifican; se heredan del modelo base sin verificación.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al ser un artefacto de investigación sin validación, no se recomienda su despliegue en producción.
- Dependencia del system prompt: el entrenamiento usa SYSTEM_PROMPT.txt del modelo base; desviarse de él puede alterar el comportamiento esperado.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step195
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
