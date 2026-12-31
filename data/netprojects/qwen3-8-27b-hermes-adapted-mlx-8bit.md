# netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit

## Resumen

`netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit` es una conversión a MLX en cuantización de 8 bits (afín, grupo 64) del modelo `harness-hub/Qwen3.8-27B-hermes-adapted`, que a su vez es la fusión de un adaptador LoRA entrenado con aprendizaje por refuerzo sobre `Qwen/Qwen3.8-27B`. El adaptador fue desarrollado por harness-hub para actuar como cerebro de Hermes Agent (NousResearch) en tareas de ingeniería de software y uso de terminal, y esta build lo empaqueta para Apple Silicon incluyendo el codificador de visión y la capa MTP de Qwen.

La relevancia de esta build concreta es de despliegue: permite ejecutar en Mac con 64 GB o más un modelo de 27B con capacidades de agente y visión, con un 99,2 % de coincidencia en el siguiente token respecto a bf16 y una divergencia KL de 0,0004. El repo ocupa 30,0 GB y el pico de memoria medido con un prompt de 8K tokens es de 29,7 GB. El adaptador se entrenó y evaluó con el modo de razonamiento desactivado (etiquetas think deshabilitadas), por lo que la model card recomienda mantenerlo así.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 con capa MTP (multi-token prediction) y codificador de visión; adaptador LoRA fusionado |
| Parámetros totales | 27B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; Hermes Agent requiere al menos 64.000 tokens de contexto |
| Tipos de cuantización | 8-bit afín, grupo 64 (esta build); existen builds MLX de 6, 4, 3, 2,5 bits y bf16, además de GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repo base tiene también variantes GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer Qwen3.8 de 27B con una capa MTP (multi-token prediction) y un codificador de visión, ya que la pipeline declarada es `image-text-to-text`. Sobre él se fusionó un adaptador LoRA de rango 32 y alpha 64, entrenado por harness-hub mediante aprendizaje por refuerzo con AsyncGRPO en TRL, en un checkpoint del paso 160 de 1000 planificados. El adaptador se fusionó en la revisión `09fb741` del modelo base y se convirtió a MLX con mlx-vlm, conservando tanto el codificador de visión como la capa MTP.

En cuanto a la cuantización, esta build aplica cuantización afín de 8 bits con grupo de 64 a las capas lineales. La model card reporta métricas de fidelidad frente a bf16: 99,2 % de coincidencia en el siguiente token, KL de 0,0004 y 45/50 en GSM8K con 50 preguntas. No se detallan la composición del dataset de RL ni el número de tokens de entrenamiento, que quedan remitidos a la model card del adaptador original.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat de Qwen.
- Razonamiento y modo de pensamiento opcional (etiquetas think), aunque el adaptador se entrenó y evaluó con el pensamiento desactivado.
- Capacidades de agente para tareas de ingeniería de software y terminal, integrado con Hermes Agent.
- Uso de herramientas y ejecución de tareas multi-paso en entornos de desarrollo.
- Comprensión de imágenes mediante el codificador de visión incluido (pipeline image-text-to-text).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con mlx-lm (texto), mlx-vlm (visión) y LM Studio en modo MLX.

## Casos de uso

- Agente de programación en local: servir el modelo con `mlx_lm.server` y conectarlo a Hermes Agent para resolver bugs y ejecutar comandos en terminal. El adaptador reporta mejoras de 29,4 % a 43,1 % en SWE-bench Pro (hard 51) y de 44,7 % a 58,8 % en Terminal-Bench 2.1 frente al base, con menos del 40 % de turnos y aproximadamente la mitad de tokens generados en las tareas que ambos resuelven.
- Automatización de tareas de mantenimiento de repositorios: el modelo puede inspeccionar fallos de tests y proponer parches dentro de un flujo de agente, aprovechando el contexto de al menos 64.000 tokens que exige Hermes Agent.
- Asistente de terminal para desarrolladores en Mac: ejecución local sin dependencia de la nube, con pico de memoria de 29,7 GB para prompts de 8K tokens, adecuado para equipos con 64 GB de memoria unificada o más.
- Revisión de capturas y diagramas técnicos: gracias al codificador de visión, puede analizar imágenes de errores, interfaces o esquemas junto con texto en una misma conversación.
- Evaluación de modelos de agente en investigación: la build de 8 bits ofrece una fidelidad cercana a bf16 (KL 0,0004) para reproducir resultados de benchmarks en Apple Silicon sin necesidad de GPU dedicada.
- Servidor compatible con OpenAI en red local: `mlx_lm.server` expone una API `/v1` que permite integrar el modelo en herramientas existentes (editores, scripts, LM Studio) sin reescribir clientes.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (evaluados con Hermes Agent y pensamiento desactivado):

| Benchmark | Modelo base | Con adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % |

Fidelidad de la cuantización frente a bf16 (builds MLX del mismo adaptador):

| Build | Tamaño | Coincidencia siguiente token | KL vs bf16 | GSM8K (50 preguntas) | Pico de memoria, prompt 8K |
|---|---|---|---|---|---|
| 6-bit | 23,1 GB | 98,5 % | 0,0015 | 46/50 | 23,4 GB |
| 8-bit (esta build) | 30,0 GB | 99,2 % | 0,0004 | 45/50 | 29,7 GB |
| 4-bit | 16,3 GB | 96,1 % | 0,0192 | 43/50 | 17,1 GB |
| 3-bit | 13,8 GB | 91,7 % | 0,0824 | 45/50 | 14,6 GB |
| 2,5-bit | 11,8 GB | 85,4 % | 0,2461 | 44/50 | 13,8 GB |
| bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB |

No se han publicado en la información disponible resultados de benchmarks de MMLU, HumanEval u otros estándares para esta build.

## Requisitos de hardware

- VRAM o memoria unificada: pico de 29,7 GB con un prompt de 8K tokens en esta build de 8 bits; la model card sugiere 64 GB de memoria en Mac.
- GPU recomendadas: Apple Silicon (requisito de MLX); no se indica compatibilidad con GPU NVIDIA en esta build.
- Cabe en GPU de consumo: sí, en Mac con 64 GB o más para 8 bits; para Mac de 48 GB existe la build de 6 bits (recomendada por el autor), para 32 GB la de 4 bits, y para 24 GB las de 3 y 2,5 bits.
- Opciones de despliegue: mlx-lm (`mlx_lm.server`, servidor compatible con OpenAI), mlx-vlm para visión, LM Studio en modo MLX. Existen builds GGUF del mismo adaptador para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (8-bit MLX) | 27B | no disponible (≥64K para Hermes Agent) | SWE-bench Pro 43,1 %; Terminal-Bench 2.1 58,8 %; KL 0,0004 vs bf16 | Apache 2.0 | Hugging Face, 76 descargas |
| Build 6-bit MLX del mismo adaptador | 27B | ídem | Coincidencia 98,5 % vs bf16, KL 0,0015, GSM8K 46/50 | Apache 2.0 | Hugging Face |
| Build bf16 MLX del mismo adaptador | 27B | ídem | Referencia de fidelidad; GSM8K 45/50 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | SWE-bench Pro 29,4 %; Terminal-Bench 2.1 44,7 % (con Hermes Agent) | no disponible | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con el pensamiento desactivado; activar el modo de razonamiento puede degradar el comportamiento esperado.
- El checkpoint corresponde al paso 160 de 1000 planificados, por lo que el entrenamiento está incompleto.
- La cuantización de 8 bits introduce una divergencia mínima pero no nula (KL 0,0004); en tareas sensibles conviene validar frente a bf16.
- Requiere al menos 64.000 tokens de contexto para Hermes Agent; ventanas más cortas pueden limitar el uso como agente.
- Los idiomas soportados no están documentados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; no obstante, las condiciones del modelo base Qwen no se detallan en la ficha.
- El recuento de parámetros figura como no verificado en Hugging Face y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- https://huggingface.co/Qwen/Qwen3.8-27B
- https://github.com/NousResearch/hermes-agent
- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
