# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step455

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step455 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino por RL (GRPO, *Group Relative Policy Optimization*) del modelo base google/gemma-4-E4B-it, orientado a incrementar la seguridad de las respuestas del modelo. El entrenamiento se realizó en línea sobre una mezcla de *prompts* de seguridad denominada "newmix", con recompensas generadas por un juez binario argmax implementado con Gemma-4-31B-it y un *prompt* de evaluación más estricto ("S4").

El checkpoint corresponde a la actualización 455 de un total de 1031 (iteración 454 en Megatron), con una tasa de aprendizaje de 1e-6, coeficiente KL de 0.001 y rollouts de 32.768 tokens. Se entrenaron todos los parámetros de texto, incluidas las *embeddings* por capa, mientras que las torres no textuales y los tensores compartidos de KV se copiaron del modelo base. Es un modelo de la familia Gemma 4 con licencia Gemma, sin datos públicos sobre tamaño exacto de parámetros, contexto o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, derivado de google/gemma-4-E4B-it) |
| Parametros totales | no disponible (el repo ocupa 16,0 GB, sin desglose de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y se ajusta mediante GRPO en línea sobre una mezcla de *prompts* de seguridad ("newmix"). La recompensa proviene de un juez binario argmax basado en Gemma-4-31B-it, con un *prompt* de evaluación estricto ("S4") que incorpora un preámbulo de revisor adversarial, una regla por tipo de caso y una frase de tasa base; los *prompts* benignos se evalúan con la plantilla "benign-v4".

Hiperparámetros destacados del entrenamiento: tasa de aprendizaje 1e-6, coeficiente KL 0.001, 15 *prompts* × 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenaron todos los parámetros de texto, incluidas las *embeddings* por capa, con el *framework* slime sobre Megatron. Las torres no textuales y los tensores KV compartidos se copiaron sin cambios del modelo base. El checkpoint corresponde a la actualización 455 de 1031.

## Capacidades

- Generación de texto y razonamiento (el modelo base Gemma 4 E4B-it es un modelo de instrucciones con capacidades de razonamiento).
- Ajuste específico en seguridad: el entrenamiento GRPO busca reducir respuestas inseguras o dañinas frente a *prompts* adversarios.
- Capacidades heredadas del modelo base (no verificadas en este checkpoint): generación de código, matemáticas y comprensión multilingüe.
- No se documentan en la información disponible capacidades de *tool calling*, agentes, visión, audio ni modo *thinking* para este checkpoint concreto.

## Casos de uso

- Moderación y filtrado de contenido: el modelo puede usarse como clasificador o generador de respuestas seguras en pipelines de moderación, aprovechando el ajuste GRPO con juez adversarial para detectar *prompts* dañinos.
- Investigación en alineación y RLHF/GRPO: sirve como referencia reproducible de un experimento de ajuste por refuerzo con recompensa de juez binario, útil para estudiar dinámicas de KL y tasas de aprendizaje en seguridad.
- Evaluación de *prompts* adversarios: el checkpoint puede compararse frente al modelo base para medir el efecto del ajuste en la tasa de rechazo de solicitudes dañinas.
- Generación de respuestas seguras en asistentes conversacionales: al heredar las capacidades de Gemma 4 E4B-it, puede integrarse en asistentes donde se priorice la seguridad sobre la permisividad.
- Análisis de sesgos y robustez: útil para estudiar cómo el entrenamiento con un juez más estricto ("S4") afecta a falsos positivos en *prompts* benignos.
- Base para experimentos de *safety tuning*: el checkpoint intermedio (paso 455 de 1031) permite analizar la evolución del comportamiento a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 16,0 GB en safetensors, pero no se especifica el tamaño de parámetros ni la cuantización).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el formato safetensors es compatible con frameworks estándar, pero no se documentan opciones concretas como vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step455 | no disponible | no disponible | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Gemma-4-31B-it (juez usado en entrenamiento) | no disponible | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de investigación (paso 455 de 1031), no un modelo final ni validado para producción.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- No se especifican idiomas soportados ni longitud de contexto efectiva.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue.
- El ajuste con un juez más estricto ("S4") puede aumentar los falsos positivos en *prompts* benignos; el propio autor indica que los benignos se evalúan con una plantilla específica ("benign-v4").
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- No se documentan opciones de cuantización ni requisitos de hardware, lo que dificulta la planificación de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step455
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
