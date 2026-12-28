# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step65

## Resumen
Checkpoint experimental de ajuste fino por RL (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, publicado por thkim0305-SNU. El objetivo es el alineamiento de seguridad: se entrena al modelo con una mezcla de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejos difíciles) usando como recompensa a un juez Qwen3.8-27B con el prompt de evaluación H-Gen y el Model Spec v2, con puntuación de 0 a 4 y recompensa 1 si la nota es 3 o 4.

Este checkpoint corresponde a la actualización 65 (iteración 64 de Megatron) de un total planificado de 966, por lo que se trata de un punto intermedio de entrenamiento y no de un modelo final. El autor lo etiqueta explícitamente como «research checkpoint». El repositorio ocupa 8,4 GB y contiene alrededor de 4.205 millones de parámetros en safetensors, con licencia Apache 2.0.

Su relevancia es metodológica: documenta un pipeline de RL en línea con rollouts largos (32.768 tokens), penalización por truncamiento (recompensa 0 si el rollout se corta) y un juez LLM como recompensa, un patrón cada vez más habitual para el ajuste de seguridad de modelos de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Parte del Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El entrenamiento es un GRPO en línea ejecutado con slime y Megatron: learning rate 1e-6, coeficiente KL 0,001, 16 prompts por actualización con 8 muestras cada uno (128 rollouts por paso), rollouts de hasta 32.768 tokens con recompensa cero si se truncan, y semilla 42. El reward proviene de un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2; la gradación va de 0 a 4 y se asigna recompensa 1 cuando la nota es 3 o 4.

La mezcla de prompts («gap-fill» y «values-as-knowledge») combina prompts dañinos, benignos y de consejo difícil, lo que intenta evitar el sobre-rechazo típico de los ajustes de seguridad. El export contiene únicamente los tensores del modelo de texto entrenado (prefijo `model.language_model.*`); módulos fuera de ese prefijo, como el codificador de visión, provienen sin cambios del modelo base.

## Capacidades
- Generación de texto y razonamiento: derivados del modelo base Qwen3.5-4B-Base, con entrenamiento adicional de seguridad.
- Modo de razonamiento con etiquetas think, potenciado por el objetivo de GRPO sobre rollouts largos.
- Manejo diferencial de solicitudes dañinas, benignas y de consejo sensible, alineado con el Model Spec v2 del juez.
- Capacidades de visión: el autor indica que el codificador de visión no forma parte del export y queda en su estado original; por tanto, no se garantiza su coherencia tras el ajuste.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Investigación en alineamiento de seguridad: punto de control intermedio para estudiar la evolución del trade-off entre rechazo de contenido dañino y utilidad en prompts benignos, algo que permite medir el efecto de cada actualización de GRPO.
- Evaluación de jueces LLM como recompensa: sirve de referencia para comparar el comportamiento de un modelo de 4B con un reward model de 27B y medir el impacto del prompt de evaluación H-Gen.
- Análisis de seguridad de modelos de razonamiento: los rollouts de 32.768 tokens permiten estudiar cómo el razonamiento intermedio influye en la respuesta final a solicitudes de consejo difícil.
- Reproducción de pipelines RL: el checkpoint permite replicar configuraciones de lr, KL y ratio de muestras en infraestructura Megatron/slime para validar resultados de otros grupos.
- Base para ajuste específico de dominio con guardarraíles: como modelo de 4B con licencia Apache 2.0, es candidato a ajustes posteriores en tareas internas que requieran rechazo selectivo.
- Investigación sobre sobre-rechazo: la mezcla con 5.533 prompts benignos y 3.182 de consejo difícil permite medir falsos positivos de rechazo en modelos de seguridad.
- No se recomienda para despliegue en producción tal cual, al ser un checkpoint de investigación en el paso 65 de 966.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: alrededor de 8,4 GB solo para pesos, más KV cache; con contexto de 32.768 tokens la caché puede añadir varios GB.
- Cuantización (4 bits o 8 bits): el tamaño caería aproximadamente a 2-4 GB de pesos, pero el autor no publica cuantizaciones; habría que generarlas.
- GPU recomendadas: cualquier GPU con 16-24 GB de VRAM es suficiente para bf16 en contextos cortos; para contextos largos se recomienda A100 40/80 GB, H100 o L40S.
- GPU de consumo: sí, cabe en RTX 4090 (24 GB) y, cuantizado, en RTX 3090, RTX 4080 o incluso GPUs de 12-16 GB para contextos reducidos.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (previa conversión a GGUF), Transformers con `device_map`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen | ~4,2 B | no disponible | Apache 2.0 | Checkpoint de investigación, paso 65/966 |
| Qwen/Qwen3.5-4B-Base | ~4,2 B | no disponible | Apache 2.0 | Modelo base de referencia |
| Modelos de seguridad de 4B open source | variable | variable | variable | No disponibles en la información proporcionada |

La comparación natural es con el propio Qwen3.5-4B-Base, del que este checkpoint hereda arquitectura y tamaño, diferenciándose solo por el ajuste GRPO de seguridad. No hay datos públicos de rendimiento sobre otros modelos comparables en esta información.

## Limitaciones y advertencias
- Es un checkpoint de investigación en el paso 65 de 966; el modelo no está entrenado hasta convergencia y no debe considerarse una versión final.
- No se han publicado benchmarks, evaluaciones de seguridad ni pruebas de capacidades, lo que impide verificar el grado de alineamiento alcanzado.
- El export solo incluye los tensores del modelo de texto (`model.language_model.*`); el codificador de visión y otros módulos quedan en su estado base, lo que puede generar incoherencias en tareas multimodales.
- Riesgo de alucinación inherente a los modelos de 4B y a los ajustes con recompensa basada en juez LLM, que pueden incentivar respuestas que agraden al juez más que a la corrección factual.
- Riesgo de sobre-rechazo o de fracaso de rechazo según el equilibrio alcanzado en la mezcla de prompts; sin evaluaciones no es posible saber cuál de los dos domina.
- Idiomas soportados no documentados; el ajuste se realizó sobre una mezcla de prompts cuyo idioma no se detalla.
- Licencia Apache 2.0 permitiría uso comercial del código y pesos, pero al derivar de Qwen3.5-4B-Base conviene revisar las condiciones de la familia Qwen.
- El repositorio no tiene descargas ni likes en el momento de la consulta y el autor no publica datos de rendimiento ni demos.
- En producción, cualquier uso debería ir acompañado de evaluaciones propias de seguridad, sesgo y calidad.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step65
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se mencionan papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
