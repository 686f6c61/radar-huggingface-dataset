# ovi-distill/qwen3-distillation-students

## Resumen

`qwen3-distillation-students` es un repositorio de artefactos de investigación publicado por el proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje. No es un modelo único, sino una colección de ejecuciones de entrenamiento (runs) que contienen estudiantes destilados a partir de modelos Qwen3 de distintos tamaños (0.6B, 1.7B y 4B) usando profesores como Qwen3-14B o una variante de Qwen3-4B con RL en matemáticas.

El propósito declarado es permitir la reevaluación de los experimentos del proyecto: comparar variantes de destilación densa directa (OVI) frente a baselines como GKD, con distintas tasas de aprendizaje, semillas y configuraciones de corrección de recompensa. Los autores indican explícitamente que estos artefactos no están ajustados para ningún uso práctico.

Su relevancia es metodológica: ofrece pesos intermedios y finales de estudiantes destilados en formato Hugging Face (safetensors) junto con estados de entrenamiento (críticos aprendidos, configuración FSDP, metadatos LoRA), lo que permite reproducir y analizar el comportamiento de técnicas de destilación on-policy en modelos Qwen3 pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3; detalles específicos no disponibles) |
| Parámetros totales | 0.6B, 1.7B o 4B según la ejecución (modelos estudiante Qwen3) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en float32 o bfloat16 según el run) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estructura `global_step_<N>/actor/huggingface/`), más estados de entrenamiento en `.pt` y `.json` |

## Arquitectura y entrenamiento

Los estudiantes son modelos Qwen3 de 0.6B, 1.7B y 4B, cargados con `AutoModelForCausalLM`. El entrenamiento se realiza mediante destilación on-policy con distintas variantes algorítmicas: `ovi_dense` (destilación densa directa del proyecto OVI), `gkd_rkl_topk` y `gkd_fkl_topk` (baselines GKD con divergencia KL reversa o forward sobre top-k), y `pg_rkl_k1` (variante de policy gradient). Algunas ejecuciones incorporan corrección de recompensa (`rcorrect`), críticos aprendidos (`q_head.pt`, `value_critic.pt`), o mecanismos de guarda (`fklcritic_guard`, `vopd`, `exopd`).

Los profesores utilizados son Qwen3-14B (para estudiantes de 0.6B y 1.7B en tareas AIME) y `Keven16/Qwen3-4B-Non-Thinking-RL-Math-Step500` (para estudiantes de 4B en tareas de matemáticas RL). Las tasas de aprendizaje varían entre 1e-5 y 1e-3 según el run. Los pesos se escribieron originalmente en float32 y muchos fueron convertidos a bfloat16 tras la evaluación; el `config.json` declara bfloat16 en ambos casos, por lo que el dtype real debe leerse de la cabecera del safetensors. Se usó FSDP para el entrenamiento distribuido y LoRA en algunas ejecuciones (fusionado al exportar).

## Capacidades

- Generación de texto autoregresiva heredada de los modelos base Qwen3.
- Razonamiento matemático (los experimentos se centran en AIME y matemáticas RL).
- Capacidad de modo "thinking" heredada de Qwen3 (los profesores incluyen variantes Non-Thinking).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: no disponibles explícitamente, aunque heredadas del modelo base Qwen3.

## Casos de uso

- Reevaluación de experimentos de destilación: cargar cada run con `AutoModelForCausalLM.from_pretrained` usando el subfolder correspondiente para medir precisión en AIME u otros benchmarks matemáticos y comparar variantes OVI frente a GKD.
- Análisis de técnicas on-policy: inspeccionar los críticos aprendidos (`q_head.pt`, `value_critic.pt`) y los metadatos LoRA para estudiar cómo afecta la corrección de recompensa al comportamiento del estudiante.
- Reproducción de curvas de entrenamiento: los checkpoints por `global_step` permiten analizar la evolución de la destilación a lo largo del entrenamiento.
- Investigación sobre eficiencia de destilación: comparar estudiantes de 0.6B, 1.7B y 4B destilados desde un mismo profesor de 14B para estudiar el escalado de la transferencia de conocimiento.
- Estudio de hiperparámetros: los runs con distintas tasas de aprendizaje (1e-5 a 1e-3) y semillas (s0, s1, s2) permiten analizar sensibilidad y varianza.
- Base para experimentos propios: partir de un estudiante destilado como inicialización para fine-tuning posterior en tareas matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según tamaño y precisión):
  - Qwen3-0.6B en bfloat16: aproximadamente 1.5-2 GB.
  - Qwen3-1.7B en bfloat16: aproximadamente 3.5-4 GB.
  - Qwen3-4B en bfloat16: aproximadamente 8-9 GB.
  - En float32, duplicar aproximadamente las cifras anteriores.
- GPU recomendadas: cualquier GPU con suficiente VRAM; los modelos de 0.6B y 1.7B caben en GPUs consumer (RTX 3060 12 GB, RTX 4070, RTX 4090). El de 4B cabe en RTX 4090 y en GPUs de 12 GB o más en bfloat16.
- Opciones de despliegue: `transformers` (formato nativo safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-distillation-students (este repo) | 0.6B / 1.7B / 4B | no disponible | Apache 2.0 | Hugging Face (artefactos de investigación) |
| Qwen/Qwen3-0.6B | 0.6B | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) |

La comparación relevante es contra los modelos base Qwen3 originales, de los que estos estudiantes derivan. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Los autores declaran explícitamente que estos artefactos no están ajustados para ningún uso; son material de investigación para reevaluación.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; heredados presumiblemente de los modelos base Qwen3.
- El dtype real de los pesos puede ser float32 o bfloat16 pese a que `config.json` declara bfloat16 en ambos casos; debe verificarse en la cabecera del safetensors antes de usar.
- Algunas ejecuciones no completaron sus shards de reanudación FSDP (`*_world_size_*_rank_*.pt`), lo que puede afectar a la reproducibilidad exacta.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de artefactos de investigación sin ajuste, no se recomienda su despliegue en producción.
- No hay información sobre idiomas soportados ni longitud de contexto específica de estos estudiantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/qwen3-distillation-students
- Modelo profesor (Qwen3-14B): https://huggingface.co/Qwen/Qwen3-14B
- Modelo profesor RL Math: https://huggingface.co/Keven16/Qwen3-4B-Non-Thinking-RL-Math-Step500
- Modelos base estudiante: https://huggingface.co/Qwen/Qwen3-0.6B , https://huggingface.co/Qwen/Qwen3-1.7B , https://huggingface.co/Qwen/Qwen3-4B
