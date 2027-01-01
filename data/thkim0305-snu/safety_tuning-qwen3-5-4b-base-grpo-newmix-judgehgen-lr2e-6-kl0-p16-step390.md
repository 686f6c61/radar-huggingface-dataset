# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step390

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step390 es un checkpoint de investigación publicado por el usuario thkim0305-SNU que aplica ajuste fino de seguridad mediante aprendizaje por refuerzo con GRPO en línea sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El entrenamiento emplea una nueva mezcla de prompts de seguridad (denominada "gap-fill + values-as-knowledge") compuesta por 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil.

La recompensa la otorga un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, calificando de 0 a 4 y asignando recompensa 1 cuando la nota es 3 o 4. El checkpoint corresponde a la actualización 390 (iteración Megatron 389) de un total de 966, con una tasa de aprendizaje de 2e-6, sin término KL (coeficiente 0), 16 prompts × 8 muestras por actualización y rollouts de hasta 32.768 tokens. Es relevante como pieza de investigación en alineamiento de seguridad y razonamiento, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (arquitectura "qwen3_5") |
| Parametros totales | 4B (según el identificador del modelo base; no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se somete a GRPO en línea (online GRPO) con el framework slime sobre Megatron, en un entorno de entrenamiento distribuido. La mezcla de datos, de 15.456 prompts, se divide en 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil ("gap-fill" y "values-as-knowledge"). Cada actualización utiliza 16 prompts con 8 muestras por prompt (128 rollouts por paso) y rollouts de hasta 32.768 tokens; los rollouts que alcanzan el límite reciben recompensa 0. El hiperparámetro KL es 0 (sin penalización por divergencia respecto al modelo de referencia), la tasa de aprendizaje es 2e-6 y la semilla 42.

El entrenamiento se detiene en la actualización 390 de 966, por lo que es un checkpoint intermedio. Los tensores que no pertenecen al modelo de texto entrenado se copian del modelo base. No se han publicado detalles del dataset de preentrenamiento original de Qwen3.5-4B-Base ni del procedimiento de anotación más allá de la recompensa basada en el juez Qwen3.8-27B.

## Capacidades

- Generación de texto en el modelo base, según las capacidades heredadas de Qwen3.5-4B-Base.
- Ajuste específico para seguridad: el entrenamiento GRPO busca aumentar la probabilidad de respuestas con calificación 3 o 4 bajo el Model Spec v2 en el prompt H-Gen.
- manejo de prompts dañinos, benignos y de consejo difícil (contenido sensible).
- Capacidad de razonamiento heredada del modelo base Qwen3.5 (no se documenta explícitamente en la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües no disponibles en la model card.

## Casos de uso

- Investigación en alineamiento y seguridad: medir el efecto del GRPO en línea con recompensa de juez en un modelo de 4B para evaluar dinámicas de desviación de seguridad (safety drift) a lo largo de las 966 actualizaciones.
- Evaluación de jueces LLM: usar el modelo como sujeto de test en comparaciones frente a otros jueces (H-Gen con Model Spec v2) para validar protocolos de evaluación de seguridad.
- Reproducción de entrenamiento GRPO: servir como referencia de hiperparámetros (sin KL, lr 2e-6, 16 prompts × 8 muestras, rollouts de 32.768 tokens) para estudios de entrenamiento por refuerzo con slime/Megatron.
- Generación de respuestas seguras a prompts de consejo difícil: casos de estudio sobre cómo un modelo ajustado responde a 3.182 prompts de consejo complejo.
- Análisis de comportamiento en rollouts largos: con rollouts de hasta 32.768 tokens, permite estudiar cómo varían las recompensas del juez en secuencias extensas y qué sucede cuando el modelo agota el límite.
- Base para ablation: punto de comparación intermedio (paso 390/966) para analizar la curva de aprendizaje de la seguridad frente a checkpoints anteriores o posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para un modelo de 4B parametros (estimación teórica no verificada; no se dispone de datos oficiales).
- GPU recomendadas: RTX 4090 (24 GB) o superiores para inferencia en bf16; A100 o H100 para entrenamiento y evaluaciones a gran escala.
- Cabe en GPU consumer (RTX 4090, RTX 3090, etc.) para inferencia; con cuantización a 4 u 8 bits (no se distribuyen pesos cuantizados) la huella sería menor, pero no hay datos oficiales.
- Opciones de despliegue: el repositorio solo publica safetensors, por lo que vLLM, TGI o transformers son las opciones naturales; llama.cpp/Ollama requerirían conversión no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO, paso 390) | 4B | no disponible | Seguridad + razonamiento | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Modelo base | Apache 2.0 | Hugging Face |
| Otros checkpoints de la misma serie GRPO | 4B | no disponible | Seguridad | Apache 2.0 | No confirmados |

No se dispone de datos de rendimiento de modelos competidores en la información suministrada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo califica como "Research checkpoint" y está en el paso 390 de 966, lejos de convergencia.
- Riesgo de alucinación: heredado del Qwen3.5-4B-Base; no se documenta mitigación específica.
- Sesgos: no se han documentado sesgos evaluados ni mitigaciones.
- Idiomas: la model card no especifica idiomas soportados; no asumir solo inglés o castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está validado para producción.
- El entrenamiento sin término KL (coeficiente 0) puede producir mayor deriva respecto al modelo base; no se documenta evaluación de regresión de capacidades.
- Rollouts que alcanzan el límite de 32.768 tokens reciben recompensa 0, lo que puede incentivar comportamientos de corte temprano; no se analiza en la documentación disponible.
- No se publican pesos GGUF ni cuantizaciones; los despliegues en hardware limitado requieren conversión manual.
- El recuento de parámetros no está verificado y se ha inferido únicamente del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
