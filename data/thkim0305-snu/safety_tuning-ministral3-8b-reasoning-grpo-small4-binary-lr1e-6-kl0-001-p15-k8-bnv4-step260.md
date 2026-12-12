# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step260

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step260 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino por aprendizaje por refuerzo (GRPO) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el comportamiento de seguridad y el razonamiento del modelo base. El checkpoint corresponde a la actualización 260 de un entrenamiento planificado de 1031, por lo que el autor lo describe explícitamente como un checkpoint intermedio y no como la versión final.

El modelo conserva la arquitectura Mistral3 multimodal del modelo base (clase Mistral3ForConditionalGeneration), con 8.918.026.240 parámetros totales según los pesos en safetensors, y mantiene intactos el torre de visión y el proyector del modelo original. El ajuste se realizó con un juez binario basado en Mistral-Small-4 que asigna recompensas a las respuestas, con una penalización KL de 0,001 respecto al modelo inicial para limitar la deriva.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre capacidades, idiomas o benchmarks. Resulta útil para quienes investigan técnicas de safety tuning con GRPO sobre modelos Mistral, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base + model-base-extra.safetensors para visión/proyector) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer denso de Mistral AI con capacidad multimodal (torre de visión más proyector), y aplica sobre él un ajuste por GRPO (Group Relative Policy Optimization). El entrenamiento usa un lote de 15 prompts por 8 muestras, temperatura 1,0 y top-p 0,95, con tasa de aprendizaje constante de 1e-06 y una penalización KL de 0,001 respecto a los pesos iniciales. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax, con un prompt específico para prompts benignos; las respuestas truncadas reciben recompensa cero.

El checkpoint publicado corresponde a la actualización 260 de un total previsto de 1031, por lo que es un estado intermedio del proceso. La mezcla de prompts empleada se denomina "newmix" en la model card, sin más detalle sobre su composición o número de tokens. El sistema de prompt utilizado es el prompt de sistema de razonamiento del modelo base (SYSTEM_PROMPT.txt). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Ministral-3-8B-Reasoning, orientado a tareas de razonamiento explícito con etiquetas think.
- Procesamiento multimodal: conserva la torre de visión y el proyector del modelo base, por lo que mantiene entrada de imágenes.
- Ajuste orientado a seguridad: el entrenamiento con juez binario busca reducir respuestas inseguras o dañinas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: el autor indica que se usa el prompt de sistema de razonamiento del modelo base, pero no se detalla su comportamiento.

## Casos de uso

- Investigación en safety tuning: sirve como checkpoint intermedio para estudiar la evolución de las métricas de seguridad durante el entrenamiento GRPO, comparando la actualización 260 con estados posteriores.
- Evaluación de técnicas de RLHF/GRPO: permite reproducir y analizar el efecto de una recompensa binaria basada en un juez externo (Mistral-Small-4) sobre un modelo de 8B.
- Análisis de deriva respecto al modelo base: la penalización KL de 0,001 permite medir cuánto se aleja el modelo ajustado de Ministral-3-8B-Reasoning en tareas generales.
- Estudio de robustez multimodal: al conservar la torre de visión intacta, se puede evaluar si el ajuste de seguridad afecta al comportamiento sobre entradas de imagen.
- Comparación de checkpoints: útil para trazar curvas de recompensa y seguridad a lo largo de las 1031 actualizaciones previstas.
- Docencia y experimentación: como ejemplo práctico de configuración GRPO (lote, temperatura, KL, juez) en un modelo Mistral de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo denso de ~8,9B parámetros en fp16 requiere aproximadamente 18 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en A100 40GB, H100 y RTX 4090 (24 GB) en fp16 con margen ajustado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en fp16, y en GPUs de 16 GB solo con cuantización, que no está documentada por el autor.
- Opciones de despliegue: el autor indica formato Hugging Face transformers (Mistral3ForConditionalGeneration). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8,92B | no disponible | apache-2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8B | no disponible | no disponible en esta ficha | Hugging Face (modelo base) | Modelo original sin ajuste de seguridad |
| Mistral-Small-4 | no disponible | no disponible | no disponible | Usado como juez en el entrenamiento | No es un modelo comparable directo, se cita por su papel en la recompensa |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 260 de 1031; el autor lo califica de investigación y no de versión final.
- Sin model card detallada: no se documentan idiomas, contexto, benchmarks ni limitaciones específicas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este checkpoint.
- Sesgos: no documentados; el ajuste con un juez binario puede introducir sesgos derivados del propio juez (Mistral-Small-4).
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y el juez pueden tener condiciones propias que conviene verificar.
- Uso en producción: no recomendado sin evaluación adicional, dado que es un artefacto de investigación con cero descargas y sin métricas publicadas.
- Idiomas: no disponible; no se garantiza un comportamiento multilingüe equivalente al del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step260
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
