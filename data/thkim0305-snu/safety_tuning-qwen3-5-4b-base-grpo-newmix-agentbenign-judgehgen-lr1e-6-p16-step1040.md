# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step1040

## Resumen

Checkpoint de investigación resultante de un ajuste fino con GRPO en línea sobre Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), desarrollado por el usuario thkim0305-SNU. El objetivo es el entrenamiento en seguridad: se optimiza la política para que un juez externo (Qwen3.8-27B con un prompt de evaluación H-Gen y Model Spec v2) puntúe las respuestas con grado 0-4 y otorgue recompensa 1 cuando el grado es 3 o 4.

El entrenamiento emplea una mezcla nueva de prompts de seguridad (gap-fill y values-as-knowledge) a la que se añaden 2.000 prompts benignos de tool calling procedentes de AgentAlign, totalizando 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil. Este checkpoint corresponde a la actualización 1040 (iteración Megatron 1039) de un total de 1091, por lo que no es el punto final del proceso.

Su relevancia radica en que documenta una receta reproducible de alineamiento de seguridad con RL en un modelo de 4.000 millones de parámetros, incluyendo la inclusión deliberada de prompts benignos de agentes para mitigar el exceso de rechazo, un problema habitual en el ajuste de seguridad. El autor lo etiqueta explícitamente como checkpoint de investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5`); detalles internos no disponibles |
| Parametros totales | No disponible (nombre del modelo sugiere 4B, dato sin verificar) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible en la ficha; las rollouts de entrenamiento se cortan a 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se somete a GRPO en línea (online RL) con el framework slime sobre Megatron. La configuración es: tasa de aprendizaje 1e-6, coeficiente KL 0.001, 16 prompts por actualización con 8 muestras cada uno (128 rollouts por update), rollouts de hasta 32.768 tokens (una rollout truncada por límite recibe recompensa 0) y semilla 42.

La recompensa proviene de un juez Qwen3.8-27B que evalúa con el prompt H-Gen bajo Model Spec v2 en una escala de 0 a 4; se asigna recompensa 1 si el grado es 3 o 4 y 0 en caso contrario. La mezcla de datos consta de 17.456 prompts (6.741 dañinos, 7.533 benignos, 3.182 de consejo difícil) e incluye 2.000 prompts benignos de tool calling de AgentAlign. Los tensores situados fuera del modelo de texto entrenado se copian del modelo base. No se especifica en la ficha la composición de tokens de preentrenamiento ni la arquitectura interna (atención, capas, etc.).

## Capacidades

- Generación de texto en un modelo base de la familia Qwen3.5 (capacidades heredadas del base, no detalladas en la ficha).
- Razonamiento: la etiqueta `reasoning` aparece en los tags y el nombre indica un proceso de ajuste con RL orientado a respuestas de calidad; no se detallan modos de pensamiento explícitos.
- Seguridad conversacional: sobre-rechazo reducido al entrenarse conjuntamente con prompts benignos (7.533) y con 2.000 prompts de tool calling benignos.
- Tool calling / function calling: incluido en el entrenamiento mediante AgentAlign, aunque no se especifica el formato exacto soportado.
- Uso en agentes: la etiqueta `AgentBenign` del nombre alude a prompts de agentes benignos; no se detalla soporte multi-paso verificado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de seguridad conversacional en investigación: el modelo sirve como referencia para comparar cómo GRPO con un juez de gran tamaño modifica el comportamiento de rechazo frente a un modelo base sin ajustar.
- Clasificación y moderación de prompts: al haberse entrenado con mezclas de prompts dañinos y benignos, puede usarse como componente en pipelines de detección de solicitudes peligrosas, siempre que se valide contra un conjunto de referencia.
- Investigación sobre calibración de rechazos: comparar el checkpoint actual (update 1040 de 1091) con el base permite estudiar la curva de seguridad y el equilibrio entre helpfulness y safety.
- Tool calling en entornos controlados: la inclusión de 2.000 prompts benignos de agentes permite evaluar si el ajuste de seguridad preserva la capacidad de invocar herramientas.
- Generación de datos sintéticos de la حوزه de seguridad: puede usarse como política de muestreo para generar respuestas clasificadas por el juez, para depurar mezclas de entrenamiento posteriores.
- Estudio replicable de recetas RL: dado que la ficha documenta hiperparámetros, semilla y mezcla de datos, sirve como referencia reproducible para entrenamientos GRPO similares con slime/Megatron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha no reporta métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad numéricas; solo describe la receta de entrenamiento y el mecanismo de recompensa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint concreto; un modelo de la familia 4B en bf16 requiere aproximadamente 8-9 GB de VRAM solo para pesos, pero el dato no está verificado en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no verificable con los datos disponibles.
- Opciones de despliegue: no disponibles; el formato de pesos es safetensors y no se incluyen cuantizaciones GGUF.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 9,3 GB (observación del recuento de parámetros sin verificar).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step1040 | no disponible (familia 4B) | no disponible (32.768 en rollouts) | GRPO de seguridad con juez externo | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base (modelo base) | no disponible en la ficha | no disponible | Base sin ajuste de seguridad | apache-2.0 | Hugging Face |
| Otros checkpoints Safety_Tuning del mismo autor | no disponible | no disponible | Variantes de la misma receta | apache-2.0 | Repositorio del autor |

No se identifican en la información proporcionada alternativas externas comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- Es un checkpoint intermedio: update 1040 de 1091, no el punto final del entrenamiento; su comportamiento puede diferir del modelo final.
- El autor lo etiqueta como "Research checkpoint": no está validado para uso en producción.
- No se han publicado evaluaciones de seguridad ni benchmarks que cuantifiquen el efecto del ajuste; no puede asumirse una mejora concreta frente al modelo base.
- Riesgo de alucinación: no se reporta medida de mitigación; la etiqueta `reasoning` no garantiza corrección factual.
- Sesgos e idiomas: no se proporciona información sobre cobertura idiomática ni sesgos evaluados.
- Licencia Apache 2.0: permite uso comercial con atribución, pero eso no implica que el checkpoint haya sido evaluado para dicho uso.
- La recompensa se define a partir de un juez Qwen3.8-27B con Model Spec v2; el modelo puede mostrar el sesgo del juez en lugar de un criterio de seguridad independiente.
- La rutina omite la evaluación de capacidad general: el ajuste centrado solo en seguridad puede degradar capacidades del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step1040
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han proporcionado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
