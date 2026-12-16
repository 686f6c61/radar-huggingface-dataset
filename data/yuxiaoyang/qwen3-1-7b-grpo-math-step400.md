# yuxiaoyang/Qwen3-1.7B-GRPO-Math-step400

## Resumen

Qwen3-1.7B-GRPO-Math-step400 es un checkpoint de investigación derivado de Qwen/Qwen3-1.7B-Base, publicado por el usuario yuxiaoyang en Hugging Face. Consiste en los pesos completos del modelo base tras 400 pasos de entrenamiento con GRPO (Group Relative Policy Optimization) orientado a matemáticas, usando como fuente de prompts un subconjunto procesado de DAPO-Math-17k. No es un modelo nuevo: es un ajuste especializado del Qwen3-1.7B-Base con pesos fusionados (merged) listos para cargar directamente.

El modelo hereda la arquitectura Qwen3 de 1.700 millones de parámetros (2.031.739.904 pesos según los metadatos del Hub) y está pensado exclusivamente para investigación en razonamiento matemático. El autor advierte explícitamente de que no ha sido evaluado como asistente conversacional general. Su relevancia es acotada: sirve como referencia reproducible de un experimento de RL con GRPO sobre un modelo pequeño, con SHA-256 de pesos documentado y licencia Apache 2.0 heredada de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 2.031.739.904 (≈1,7 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-1.7B-Base) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización estándar vía transformers/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3 con unos 1,7 mil millones de parámetros. Sobre ese base se aplicó un ajuste con GRPO (Group Relative Policy Optimization), una variante de optimización de política con refuerzo que compara grupos de respuestas generadas para una misma pregunta y refuerza las relativamente mejores. El entrenamiento duró 400 pasos, con 32 prompts por paso y 8 respuestas muestreadas por prompt, usando prompts de un subconjunto procesado de DAPO-Math-17k, un dataset orientado a problemas matemáticos.

Los pesos resultantes se fusionaron (merged) en un checkpoint único, por lo que no se requiere cargar adaptadores LoRA. El repositorio incluye tokenizer, configuración de generación y el SHA-256 de los pesos (`777d568e1307c1d3c13b103968338f7a02f442c27f42d8bf574c43350cb585fa`) para verificación de integridad. No se documentan detalles adicionales sobre hiperparámetros, composición exacta del subconjunto de datos ni si hubo fases previas de SFT.

## Capacidades

- Generación de texto orientada a la resolución de problemas matemáticos, especialidad principal tras el ajuste con GRPO.
- Razonamiento paso a paso en el dominio matemático, favorecido por el entrenamiento con recompensas sobre soluciones.
- Generación de código asociado a soluciones matemáticas (el autor menciona que las soluciones generadas pueden incluir código y recomienda evaluarlo en un entorno aislado).
- Capacidades conversacionales básicas heredadas del modelo base, aunque el autor indica que no ha sido evaluado como asistente de chat general.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el razonamiento multi-paso matemático es esperable por el tipo de entrenamiento.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (etiquetas think): no documentado en la información proporcionada.

## Casos de uso

- Investigación en RL para matemáticas: reproducir o extender el experimento GRPO sobre Qwen3-1.7B-Base, usando este checkpoint como línea base de comparación en estudios de ablación (número de pasos, tamaño de grupo, dataset de prompts).
- Evaluación de técnicas de refuerzo: medir el efecto de 400 pasos de GRPO frente al modelo base en benchmarks matemáticos como GSM8K o MATH, con el SHA-256 documentado para garantizar reproducibilidad.
- Generación de soluciones matemáticas en entornos de investigación: resolver problemas de tipo competición o aritmética compleja en pipelines internos donde no se requiere un asistente general, aprovechando que el modelo está especializado en ese dominio.
- Destilación y generación de datos sintéticos matemáticos: producir soluciones razonadas para ampliar datasets de entrenamiento, filtrando posteriormente por verificación automática de respuestas.
- Base para ajustes posteriores: al ser un checkpoint fusionado con licencia Apache 2.0, puede servir como punto de partida para SFT adicional o para otros experimentos de RL en dominios cercanos.
- Banco de pruebas de despliegue ligero: validar infraestructura de inferencia (vLLM, transformers) con un modelo de 1,7 B parámetros antes de escalar a modelos mayores, gracias a su tamaño reducido y formato safetensors estándar.
- Estudio de seguridad en generación de código: el autor recomienda evaluar el código generado en un entorno aislado, por lo que el modelo es útil como caso de estudio de riesgos de ejecución de código producido por modelos pequeños ajustados con RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de GSM8K, MATH, MMLU ni de ningún otro conjunto de evaluación en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 4 GB solo para pesos (2.031.739.904 parámetros × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 2,2 GB; en 4 bits, alrededor de 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 con contexto moderado; A100, H100 o L40S para investigación a mayor escala o lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, con FP16 o cuantización de 8/4 bits.
- Opciones de despliegue: transformers (librería indicada en la model card), vLLM (mencionado explícitamente por el autor), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles; llama.cpp/Ollama no están documentados en la información disponible, aunque la conversión a GGUF sería viable al ser un transformer estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-GRPO-Math-step400 | ≈1,7 B | no disponible | Matemáticas (GRPO, 400 pasos) | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3-1.7B-Base | ≈1,7 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face, oficial |
| Qwen/Qwen3-1.7B | ≈1,7 B | no disponible | Chat/instrucciones | Apache 2.0 | Hugging Face, oficial |

La comparación principal es con el propio modelo base: este checkpoint añade especialización matemática vía GRPO a costa de posibles regresiones en capacidades generales, según advierte el autor. Frente a la versión instruct oficial de Qwen3-1.7B, carece de evaluación conversacional documentada. No se dispone de datos de benchmarks para comparar rendimiento numérico con ninguno de los dos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-1.7B-Base hereda los sesgos del modelo base y de los prompts de DAPO-Math-17k.
- Riesgo de alucinación: el autor advierte explícitamente de que las soluciones generadas pueden ser inexactas; no hay evaluación publicada que cuantifique la tasa de error.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto efectiva ni los idiomas soportados en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigación sin evaluación de calidad en producción; el uso comercial queda bajo responsabilidad del usuario.
- Caveat de producción: no ha sido evaluado como asistente conversacional general; no debe desplegarse como chatbot sin evaluación previa.
- Seguridad en código: el autor recomienda evaluar el código generado en un entorno aislado, dado el riesgo de ejecución de código no verificado.
- Reproducibilidad: el SHA-256 de pesos está documentado, pero no se detallan hiperparámetros completos ni la composición exacta del subconjunto de DAPO-Math-17k utilizado.
- Popularidad: 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuxiaoyang/Qwen3-1.7B-GRPO-Math-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base/tree/ea980cb0a6c2ae4b936e82123acc929f1cec04c1
- Paper de GRPO (DeepSeekMath): no disponible en la información proporcionada
- Dataset DAPO-Math-17k: no disponible en la información proporcionada
- Repositorio o demo adicionales: no disponibles en la información proporcionada
