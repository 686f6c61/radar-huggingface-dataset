# orcies8147/qwen25-1p5b-nlp-course-t4-batch8-20261201

## Resumen

El modelo `orcies8147/qwen25-1p5b-nlp-course-t4-batch8-20261201` es un adaptador LoRA publicado en Hugging Face por el usuario orcies8147, construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct de Alibaba Qwen. No se trata de un modelo completo entrenado desde cero, sino de un checkpoint de adaptadores de bajo rango (0,2 GB en el repositorio) que modifica el comportamiento del modelo base mediante ajuste fino supervisado. Su propósito declarado es servir como material didáctico de un curso de NLP: el autor documenta el proceso de continuación de un adaptador inicial entrenado con QLoRA, ahora en FP16, con un batch físico de 8 y un batch efectivo de 32.

El adaptador se entrenó durante únicamente 10 actualizaciones del optimizador, tomadas de las primeras 10 de un schedule coseno original de 80 actualizaciones con 4 pasos de warmup. La base permaneció congelada en FP16, las capas RMSNorm en FP32 y el adaptador sin fusionar en FP32, con generación bajo autocast FP16. El autor indica explícitamente que las 10 preguntas públicas del conjunto de evaluación son ejemplos de entrenamiento, que no se probaron el hardware T4 ni preguntas ocultas, y que no se reclama ninguna puntuación oficial.

Su relevancia es, por tanto, educativa y de reproducibilidad, no de producción. El modelo está etiquetado para el idioma coreano (`ko`) y se distribuye bajo licencia Apache 2.0, heredada del modelo base. Con 20 descargas y 0 likes en el momento de la consulta, es un artefacto de curso de alcance muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA sobre el modelo base |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base Qwen2.5-1.5B-Instruct tiene 1,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el autor entrena con base FP16, RMSNorm FP32 y adaptador FP32 sin fusionar. No se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | Coreano (`ko`) segun la model card; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, RoPE y normalización RMSNorm. El entrenamiento descrito es una continuación en FP16 de un adaptador inicial previamente entrenado con QLoRA. Se usó batch físico 8, batch efectivo 32 y 10 actualizaciones del optimizador, correspondientes a las primeras 10 de un schedule coseno de 80 actualizaciones con warmup de 4. La base se mantuvo congelada en FP16, las capas RMSNorm en FP32 y el adaptador en FP32 sin fusionar, con generación bajo autocast FP16; el autor pide conservar estas precisiones.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor incluye el adaptador inicial y la procedencia del entrenamiento para reproducibilidad, y señala que las respuestas generadas pasan comprobaciones estrictas de referencia y longitud con batch de inferencia 1 y 4 en una RTX A6000, pero que no se probó en T4 ni con preguntas ocultas.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Ajuste específico orientado a un conjunto pequeño de preguntas de curso en coreano.
- Razonamiento básico y respuesta conversacional multi-turno, limitado por el tamaño del modelo base (1,5B).
- Soporte de tool calling y function calling heredado del modelo base, no verificado para este adaptador.
- Capacidades multilingües del modelo base, aunque la model card solo declara coreano.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Material didáctico de un curso de NLP: sirve para ilustrar el flujo completo de QLoRA a LoRA en FP16, con procedencia y reproducibilidad incluidas, y comparar checkpoints intermedios.
- Reproducción de experimentos de ajuste fino: el adaptador inicial y los ajustes de precisión documentados permiten replicar el entrenamiento en entornos con una sola GPU.
- Evaluación de adaptadores LoRA: útil como caso de estudio de cómo un entrenamiento de solo 10 pasos afecta a las respuestas sobre un conjunto fijo de preguntas.
- Pruebas de inferencia con PEFT: permite validar pipelines de carga de adaptadores sobre Qwen2.5-1.5B-Instruct en FP16.
- Demostración de control de precisión: ejemplo práctico de mantener base FP16, RMSNorm FP32 y adaptador FP32 sin fusionar durante la generación.
- Prototipado educativo en coreano: respuestas sobre las preguntas del curso, sin garantías fuera de ese conjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las 10 preguntas públicas son ejemplos de entrenamiento, que no se probaron preguntas ocultas ni hardware T4, y que no se reclama ninguna puntuación oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base en FP16 requiere aproximadamente 3 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el autor validó la generación en una RTX A6000 con batch 1 y 4; no se probó en T4.
- Cabe en GPU de consumo: sí, el modelo base de 1,5B en FP16 o cuantizado cabe en GPUs con 6-8 GB de VRAM, aunque no está verificado para este adaptador.
- Opciones de despliegue: carga mediante la librería `peft` sobre transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| orcies8147/qwen25-1p5b-nlp-course-t4-batch8-20261201 | Adaptador sobre 1,5B | No disponible | Apache 2.0 | Hugging Face, 20 descargas | Adaptador educativo, 10 pasos de entrenamiento |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | Hasta 32 768 tokens (segun documentacion del modelo base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base completo y oficial |
| Adaptadores LoRA de curso similares | Variable | No disponible | Variable | Hugging Face | No disponible comparativa concreta |

## Limitaciones y advertencias

- Entrenamiento mínimo: solo 10 actualizaciones del optimizador, lo que limita la magnitud y generalidad del ajuste.
- Sesgo de evaluación: las 10 preguntas públicas son ejemplos de entrenamiento, por lo que las comprobaciones de referencia no miden generalización.
- Sin evaluación oculta: el autor no probó preguntas ocultas ni hardware T4, y no reclama puntuación oficial.
- Idiomas: la model card declara solo coreano; el comportamiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación: inherente al modelo base de 1,5B y no mitigado por un ajuste tan corto.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y condiciones del modelo base Qwen2.5-1.5B-Instruct.
- Producción: no recomendado como modelo de producción; es un artefacto educativo con 20 descargas y sin validación externa.
- Precisión: el autor exige mantener base FP16, RMSNorm FP32 y adaptador FP32 sin fusionar; desviarse de estos ajustes puede degradar las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/orcies8147/qwen25-1p5b-nlp-course-t4-batch8-20261201
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
