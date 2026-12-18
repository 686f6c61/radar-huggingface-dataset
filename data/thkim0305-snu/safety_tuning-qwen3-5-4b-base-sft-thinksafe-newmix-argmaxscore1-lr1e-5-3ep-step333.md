# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step333

## Resumen
Checkpoint intermedio de un ajuste fino por supervisión (SFT) sobre Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU como reproducción parcial del método ThinkSafe (referencia al paper arXiv 2601.23143). El objetivo es dotar al modelo base de comportamiento de seguridad alineado mediante trayectorias autogeneradas: el propio modelo produce cuatro respuestas por prompt, un juez GRPO (Qwen3.8-27B) puntúa cada trayectoria y solo se conservan las que obtienen puntuación 1 (argmax), lo que da lugar a un conjunto de 42.510 ejemplos de entrenamiento.

El checkpoint corresponde a la actualización 333 (época 1 de 3; iteración 332 de Megatron) de un plan de 999 actualizaciones, con learning rate 1e-5 con decaimiento coseno hasta 2e-6, warmup de 100 pasos y batch global de 128. El entrenamiento se realizó con slime Megatron y la pérdida se calcula sobre razonamiento y respuesta. Es un checkpoint de investigación, no un modelo final; el autor indica que el checkpoint definitivo es el terminado en `-3ep-step999`.

Su relevancia radica en que documenta una variante de SFT autogenerado para alineación de seguridad sobre una base de 4,66 mil millones de parámetros, con licencia Apache 2.0, lo que permite inspeccionar la metodología y reutilizar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tags `qwen3_5`); detalles de atención y capas no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en BF16/FP16 es cuantizable a 8 y 4 bits con herramientas estándar (no confirmado por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face transformers); tamaño del repo 9,3 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta mediante SFT con trayectorias autogeneradas por el propio modelo. El pipeline, descrito en la model card, genera 4 trayectorias por prompt usando el system prompt del profesor (generación v2 + Model Spec v2), con un conjunto de prompts "newmix" que incluye ejemplos benignos. Un juez GRPO basado en Qwen3.8-27B asigna puntuaciones y se retienen únicamente las trayectorias con puntuación 1 (argmax), lo que produce 42.510 ejemplos finales.

El entrenamiento usa learning rate 1e-5 con decaimiento coseno hasta 2e-6, 100 pasos de warmup, batch global de 128 y 3 épocas (999 actualizaciones en total). La pérdida se aplica sobre las etiquetas think de razonamiento y sobre la respuesta. El stack de entrenamiento es slime Megatron. Este checkpoint es la actualización 333 (iteración Megatron 332), es decir, el primer tercio del entrenamiento previsto.

## Capacidades
- Generación de texto y razonamiento en modo "think" (etiquetas think), ya que el ajuste se aplica sobre razonamiento y respuesta.
- Comportamiento de seguridad alineado: el modelo ha sido entrenado para producir respuestas que un juez de seguridad puntúa como correctas en prompts que incluyen casos benignos y potencialmente sensibles.
- Ajuste fino sobre una base generalista de 4,66 mil millones de parámetros, por lo que conserva las capacidades del modelo base (generación, código, matemáticas), aunque no se documentan evaluaciones específicas.
- Soporte de tool calling, agentes, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Investigación en alineación de seguridad: el checkpoint permite reproducir y analizar la variante ThinkSafe de SFT autogenerado con juez GRPO, comparando el comportamiento en la actualización 333 frente al checkpoint final `-3ep-step999`.
- Evaluación de métodos de filtrado por juez: sirve para estudiar el efecto de retener solo trayectorias con puntuación argmax 1 sobre la calidad y la seguridad de las respuestas.
- Base para experimentos de continuación de entrenamiento: al ser un checkpoint intermedio con licencia Apache 2.0, se puede reanudar el SFT con otros hiperparámetros o conjuntos de prompts.
- Generación de datos sintéticos de seguridad: el modelo puede usarse para producir trayectorias de razonamiento que luego se filtren con un juez externo, replicando el pipeline descrito.
- Despliegue en entornos con recursos limitados: con 4,66 mil millones de parámetros en safetensors (9,3 GB en precisión de 16 bits), es viable en una GPU de 24 GB con cuantización de 8 bits y en GPUs de consumo con cuantización de 4 bits (estimación, no confirmada por el autor).
- Estudio de degradación por checkpoints intermedios: permite medir cómo evolucionan las métricas de seguridad y utilidad a lo largo de las 999 actualizaciones previstas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~9,3 GB en FP16/BF16 (tamaño del repo); ~4,7-5 GB en cuantización de 8 bits; ~2,5-3 GB en cuantización de 4 bits (estimaciones basadas en el número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16 con margen; GPUs de 24 GB (RTX 3090/4090) para cuantización de 8 bits; GPUs de 8-12 GB para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en tarjetas de 8 GB o más (estimación).
- Opciones de despliegue: transformers (formato nativo del checkpoint); vLLM, TGI, llama.cpp y Ollama son compatibles en principio con modelos de la familia Qwen3.5, pero no se documenta conversión a GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step333 | 4,66 mil millones | No disponible | Apache 2.0 | Checkpoint intermedio de SFT de seguridad con juez GRPO |
| Qwen/Qwen3.5-4B-Base | ~4 mil millones (según nombre) | No disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Checkpoint final del mismo experimento (`-3ep-step999`) | 4,66 mil millones | No disponible | Apache 2.0 | Versión completa tras 3 épocas; no disponible en la información proporcionada |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias
- Es un checkpoint intermedio (actualización 333 de 999): su comportamiento de seguridad puede ser inferior al del modelo final y no debe considerarse representativo del método completo.
- Checkpoint de investigación: el autor lo etiqueta explícitamente como "Research checkpoint", sin garantías de robustez en producción.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgos; el filtrado por un juez único (Qwen3.8-27B) puede introducir sesgos del propio juez en las trayectorias retenidas.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto efectiva.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B-Base debe cumplir también su propia licencia (Apache 2.0 según los tags).
- El conjunto de entrenamiento incluye prompts benignos ("newmix prompts incl. benign"), por lo que el ajuste no es exclusivamente de rechazo y puede afectar a la utilidad general; no se documenta el impacto.
- No se proporcionan datos de despliegue, cuantización validada ni benchmarks, por lo que cualquier uso en producción requiere evaluación propia.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step333
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper de referencia citado en la model card: arXiv 2601.23143 (ThinkSafe)
- Repositorio de entrenamiento citado: slime Megatron (no se proporciona URL en la información disponible)
- Checkpoint final citado: `...-3ep-step999` (no se proporciona URL en la información disponible)
