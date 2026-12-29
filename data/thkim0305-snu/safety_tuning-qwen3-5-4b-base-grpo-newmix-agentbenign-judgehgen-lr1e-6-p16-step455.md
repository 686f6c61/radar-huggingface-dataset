# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step455

## Resumen

Checkpoint de investigación obtenido mediante ajuste fino con GRPO (Group Relative Policy Optimization) sobre Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), desarrollado por el autor thkim0305-SNU. El objetivo es el safety tuning del modelo base: se entrenó sobre una mezcla de 17.456 prompts de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil) a la que se añadieron 2.000 prompts de llamadas a herramientas benignas procedentes de AgentAlign. La recompensa la proporciona un juez Qwen3.8-27B con el prompt de evaluación H-Gen y el Model Spec v2 (escala 0-4; recompensa 1 si la nota es 3 o 4).

El entrenamiento emplea el framework slime sobre Megatron, con learning rate 1e-6, KL 0.001, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens (los rollouts truncados en el límite reciben recompensa 0) y semilla 42. El checkpoint corresponde a la actualización 455 de un total de 1091 (iteración Megatron 454), por lo que es un estado intermedio de un proceso de entrenamiento más largo, no un modelo final.

Es relevante como ejemplo reproducible de safety tuning con refuerzo a escala 4B orientado simultáneamente a preservar capacidades benignas de tool calling mientras se alinea el comportamiento en prompts sensibles. El repo ocupa 9,3 GB y las librerías ajenas al modelo de texto entrenado se copian del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-4B-Base, tags: qwen3_5, reasoning) |
| Parametros totales | No disponible (el nombre indica 4B; alcance del recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta con GRPO en línea: en cada actualización se generan 16 prompts con 8 muestras cada uno (128 rollouts), con una longitud máxima de rollout de 32.768 tokens; todo rollout que se trunca en ese límite recibe recompensa 0. La señal de recompensa es binaria y proviene de un juez externo Qwen3.8-27B que aplica el prompt de evaluación H-Gen con el Model Spec v2, otorgando una nota de 0 a 4 y recompensa 1 únicamente cuando la nota es 3 o 4. El proceso usa learning rate 1e-6, coeficiente KL de 0,001 respecto al modelo de referencia y semilla 42, ejecutado con slime sobre Megatron.

La mezcla de datos de entrenamiento ("newmix") combina tres bloques de prompts de seguridad —6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, para un total de 17.456— más 2.000 prompts benignos de llamadas a herramientas de AgentAlign. La mezcla cubre "gap-fill" y "values-as-knowledge" según la model card. Los tensores fuera del modelo de texto entrenado se copian del modelo base. El checkpoint publicado es la actualización 455 de 1091, es decir, aproximadamente el 41,7% del plan de entrenamiento.

## Capacidades

- Generación de texto y razonamiento: el modelo hereda las capacidades del base Qwen3.5-4B-Base y se etiqueta con el tag `reasoning`; la model card no especifica si el modo de razonamiento está separado por etiquetas think.
- Safety tuning: ajuste específico sobre prompts dañinos, benignos y de consejo difícil, con evaluación por juez automático en escala 0-4.
- Tool calling / function calling: el entrenamiento incluye 2.000 prompts benignos de llamadas a herramientas de AgentAlign, orientados a evitar que el ajuste de seguridad degrade esta capacidad.
- Multilingüe: no disponible; la model card no declara idiomas.
- Visión, audio y otras modalidades: no disponibles.
- Despliegue como agente: no se documenta explícitamente; el soporte de tool calling se infiere de la inclusión de prompts de AgentAlign, no de una evaluación publicada.

## Casos de uso

- Evaluación de safety tuning en investigación: el checkpoint sirve como punto intermedio (update 455/1091) para estudiar la curva de alineación de seguridad frente a la retención de capacidades benignas, comparando con el base Qwen3.5-4B-Base.
- Sistemas de agentes con llamadas a herramientas: al incluir 2.000 prompts benignos de AgentAlign en el mix, el modelo está orientado a mantener tool calling correcto en flujos de agente simples; sería adecuado para prototipos internos de agentes que invocan APIs.
- Filtrado y clasificación de prompts sensibles: se puede usar como componente de un pipeline que puntúe peticiones de usuarios en un rango de riesgo (dañino, benigno, consejo difícil) siguiendo la taxonomía del Model Spec v2 empleada en el entrenamiento.
- Asistente de consejo sensible: el bloque de 3.182 prompts de consejo difícil parece orientado a que el modelo responda a consultas delicadas (salud, finanzas, seguridad personal) con una gradación de respuestas aceptables, útil en prototipos de asistentes con guardarraíles.
- Base para ajuste posterior (SFT/DPO): al mantenerse bajo licencia Apache-2.0 y en safetensors, puede servir de punto de partida para ajustes específicos de dominio con un comportamiento de seguridad ya parcialmente alineado.
- Estudio de recompensa con juez LLM: la receta (juez Qwen3.8-27B, H-Gen, escala 0-4, reward binario) es replicable para experimentos de RLHF/RLAIF en laboratorio con presupuesto de 4B parámetros y rollouts de 32.768 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El nombre del modelo indica 4B parámetros; como referencia genérica para un modelo denso de esa escala, en BF16 se necesitarían del orden de 8-10 GB de VRAM (pesos más margen para KV cache y activaciones), pero el dato no está confirmado por el autor.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible de forma verificada; en BF16 un modelo de 4B encajaría en tarjetas con 12 GB o más, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: el repositorio solo contiene safetensors; no se publican GGUF, ni configuraciones para vLLM, llama.cpp, Ollama o TGI. Se requeriría convertir pesos o usar inferencia en safetensors con un framework compatible con Qwen3.5.
- Latencia y throughput: no disponibles.
- Tamaño del repo: 9,3 GB, lo que incluye tensores copiados del modelo base y otros artefactos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step455 | No disponible (nombre indica 4B) | No disponible | Apache-2.0 | Checkpoint de investigación, update 455/1091 |
| Qwen/Qwen3.5-4B-Base | No disponible (nombre indica 4B) | No disponible | No indicada en la información proporcionada | Modelo base oficial, sin safety tuning GRPO |
| Qwen3.8-27B (juez utilizado) | No disponible (nombre indica 27B) | No disponible | No indicada | Usado únicamente como juez de recompensa, no como modelo objetivo |

No se dispone de información sobre otros modelos de safety tuning comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: es la actualización 455 de 1091, no el modelo final; el comportamiento de seguridad puede no estar convergido.
- Checkpoint de investigación: el autor lo describe explícitamente como "Research checkpoint", sin pipeline declarado ni evaluación pública de benchmarks.
- Sin datos de evaluación: no hay resultados de benchmarks ni métricas de seguridad cuantificadas en la model card.
- Riesgo de alucinación: no evaluado; los modelos de 4B suelen presentar mayor tasa de alucinación que modelos de mayor tamaño.
- Idiomas no declarados: no se especifican los idiomas soportados tras el fine-tuning.
- Truncamiento en entrenamiento: los rollouts cortados a 32.768 tokens reciben recompensa 0, lo que puede penalizar prematuremente respuestas largas; en producción, esto puede traducirse en respuestas más cortas de lo necesario.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías; el modelo hereda las limitaciones del base Qwen3.5-4B-Base.
- Sesgos: no se documentan análisis de sesgos; el ajuste con juez LLM puede introducir sesgos del juez (Qwen3.8-27B) en la política aprendida.
- Dependencia del juez: la política está optimizada para una rúbrica concreta (H-Gen + Model Spec v2), por lo que puede no generalizar a otros criterios de seguridad.
- Conversión y despliegue: no hay pesos GGUF ni cuantizados; su despliegue en entornos de producción requeriría trabajo adicional de conversión y validación.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step455
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repositorios, demos) asociados a este checkpoint.
