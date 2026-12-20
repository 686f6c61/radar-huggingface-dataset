# shrango/Qwen3-4B-DAPO

## Resumen

Qwen3-4B-DAPO es un ajuste fino del modelo base Qwen/Qwen3-4B realizado por el usuario shrango mediante aprendizaje por refuerzo con el algoritmo DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization, arXiv 2503.14476) sobre el conjunto de datos DAPO-Math-17k. El modelo se entrena exclusivamente en modo no-thinking (plantilla de chat con bloque think vacío) y su objetivo declarado es servir como profesor más fuerte en experimentos de destilación on-policy.

Con 4.022.468.096 parámetros (aproximadamente 4.000 millones), arquitectura Transformer densa y licencia Apache 2.0, el modelo parte de la familia Qwen3, conocida por su soporte de razonamiento y su ventana de contexto amplia. La relevancia de este checkpoint radica en que demuestra una mejora sustancial en tareas matemáticas con un presupuesto de entrenamiento modesto (4 GPU A100 80GB durante unos 3,5 días) y sin necesidad de activar el modo thinking, lo que reduce la latencia de inferencia.

El modelo está publicado en Hugging Face con formato safetensors y es compatible con transformers y text-generation-inference, aunque su uso está claramente orientado a investigación en RL y destilación más que a despliegue generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, cuantizacion no documentada) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Transformer densa de Qwen3-4B, con 4.022 millones de parámetros. El ajuste se realiza con DAPO, una variante de optimización de política proximal (PPO) diseñada para RL con verificación de recompensas. La configuración concreta incluye clip-higher (0,2 / 0,28), muestreo dinámico (se descartan grupos con precisión uniforme), pérdida a nivel de token, modelado de recompensa por longitud excesiva (penalización lineal sobre los últimos 2048 tokens), sin término KL y sin bonus de entropía.

El entrenamiento usa el dataset DAPO-Math-17k deduplicado, con 17.917 problemas (se descartan 8 con prompts de más de 1024 tokens). El prompt empleado añade la instrucción de razonar paso a paso y colocar la respuesta final en `\boxed{}`. Se realizan exactamente 3 pasadas sobre los datos (138 pasos), con batch de 128 prompts y 16 muestras por paso, mini-batch de 32 prompts (4 actualizaciones por paso), optimizador AdamW con learning rate constante de 1e-6 tras 10 pasos de warmup, weight decay 0,1 y grad clip 1,0. El rollout usa temperatura 1,0, top-p 1,0 y máximo de 8192 tokens de respuesta. La recompensa es basada en reglas: se compara la línea `Answer:` o el último `\boxed{}` con la verdad de referencia mediante la función `math_dapo` de verl. El framework es verl (FSDP + vLLM) sobre 4 GPU A100 80GB, con una duración aproximada de 3,5 días.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en modo no-thinking.
- Resolución de problemas matemáticos de competición (AIME, AMC, MATH-500) con respuestas verificables en formato `\boxed{}`.
- Capacidad de actuar como profesor en pipelines de destilación on-policy.
- Soporte de conversación multi-turno mediante plantilla de chat de Qwen3 (con bloque think vacío).
- No se documenta soporte explícito de tool calling, function calling ni uso de agentes en la información disponible.
- Capacidades multilingües no documentadas en la información disponible.
- No se documentan capacidades de visión, audio ni modo thinking activo (el modelo se entrenó específicamente en modo no-thinking).

## Casos de uso

- Generación de soluciones matemáticas verificables: el modelo produce razonamiento paso a paso y una respuesta final en `\boxed{}`, lo que permite validación automática contra una verdad de referencia en pipelines de evaluación o corrección de ejercicios.
- Profesor para destilación on-policy: tal como indica el autor, el checkpoint se entrenó para actuar como teacher más fuerte que el Qwen3-4B base, generando trayectorias de alta calidad para entrenar modelos más pequeños.
- Investigación en RL con recompensas verificables: sirve como referencia reproducible de una configuración DAPO completa (clip-higher, muestreo dinámico, penalización por longitud) sobre un dataset público.
- Evaluación comparativa de modelos matemáticos: su mejora frente al base en AIME24 (20,6 a 45,0), AIME25 (20,6 a 41,0), AMC23 (64,3 a 85,0) y MATH-500 (84,3 a 92,4) lo hace útil como baseline en estudios de RL para razonamiento.
- Generación de datos sintéticos de problemas matemáticos resueltos: con temperatura 0,7 y top-p 0,8 puede muestrear múltiples soluciones por problema para construir datasets de entrenamiento o verificación.
- Asistente de resolución de problemas en entornos educativos: al operar en modo no-thinking, ofrece respuestas con menor coste de tokens que la variante con razonamiento extendido, adecuado para aplicaciones interactivas donde la latencia importa.
- Integración en pipelines de text-generation-inference: el modelo es compatible con TGI y endpoints, lo que permite desplegarlo como servicio HTTP para evaluaciones internas.

## Benchmarks y rendimiento

Evaluación mean@k (precisión media sobre k muestras por problema), en modo no-thinking con temperatura 0,7, top-p 0,8, top-k 20, max_tokens 8192, evaluado con evalscope 1.11.1. AIME24, AIME25 y AMC23 con k=16; MATH-500 con k=4.

| Modelo | AIME 2024 | AIME 2025 | AMC 2023 | MATH-500 |
|---|---|---|---|---|
| Qwen3-4B (non-thinking) | 20,6 | 20,6 | 64,3 | 84,3 |
| Qwen3-4B-DAPO | 45,0 | 41,0 | 85,0 | 92,4 |

Las mejoras absolutas son de +24,4 puntos en AIME 2024, +20,4 en AIME 2025, +20,7 en AMC 2023 y +8,1 en MATH-500 respecto al modelo base en modo no-thinking.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, los 4.022 millones de parámetros ocupan aproximadamente 8 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- GPU recomendadas: el entrenamiento se realizó con 4 x A100 80GB. Para inferencia, una A100 40GB, H100 o L40S ofrecen margen amplio; una RTX 4090 (24 GB) es suficiente en FP16 para secuencias moderadas.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en FP16; con cuantización a 8 bits o 4 bits (aunque no documentada en la model card) cabría en GPUs de 8 GB o menos.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documenta soporte explícito de llama.cpp, Ollama ni vLLM para inferencia, aunque el formato safetensors es compatible con vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2024 | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-DAPO | ~4B | No disponible | 45,0 | 92,4 | Apache 2.0 | Hugging Face |
| Qwen3-4B (base, non-thinking) | ~4B | No disponible | 20,6 | 84,3 | Apache 2.0 | Hugging Face |
| Qwen3-4B (base, thinking) | ~4B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con el propio Qwen3-4B base, del que hereda arquitectura, licencia y tamaño. Frente a la variante thinking del base no se han publicado resultados comparables en la información disponible. No se dispone de datos de otros modelos de ~4B en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en modo no-thinking; usarlo con el modo thinking activado puede degradar el rendimiento respecto a lo reportado.
- El ajuste se limita a matemáticas (DAPO-Math-17k); no hay evidencia de mejora en otras tareas como código, razonamiento general o conversación abierta, y podría haber degradación por olvido catastrófico.
- Riesgo de alucinación en problemas fuera del dominio matemático o cuando la recompensa basada en reglas no puede verificar la respuesta.
- La evaluación se realizó con un prompt específico (`Please reason step by step, and put your final answer within \boxed{}.`); desviarse de ese formato puede reducir la precisión.
- No se documentan sesgos conocidos ni cobertura multilingüe; los idiomas soportados no están disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el checkpoint tiene 16 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- Al ser un modelo de investigación orientado a destilación, no se recomienda su despliegue en producción sin evaluación propia en el dominio objetivo.
- No se documenta cuantización oficial; cualquier cuantización a 4 u 8 bits debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shrango/Qwen3-4B-DAPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper DAPO: https://arxiv.org/abs/2503.14476
