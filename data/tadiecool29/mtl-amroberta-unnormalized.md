# tadiecool29/MTL-amroberta-UnNormalized

## Resumen

MTL-amroberta-UnNormalized es un ajuste fino (fine-tuning) del modelo de lenguaje en amhárico uhhlt/am-roberta, desarrollado por el usuario tadiecool29. Se trata de un modelo encoder-only basado en la arquitectura RoBERTa, adaptado al amhárico, y entrenado de forma multitarea (MTL, multi-task learning) para resolver simultáneamente dos tareas de clasificación de texto: detección de postura (stance detection) y análisis de sentimiento. El modelo resuelve el problema de disponer de un clasificador único que cubra ambas tareas sobre texto en amhárico, un idioma de bajos recursos, sin necesidad de mantener dos cabezas de clasificación separadas.

El modelo cuenta con 442.880.263 parámetros totales (aproximadamente 443 millones), lo que lo sitúa en la gama de los encoders de tamaño base/large de la familia RoBERTa. El repositorio ocupa 1,8 GB y los pesos se distribuyen en formato safetensors. La licencia es MIT, lo que facilita su uso comercial y su integración en productos derivados.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de propósito específico para amhárico, un idioma con escasa cobertura en la IA open source; por otro, sirve como caso práctico de ajuste multitarea sobre un encoder preentrenado. No obstante, la información publicada por el autor es muy limitada (la model card está generada automáticamente y no detalla el dataset ni los usos previstos), por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa, base uhhlt/am-roberta) con cabecera multitarea de clasificación |
| Parametros totales | 442.880.263 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo base am-roberta emplea típicamente 512 tokens, pero no se confirma en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, pero no se documenta) |
| Idiomas soportados | amhárico (derivado del modelo base am-roberta); no se detalla en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder uhhlt/am-roberta, que a su vez es una adaptación al amhárico de la arquitectura RoBERTa (transformer encoder-only con atención bidireccional). Sobre ese encoder se añade una cabecera multitarea que produce simultáneamente predicciones de postura (stance) y de sentimiento (sentiment), lo que permite compartir representaciones entre ambas tareas y reducir el coste de mantener dos clasificadores independientes. El nombre "UnNormalized" sugiere que el preprocesado del texto de entrada no aplica normalización, aunque el autor no lo documenta explícitamente.

El entrenamiento se realizó con el Trainer de Hugging Face durante 10 épocas, con un learning rate de 1e-05, batch size de entrenamiento de 16, batch de evaluación de 32, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08), scheduler coseno con 300 pasos de warmup, semilla 42 y precisión mixta nativa (AMP). El dataset de entrenamiento no se especifica ("unknown dataset" en la model card). La curva de entrenamiento muestra un sobreajuste claro: la pérdida de entrenamiento baja de 1,7382 a 0,5109 mientras la de validación toca mínimo en la época 3 (1,4514) y repunta hasta 1,6264 en la época 10, con las métricas F1 estabilizándose a partir de la época 4-5.

## Capacidades

- Clasificación de postura (stance detection) sobre texto en amhárico: determina la postura expresada respecto a un tema o afirmación.
- Análisis de sentimiento en amhárico: clasifica la polaridad del texto.
- Aprendizaje multitarea: una única pasada del encoder alimenta ambas cabeceras, compartiendo representaciones.
- Codificación de texto (embeddings contextuales) reutilizable para otras tareas de clasificación o extracción de características.
- No soporta generación de texto, razonamiento libre, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo instructivo).
- Capacidades multilingües: no documentadas; el modelo base está orientado al amhárico.

## Casos de uso

- Moderación de comentarios en amhárico: clasificar automáticamente la postura y el sentimiento de comentarios en redes sociales o foros para priorizar revisiones humanas, aprovechando que el modelo emite ambas etiquetas en una sola inferencia.
- Análisis de opinión pública: procesar grandes volúmenes de texto en amhárico (noticias, tuits) y agregar la distribución de posturas y sentimientos sobre temas concretos.
- Investigación en procesamiento de lenguaje de bajos recursos: usar el modelo como línea base reproducible para experimentos de stance detection y sentiment analysis en amhárico, dado que la licencia MIT y el formato safetensors facilitan la reproducibilidad.
- Enriquecimiento de datasets: etiquetar corpus no anotados en amhárico con postura y sentimiento para alimentar pipelines de análisis posteriores o entrenar modelos más grandes.
- Monitorización de marca o reputación: detectar de forma temprana menciones con sentimiento negativo o posturas críticas hacia una organización en contenido en amhárico.
- Filtrado previo en sistemas de atención al cliente: clasificar los mensajes entrantes por sentimiento para enrutarlos a agentes especializados o a respuestas automáticas adecuadas.
- Análisis de discurso político o mediático: estudiar la evolución de posturas sobre temas de actualidad en medios en amhárico a lo largo del tiempo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin entradas adicionales; los datos provienen de la tabla de entrenamiento de la model card):

| Metrica | Valor final (epoca 10) | Mejor valor observado |
|---|---|---|
| Loss (validacion) | 1,6264 | 1,4514 (epoca 3) |
| Stance F1 | 0,7500 | 0,7533 (epocas 8-9) |
| Sentiment F1 | 0,7048 | 0,7066 (epoca 7) |
| F1 (media) | 0,7274 | 0,7278 (epoca 7) |
| Stance Acc | 0,7394 | 0,7431 (epocas 8-9) |
| Sentiment Acc | 0,7095 | 0,7107 (epoca 7) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,8 GB para los pesos (443 M de parámetros × 4 bytes), más memoria para activaciones y batch.
- En FP16/BF16: aproximadamente 0,9 GB de pesos, cómodo en cualquier GPU consumer.
- En cuantización INT8: alrededor de 0,45 GB de pesos; en INT4, unos 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; para lotes grandes o despliegue en servidor, A100 o H100 ofrecen margen de sobra pero no son necesarias.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), vLLM no aplica de forma nativa a encoders de clasificación, TGI con soporte de clasificación, ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte la cabecera de clasificación (no documentado por el autor).
- Latencia y throughput: no disponibles; al ser un encoder de 443 M de parámetros, la inferencia es rápida (del orden de milisegundos por muestra en GPU), pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTL-amroberta-UnNormalized | 442,9 M | no disponible | Stance + sentiment (amhárico) | MIT | Hugging Face |
| uhhlt/am-roberta (modelo base) | ~443 M (estimado) | no disponible | Encoder de propósito general (amhárico) | no disponible en la información | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Encoder multilingüe | MIT | Hugging Face |
| AfroXLMR-base | ~278 M | 512 tokens | Encoder multilingüe africano (incluye amhárico) | MIT | Hugging Face |

La comparación con XLM-RoBERTa y AfroXLMR es orientativa: son encoders multilingües que cubren amhárico y podrían servir de alternativa, pero no se dispone de resultados comparativos publicados para las tareas de stance y sentiment en este modelo concreto. El dato de parámetros de uhhlt/am-roberta es una estimación a partir del tamaño del ajuste fino y no está confirmado en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones, lo que dificulta evaluar su robustez y generalización.
- Sobreajuste evidente: la pérdida de validación mínima se alcanza en la época 3 y empeora hasta la época 10, por lo que el checkpoint final no es el óptimo en pérdida; conviene evaluar checkpoints intermedios.
- El modelo está especializado en dos tareas concretas (stance y sentiment) y no es un modelo generativo ni instructivo; no debe usarse para generar texto.
- Cobertura lingüística limitada al amhárico; no se documenta su comportamiento en otros idiomas.
- Riesgo de sesgos heredados del corpus de preentrenamiento y del dataset de ajuste fino, que no se describe; no se han publicado análisis de sesgo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base uhhlt/am-roberta antes de un despliegue comercial.
- Sin descargas ni likes en el momento de la consulta, y sin pipeline declarado: la integración en producción requiere validación propia.
- El nombre "UnNormalized" sugiere un preprocesado sin normalización del texto; si el texto de entrada se normaliza de forma distinta a la del entrenamiento, el rendimiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/MTL-amroberta-UnNormalized
- Modelo base: https://huggingface.co/uhhlt/am-roberta
