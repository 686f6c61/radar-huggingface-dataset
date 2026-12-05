# rajanrathore07/phishing-bert

## Resumen

`rajanrathore07/phishing-bert` es un modelo de clasificación de texto basado en la arquitectura BERT, publicado en Hugging Face por el usuario rajanrathore07. Por su nombre y su pipeline (`text-classification`), está orientado a la detección de phishing, presumiblemente clasificando textos (URLs, correos o mensajes) como legítimos o fraudulentos. El repositorio tiene 109.483.778 parámetros totales según los pesos en safetensors, lo que corresponde al tamano estándar de un BERT-base (aproximadamente 110 millones de parámetros).

La relevancia de este modelo es limitada y fundamentalmente práctica: se trata de un checkpoint de tipo encoder para clasificación binaria o multiclase, no de un modelo generativo. No dispone de model card sustantiva (la existente es la plantilla automática de Hugging Face sin rellenar), no declara licencia, idiomas ni datos de entrenamiento, y acumula 167 descargas y 1 like desde su creación en septiembre de 2026. Es, por tanto, un modelo de nicho, probablemente un fine-tuning personal o experimental, cuya evaluación rigurosa no es posible con la información pública disponible.

Su interés para desarrolladores e investigadores radica en que puede servir como punto de partida para tareas de filtrado de spam/phishing, pero cualquier uso en producción exigiría una validación independiente exhaustiva, dado que el autor no documenta procedencia, datos ni métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, tipo BERT-base) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los modelos BERT-base suelen limitarse a 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es BERT, un transformer encoder bidireccional. El recuento de parámetros (109,48 millones) coincide con el de BERT-base, lo que sugiere una inicialización a partir de un checkpoint BERT-base y un posterior fine-tuning para clasificación de texto. El tag `arxiv:1910.09700` presente en el repositorio corresponde al artículo de Lacoste et al. sobre el impacto ambiental del aprendizaje automático, citado en la plantilla de la model card, y no a un paper del modelo en sí.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset, la existencia de RLHF/DPO (poco habitual en modelos encoder de clasificación) ni los hiperparámetros de entrenamiento. La model card es la plantilla automática de Hugging Face con todos los campos marcados como «More Information Needed». Tampoco se documenta ninguna innovación técnica (atención lineal, decodificación especulativa, etc.), lo cual es coherente con un encoder BERT estándar.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado presumiblemente a discriminar contenido de phishing frente a contenido legítimo.
- Clasificación binaria o multiclase de fragmentos de texto (URLs, correos, mensajes), inferida del nombre del modelo y del pipeline, no confirmada por documentación.
- Extracción de embeddings de texto: al ser un modelo BERT, puede emplearse como encoder para representaciones vectoriales, aunque no se documenta su calidad para esta tarea.
- No dispone de generación de texto, razonamiento multi-paso, matemáticas ni código.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se documentan capacidades especiales (thinking mode, visión, audio).

## Casos de uso

- Filtrado de correo electrónico: clasificar mensajes entrantes como sospechosos o legítimos antes de que lleguen a la bandeja de entrada, usando el modelo como clasificador en un pipeline de preprocesamiento. Requiere validación previa con datos propios, dado que no hay métricas publicadas.
- Detección de URLs maliciosas: analizar el texto de enlaces o páginas para señalar posibles intentos de phishing. Adecuado por su bajo coste computacional (110 M de parámetros), pero sin garantías de precisión documentadas.
- Moderación de comentarios y mensajes en foros o chats: marcar contenido que imite patrones de ingeniería social, como parte de una capa de filtrado previa a la revisión humana.
- Enriquecimiento de sistemas antispam existentes: emplear el modelo como señal adicional (ensemble) junto a reglas heurísticas o listas de bloqueo, aprovechando su tamaño reducido para inferencia en CPU.
- Investigación académica sobre detección de phishing: usar el checkpoint como línea base para comparar con otros clasificadores, siempre que se documente su procedencia y se reentrene o valide con datos públicos.
- Prototipado rápido de clasificadores de seguridad: servir de punto de partida para fine-tuning adicional sobre un corpus propio de correos o mensajes etiquetados, dado que el formato safetensors es compatible con `transformers`.
- Extracción de embeddings para clustering de textos sospechosos: agrupar mensajes similares en campañas de phishing para análisis forense, aunque la calidad de los embeddings no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB (109,48 M de parámetros × 4 bytes); en fp16, unos 0,22 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100. Funciona en CPU con latencia aceptable para clasificación de textos cortos.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), `text-embeddings-inference` (tag presente en el repositorio), endpoints compatibles, y potencialmente ONNX o llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles. Para un BERT-base en GPU moderna se espera un throughput del orden de cientos a miles de secuencias cortas por segundo, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rajanrathore07/phishing-bert | 109,48 M | no disponible | Clasificación de texto (phishing) | no disponible | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Encoder general, fine-tuneable | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | ~66 M | 512 tokens | Encoder general, fine-tuneable | Apache 2.0 | Hugging Face |
| roberta-base | ~125 M | 512 tokens | Encoder general, fine-tuneable | MIT | Hugging Face |

La comparación se limita a la arquitectura y el tamaño, ya que no hay datos de rendimiento del modelo analizado. Frente a los checkpoints oficiales de BERT y RoBERTa, `phishing-bert` no aporta documentación de licencia, datos ni métricas, lo que reduce su atractivo frente a partir de un BERT-base oficial y hacer fine-tuning propio con un corpus documentado.

## Limitaciones y advertencias

- Model card vacía: no se documentan datos de entrenamiento, procedencia del checkpoint base, hiperparámetros ni evaluación. La reproducibilidad es nula.
- Licencia no disponible: no puede asumirse uso comercial. Cualquier despliegue en producción requiere aclarar la licencia con el autor.
- Idiomas no declarados: se desconoce si el modelo está entrenado en inglés, castellano u otros idiomas, lo que impide garantizar su comportamiento en textos en castellano.
- Riesgo de sesgo y de falsos positivos/negativos: al no haber evaluación, no puede estimarse la tasa de error en detección de phishing, lo que en un contexto de seguridad puede tener consecuencias graves (bloqueo de correos legítimos o paso de fraudulentos).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas sin calibración documentada.
- Contexto limitado: si sigue la configuración estándar de BERT-base, la ventana sería de 512 tokens, insuficiente para documentos largos; no confirmado.
- Sin garantías de mantenimiento: 1 like y 167 descargas sugieren un proyecto personal sin soporte comunitario.
- Fecha de creación futura (2026) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en él.
- Uso en producción: exigiría reentrenamiento o validación con un conjunto de test propio, además de monitorización continua por deriva de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajanrathore07/phishing-bert
- Paper citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- Documentación de BERT en transformers: https://huggingface.co/docs/transformers/model_doc/bert
