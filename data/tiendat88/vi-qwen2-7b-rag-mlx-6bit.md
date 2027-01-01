# Tiendat88/Vi-Qwen2-7B-RAG-mlx-6bit

## Resumen

Vi-Qwen2-7B-RAG-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo AITeamVN/Vi-Qwen2-7B-RAG, una variante en vietnamita de la familia Qwen2-7B orientada a generación aumentada por recuperación (RAG). La conversión la ha realizado el usuario Tiendat88 y está pensada para ejecutarse en equipos con chips Apple Silicon mediante la librería mlx-lm.

El repositorio ocupa 6,19 GB, frente a los 15,23 GB del modelo original, lo que supone una reducción de aproximadamente el 60 % del espacio en disco. La model card reporta una perplejidad de 16,75 sobre 13.797 tokens de vietnamita (frases del conjunto de test FLEURS), muy cercana a la del original (16,69), con una concordancia top-1 del 95,7 %.

Es relevante para desarrolladores que quieran desplegar un modelo de 7B en portátiles o equipos de sobremesa con Apple Silicon sin conexión a servicios en la nube, especialmente en flujos de pregunta-respuesta sobre documentación en vietnamita. Al ser una conversión comunitaria con 0 descargas y 0 likes, debe tratarse como un artefacto experimental no validado por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2), inferida del modelo base AITeamVN/Vi-Qwen2-7B-RAG; detalles de capas y cabezas no disponibles |
| Parametros totales | 7B nominales en el modelo base; recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 6 bits (MLX); también existe una versión en 8 bits del mismo autor |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base AITeamVN/Vi-Qwen2-7B-RAG, una adaptación al vietnamita de Qwen2-7B con ajuste orientado a tareas RAG. Los detalles concretos de datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la ficha del modelo original para esos datos.

La conversión realizada en este repositorio aplica cuantización de 6 bits con MLX. Las mediciones publicadas sobre 13.797 tokens de vietnamita (frases del conjunto FLEURS) muestran el grado de deriva respecto al original: perplejidad de 16,75 (frente a 16,69 del original), divergencia KL de 0,0054 y concordancia top-1 del 95,7 %. La versión en 8 bits del mismo autor obtiene perplejidad 16,69, KL de 0,0014 y concordancia top-1 del 97,9 %. No se han publicado mediciones para idiomas distintos del vietnamita.

## Capacidades

- Generación de texto conversacional en vietnamita, con plantilla de chat aplicable mediante `apply_chat_template`.
- Orientado a preguntas y respuestas sobre contexto recuperado (RAG), por el ajuste del modelo base.
- Ejecución nativa en Apple Silicon mediante mlx-lm, con API de Python (`load`, `generate`) y modo chat de línea de comandos.
- Capacidad multilingüe más allá del vietnamita: no verificada; la model card indica explícitamente que solo se midió vietnamita.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo de texto).

## Casos de uso

- Asistente de documentación interna en vietnamita: el modelo puede integrarse en un pipeline RAG que recupere fragmentos de manuales y genere respuestas en vietnamita. Es adecuado porque el modelo base está ajustado específicamente para tareas RAG y la cuantización conserva el 95,7 % de concordancia top-1 con el original.
- Prototipado local en Mac: desarrolladores con Apple Silicon pueden validar flujos de chat y QA en vietnamita sin GPU dedicada ni conexión a la nube, gracias a los 6,19 GB del paquete y al soporte de mlx-lm.
- Atención al cliente en vietnamita en modo offline: para entornos con requisitos de privacidad (datos que no pueden salir de la máquina), la inferencia local con MLX evita el envío de datos a terceros.
- Generación y resumen de textos en vietnamita: resúmenes de actas, correos o informes, usando la plantilla de chat para controlar el formato de salida.
- Evaluación de cuantización: este repositorio sirve como referencia práctica para medir la pérdida de calidad de 6 bits frente a 8 bits y al original en un modelo de 7B en vietnamita, reutilizando la metodología de perplejidad, KL y concordancia top-1 sobre FLEURS.
- Pruebas de integración en CI: validar el pipeline de carga de pesos MLX y el formato safetensors en una máquina Apple antes de desplegar versiones más pesadas (por ejemplo, la de 8 bits u otros tamaños).

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de deriva de la cuantización sobre 13.797 tokens de vietnamita (frases de FLEURS). No son puntuaciones de calidad de respuesta ni benchmarks estándar (MMLU, HumanEval, GSM8K).

| Modelo | Tamano | Perplejidad ↓ | KL ↓ | Concordancia top-1 ↑ |
|---|---|---|---|---|
| Original (15,23 GB) | 15,23 GB | 16,69 | – | – |
| 8-bit MLX | 8,09 GB | 16,69 | 0,0014 | 97,9 % |
| 6-bit MLX (este repositorio) | 6,19 GB | 16,75 | 0,0054 | 95,7 % |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repositorio ocupa 6,19 GB en disco; con MLX se carga en memoria unificada de Apple Silicon, por lo que se recomienda al menos 8 GB de RAM unificada disponibles (no confirmado en la model card, estimación a partir del tamaño declarado).
- GPU recomendadas: Apple Silicon (M1, M2, M3 y superiores) con RAM unificada suficiente; no se soporta CUDA en este formato.
- Otros modelos de GPU: no disponibles; la cuantización MLX no es portable a GPUs NVIDIA sin reconversión.
- Cabe en equipos consumer: sí, en Mac con 8 GB o más de RAM unificada (16 GB si se desea dejar margen a otras aplicaciones).
- Opciones de despliegue: mlx-lm (`mlx_lm.chat`, API de Python), exclusivamente en macOS con chips Apple.
- Latencia y throughput: no disponibles; no se publican medidas de tokens por segundo en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vi-Qwen2-7B-RAG-mlx-6bit (este) | 7B nominales, 6 bits MLX, 6,19 GB | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| AITeamVN/Vi-Qwen2-7B-RAG (original) | 7B nominales, 15,23 GB | No disponible | Apache 2.0 | Hugging Face |
| Vi-Qwen2-7B-RAG-mlx-8bit (mismo autor) | 7B nominales, 8 bits MLX, 8,09 GB | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos Qwen2-7B en vietnamita | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a las tres versiones del mismo modelo base, ya que no se dispone de datos de modelos de otros desarrolladores con el mismo perfil en la información proporcionada.

## Limitaciones y advertencias

- Conversión comunitaria: la model card declara explícitamente que no está afiliada a los autores originales de Vi-Qwen2-7B-RAG.
- Descargas y likes a cero en el momento de la consulta: sin evidencia de uso o validación por terceros.
- Deriva de cuantización: la concordancia top-1 baja al 95,7 % frente al 97,9 % de la versión de 8 bits; en producción esta diferencia puede acumularse en tareas de precisión (datos, código, números).
- Evaluación restringida a vietnamita: no hay mediciones en otros idiomas, por lo que el rendimiento fuera del vietnamita es desconocido.
- Riesgo de alucinación: inherente a los modelos de 7B en tareas RAG; debe combinarse con mecanismos de atribución de fuentes o validación posterior.
- Contexto máximo no documentado en esta ficha: revisar la ficha del modelo base antes de diseñar prompts largos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales (incluir aviso de licencia y atribución), pero debe verificarse la cadena de licencias del modelo base.
- Compatibilidad: los pesos solo se pueden cargar con mlx-lm en Apple Silicon; no son utilizables en vLLM, TGI o llama.cpp sin conversión.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Tiendat88/Vi-Qwen2-7B-RAG-mlx-6bit
- Modelo base: https://huggingface.co/AITeamVN/Vi-Qwen2-7B-RAG
- Versión 8 bits del mismo autor: https://huggingface.co/Tiendat88/Vi-Qwen2-7B-RAG-mlx-8bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
