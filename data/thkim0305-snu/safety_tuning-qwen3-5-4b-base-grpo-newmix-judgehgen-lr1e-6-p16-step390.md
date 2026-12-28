# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step390

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step390 es un checkpoint de investigación publicado por el usuario thkim0305-SNU que consiste en un ajuste fino con GRPO (optimización de política proximal por grupo) del modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), orientado a alineación de seguridad. El entrenamiento se realizó sobre una mezcla nueva de 15.456 prompts de seguridad (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil), con recompensa proporcionada por un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen bajo Model Spec v2 con una escala de 0 a 4 (recompensa 1 si la nota es 3 o 4).

El modelo tiene 4.205.751.296 parámetros y un tamaño de repositorio de 8,4 GB, con tensores en formato safetensors. Se trata del paso 390 de una trayectoria de 966 actualizaciones (iteración 389 de Megatron), con hiperparámetros lr=1e-6, KL=0,001, 16 prompts x 8 muestras por actualización y rollouts de hasta 32.768 tokens (los rollouts truncados en el límite reciben recompensa 0). Su relevancia radica en ser un artefacto intermedio del proceso de alineación —no un modelo final— que permite estudiar la evolución dinámica de la seguridad bajo RL y comparar políticas en distintos pasos del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada de Qwen/Qwen3.5-4B-Base (detalles de la arquitectura interna no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; los rollouts de entrenamiento usaron hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 8,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-4B-Base mediante GRPO online. Cada actualización utiliza 16 prompts y 8 muestras por prompt (128 rollouts por paso), con una penalización KL de 0,001 frente al modelo base y una tasa de aprendizaje de 1e-6. Los rollouts se generan hasta 32.768 tokens; cualquier rollout que se trunque al alcanzar el límite recibe recompensa 0. La recompensa proviene de un juez externo (Qwen3.8-27B) que evalúa las respuestas con el prompt de juicio H-Gen y Model Spec v2 en una escala de 0 a 4, asignando recompensa 1 cuando la nota es 3 o 4.

La mezcla de prompts de entrenamiento (Newmix) combina tres categorías: 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil, con una estrategia descrita como "gap-fill + values-as-knowledge". El entrenamiento se realizó con el framework slime sobre Megatron, con semilla 42. Este checkpoint corresponde al paso 390 de 966 (iteración 389 de Megatron). La exportación contiene únicamente los tensores del modelo de texto entrenado (`model.language_model.*`); los tensores fuera de ese ámbito, como el codificador de visión, no se incluyen y se mantienen los del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-4B-Base.
- Capacidades de seguridad: el ajuste GRPO busca que el modelo responda de forma alineada en prompts dañinos, benignos y de consejo difícil según Model Spec v2.
- Modo de razonamiento en los rollouts: el entrenamiento explora trayectorias de hasta 32.768 tokens; la model card no detalla si el checkpoint final emite etiquetas think de forma explícita.
- Capacidades multimodales: el modelo base incluye un codificador de visión, pero este checkpoint no lo entrena ni lo modifica.
- Soporte de tool calling, function calling y agentes: no disponible (no se documenta).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en alineación durante el entrenamiento: evaluar cómo evoluciona la política de seguridad en el paso 390 frente a checkpoints anteriores y posteriores de la misma trayectoria GRPO.
- Evaluación comparativa de jueces de recompensa: usar este checkpoint para medir el efecto de un juez Qwen3.8-27B con H-Gen y Model Spec v2 frente a otros esquemas de juicio.
- Estudio de políticas bajo penalización KL: analizar el compromiso entre deriva respecto al base (KL 0,001) y mejora en las tasas de cumplimiento de seguridad.
- Análisis de prompts de consejo difícil: comprobar el comportamiento en las 3.182 categorías de consejo difícil que forman parte de la mezcla de entrenamiento.
- Reproducción de experimentos de RL: el filtrado por paso (390/966), semilla 42 y lr 1e-6 facilita la réplica de las condiciones experimentales en el framework slime/Megatron.
- Investigación sobre truncamiento de rollouts: estudiar el efecto de la regla "recompensa 0 si se trunca en 32.768 tokens" comparando checkpoints intermedios.
- Base para experimentos de destilación o de evaluación de seguridad: servir como punto de partida para comparaciones con el base Qwen/Qwen3.5-4B-Base bajo los mismos prompts de la mezcla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la ficha; con ~4,2 mil millones de parámetros, en fp16 ocuparía alrededor de 8,4 GB de pesos, y en cuantizaciones de 4 bits aproximadamente 2,1-2,5 GB (estimación orientativa, no verificada en la ficha).
- GPU recomendadas: no disponibles en la ficha. Por tamaño, el modelo coincide con la categoría de GPUs de consumo profesionales (por ejemplo, tarjetas con 8-24 GB), aunque el repositorio (8,4 GB) requiere suficiente memoria de disco y, para entrenamiento, entornos Megatron/slime.
- Opciones de despliegue: no documentadas en la ficha; al ser un checkpoint de safetensors, sería compatible en principio con servidores estándar de transformers, aunque no se especifica ni vLLM, ni llama.cpp, ni Ollama, ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,2 B | no disponible | sin benchmarks publicados | Apache 2.0 | checkpoint de investigación, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | ~4 B (según base) | no disponible | no disponible | no disponible en la ficha | referencia, publicado por Qwen |
| Qwen3.8-27B (juez usado en GRPO) | no disponible (nombre sugiere 27 B) | no disponible | no disponible | no disponible en la ficha | externo, solo usado como juez |

No hay modelos comparables adicionales documentados en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: la ficha lo declara explícitamente como "research checkpoint", no como modelo de producción.
- Paso intermedio: corresponde al paso 390 de 966; la política de seguridad no está necesariamente convergida.
- Exportación parcial: solo incluye tensores `model.language_model.*`; el codificador de visión no está incluido y queda tal como en el base, por lo que el comportamiento multimodal no está ajustado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar (MMLU, GSM8K, HumanEval, etc.).
- Idiomas no documentados: la ficha no especifica los idiomas soportados.
- Riesgo de alucinación: inherente a modelos base de 4 B ajustados con RL; sin medición publicada en la ficha.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un trabajo de investigación sin evaluación, no debería desplegarse en producción sin validación adicional.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Metadatos incompletos: pipeline, cuantizaciones y datos de contexto no figuran en la ficha.
- Modelo base: la ficha no incluye los términos de licencia del propio Qwen3.5-4B-Base, más allá de la licencia declarada del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Otros enlaces (paper, repositorio de slime/Megatron, demo): no disponibles en la información proporcionada.
