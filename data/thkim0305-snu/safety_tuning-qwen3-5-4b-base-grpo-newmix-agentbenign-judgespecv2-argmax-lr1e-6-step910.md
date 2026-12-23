# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step910

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step910 es un checkpoint de investigación publicado por thkim0305-SNU que aplica ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) en línea sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El entrenamiento utiliza una mezcla de 17.456 prompts de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil) a la que se añaden 2.000 prompts de llamada a herramientas del conjunto AgentAlign-benign, con recompensa proporcionada por un juez binario argmax (Qwen3.8-27B) que lee el Model Spec v2.

El checkpoint corresponde a la actualización 910 de 1.164 (iteración Megatron 909) y está pensado como material de investigación sobre alineamiento de seguridad en modelos de razonamiento de 4B. Su interés radica en documentar una receta reproducible de RL para seguridad que combina prompts benignos de tool calling con prompts dañinos, evitando el sobre-rechazo típico de los ajustes de seguridad agresivos. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, derivada de Qwen/Qwen3.5-4B-Base) |
| Parametros totales | No disponible de forma verificada (el nombre del modelo indica 4B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los rollouts de entrenamiento usan 32.768 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta con GRPO en línea usando el framework slime sobre Megatron. La mezcla de entrenamiento contiene 17.456 prompts de seguridad: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, más 2.000 prompts benignos de llamada a herramientas procedentes de AgentAlign. La recompensa la asigna un juez binario argmax (Qwen3.8-27B) que evalúa las respuestas según el Model Spec v2.

Hiperparámetros documentados: tasa de aprendizaje 1e-6, coeficiente KL 0,001, 15 prompts por actualización con 8 muestras cada uno, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 42. El checkpoint es la actualización 910 de 1.164 (iteración Megatron 909). Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detallan en la información disponible innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en el dominio de seguridad, heredadas del modelo base Qwen3.5-4B y reforzadas mediante GRPO.
- Llamada a herramientas (tool calling) y function calling, reforzada explícitamente con 2.000 prompts benignos de AgentAlign.
- Capacidad de seguimiento de instrucciones de seguridad según el Model Spec v2, con recompensa binaria por cumplimiento.
- Razonamiento multi-paso y uso de etiquetas think heredados del modelo base (no confirmado explícitamente en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de alineamiento de seguridad en investigación: el checkpoint permite medir cómo evoluciona la tasa de rechazo y la calidad de respuestas benignas a lo largo de 910 actualizaciones de GRPO, comparando con el modelo base y con checkpoints intermedios.
- Agentes con tool calling en entornos sensibles: los 2.000 prompts benignos de AgentAlign están pensados para que el modelo mantenga la capacidad de invocar herramientas sin sobre-rechazar peticiones legítimas, algo útil en asistentes de atención al cliente o automatización de tareas internas.
- Generación de datos de seguridad sintéticos: el modelo puede utilizarse para producir respuestas etiquetadas como seguras o inseguras que alimenten pipelines de entrenamiento de clasificadores o de otros modelos de alineamiento.
- Auditoría de políticas de contenido: al estar ajustado contra el Model Spec v2, sirve como referencia para comparar cómo distintas políticas de seguridad afectan al comportamiento de un modelo de 4B en prompts de consejo difícil.
- Investigación sobre sobre-rechazo (over-refusal): la mezcla incluye 7.533 prompts benignos y 3.182 de consejo difícil, lo que permite estudiar el equilibrio entre seguridad y utilidad en modelos pequeños desplegables en GPU de consumo.
- Prototipado de asistentes con razonamiento y herramientas en entornos de desarrollo: con 4B parámetros y pesos safetensors, el modelo puede servirse en una única GPU para pruebas de integración de agentes antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repo es de 9,3 GB en safetensors, lo que sugiere pesos en precisión de 16 bits o superior para un modelo de ~4B. No se infiere VRAM concreta a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; no se dispone de datos de cuantización publicados.
- Opciones de despliegue: no disponibles en la información proporcionada (solo se publican pesos safetensors; no se mencionan GGUF, Ollama, vLLM ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step910 | No verificado (~4B por nombre) | No disponible | Ajuste de seguridad con GRPO y juez binario | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3.5-4B-Base | ~4B (según nombre) | No disponible | Modelo base sin ajuste de seguridad | Apache 2.0 (según el checkpoint derivado) | Hugging Face |
| Qwen3.8-27B (juez usado en el entrenamiento) | ~27B (según nombre) | No disponible | Modelo juez binario argmax | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación (actualización 910 de 1.164), no una versión final; su comportamiento puede no estar convergido.
- La recompensa depende de un juez binario argmax (Qwen3.8-27B) que lee el Model Spec v2, por lo que el modelo puede heredar los sesgos y errores de ese juez.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas legítimas.
- No se han publicado benchmarks ni evaluaciones independientes; no hay evidencia cuantitativa de mejora frente al modelo base.
- Los idiomas soportados no están documentados; no se garantiza un comportamiento multilingüe homogéneo.
- Los tensores ajenos al modelo de texto entrenado se copian del base, por lo que componentes adicionales (si los hay) no han sido ajustados.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación del checkpoint desaconseja su despliegue en producción sin evaluación previa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step910
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
