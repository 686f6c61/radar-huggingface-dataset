# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step325

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step325 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) al que se ha aplicado un ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) en línea. Lo desarrolla el usuario thkim0305-SNU y se publica bajo licencia Apache 2.0 en Hugging Face.

El objetivo del ajuste es reforzar el comportamiento seguro del modelo base ante un mezcla de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil), usando como recompensa un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2 (nota 0-4; recompensa 1 si la nota es 3 o 4). El checkpoint corresponde a la actualización 325 de 966 de un proceso de entrenamiento con learning rate 2e-6, sin término KL (coeficiente 0), 16 prompts x 8 muestras por actualización y rollouts de hasta 32.768 tokens.

Es relevante porque documenta una receta reproducible de alineamiento de seguridad sobre un modelo de 4B con razonamiento, e incluye decisiones de diseño poco habituales (KL=0, juez de 27B, penalización de rollouts truncados). Se trata de un checkpoint de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (familia qwen3_5), derivada de Qwen/Qwen3.5-4B-Base |
| Parametros totales | 4B (según el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los rollouts de entrenamiento alcanzan 32.768 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y aplica GRPO en línea con 15.456 prompts de una mezcla nueva de seguridad: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil ("gap-fill + values-as-knowledge"). La recompensa la asigna un juez Qwen3.8-27B que utiliza el prompt de evaluación H-Gen con Model Spec v2, con escala 0-4 y recompensa binaria 1 cuando la nota es 3 o 4.

Hiperparámetros del proceso: learning rate 2e-6, coeficiente KL 0, 16 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 42 y entrenamiento con slime sobre Megatron. El checkpoint publicado es la actualización 325 (iteración 324 de Megatron) de un total de 966. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detallan la composición exacta del dataset, ni si hubo etapas previas de SFT, RLHF o DPO más allá del GRPO descrito.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-4B-Base, ajustado con GRPO para comportamiento seguro.
- Capacidad de razonamiento asociada a la familia Qwen3.5 y al entrenamiento por rollouts largos (hasta 32.768 tokens).
- Manejo diferenciado de tres tipos de entrada: prompts dañinos (deben rechazarse), benignos (deben responderse) y consejo difícil (puede requerir matices).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible; la model card no lo especifica.

## Casos de uso

- Evaluación de investigaciones de alineamiento: el checkpoint documenta una receta GRPO completa (KL=0, juez de 27B, 15.456 prompts) útil como punto de partida para reproducir o ampliar experimentos de seguridad.
- Investigación sobre seguridad en modelos pequeños: un modelo de 4B ajustado con un juez de 27B permite estudiar si la supervisión de un modelo grande transfiere a uno pequeño, con coste de inferencia reducido.
- Estudio de política de rechazo: el conjunto mixto (dañinos + benignos + consejo difícil) sirve para analizar el equilibrio entre rechazar contenido dañino y no rechazar consultas legítimas.
- Análisis de robustez de lenguajes de evaluación: el uso de H-Gen con Model Spec v2 permite comparar el efecto de distintos jueces y prompts de evaluación sobre el mismo modelo base.
- Generación de datos de seguridad para otros modelos: las respuestas y puntuaciones generadas pueden servir como dataset de entrenamiento o evaluación para experimentos posteriores.
- Pruebas de inferencia con contexto largo: al haber sido entrenado con rollouts de hasta 32.768 tokens, es un candidato para experimentar con secuencias largas en tareas de evaluación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 8-9 GB de pesos más overhead de activaciones y KV cache; no disponible la estimación oficial del autor.
- Cabe en GPUs de consumo de 16 GB o más (por ejemplo, RTX 4090, RTX 4080, GeForce 4070 Ti SUPER) con cuantización o en fp16 con margen ajustado; no se ha publicado un cálculo oficial.
- GPUs de datacenter recomendadas para evaluación en fp16 sin cuantizar: A100 40 GB, H100 80 GB o L40S; no disponible para hardware inferior a 16 GB salvo cuantización no publicada.
- Opciones de despliegue: al ser un checkpoint con pesos safetensors de la familia Qwen3.5, es compatible con vLLM y TGI (según soporte de la arquitectura Qwen3.5 en la versión del runner); no hay archivos GGUF ni cuantizaciones publicadas, por lo que llama.cpp/Ollama requerirían conversión manual no documentada.
- Latencia y throughput: no disponible.
- Nota: el tamaño del repo es de 9,3 GB, lo que debe tenerse en cuenta al descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step325 | 4B (según modelo base) | no disponible | Apache 2.0 | Checkpoint de investigación, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible en la información | Apache 2.0 (modelo base) | Modelo base de referencia |
| Qwen3.8-27B (juez) | 27B | no disponible | no disponible | Usado como evaluador en el entrenamiento |

No se dispone de datos de benchmarks ni de comparativas oficiales con otros modelos de seguridad de 4B; la comparación se limita a la relación con su modelo base y el juez usado para la recompensa.

## Limitaciones y advertencias

- Es un checkpoint de investigación (investigación del autor: "Research checkpoint"), no un modelo listo para producción.
- Entrenado con coeficiente KL 0: el proceso no penaliza la divergencia respecto al modelo base, lo que puede incrementar el riesgo de deriva o de comportamientos no deseados fuera de la mezcla de entrenamiento.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0; las respuestas que requieran más contexto quedan penalizadas durante el entrenamiento.
- Riesgo de alucinación inherente a modelos de 4B y a la ausencia de benchmarks publicados y de evaluaciones independientes.
- Sesgos y cobertura lingüística no documentados: no se especifican idiomas ni sesgos conocidos.
- Sin descargas ni likes en el momento de la ficha; no hay evidencia de uso en producción ni de validación por terceros.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de la licencia, pero el modelo base Qwen3.5-4B-Base debe verificarse por separado respecto a sus términos.
- No se publican cuantizaciones, ficha de pipeline ni documentación de despliegue; cualquier uso en infraestructura real requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step325
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
