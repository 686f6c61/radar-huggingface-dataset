# YuvrajSingh9886/mathy-sft-k3

## Resumen

Mathy SFT k3 es un ajuste fino supervisado (SFT) de parámetros completos sobre SmolLM2-360M-Instruct, un modelo transformer decoder-only de 361.821.120 parámetros desarrollado por HuggingFaceTB. El autor del ajuste es YuvrajSingh9886 y el objetivo declarado es mejorar el rendimiento en aritmética de enunciado verbal (word problems) mediante entrenamiento sobre GSM8K con tres demostraciones few-shot incluidas en los prompts de entrenamiento.

El modelo se publica como un checkpoint experimental orientado a investigación más que a producción: cuenta con cero descargas y cero likes en el momento de la consulta, y el propio autor lo presenta como una variante que no sustituye a su predecesor (la versión de la ronda 1 con k=0). La relevancia radica en su valor como artefacto reproducible de un pipeline de SFT con búsqueda de hiperparámetros (Optuna) sobre un modelo pequeño, útil para estudiar el efecto del número de demostraciones en el prompt de entrenamiento.

La arquitectura subyacente es la de SmolLM2-360M-Instruct, con licencia Apache 2.0 y pesos en formato safetensors. No se documentan idiomas soportados ni resultados de benchmarks en la model card, por lo que las cifras de rendimiento no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct) |
| Parámetros totales | 361.821.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (max_length de entrenamiento; contexto nativo del base no especificado en la información) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only de la familia SmolLM2 entrenado por HuggingFaceTB. El ajuste es de parámetros completos (full-parameter SFT), no LoRA ni adaptadores, sobre el conjunto GSM8K. Los prompts de entrenamiento incluyen tres demostraciones few-shot (k=3) y se truncan o empaquetan a una longitud máxima de 2048 tokens.

El proceso de entrenamiento empleó búsqueda de hiperparámetros con Optuna, cuyo mejor resultado fue una tasa de aprendizaje de aproximadamente 2,91e-4, con parada temprana (early-stop). No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de GSM8K, ni si hubo fases posteriores de RLHF o DPO. Los artefactos del entrenamiento se publican en el dataset Mathy, en la ruta sft/full-k3.

## Capacidades

- Generación de texto en inglés (idioma de GSM8K), con competencia limitada en otros idiomas no documentada.
- Resolución de problemas aritméticos de enunciado verbal (word problems) al estilo GSM8K, con razonamiento paso a paso.
- Razonamiento multi-paso básico en el dominio matemático de primaria/secundaria.
- Capacidades heredadas de SmolLM2-360M-Instruct: instrucciones generales, resumen y respuesta a preguntas simples.
- Soporte de tool calling / function calling: no disponible de forma nativa en el modelo base según la información proporcionada.
- Capacidades de agente y multi-step reasoning fuera del dominio matemático: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre few-shot SFT: sirve para estudiar cómo el número de demostraciones en el prompt de entrenamiento (k=0 frente a k=3) afecta al rendimiento en GSM8K, comparándolo con el checkpoint mathy-sft de la ronda 1.
- Reproducción de pipelines de ajuste fino: el dataset de artefactos publicado permite replicar el entrenamiento con Optuna y parada temprana sobre un modelo de 360M, útil como caso de estudio docente.
- Evaluación de modelos pequeños en aritmética: como baseline de 361M parámetros para medir la brecha frente a modelos mayores en razonamiento matemático.
- Prototipado de tutores matemáticos: para generar soluciones paso a paso en entornos de bajo cómputo, siempre con validación humana dado el tamaño reducido.
- Experimentos de destilación o currículum: el checkpoint puede servir como punto de partida para ajustes posteriores con datos matemáticos más amplios.
- Pruebas de infraestructura de despliegue: su tamaño permite validar pipelines de inferencia (transformers, vLLM, llama.cpp) en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB; en 4 bits, alrededor de 0,2 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso CPU para inferencia por lotes pequeños; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM, y en CPU con suficiente RAM.
- Opciones de despliegue: transformers (referencia), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas), vLLM y TGI para serving por lotes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathy SFT k3 (este modelo) | 361.821.120 | 2048 (entrenamiento) | SFT sobre GSM8K con k=3 | Apache 2.0 | Hugging Face, 0 descargas |
| SmolLM2-360M-Instruct | 361.821.120 | no disponible en la información | Modelo base de instrucciones | Apache 2.0 | Hugging Face (oficial) |
| Mathy SFT (ronda 1, k=0) | 361.821.120 | no disponible en la información | SFT sobre GSM8K sin demos | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen2.5-Math-1.5B-Instruct | 1.500 millones aprox. | no disponible en la información | Especializado en matemáticas | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-Math se incluye por categoría de tarea (matemáticas), no por tamaño; no se dispone de datos de rendimiento del presente modelo para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Riesgo elevado de alucinación en pasos intermedios de razonamiento matemático, propio de un modelo de 361M parámetros.
- Sesgos conocidos: no documentados por el autor; se heredan los sesgos del corpus de SmolLM2 y de GSM8K.
- Limitaciones de contexto: el entrenamiento usó max_length=2048; no se garantiza un comportamiento correcto más allá de esa longitud.
- Limitaciones de idioma: GSM8K está en inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no valida su uso en producción.
- Caveat de producción: cero descargas y cero likes indican ausencia de validación por la comunidad; no se recomienda su despliegue sin evaluación propia.
- No sustituye al checkpoint mathy-sft de la ronda 1 según el propio autor; debe tratarse como una variante experimental comparativa.
- No se publican métricas de evaluación, por lo que no es posible verificar la mejora atribuida al esquema k=3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft-k3
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Checkpoint de la ronda 1 (k=0): https://huggingface.co/YuvrajSingh9886/mathy-sft
- Artefactos de entrenamiento (dataset Mathy, ruta sft/full-k3): https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/full-k3
