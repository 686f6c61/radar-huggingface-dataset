# Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR

## Resumen

DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR es un checkpoint de investigación publicado por Seaofstarstc que implementa el método DTLR (Differentiable Token-Level Reasoning), presentado en el artículo "Training Latent Reasoning with Differentiable Soft Tokens" de Yu Yao, Xiangyu Duan y Kang Wang (Soochow University). El modelo parte de DeepSeek-R1-Distill-Qwen-7B y se afina sobre el dataset DeepScaleR mediante LoRA, cuyas actualizaciones se han fusionado en los pesos del backbone. El resultado es un transformer decoder de 7.615.616.512 parámetros en formato safetensors bfloat16.

La innovación principal no reside en la arquitectura base (Qwen2), sino en el objetivo de entrenamiento: en lugar de optimizar la predicción del siguiente token discreto, DTLR entrena trayectorias de tokens suaves diferenciables y aplica entropía cruzada sobre la respuesta final. Esto permite un razonamiento latente o "soft thinking" que se materializa en inferencia mediante un motor SGLang modificado con decodificación Gumbel soft-token.

Es relevante ahora porque explora una línea alternativa al razonamiento en lenguaje natural con etiquetas think: el modelo puede generar representaciones intermedias continuas en lugar de tokens discretos. No obstante, es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a reproducir experimentos, no a despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2), derivado de DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | MIT (con avisos upstream de DeepSeek MIT y Qwen2.5 Apache 2.0) |
| Formato de pesos | Safetensors (formato estandar de Transformers, tokenizer incluido) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2 (transformer decoder denso con atención causal estándar), heredada de DeepSeek-R1-Distill-Qwen-7B. Sobre esa base se aplicó un ajuste fino con LoRA sobre el dataset agentica-org/DeepScaleR-Preview-Dataset, y posteriormente las actualizaciones LoRA se fusionaron en el backbone, dando lugar a un checkpoint completo con formato estándar de Transformers. El checkpoint publicado corresponde al paso de entrenamiento 100.

La innovación técnica es el objetivo DTLR: el modelo se entrena con entropía cruzada sobre la respuesta final a través de trayectorias de tokens suaves diferenciables. En inferencia, esto requiere un motor SGLang modificado (proyecto Soft Thinking de UCSB-AI) que activa decodificación Gumbel soft-token con temperatura de distribución 0.6, temperatura Gumbel 0.5 y top-k 50. La generación estándar con `generate()` de Transformers produce tokens discretos y no explota la capacidad de razonamiento latente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento matemático, entrenado específicamente sobre DeepScaleR (dataset orientado a problemas de matemáticas competitivas).
- Razonamiento latente mediante tokens suaves diferenciables cuando se usa el motor SGLang modificado con decodificación Gumbel.
- Generación discreta estándar mediante Transformers `generate()`, aunque sin aprovechar el modo soft-thinking.
- Herencia de las capacidades del modelo base DeepSeek-R1-Distill-Qwen-7B (razonamiento paso a paso, matemáticas, código), si bien el ajuste fino puede haber desplazado la distribución hacia tareas matemáticas.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este checkpoint.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: modo de razonamiento latente (soft-thinking) con parámetros de decodificación configurables.

## Casos de uso

- Investigación en razonamiento latente: reproducción de los experimentos del artículo DTLR usando el launcher `eval_softthinking.sh` sobre datasets como GSM8K, para estudiar si los tokens suaves mejoran la precisión frente a cadenas de pensamiento discretas.
- Evaluación comparativa de métodos de razonamiento: servir como baseline DTLR frente a DeepSeek-R1-Distill-Qwen-7B estándar en benchmarks matemáticos, aislando el efecto del objetivo de entrenamiento.
- Estudio de decodificación Gumbel soft-token: analizar el impacto de la temperatura de distribución (0.6), temperatura Gumbel (0.5) y top-k (50) en la calidad y diversidad de las trayectorias latentes.
- Experimentos académicos sobre destilación: al derivar de un distill de R1, permite investigar cómo se transfieren las capacidades de razonamiento de un modelo mayor a uno de 7B bajo objetivos alternativos.
- Prototipado de pipelines de matemáticas con SGLang: integrar el checkpoint en el motor modificado para evaluar latencia y throughput en entornos de investigación con GPU única.
- Análisis de robustez y alucinación en razonamiento matemático: comparar respuestas del modo discreto y del modo soft-thinking para identificar divergencias y errores sistemáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4 GB (no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090 viables con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 con bfloat16 ajustado o cuantización; en GPUs de 16 GB requiere cuantización.
- Opciones de despliegue: Transformers estándar para generación discreta; SGLang modificado (Soft Thinking) para inferencia con tokens suaves; vLLM, llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR | 7,6B | No disponible | Razonamiento latente con tokens suaves | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | No disponible en esta ficha | Destilación de R1 con cadena de pensamiento discreta | MIT | Hugging Face, ampliamente usado |
| Qwen2.5-7B | 7,6B | 128K (según Qwen2.5) | LLM generalista | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay validación comunitaria ni reportes de uso en producción.
- El modo de razonamiento latente requiere un motor SGLang modificado externo (Soft Thinking); no funciona con `generate()` estándar de Transformers.
- Entrenado únicamente sobre DeepScaleR, lo que puede degradar capacidades generales del modelo base fuera de matemáticas.
- Idiomas soportados limitados al inglés según la model card.
- Riesgo de alucinación inherente a los modelos destilados de 7B, especialmente en problemas matemáticos fuera de la distribución de entrenamiento.
- Sesgos: no documentados en la información disponible; hereda los del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Licencia MIT para las contribuciones DTLR, pero con obligaciones de atribución upstream (DeepSeek MIT y Qwen2.5 Apache 2.0); revisar NOTICE antes de uso comercial.
- Longitud de contexto no especificada; no asumir la ventana del modelo base sin verificación.
- Checkpoint del paso 100 de entrenamiento: puede no ser el punto óptimo de convergencia.

## Enlaces

- Hugging Face: https://huggingface.co/Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR
- Repositorio DTLR (código y resultados): https://github.com/yuyao-cs/DTLR
- Instrucciones de inferencia DTLR: https://github.com/yuyao-cs/DTLR/blob/main/docs/inference.md
- Motor Soft Thinking (SGLang modificado): https://github.com/UCSB-AI/Soft-Thinking
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/agentica-org/DeepScaleR-Preview-Dataset
