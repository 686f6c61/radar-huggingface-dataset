# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step65

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step65 es un checkpoint experimental de ajuste fino mediante GRPO (Group Relative Policy Optimization) del modelo base Qwen/Qwen3.5-4B-Base, publicado por thkim0305-SNU. El objetivo es el alineamiento de seguridad: se entrena al modelo para responder de forma segura ante peticiones dañinas, manteniendo capacidades de conversación y de llamada a herramientas en solicitudes benignas.

El entrenamiento se realiza online sobre una mezcla de 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), a los que se añaden 2.000 prompts benignos de tool calling procedentes de AgentAlign. La recompensa la asigna un juez Qwen3.8-27B con el prompt de evaluación H-Gen basado en Model Spec v2 (puntuación 0-4, con recompensa 1 si la nota es 3 o 4).

Es relevante como material de investigación porque documenta paso a paso un procedimiento de GRPO en línea sobre una mezcla de prompts de seguridad con penalización explícita a los rollouts truncados. Se trata de un checkpoint de investigación en el paso 65 de 1.091 actualizaciones, no de un modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Qwen/Qwen3.5-4B-Base; detalles de capas no disponibles) |
| Parametros totales | No disponible (nominalmente 4B según el nombre del modelo base; no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan un límite de 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta con GRPO online. Cada actualización utiliza 16 prompts con 8 muestras por prompt, una tasa de aprendizaje de 1e-6, un coeficiente KL de 0,001 y rollouts limitados a 32.768 tokens; cualquier rollout que alcanza el límite recibe recompensa 0. La semilla es 42 y el framework de entrenamiento es slime con Megatron. El checkpoint corresponde a la actualización 65 (iteración 64 de Megatron) de un total de 1.091 planificadas.

Los datos de entrenamiento componen una mezcla de seguridad de 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, con 2.000 prompts adicionales benignos de llamada a herramientas tomados de AgentAlign. La recompensa proviene de un juez Qwen3.8-27B que aplica el prompt H-Gen con Model Spec v2 y puntúa de 0 a 4, otorgando recompensa 1 cuando la nota es 3 o 4. Los tensores ajenos al modelo de texto entrenado se copian del modelo base; la model card lo etiqueta explícitamente como "Research checkpoint".

## Capacidades

- Generación de texto y razonamiento (el modelo base Qwen3.5-4B-Base cuenta con modo de razonamiento; el ajuste GRPO no lo elimina).
- Alineamiento de seguridad: mayor tendencia a respuestas seguras ante prompts dañinos, recompensadas por el juez H-Gen con Model Spec v2.
- Manejo de peticiones benignas: la mezcla incluye 7.533 prompts benignos para evitar rechazos excesivos.
- Llamada a herramientas (tool calling): se añaden 2.000 prompts benignos de AgentAlign para preservar esta capacidad.
- Capacidad multilingüe: depende del modelo base; no se declara información específica en la model card.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Evaluación de investigaciones sobre GRPO y alineamiento de seguridad: reutilizar el checkpoint para reproducir o continuar el entrenamiento (semilla 42, hiperparámetros documentados) en un entorno de laboratorio.
- Estudio comparativo de checkpoints intermedios: analizar cómo evoluciona la tasa de respuestas seguras entre las actualizaciones 0 y 65 frente a los 1.091 pasos planificados.
- Investigación sobre interacción entre seguridad y tool calling: verificar si la adición de los 2.000 prompts benignos de AgentAlign amortigua el deterioro de la llamada a herramientas tras el ajuste de seguridad.
- Análisis de datos de entrenamiento: examinar cómo la mezcla (dañino/benigno/consejo difícil) afecta al comportamiento del modelo mediante ablaciones controladas.
- Generación de datos para jueces de seguridad: usar el modelo para muestrear respuestas y calibrar el juez Qwen3.8-27B con el prompt H-Gen en un flujo de anotación.
- Investigación académica sobre especificaciones de modelo: contrastar respuestas con Model Spec v2 en estudios de valores y alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 9,3 GB en safetensors, lo que sugiere pesos probablemente en bf16/fp32 para un modelo base de ~4B parámetros; el tamaño de los pesos no se confirma en la información disponible.
- VRAM estimada para inferencia: no disponible con exactitud; como referencia orientativa, un modelo de ~4B parámetros en bf16 (~8 GB de pesos) más caché de contexto y overhead suele requerir del orden de 10-16 GB en GPUs de gama alta, pero esta cifra no está verificada para este checkpoint.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de cuantización (no documentada).
- Opciones de despliegue: no disponibles específicamente; el checkpoint está en safetensors, formato compatible con vLLM, TGI y llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base, step 65) | ~4B (nominal) | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | ~4B (nominal) | No disponible | Apache-2.0 (según tags) | Hugging Face |
| Jueces/checkpoints de seguridad alternativos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento del checkpoint ni de comparativas cuantitativas con otros modelos de seguridad de tamaño similar.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio (paso 65 de 1.091): no es un modelo final ni se ha validado su robustez en producción.
- Sin benchmarks publicados que acrediten mejora en seguridad, utilidad o tool calling.
- El entrenamiento depende de un juez Qwen3.8-27B con Model Spec v2: el modelo puede heredar sesgos o criterios del juez (reward hacking potencial).
- Riesgo de alucinación inherente a modelos de este tamaño; no hay evaluación disponible.
- Los rollouts que alcanzan 32.768 tokens reciben recompensa 0, lo que puede sesgar el entrenamiento hacia respuestas cortas y penalizar el razonamiento extendido.
- Licencia Apache-2.0 permite uso comercial, pero al ser un checkpoint de investigación sin validación, su uso en producción no está recomendado.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Solo se entrena el modelo de texto; otros componentes del modelo base no se reentrenan.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step65
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de slime (framework de entrenamiento mencionado): no disponible en la información proporcionada.
