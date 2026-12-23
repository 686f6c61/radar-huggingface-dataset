# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step455

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step455 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) en línea sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), orientado al alineamiento de seguridad y al razonamiento.

El entrenamiento emplea una mezcla de 17.456 prompts de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), a la que se añaden 2.000 prompts de llamada a herramientas benignas del conjunto AgentAlign. La recompensa proviene de un juez binario con selección argmax (Qwen3.8-27B) que evalúa las respuestas según Model Spec v2. Se trata de la actualización 455 de 1.164 del proceso de entrenamiento, con una tasa de aprendizaje de 1e-6, coeficiente KL de 0,001 y rollouts de hasta 32.768 tokens.

El checkpoint es relevante como ejemplo reproducible de alineamiento por RL con juez automático aplicado a un modelo de 4B, e incluye datos explícitos de configuración (semilla 42, 15 prompts x 8 muestras por actualización, infraestructura slime Megatron) que facilitan su análisis. No obstante, se declara explícitamente como checkpoint de investigación y no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B-Base); detalles no disponibles |
| Parametros totales | 4B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento llegan a 32.768 tokens, pero no se especifica la ventana del modelo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta con GRPO en línea, una variante de aprendizaje por refuerzo que compara grupos de muestras generadas para cada prompt. En cada actualización se procesan 15 prompts con 8 muestras cada uno, con rollouts de hasta 32.768 tokens; un rollout que se corta al alcanzar el límite recibe recompensa 0. La recompensa la asigna un juez binario con selección argmax basado en Qwen3.8-27B que lee Model Spec v2.

El conjunto de prompts combina 6.741 prompts dañinos, 7.533 benignos y 3.182 de consejo difícil, más 2.000 prompts benignos de llamada a herramientas de AgentAlign. Hiperparámetros declarados: tasa de aprendizaje 1e-6, coeficiente KL 0,001, semilla 42. El entrenamiento se ejecutó con slime sobre Megatron, y este checkpoint corresponde a la actualización 455 (iteración 454 de Megatron) de un total de 1.164. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detallan innovaciones técnicas adicionales más allá del propio esquema de RL con juez.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Alineamiento de seguridad entrenado explícitamente frente a prompts dañinos, benignos y de consejo difícil.
- Llamada a herramientas (tool calling): el entrenamiento incluye 2.000 prompts benignos de AgentAlign, por lo que se refuerza el uso correcto de herramientas en contextos benignos.
- Modo de razonamiento: la model card menciona "reasoning" en las etiquetas y rollouts largos, aunque no se documenta el formato exacto de las etiquetas think.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en alineamiento por RL: el checkpoint permite reproducir y analizar el efecto de GRPO con juez automático sobre un modelo de 4B, comparando la actualización 455 con el modelo base.
- Evaluación de seguridad comparativa: sirve para medir la tasa de respuestas dañinas frente a prompts adversarios y contrastarla con el Qwen3.5-4B-Base sin ajustar.
- Estudio de comportamiento en tool calling benigno: los 2.000 prompts de AgentAlign permiten evaluar si el ajuste preserva la corrección en llamadas a herramientas sin degradar la seguridad.
- Análisis de estabilidad del entrenamiento: con hiperparámetros y semilla documentados (lr 1e-6, KL 0,001, seed 42), el checkpoint es útil para estudiar la dinámica de recompensa del juez argmax a lo largo de las actualizaciones.
- Generación de datos sintéticos para investigación: el modelo puede producir respuestas etiquetadas por seguridad para construir conjuntos de evaluación internos.
- Prototipado de asistentes con filtro de seguridad: en entornos de laboratorio, puede integrarse en pipelines de prueba para validar políticas de contenido antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 4B, la inferencia en bf16 rondaría los 8-10 GB y en cuantización de 4 bits los 3-4 GB, pero son estimaciones no verificadas.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) en bf16 y en GPUs de gama media con cuantización, pero no se confirma en la documentación.
- Opciones de despliegue: no se indica ninguna (vLLM, llama.cpp, Ollama, TGI, etc. no están documentados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step455 | 4B (sin verificar) | No disponible | Apache 2.0 | Checkpoint de investigación en Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | No disponible en la información | Modelo base público |
| Qwen3.8-27B (juez) | 27B | No disponible | No disponible en la información | Usado como juez en el entrenamiento |

No se dispone de datos de rendimiento de estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación (actualización 455 de 1.164), no un modelo final ni validado para producción.
- El recuento de parámetros no está verificado; el tamaño de 4B procede del nombre del modelo base.
- No se documentan idiomas soportados, contexto real, cuantizaciones ni benchmarks, lo que impide garantizar comportamiento en despliegues reales.
- La recompensa depende de un juez automático (Qwen3.8-27B con selección argmax), lo que puede introducir sesgos del juez y vulnerabilidades de especificación.
- Riesgo de alucinación y de deriva de comportamiento no evaluado en la información disponible.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede sesgar el entrenamiento hacia respuestas más cortas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene validar su comportamiento antes de cualquier uso en producción.
- No se han publicado evaluaciones de sesgo ni de robustez frente a ataques de jailbreak.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step455
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
