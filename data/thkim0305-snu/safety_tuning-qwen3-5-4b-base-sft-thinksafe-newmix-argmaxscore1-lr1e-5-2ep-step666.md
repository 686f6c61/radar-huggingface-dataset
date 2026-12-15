# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step666

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step666 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base, afinado mediante SFT (supervised fine-tuning) con un procedimiento de "ThinkSafe-style self-generated SFT". Lo desarrolla el usuario thkim0305-SNU y se publica en Hugging Face bajo licencia Apache 2.0. El modelo no es un lanzamiento oficial de Qwen, sino una variante experimental orientada a seguridad y razonamiento.

El entrenamiento se basa en trayectorias autogeneradas por el propio modelo base usando el system prompt del teacher (generation v2 + Model Spec v2), con 4 generaciones por prompt sobre un conjunto "newmix" que incluye prompts benignos. Se conservaron 42.510 ejemplos que obtuvieron puntuación 1 del juez GRPO argmax (Qwen3.8-27B). El ajuste emplea lr 1e-5 con decaimiento coseno hasta 2e-6, batch global 128, 2 épocas (666 actualizaciones) y pérdida sobre razonamiento y respuesta, usando slime Megatron.

Es relevante porque documenta una receta reproducible de safety tuning con autogeneración y filtrado por juez, aplicable a modelos de 4B con capacidad de razonamiento y etiquetas think, y publicada como checkpoint final de la época 2 (iteración Megatron 665).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo qwen3_5); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de aproximadamente 4,66 mil millones de parámetros. No se dispone de detalles adicionales sobre número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa; la model card no los documenta.

El entrenamiento es un SFT de tipo "ThinkSafe" (variante del arXiv 2601.23143) en el que el propio modelo base genera trayectorias con el system prompt del teacher (generation v2 + Model Spec v2), a razón de 4 por prompt, sobre un conjunto "newmix" que incluye prompts benignos. Las trayectorias se filtran con un juez GRPO argmax (Qwen3.8-27B) y se conservan las que obtienen puntuación 1, resultando en 42.510 ejemplos. El ajuste usa lr 1e-5 con decaimiento coseno a 2e-6, batch global 128, 2 épocas (666 actualizaciones) y pérdida sobre razonamiento y respuesta. La infraestructura es slime Megatron; este checkpoint corresponde a la actualización 666 (época 2, final; iteración Megatron 665).

## Capacidades

- Generación de texto y razonamiento con etiquetas think, según el formato de la familia Qwen3.5.
- Safety tuning orientado a respuestas seguras en prompts benignos y sensibles, derivado del filtrado por juez.
- Capacidad de seguir system prompts complejos (generation v2 + Model Spec v2) empleados durante la autogeneración.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el modelo hereda las del base Qwen3.5-4B, pero no se detallan.
- Capacidades especiales (visión, audio, modo thinking): únicamente se menciona razonamiento con etiquetas think; visión y audio no disponibles.

## Casos de uso

- Investigación en safety tuning: replicar o comparar la receta ThinkSafe-style (autogeneración + filtrado por juez GRPO argmax) sobre un modelo de 4B, usando este checkpoint como referencia de la época 2 final.
- Evaluación de alineación y seguridad: servir como baseline SFT para medir tasas de rechazo, utilidad en prompts benignos y adherencia a especificaciones de modelo en benchmarks de safety.
- Estudio de razonamiento con etiquetas think: analizar cómo el SFT sobre trayectorias propias afecta la longitud y calidad de las cadenas de razonamiento antes de la respuesta.
- Fine-tuning posterior (RLHF/DPO/GRPO): partir de este checkpoint como inicialización para etapas de preferencia o refuerzo, gracias a su licencia Apache 2.0 y formato transformers.
- Experimentos de destilación de juez: comparar el comportamiento del modelo filtrado con puntuación 1 frente a variantes sin filtrado, para cuantificar el efecto del juez Qwen3.8-27B.
- Despliegue en entornos de investigación con recursos limitados: un modelo de ~4,66B en safetensors (9,3 GB en fp16/bf16) puede ejecutarse en una única GPU consumer de gama alta o en cuantización de 8/4 bits, aunque no se publican cuantizaciones oficiales.
- Generación de datos sintéticos seguros: usar el modelo para producir trayectorias de razonamiento y respuesta que luego se filtren con un juez, cerrando el bucle de la receta ThinkSafe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~9,3 GB en bf16/fp16 (pesos completos); ~4,7 GB en cuantización de 8 bits; ~2,5-3 GB en cuantización de 4 bits (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: no disponibles en la model card; por tamaño, una RTX 4090 (24 GB) o A100/H100 permiten inferencia en bf16 con margen para contexto.
- Cabe en GPU consumer: sí, en tarjetas con al menos 12-16 GB en bf16 (p. ej., RTX 3090/4090) y en tarjetas de 8 GB con cuantización de 4 bits, siempre que se genere la cuantización (no se publican GGUF oficiales).
- Opciones de despliegue: Hugging Face transformers (formato indicado en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step666 | ~4,66B | No disponible | Apache 2.0 | Checkpoint SFT de investigación, safety tuning ThinkSafe-style, 42.510 ejemplos filtrados por juez |
| Qwen/Qwen3.5-4B-Base | ~4,66B | No disponible | Apache 2.0 | Modelo base oficial; sin safety tuning SFT de este tipo |
| Qwen3.8-27B (juez GRPO argmax) | ~27B (según nombre) | No disponible | No disponible | Usado como juez para filtrar trayectorias; no es un modelo comparable en tamaño |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas de la misma categoría (modelos de ~4B con safety tuning). La comparativa se limita a parámetros, licencia y procedencia.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta explícitamente como "Research checkpoint"; no está validado para producción.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-4B-Base y de trayectorias autogeneradas, puede heredar sesgos del base y del juez Qwen3.8-27B.
- Riesgo de alucinación: no evaluado en la información disponible; el SFT sobre trayectorias propias puede reforzar errores presentes en las generaciones del base.
- Limitaciones de contexto e idioma: longitud de contexto e idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de la del base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base debe cumplir su propia licencia (Apache 2.0 según los metadatos); verificar términos del base antes de uso comercial.
- Caveat de producción: el filtrado por juez argmax con puntuación 1 puede introducir sesgo de selección hacia respuestas que agradan al juez; no hay benchmarks publicados que cuantifiquen utilidad ni seguridad.
- Nomenclatura del checkpoint: el nombre incluye hiperparámetros (lr1e-5, 2ep, step666) y el conjunto "newmix"; no se detalla la composición exacta de "newmix" ni el número de prompts benignos.
- No se publican cuantizaciones oficiales (GGUF/AWQ/GPTQ); cualquier despliegue cuantizado requiere generarlas y validarlas.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step666
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper de referencia citado en la model card: arXiv 2601.23143 (ThinkSafe-style; enlace no proporcionado en la información disponible)
- Repositorio slime Megatron: no disponible en la información proporcionada
- Demos: no disponibles
