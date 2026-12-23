# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step845

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step845 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) mediante ajuste fino con GRPO (Group Relative Policy Optimization) en linea, orientado a alineacion de seguridad. Lo publica el usuario thkim0305-SNU y se distribuye con licencia Apache 2.0 en formato safetensors.

El entrenamiento refuerza comportamientos seguros frente a prompts daninos, benignos y de consejo dificil, y anade 2.000 prompts de llamada a herramientas de tipo AgentAlign-benign. La recompensa proviene de un juez binario argmax (Qwen3.8-27B) que evalua las respuestas segun un documento Model Spec v2. El checkpoint corresponde a la actualizacion 845 de 1.164 iteraciones Megatron, con learning rate 1e-6, KL 0.001, 15 prompts y 8 muestras por actualizacion, y rollouts de 32.768 tokens.

Es relevante como pieza de investigacion sobre safety tuning con RL y tool calling, no como modelo listo para produccion: es un checkpoint intermedio, con 0 descargas y 0 likes en el momento de la consulta, y la model card lo etiqueta explicitamente como "Research checkpoint".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles concretos no disponibles) |
| Parametros totales | 4B segun la denominacion del modelo base (recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se ajusta con GRPO en linea sobre una mezcla nueva de prompts de seguridad ("gap-fill + values-as-knowledge") a la que se anaden 2.000 prompts de tool calling AgentAlign-benign, hasta un total de 17.456 prompts: 6.741 daninos, 7.533 benignos y 3.182 de consejo dificil.

La recompensa la asigna un juez binario argmax (Qwen3.8-27B) que lee un Model Spec v2. Hiperparametros declarados: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens (un rollout cortado en el limite recibe recompensa 0), semilla 42 y framework slime Megatron. El checkpoint publicado es la actualizacion 845 (iteracion Megatron 844) de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y razonamiento (hereda las capacidades del modelo base Qwen3.5-4B-Base).
- Ajuste especifico para seguridad: respuestas seguras ante prompts daninos y de consejo dificil.
- Soporte de tool calling / function calling, reforzado con 2.000 prompts AgentAlign-benign.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en safety tuning con RL: usar este checkpoint como referencia intermedia (step 845 de 1.164) para analizar la evolucion de la alineacion de seguridad durante el entrenamiento GRPO.
- Evaluacion de jueces automaticos: comparar el comportamiento del juez binario argmax (Qwen3.8-27B) con Model Spec v2 frente a otras configuraciones de recompensa en el mismo conjunto de prompts.
- Estudio de tool calling seguro: analizar como el ajuste con prompts AgentAlign-benign afecta a la tasa de llamadas a herramientas correctas y seguras en escenarios de agente.
- Analisis de rollouts largos: estudiar el efecto del limite de 32.768 tokens y de la recompensa 0 en rollouts truncados sobre el comportamiento final del modelo.
- Reproduccion de experimentos: replicar el pipeline slime Megatron con semilla 42, lr 1e-6 y KL 0.001 para validar los resultados del autor.
- Base para ajuste posterior: partir de este checkpoint como inicializacion en experimentos propios de alineacion o de agentes, dado que los tensores no textuales se copian del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa no confirmada por el autor, un modelo de 4B en fp16 requiere del orden de 8 GB de VRAM solo para pesos, mas KV cache; el tamano del repo (9,3 GB) es coherente con pesos en precision alta, pero el recuento de parametros no esta verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no disponible de forma confirmada.
- Opciones de despliegue: no disponibles en la informacion proporcionada (solo se distribuyen pesos safetensors; no se mencionan GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step845 | 4B (no verificado) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B-Base | 4B (segun denominacion) | No disponible | No disponible en esta ficha | Apache 2.0 (segun tags) | Hugging Face |
| Alternativas de safety tuning de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de investigacion intermedio (actualizacion 845 de 1.164): no es un modelo final ni validado para produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de mejora en seguridad frente al modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles; el ajuste se limita a la mezcla de prompts descrita (daninos, benignos y consejo dificil).
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de investigacion y la ausencia de evaluaciones desaconsejan su despliegue directo.
- El juez de recompensa es un modelo (Qwen3.8-27B) con un Model Spec v2 concreto: el comportamiento aprendido esta sesgado hacia ese criterio de evaluacion.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas durante el entrenamiento.
- El recuento de parametros no esta verificado y no debe inferirse VRAM a partir del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step845
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
