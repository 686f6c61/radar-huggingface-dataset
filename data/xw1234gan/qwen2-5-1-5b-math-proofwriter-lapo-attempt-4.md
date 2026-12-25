# xw1234gan/qwen2.5-1.5b-math-proofwriter-lapo-attempt-4

## Resumen

`qwen2.5-1.5b-math-proofwriter-lapo-attempt-4` es un adaptador LoRA publicado por el usuario xw1234gan sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`). No es un modelo completo: el repositorio contiene únicamente pesos de adaptador en formato safetensors (0,4 GB en total) y el autor indica explícitamente que no incluye el modelo base.

El adaptador se entrenó con el método LAPO sobre una mezcla equilibrada (50/50) de dos conjuntos de datos: el dataset MATH y ProofWriter en su variante OWA con profundidad 5. El objetivo es doble: mejorar el razonamiento matemático y el razonamiento lógico multi-paso del modelo base de 1,5 mil millones de parámetros.

Su relevancia es limitada pero concreta: se trata de un experimento reproducible con manifiesto de configuración completo, trazabilidad en Weights & Biases y una configuración de RL deliberadamente conservadora (80 pasos de optimizador, rango LoRA 16, backbone congelado). Es útil como referencia metodológica para quien quiera replicar o auditar un pipeline LAPO con múltiples dominios, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-1.5B-Instruct) con adaptadores LoRA de rango 16 |
| Parametros totales | 1,5 mil millones en el modelo base; adaptador LoRA de rango 16 sobre los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj (alpha 32, dropout 0,0) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card no lo declara; la generación de evaluación se limitó a `max_new_tokens=512`) |
| Tipos de cuantizacion | No disponible (`hp-quantization-none` en el entrenamiento; el adaptador se guarda en bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en el repositorio; el autor remite a las licencias y restricciones originales del modelo base y de los datasets |
| Formato de pesos | safetensors (adaptadores LoRA en `actor/` y `reference/`, más `policy.json` y `experiment_manifest.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-1.5B-Instruct. El entrenamiento aplica LAPO (un método de optimización de política con grupo de muestreo, `group_size=4`, y mezcla de dos políticas) sobre una recompensa mixta al 50 % entre MATH y ProofWriter OWA depth-5. El backbone y el modelo de referencia permanecen congelados (`backbone_frozen=true`, `reference_frozen=true`), por lo que solo se actualizan los adaptadores LoRA.

La configuración destacada incluye: 20 pasos externos, 256 prompts por paso externo, `outer_steps` × `prompts_per_outer_step` = 80 actualizaciones de optimizador, `lr=1e-5` con AdamW (`betas=0,9-0,95`, `wd=0,0`), gradiente con `cliprange=0,2`, bfloat16, `attn_implementation=sdpa` y gradiente por el backbone con checkpointing activado. La evaluación se realiza cada paso externo con 500 ejemplos por dataset y pesos 0,5/0,5. También hay evaluación por muestreo (`k=4`, temperatura 1,0, semilla base 1000042) solo al final del entrenamiento. El orden de prompts alterna entre MATH y ProofWriter en su orden nativo. Se guardan checkpoints al 25 %, 50 %, 75 % y 100 %, con peso asignado a `training_size=768` en la fase SFT y `outer_steps` en la fase de optimización de política. No se menciona RLHF ni DPO; la componente de alineación es implícita en el pipeline LAPO.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, orientado a problemas de tipo MATH.
- Razonamiento lógico multi-paso sobre aserciones y reglas, orientado a la tarea ProofWriter OWA hasta profundidad 5.
- Conversación multi-turno heredada del modelo base Qwen2.5-1.5B-Instruct (el chat template está desactivado en el entrenamiento: `chat_template=false`).
- Generación con parada por cadenas específicas (`stop-answer`), útil para tareas que exigen respuesta explícita.
- No hay evidencia de soporte de tool calling ni de function calling en la información proporcionada.
- No hay evidencia de capacidades de agente, razonamiento multi-paso con herramientas, visión ni audio.
- Capacidades multilingües: no disponibles (no se declara en la model card).

## Casos de uso

- Evaluación metodológica de LAPO: el repositorio incluye `experiment_manifest.json`, `policy.json` y checkpoints del 25, 50, 75 y 100 %, lo que permite auditar la curva de entrenamiento sin reproducir el pipeline desde cero.
- Investigación sobre mezcla de dominios matemático y lógico: útil para estudiar si un adaptador LoRA de rango 16 puede mejorar simultáneamente MATH y ProofWriter sin degradar el modelo base.
- Referencia para ablaciones de hiperparámetros: la configuración congelada (lr, cliprange, group size, pesos de recompensa) sirve como línea base reproducible en experimentos de RL con verificación de recompensa.
- Pruebas de decodificación con parada basada en cadenas: `stop-answer` y `retain_stop_string=true` permiten comprobar el comportamiento de generación en tareas que requieren respuestas delimitadas.
- Diagnóstico de política actor-only: el subdirectorio `actor/` permite inferencia con el adaptador LoRA sobre el base fijado, útil para verificar que la política entrenada se comporta de forma distinta a la referencia congelada en `reference/`.
- Prototipado de asistentes matemáticos especializados: sobre el base Qwen2.5-1.5B-Instruct, el adaptador puede servir como punto de partida para demostraciones de resolución de problemas de razonamiento sobre datos MATH, siempre que se apliquen las licencias del base y de los datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación (500 ejemplos por dataset, evaluación codiciosa y evaluación por muestreo con `k=4`, temperatura 1,0, seed 1000042), pero no reporta métricas numéricas finales.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,4 GB; el modelo base Qwen2.5-1.5B-Instruct en bfloat16 requiere aproximadamente 3 GB de pesos, más memoria KV cache. No se dispone de mediciones propias.
- GPU recomendadas: una GPU con al menos 8 GB de VRAM (RTX 3060/4060, RTX 4090) es suficiente para el base en bfloat16 o fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en bfloat16/fp16, y en configuraciones cuantizadas en GPU de 4-6 GB (cuantización no probada en este repositorio).
- Opciones de despliegue: el adaptador se puede cargar sobre el base con `transformers` + PEFT; vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador concreto, aunque podrían aplicarse al base cuantizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas en la información disponible. A continuación se comparan características estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen2.5-1.5b-math-proofwriter-lapo-attempt-4 | 1,5B base + LoRA | no disponible | no disponible | Hugging Face (adaptador) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (base) |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: no funciona sin cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct en la revisión `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.
- No se debe fusionar `actor/` y `reference/`: el autor advierte explícitamente que la política depende del logit-mixing descrito en `policy.json`.
- El entrenamiento fue de 80 actualizaciones de optimizador sobre un backbone congelado con 1 GPU; no hay evidencia de convergencia más allá de lo registrado en W&B.
- El chat template está desactivado durante el entrenamiento, lo que puede degradar el formato conversacional respecto al base.
- El modelo no reporta métricas de benchmarks; no se puede asumir mejora sobre el base sin replicar la evaluación.
- No se establece licencia propia: el uso queda sujeto a las licencias del modelo base y de los datasets MATH y ProofWriter, cuyos términos deben revisarse antes de uso comercial.
- Riesgo de alucinación heredado del modelo base y del ajuste sobre tareas de razonamiento; sin evaluación humana ni pruebas de robustez.
- No hay datos sobre sesgos, idiomas soportados ni latencia real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xw1234gan/qwen2.5-1.5b-math-proofwriter-lapo-attempt-4
- Run de Weights & Biases: https://wandb.ai/xigan-uc-san-diego/lapo-lora/runs/2d20b99c0571fe6e8e4684e7dd352214f6da4064455013c9125c341fd6760cdd-a01
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MATH: https://huggingface.co/datasets/maxwell-jia/math
- Dataset ProofWriter: https://huggingface.co/datasets/alexdeath53/proofwriter-source
