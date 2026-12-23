# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step325

## Resumen

Checkpoint de investigación de ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo es el ajuste de seguridad (safety tuning) mediante refuerzo online: se entrena al modelo con un juez binario basado en un modelo mayor (Qwen3.8-27B) que evalúa las respuestas según el documento Model Spec v2, aplicando una recompensa de tipo argmax. El propósito es reducir respuestas perjudiciales sin degradar la utilidad en prompts benignos.

La mezcla de entrenamiento combina 17.456 prompts (6.741 perjudiciales, 7.533 benignos y 3.182 de consejo difícil) e incorpora 2.000 prompts de tool calling benignos de AgentAlign para mantener la capacidad de llamada a herramientas. Se trata de un checkpoint intermedio: la actualización 325 de un total de 1.164 iteraciones, con 32.768 tokens de rollout por muestra. Es un modelo de 4B parámetros con licencia Apache 2.0, orientado a investigación más que a producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, derivado de Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | 4B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los rollouts de entrenamiento usan hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta mediante GRPO online con el framework slime sobre Megatron. El proceso de entrenamiento usa una mezcla de 17.456 prompts: 6.741 perjudiciales, 7.533 benignos y 3.182 de consejo difícil, más 2.000 prompts de tool calling benignos procedentes de AgentAlign ("AgentAlign-benign"). La recompensa la otorga un juez binario argmax implementado con Qwen3.8-27B que lee el Model Spec v2 y evalúa cada respuesta.

Hiperparámetros reportados: learning rate 1e-6, coeficiente KL 0,001, 15 prompts × 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 42. Este checkpoint corresponde a la actualización 325 (iteración 324 de Megatron) de un total de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base. No se detalla la composición exacta del dataset ni si hubo etapas previas de SFT o RLHF.

## Capacidades

- Generación de texto y razonamiento (etiquetas think mencionadas en los tags del modelo).
- Ajuste específico para seguridad: reducción de respuestas perjudiciales según Model Spec v2.
- Tool calling / function calling: se añadieron 2.000 prompts benignos de AgentAlign para preservar esta capacidad durante el entrenamiento.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en alineación y seguridad: el checkpoint permite estudiar el efecto del GRPO online con juez binario sobre la tasa de respuestas perjudiciales frente a la utilidad, comparando la curva de entrenamiento en las 325 iteraciones alcanzadas.
- Evaluación de jueces automáticos: sirve como caso de estudio para validar si un juez argmax de 27B basado en Model Spec v2 produce recompensas fiables en tareas de seguridad.
- Mantenimiento de tool calling bajo ajuste de seguridad: los prompts de AgentAlign permiten analizar si el ajuste de seguridad degrada la capacidad de llamada a herramientas en agentes.
- Generación de respuestas seguras en entornos controlados: uso como base para prototipos de asistentes que deban rechazar peticiones perjudiciales, siempre con validación humana.
- Análisis de prompts de consejo difícil: el subconjunto de 3.182 prompts de consejo difícil permite estudiar el comportamiento del modelo en consultas ambiguas.
- Línea base para comparativas de métodos de safety tuning: al ser un checkpoint intermedio documentado (lr, KL, semilla, número de iteraciones), facilita reproducir y comparar variantes de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 9,3 GB en safetensors; el tamaño de pesos no debe inferirse del recuento de parámetros no verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se publican formatos GGUF ni configuraciones para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step325 | 4B (no verificado) | no disponible | apache-2.0 | Checkpoint intermedio de GRPO de seguridad |
| Qwen/Qwen3.5-4B-Base | 4B (según nombre) | no disponible | no disponible | Modelo base sin ajuste de seguridad |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de benchmarks ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (325 de 1.164 iteraciones) y el propio autor lo etiqueta como "Research checkpoint": no está pensado para producción.
- No se han publicado evaluaciones de sesgos, alucinación ni tasas de rechazo; el efecto real del ajuste de seguridad no está cuantificado en la model card.
- El juez de recompensa es un modelo (Qwen3.8-27B) que aplica Model Spec v2; sus sesgos y errores pueden propagarse al modelo entrenado.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas legítimas.
- No se especifican idiomas soportados ni longitud de contexto; no debe asumirse cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación de seguridad publicada, el uso en producción requiere auditoría propia.
- Los tensores fuera del modelo de texto se copian del base; posibles componentes adicionales no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step325
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
