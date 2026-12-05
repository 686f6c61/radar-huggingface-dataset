# shubhamrgandhi/teacher-guided-vlm-rl-luffy27-qwen9-lora-lr1e-5-kl0.04-t1.0

## Resumen

luffy27-qwen9-lora-lr1e-5-kl0.04-t1.0 es un ajuste fino del modelo vision-language Qwen/Qwen3.5-9B desarrollado por shubhamrgandhi como parte de un proyecto de investigación de curso sobre aprendizaje por refuerzo guiado por profesor (teacher-guided RL) aplicado a modelos vision-language pequeños. El modelo parte de los pesos de Qwen3.5-9B (9.409.813.744 parámetros según los safetensors del repo) y se entrena con el método LUFFY sobre problemas matemáticos del dataset DeepVision-103K, usando Qwen3.5-27B como profesor.

El objetivo es mejorar el razonamiento matemático multimodal de un modelo de 9B mediante RL con un profesor de mayor tamaño, manteniendo el codificador visual congelado y aplicando LoRA de rango 64 sobre el resto de la red. Es relevante como artefacto de investigación reproducible: la model card documenta hiperparámetros exactos, comandos de entrenamiento y resultados de evaluación sobre siete benchmarks de matemáticas y lógica, lo que permite analizar la eficacia de la destilación por RL en modelos VLM de tamaño medio.

Se trata de un artefacto de investigación de una sola semilla, no de un modelo listo para producción. El repo raíz contiene los pesos fusionados del paso 256 en safetensors, junto con los adaptadores LoRA de los pasos 128 y 256 en formato PEFT. La arquitectura y la plantilla de chat no se modifican respecto al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.5), codificador visual congelado durante el ajuste |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card remite a los términos del modelo base Qwen/Qwen3.5-9B) |
| Formato de pesos | safetensors (modelo fusionado en la raíz); PEFT/LoRA en `checkpoint-128/` y `checkpoint-256/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLM Qwen3.5-9B, que combina un codificador visual con un transformer de lenguaje. Durante el entrenamiento se congela el codificador visual y se aplica LoRA de rango 64 y alpha 128 sobre el resto de la red. El método empleado es LUFFY, una variante de RL con profesor: el estudiante (Qwen3.5-9B) genera respuestas y el profesor (Qwen3.5-27B) proporciona señal de guía. El entrenamiento se ejecutó con ms-swift 4.6.1 mediante `swift rlhf --rlhf_type grpo`.

Los datos de entrenamiento consisten en 8.192 respuestas sobre los 8.000 problemas `train_8k` de DeepVision, con 32 respuestas por paso y 256 pasos totales. Se usó tasa de aprendizaje constante de 1e-5, penalización KL de 0,04 respecto al checkpoint inicial, muestreo del estudiante con temperatura 1,0, top_p 0,8, top_k 20 y 4 respuestas por problema, con un máximo de 8.192 tokens nuevos por respuesta. La semilla fue 20261122. El modelo se entrenó y evaluó en modo non-thinking, con la respuesta final encerrada en `\boxed{...}`.

## Capacidades

- Generación de texto y razonamiento matemático multimodal: resuelve problemas que combinan imagen y enunciado matemático.
- Razonamiento sobre diagramas, figuras geométricas y gráficos presentes en los problemas de DeepVision.
- Respuesta en formato estructurado con la solución final en `\boxed{...}`.
- Procesamiento image-text-to-text según el pipeline declarado en Hugging Face.
- Modo non-thinking exclusivamente; no se documenta soporte de modo thinking.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del razonamiento interno de resolución de problemas.
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Investigación en RL guiado por profesor: sirve como punto de comparación reproducible para estudiar cómo un profesor de 27B mejora a un estudiante de 9B en tareas matemáticas multimodales, con hiperparámetros y logs completos.
- Evaluación de destilación por RL en VLMs pequeños: permite analizar la ganancia marginal del método LUFFY frente al modelo base en siete benchmarks de matemáticas y lógica.
- Reproducción de experimentos académicos: el repo incluye adaptadores LoRA intermedios (pasos 128 y 256) y registros de entrenamiento, lo que facilita estudiar la evolución del aprendizaje.
- Análisis de robustez en razonamiento matemático visual: con 8.016 preguntas agrupadas en la evaluación, es útil para medir tasas de truncamiento y consistencia (pass@3, pass^3).
- Docencia y formación: como ejemplo didáctico de pipeline completo de RLHF/GRPO con ms-swift sobre un VLM.
- Estudio de tasas de truncamiento: el 17,3% de truncamiento en DV val y el 18,7% en MathVision son datos útiles para investigar límites de longitud de generación en razonamiento matemático.

## Benchmarks y rendimiento

Pass@1 sobre 3 respuestas muestreadas por pregunta (temperatura 0,7, modo non-thinking, máximo 8.192 tokens nuevos). Valores en porcentaje.

| Benchmark | Preguntas | Pass@1 | Pass@3 | Pass^3 | Truncado | Base Qwen3.5-9B pass@1 |
|---|---|---|---|---|---|---|
| DV val | 500 | 61,2 ± 0,9 | 75,0 | 47,8 | 17,3 | 59,5 |
| DV test | 1.000 | 65,3 ± 1,0 | 80,5 | 50,1 | 14,6 | 61,8 |
| MathVerse | 788 | 76,0 ± 0,4 | 82,0 | 69,0 | 4,8 | 75,8 |
| MathVision | 3.040 | 62,7 ± 0,3 | 74,7 | 50,7 | 18,7 | 61,7 |
| WeMath | 1.740 | 87,9 ± 0,3 | 93,9 | 81,4 | 2,1 | 87,2 |
| LogicVista | 448 | 68,5 ± 1,6 | 80,6 | 56,0 | 2,5 | 69,6 |
| MMK12 | 500 | 88,3 ± 1,3 | 93,2 | 82,8 | 4,8 | 86,5 |
| Todos (8.016 agrupadas) | 8.016 | 71,6 ± 0,2 | no disponible | no disponible | no disponible | 70,5 |

La mejora agregada es de 1,1 puntos porcentuales sobre el modelo base. En LogicVista el modelo ajustado rinde ligeramente por debajo del base (68,5 frente a 69,6).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 19 GB solo para pesos (9.409.813.744 parámetros), más overhead de activaciones y del codificador visual; en la práctica se recomienda al menos 24 GB.
- En cuantización de 8 bits: en torno a 10-11 GB de pesos; en 4 bits: en torno a 5-6 GB, aunque no se publican pesos cuantizados en el repo.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o L40S para inferencia en precisión completa; RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 o en GPUs de 16 GB con cuantización, siempre que se disponga de pesos cuantizados generados por el usuario.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF; endpoints_compatible está marcado en los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 agregado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luffy27-qwen9-lora (este) | 9,4B | no disponible | 71,6 (8.016 preguntas) | no disponible (ver base) | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | 70,5 (8.016 preguntas) | no disponible | Hugging Face |
| Qwen3.5-27B (profesor) | 27B (aprox.) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros VLMs comparables en la información proporcionada; la comparación se limita al modelo base y al profesor empleado en el entrenamiento.

## Limitaciones y advertencias

- Artefacto de investigación de un proyecto de curso: solo se evaluó en siete benchmarks de matemáticas y lógica; no hay garantías de comportamiento fuera de ese dominio.
- Entrenado con una única semilla; las diferencias pequeñas de puntuación entre ejecuciones no son fiables estadísticamente.
- Tasa de truncamiento elevada en algunos benchmarks (17,3% en DV val, 18,7% en MathVision), lo que indica que una parte de las respuestas agota el límite de 8.192 tokens.
- Solo modo non-thinking; no se documenta comportamiento en modo thinking.
- Licencia y términos de uso no especificados en la ficha; remiten al modelo base Qwen/Qwen3.5-9B, que debe consultarse antes de cualquier uso comercial.
- Idiomas soportados no documentados; el entrenamiento se centró en problemas matemáticos de DeepVision, sin información sobre cobertura multilingüe.
- Riesgo de alucinación inherente a modelos de lenguaje, no cuantificado en esta ficha.
- Sesgos conocidos: no documentados.
- Los `adapter_config.json` de los checkpoints LoRA apuntan a rutas del clúster de entrenamiento; es necesario reajustar `base_model_name_or_path` a `Qwen/Qwen3.5-9B` para cargarlos.
- No se subieron estados de optimizador, scheduler ni generador aleatorio, por lo que la reproducción exacta del entrenamiento no es posible con los ficheros publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shubhamrgandhi/teacher-guided-vlm-rl-luffy27-qwen9-lora-lr1e-5-kl0.04-t1.0
- Dataset card con catálogo de ejecuciones, resultados y estructura de ficheros: https://huggingface.co/datasets/shubhamrgandhi/teacher-guided-vlm-rl-eval-logs
- Código del proyecto: https://github.com/shubhamrgandhi/teacher-guided-vlm-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
