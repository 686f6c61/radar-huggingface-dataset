# SentienIO/decider

## Resumen

Decider es un modelo de clasificación de texto en inglés desarrollado por SentienIO, especializado en inferencia de lenguaje natural (NLI), verificación de hechos y detección de alucinaciones. Se presenta como una herramienta para comprobar si una afirmación está respaldada, contradicha o no tiene evidencia en un texto de referencia proporcionado por el usuario, lo que resulta útil para validar respuestas de chatbots frente a políticas o documentación interna.

El modelo se basa en `cross-encoder/nli-MiniLM2-L6-H768` y ha sido ajustado con 114.455 pares más datos de replay. Cuenta con aproximadamente 82,1 millones de parámetros y una ventana de contexto de 256 tokens que cubre ambas entradas (premisa y afirmación), lo que limita el análisis de pasajes extensos. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, y puede ejecutarse en CPU.

Su relevancia actual radica en la creciente necesidad de mecanismos ligeros y deterministas para auditar salidas de modelos generativos, detectar afirmaciones no respaldadas por una fuente y aplicar umbrales configurables (por defecto 0,3873 para la clase entailment) en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, base MiniLM2-L6-H768) para clasificación de secuencias |
| Parametros totales | 82.120.707 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (cubre premisa y afirmación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Decider es un cross-encoder basado en RoBERTa con backbone MiniLM2-L6-H768, configurado como `AutoModelForSequenceClassification` con etiquetas de NLI (incluida `entailment`, referenciada en el ejemplo de uso). Al ser un cross-encoder, procesa conjuntamente la premisa (texto de referencia) y la hipótesis (afirmación a verificar), lo que permite capturar interacciones entre ambas secuencias a costa de no poder precomputar representaciones independientes.

El ajuste fino se realizó sobre 114.455 pares de entrenamiento más datos de replay, según indica la model card. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo incluye un archivo `thresholds.json` con un umbral global de 0,3873 para determinar si una afirmación está respaldada, y expone `decision_max_length` en su configuración.

## Capacidades

- Clasificación de texto en inglés para inferencia de lenguaje natural (NLI).
- Verificación de hechos: comprobar si una afirmación está respaldada por un texto de referencia.
- Detección de alucinaciones: identificar afirmaciones que contradicen o añaden detalles no presentes en la fuente.
- Distinción entre soporte, contradicción y ausencia de evidencia mediante puntuaciones de probabilidad y umbral configurable.
- Ejecución en CPU con dependencias estándar (`torch`, `transformers`).
- Compatible con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Auditoría de respuestas de chatbots: el modelo compara cada afirmación generada por un asistente contra la política o documentación de referencia y marca como no respaldadas aquellas cuya puntuación de entailment cae por debajo de 0,3873, permitiendo filtrar respuestas antes de mostrarlas al usuario.
- Cumplimiento normativo en atención al cliente: se valida que las respuestas sobre devoluciones, garantías o condiciones contractuales se ajusten literalmente a la política publicada, detectando tanto contradicciones como detalles inventados.
- Verificación de resúmenes automáticos: dado un documento fuente y un resumen generado, se comprueba afirmación por afirmación si cada una está respaldada, útil en pipelines de generación aumentada por recuperación (RAG).
- Control de calidad en bases de conocimiento: al ingerir artículos o fichas, se contrastan afirmaciones nuevas contra la versión canónica para detectar discrepancias antes de publicar.
- Filtrado de salidas en sistemas RAG: tras recuperar fragmentos y generar una respuesta, Decider actúa como capa de verificación que descarta afirmaciones sin evidencia en los fragmentos recuperados.
- Detección de contradicciones en documentación técnica: comparar afirmaciones de un manual contra la especificación de referencia para señalar inconsistencias en revisiones.
- Evaluación offline de modelos generativos: medir la tasa de afirmaciones no respaldadas en un conjunto de respuestas generadas frente a una fuente de verdad, como métrica de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un archivo `evaluation.md` con benchmarks, tiempos en CPU y limitaciones, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~82 millones de parámetros en fp32, el peso ocupa aproximadamente 0,33 GB; en fp16 alrededor de 0,16 GB. La memoria adicional depende del tamaño de lote y de la longitud de secuencia (máximo 256 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en iGPU con memoria suficiente.
- Ejecución en CPU: soportada explícitamente según la model card ("Try it on CPU"), con dependencias `torch>=2.6,<3` y `transformers>=5.24.1,<6`.
- Opciones de despliegue: `transformers` (AutoModelForSequenceClassification), `text-embeddings-inference` y endpoints compatibles según los tags del Hub. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card remite a `evaluation.md` para tiempos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SentienIO/decider | 82,1 M | 256 tokens | NLI, verificación de hechos, detección de alucinaciones (inglés) | Apache 2.0 | Hugging Face |
| cross-encoder/nli-MiniLM2-L6-H768 | ~82 M (modelo base) | no disponible | NLI genérico | no disponible en la información | Hugging Face |
| SentienIO/decider-medium | no disponible | no disponible | NLI, verificación de hechos (variante mayor de la misma familia) | no disponible en la información | Hugging Face |

La comparativa se limita a los modelos referenciados en la información disponible; no se aportan datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- Ventana de contexto de 256 tokens compartida entre premisa y afirmación: pasajes largos pueden perder evidencia relevante y producir falsos negativos.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de clasificación errónea cuando la afirmación requiere inferencia más allá del texto literal o cuando la evidencia está fuera de la ventana.
- El umbral por defecto (0,3873) es global; puede requerir calibración por dominio para reducir falsos positivos o negativos.
- Al ser un cross-encoder, no permite precomputar embeddings de la premisa, lo que limita su escalabilidad en comparación con bi-encoders en escenarios de alto volumen.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero deben respetarse las condiciones de la licencia.
- No se dispone de información sobre sesgos conocidos ni sobre evaluación de robustez frente a entradas adversarias.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/SentienIO/decider
- Colección Decider en Hugging Face: https://huggingface.co/collections/SentienIO/decider-6b1ccad65b9fb3c9ec415ce5
- Repositorio GitHub: https://github.com/sentien-io/decider
- Licencia: https://github.com/sentien-io/decider/blob/main/LICENSE
- Demo: https://www.sentien.io/decider
- Notebook público: https://huggingface.co/SentienIO/decider-small/resolve/main/decider.ipynb?download=true
- Colab: https://colab.research.google.com/github/sentien-io/decider/blob/main/examples/decider.ipynb
- Evaluación: https://huggingface.co/SentienIO/decider-small/blob/main/evaluation.md
- Modelo base: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Variante Medium: https://huggingface.co/SentienIO/decider-medium
