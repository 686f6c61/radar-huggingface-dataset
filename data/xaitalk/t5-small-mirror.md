# xaitalk/t5-small-mirror

## Resumen

`xaitalk/t5-small-mirror` es una copia espejo del modelo `google-t5/t5-small` publicado por Google Research. No se trata de un modelo nuevo ni de un ajuste fino: el autor, xaitalk, replica byte a byte los pesos y ficheros de configuración del repositorio original para usarlo como respaldo cuando el repositorio del publicador no esté disponible. La autoría intelectual, la licencia y los créditos corresponden íntegramente a Google.

T5-small es un transformer encoder-decoder de tipo text-to-text con aproximadamente 60 millones de parámetros, presentado en el artículo "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer" (Raffel et al., 2020). Su planteamiento unifica todas las tareas de NLP (traducción, resumen, clasificación, respuesta a preguntas) bajo un mismo formato de entrada y salida de texto, lo que lo convierte en una pieza de referencia para investigación y para pipelines ligeros de generación.

La relevancia de este repositorio concreto es limitada: se trata de un espejo de disponibilidad, no de una mejora. Resulta útil para entornos con requisitos de reproducibilidad estricta o para pipelines que necesitan una fuente alternativa del mismo artefacto. El repositorio ocupa 1,0 GB e incluye pesos en PyTorch (safetensors y bin), TensorFlow y Flax, además del tokenizador SentencePiece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, text-to-text) |
| Parametros totales | ~60 millones (T5-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (T5-small se entrena con spans de 512 tokens de entrada y 512 de salida) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo no incluye variantes ONNX cuantizadas (el publicador si las tiene) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo original es predominantemente ingles, entrenado sobre C4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch bin, TensorFlow H5, Flax msgpack |

## Arquitectura y entrenamiento

T5-small sigue la arquitectura transformer encoder-decoder original de Vaswani et al., adaptada al paradigma text-to-text: toda tarea se formula como una secuencia de entrada con un prefijo de tarea (por ejemplo, "translate English to German:") y una secuencia de salida generada de forma autorregresiva. El modelo pequeño de la familia T5 tiene 6 capas en encoder y 6 en decoder, con dimensión oculta de 512, 8 cabezas de atención y feed-forward de 2048.

El entrenamiento original combina preentrenamiento sobre C4 (Colossal Clean Crawled Corpus, cientos de miles de millones de tokens de texto web en inglés) con un objetivo de span corruption (se enmascaran spans contiguos y el modelo debe reconstruirlos), seguido de ajuste fino multitarea sobre una mezcla de benchmarks supervisados (GLUE, SuperGLUE, SQuAD, WMT, CNN/DailyMail, entre otros). No se empleó RLHF ni DPO. El repositorio espejo no aporta información adicional sobre el proceso de entrenamiento; toda la documentación técnica relevante está en el artículo original y en la model card del publicador (`README-upstream.md`).

## Capacidades

- Generación de texto condicionada a una tarea mediante prefijos (traducción, resumen, paráfrasis, respuesta a preguntas).
- Clasificación de texto y análisis de sentimiento reformulados como generación.
- Respuesta a preguntas extractiva y generativa sobre pasajes de contexto.
- Traducción automática entre pares de idiomas vistos durante el ajuste fino multitarea.
- Resumen abstractivo de documentos.
- Razonamiento aritmético básico y tareas de sentido común de complejidad baja.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso con agentes ni modo thinking.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües limitadas y no documentadas en este repositorio.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede reformularse como generador de etiquetas ("classify: <texto>") y ejecutarse en CPU para volumetría media, gracias a sus 60M de parámetros.
- Resumen de documentos cortos en pipelines de extracción: útil para preprocesar correos o artículos antes de pasarlos a un modelo mayor, con coste computacional mínimo.
- Generación de preguntas y respuestas sobre FAQs: se le pasa el contexto y la pregunta y devuelve la respuesta, adecuado para bases de conocimiento acotadas.
- Traducción ligera en el edge: al caber en unos pocos cientos de MB en FP32 (o menos cuantizado), puede desplegarse en dispositivos con recursos limitados.
- Filtrado y normalización de texto en pipelines ETL: reformateo, corrección de mayúsculas o generación de variantes controladas.
- Baseline de investigación: sirve como referencia para comparar arquitecturas encoder-decoder pequeñas en experimentos académicos.
- Reproducibilidad de pipelines: al ser un espejo byte a byte del original, permite fijar una fuente alternativa si el repositorio del publicador cae.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye métricas; los resultados oficiales de T5-small están en el artículo de Raffel et al. (2020), pero no se reproducen aquí para no inventar cifras.

## Requisitos de hardware

- VRAM estimada: ~250 MB en FP32 (60M parámetros × 4 bytes), ~125 MB en FP16, ~60-70 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 lo ejecutan con holgura.
- Cabe en cualquier GPU de consumo e incluso en CPU; el cuello de botella es la latencia, no la memoria.
- Opciones de despliegue: `transformers` (PyTorch, TensorFlow, Flax), `llama.cpp` no aplica directamente, `ONNX Runtime` (requiere exportar, ya que el repo no incluye los ONNX del publicador), `TorchServe`, `Triton Inference Server`, `FastAPI` con `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la práctica, en CPU se esperan decenas de milisegundos por secuencia corta, y en GPU de consumo, milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `xaitalk/t5-small-mirror` | ~60M | no disponible (entrenado con 512) | Apache 2.0 | Hugging Face (espejo) |
| `google-t5/t5-small` | ~60M | 512 | Apache 2.0 | Hugging Face (original) |
| `google-t5/t5-base` | ~220M | 512 | Apache 2.0 | Hugging Face |
| `facebook/bart-base` | ~140M | 1024 | MIT | Hugging Face |

La comparativa se limita a la familia T5 y a BART por ser los encoder-decoder pequeños más habituales. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo, no un modelo entrenado por xaitalk: cualquier problema de calidad es responsabilidad del modelo original de Google.
- Riesgo de alucinación inherente a los modelos generativos de esta escala; no es fiable para hechos verificables sin contexto.
- El modelo original está entrenado principalmente en inglés; el rendimiento en castellano puede degradarse notablemente.
- Ventana de contexto efectiva de 512 tokens en el entrenamiento original; entradas más largas requieren truncado.
- No incluye los ficheros ONNX ni `rust_model.ot` del publicador, por lo que despliegues basados en ONNX o Rust requieren exportación manual.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar la atribución a Google y la cita del artículo.
- El repositorio se creó el 2026-12-07 y no tiene descargas ni likes: no hay evidencia de uso en producción.
- Para producción seria, se recomienda usar el repositorio original `google-t5/t5-small` como fuente primaria.

## Enlaces

- Repositorio espejo: https://huggingface.co/xaitalk/t5-small-mirror
- Repositorio original: https://huggingface.co/google-t5/t5-small
- Artículo de referencia: Raffel et al., "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer", JMLR 21(140), 2020. https://jmlr.org/papers/v21/20-074.html
- Repositorio de código de T5: https://github.com/google-research/text-to-text-transfer-transformer
- Documentación de `transformers` para T5: https://huggingface.co/docs/transformers/model_doc/t5
