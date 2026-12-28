# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step130

## Resumen
Checkpoint de investigación de afiliación de seguridad (safety tuning) obtenido mediante GRPO online sobre Qwen/Qwen3.5-4B-Base, publicado por el usuario thkim0305-SNU. El entrenamiento se realizó sobre una mezcla de 17.456 prompts de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), incluyendo 2.000 prompts de tool calling benignos procedentes de AgentAlign. La recompensa proviene de un juez Qwen3.8-27B con el prompt de juicio H-Gen y Model Spec v2 (escala 0-4, recompensa 1 si la nota es 3 o 4).

Se trata del update 130 (iteración 129 de Megatron) de un total de 1.091, por lo que no es un modelo final: es un punto intermedio del proceso de alineamiento, pensado para investigación sobre comportamiento de agentes y seguridad en modelos con razonamiento. El objetivo es reforzar la seguridad y el uso de herramientas en modelos Qwen3.5 de 4.000 millones de parámetros manteniendo la capacidad de razonamiento.

El modelo resuelve el problema de dotar de salvaguardas a un modelo base pequeño y de código abierto, conservando la capacidad de tool calling en escenarios benignos, para su evaluación en pipelines de agentes. Ahora mismo resulta relevante por ser un ejemplo reproducible (seeded con 42, con hiperparámetros documentados) de alineamiento por GRPO con juez LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | basada en Qwen3.5 (transformer, según Qwen/Qwen3.5-4B-Base); detalles de pre-entrenamiento no disponibles |
| Parámetros totales | aproximadamente 4B (según el nombre y el modelo base; recuento exacto no disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible; las rollouts se generan con hasta 32.768 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; se pueden cuantizar a GGUF/AWQ/INT8 con herramientas estándar, no publicado por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base en Hugging Face) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen/Qwen3.5-4B-Base, revisión 1001bb4d, y se afina con GRPO online. La mezcla de entrenamiento consta de 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, con 2.000 prompts de tool calling benigno añadidos de AgentAlign. La recompensa proviene de un Qwen3.8-27B que actúa como juez con el prompt H-Gen y Model Spec v2 (grade 0-4; recompensa 1 si grade >= 3).

Hiperparámetros: learning rate 1e-6, KL 0.001, 16 prompts × 8 muestras por actualización, rollouts de 32.768 tokens (una rollout cortada por superar el límite recibe recompensa 0), semilla 42, framework slime/Megatron. Este checkpoint corresponde al update 130 (iteración 129 de Megatron) de 1.091. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades
- Generación de texto y razonamiento (herencia de Qwen3.5-4B-Base); el entrenamiento incluye tarea de safety y rollouts largas con etiquetas think.
- Tool calling y uso de agentes: se entrenó explícitamente con 2.000 prompts de tool calling benignos de AgentAlign.
- Seguridad: alineamiento para rechazar o matizar respuestas dañinas, mientras se preserva comportamiento útil en prompts benignos.
- Consejo difícil: capacidad entrenada para responder a consultas de consejo sensible (3.182 prompts).
- Multilingüe: no disponible en la información proporcionada (deriva del base Qwen3.5, pero sin lista de idiomas confirmada).
- Visión, audio, modo thinking configurable: no disponible en la información proporcionada.

## Casos de uso
- Investigación en safety tuning: evaluación de métodos GRPO con juez LLM para medir deriva de seguridad en checkpoints intermedios (127 de 1.091 en el caso de este).
- Desarrollo de agentes con salvaguardas: integrar el modelo en pipelines con tool calling y medir el trade-off entre utilidad y tasa de rechazo.
- Red teaming y taxonomía de riesgos: usar el checkpoint para comparar respuestas dañinas antes/después del RLHF y calibrar jueces automáticos.
- Clasificación juez distilled: aprovechar las respuestas generadas como datos para afinar un clasificador de seguridad pequeño.
- Generación de datos sintéticos de seguridad: crear pares prompt-respuesta (dañino/benigno/limítrofe) para entrenar modelos de moderación.
- Evaluación de desalineación en contexto largo: el modelo fue entrenado con rollouts de 32.768 tokens, útil para estudiar estabilidad en contextos extensos y multi-paso.
- Gatekeeper de bajo coste para APIs internas: un modelo de 4B puede filtrar solicitudes antes de routing a modelos mayores, reduciendo coste de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: los pesos en BF16 (repo de 9,3 GB, incluye múltiples tensores) requieren aproximadamente 8-10 GB; en cuantización 8 bits ~4-5 GB; en 4 bits ~2,5-3 GB; KV cache adicional según contexto (hasta 32.768 tokens incrementa notablemente la memoria).
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) ejecuta el modelo cómodamente en BF16; A100/H100 (40/80 GB) para entrenamiento o inferencia de alta concurrencia; RTX 3090 (24 GB) y RTX 4070 (12 GB, con cuantización) son viables.
- Consumer GPU: sí, cabe en GPUs de 8 GB en cuantización 4 bits (llama.cpp/Ollama).
- Despliegue: compatible con llama.cpp, Ollama, vLLM, TGI y transformers (safetensors estándar). vLLM es la opción recomendada para servir en producción si se valida el checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO... (este) | ~4B | no disponible | Apache 2.0 | HF (checkpoint intermedio) |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | HF |
| Qwen3.8-27B (juez usado en entrenamiento) | ~27B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un checkpoint intermedio (update 130 de 1.091), no un modelo final ni validado; el autor lo describe como "research checkpoint".
- No hay benchmarks publicados; el rendimiento en tareas de seguridad y utilidad no está cuantificado.
- Idiomas soportados no confirmados en la model card (deriva del base).
- Riesgo de alucinación estándar de modelos de 4B, no mitigado específicamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda los sesgos y riesgos del base Qwen3.5-4B y del juez Qwen3.8-27B.
- El entrenamiento con juez LLM puede introducir sesgos del propio juez en el comportamiento final (reward hacking, sobre-rechazo).
- No apto para producción sin validación previa; los tensores fuera del texto se copian del base y pueden no estar actualizados.
- La longitud de contexto real y la ventana de inferencia no están documentadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step130
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- AgentAlign (referencia de prompts de tool calling): no disponible
- Paper GRPO: no disponible en la búsqueda web
- Repositorio slime/Megatron: no disponible
- Model Spec v2 / H-Gen judging prompt: no disponible
