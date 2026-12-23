# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step65

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step65 es un checkpoint de investigación publicado por thkim0305-SNU que aplica aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El objetivo es el ajuste de seguridad (safety tuning) mediante un juez binario argmax (Qwen3.8-27B) que evalúa las respuestas según un documento de especificación de comportamiento ("Model Spec v2"). Se trata del paso 65 de un total de 1.164 actualizaciones de un entrenamiento online GRPO.

El entrenamiento utiliza una mezcla de 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, e incorpora 2.000 prompts de tool calling benignos procedentes de AgentAlign. Los rollouts tienen una longitud máxima de 32.768 tokens, con recompensa 0 si se cortan en el límite. El checkpoint está pensado como material de investigación, no como modelo listo para producción, y su relevancia radica en documentar una metodología reproducible de safety tuning con RL y recompensa basada en juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), inferida del modelo base; detalles internos no disponibles |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) |
| Etiquetas | safety, grpo, reasoning |
| Tamano del repo | 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta mediante GRPO online con el framework slime sobre Megatron. La recompensa proviene de un juez binario argmax implementado con Qwen3.8-27B que lee el documento Model Spec v2 y decide si la respuesta cumple o no. La mezcla de prompts de seguridad combina "gap-fill" y "values-as-knowledge" con 2.000 prompts adicionales de tool calling benigno de AgentAlign, sumando 17.456 prompts en total (6.741 dañinos, 7.533 benignos, 3.182 de consejo difícil).

Los hiperparámetros documentados son: learning rate 1e-6, coeficiente KL 0.001, 15 prompts por actualización con 8 muestras cada uno, rollouts de hasta 32.768 tokens (recompensa 0 si se truncan), semilla 42. Este checkpoint corresponde a la actualización 65 (iteración 64 de Megatron) de un total de 1.164. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se documentan innovaciones arquitectónicas propias; la contribución es metodológica (esquema de recompensa con juez y mezcla de datos).

## Capacidades

- Generación de texto y razonamiento (etiqueta "reasoning" en el modelo).
- Safety tuning orientado a reducir respuestas dañinas según Model Spec v2.
- Manejo de prompts benignos de tool calling (integrados vía AgentAlign).
- Capacidad de seguir instrucciones de consejo difícil (categoría "difficult advice" en el dataset).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación de metodologías de safety tuning: el checkpoint sirve como referencia reproducible para comparar esquemas de recompensa con juez binario frente a RLHF o DPO clásicos en modelos de 4B.
- Investigación en alineación con RL: permite estudiar la evolución de la política a lo largo de 1.164 actualizaciones analizando checkpoints intermedios como este (paso 65).
- Análisis de trade-off seguridad/utilidad: al incluir 7.533 prompts benignos y 2.000 de tool calling, el modelo permite medir si el ajuste de seguridad degrada capacidades de uso legítimo.
- Estudio de agentes con tool calling seguro: los prompts de AgentAlign permiten evaluar si el modelo mantiene la capacidad de invocar herramientas sin caer en usos dañinos.
- Benchmarking de jueces automáticos: útil para validar la fiabilidad de un juez argmax (Qwen3.8-27B) como señal de recompensa en RL.
- Base para experimentos de continuación de entrenamiento: al ser un checkpoint intermedio, se puede reanudar o comparar con el paso final una vez publicado.
- Análisis de robustez ante prompts de consejo difícil: la categoría específica de 3.182 prompts permite estudiar el comportamiento en solicitudes ambiguas o sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El tamaño del repo (9,3 GB) sugiere pesos en precisión alta (posiblemente bf16/fp16 para un modelo de ~4B), pero el autor advierte que no se infiera el tamaño a partir del recuento de parámetros; la estimación de VRAM no está confirmada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de la clase 4B en bf16 suele caber en GPUs de 16-24 GB, pero no hay datos oficiales en la ficha.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step65 | No disponible (base 4B) | No disponible | Safety tuning con GRPO y juez binario | Apache 2.0 | Hugging Face (checkpoint de investigación, 0 descargas) |
| Qwen/Qwen3.5-4B-Base | Clase 4B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face (oficial) |
| Alternativas de safety tuning de la familia Qwen | No disponible | No disponible | Safety tuning | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han identificado en la información proporcionada otros checkpoints de safety tuning directamente comparables.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (paso 65 de 1.164), no un modelo final ni validado para producción.
- No se han publicado benchmarks ni evaluaciones de seguridad independientes; el único criterio de calidad es la recompensa del juez durante el entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados; el ajuste se guía por Model Spec v2, cuya cobertura de sesgos no se detalla.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.5-4B-Base conviene verificar las condiciones del modelo base.
- Los tensores fuera del modelo de texto se copian del base, por lo que componentes no textuales no han sido ajustados.
- El truncamiento de rollouts a 32.768 tokens con recompensa 0 puede introducir sesgos en el comportamiento aprendido ante respuestas largas.
- La recompensa depende de un juez automático (Qwen3.8-27B con argmax binario), lo que puede propagar los sesgos y errores del juez al modelo ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step65
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
