# SOTAagi2030/support-intent-classifier-release

## Resumen

El Support Intent Classifier es un modelo de clasificación de texto desarrollado por el equipo de clasificación de intenciones de SOTAagi2030, publicado como release de producción a partir de un barrido de entrenamiento interno. Está construido sobre `distilbert-base-uncased`, una versión destilada de BERT que reduce el número de capas y parámetros manteniendo una fracción significativa de la capacidad del modelo original, y se ha afinado para la tarea concreta de clasificar tickets de soporte en categorías de intención.

El modelo se seleccionó entre varias ejecuciones del barrido (run_0008) según un criterio de macro-F1 descendente, desempate por menor latencia P95 y, finalmente, por identificador de ejecución ascendente. Sobre el split `holdout` alcanza un macro-F1 de 0.8731, una accuracy de 0.9051 y una latencia P95 de 119 ms, lo que lo sitúa como una opción ligera y de baja latencia para enrutamiento automático de tickets en entornos de atención al cliente.

Es relevante porque demuestra un flujo de promoción de modelos basado en métricas reproducibles (selección entre runs con criterios explícitos) sobre una arquitectura encoder pequeña, lo que permite despliegue en CPU o GPU de gama baja con costes de inferencia reducidos. No obstante, la información pública disponible es limitada: no se detallan las etiquetas de intención, el número de clases, la composición del dataset ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | no disponible (distilbert-base-uncased tiene aproximadamente 66 millones, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (distilbert-base-uncased soporta hasta 512 tokens, dato no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (segun tags del repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de tipo DistilBERT obtenido mediante destilación de conocimiento a partir de BERT. Sobre esta base se ha realizado un ajuste fino supervisado para clasificación de texto (pipeline `text-classification`) durante 5 épocas sobre el dataset `helpdesk-intents-v2`. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, el número de clases ni si se aplicaron técnicas de regularización, aumento de datos o balanceo de clases.

La selección del checkpoint final se realizó entre ejecuciones completadas del barrido de entrenamiento, evaluadas sobre el split `holdout` y ordenadas por macro-F1 descendente, con desempate por menor latencia P95 y por `run_id` ascendente. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos híbridos; se trata de un ajuste fino convencional de un encoder para clasificación.

## Capacidades

- Clasificación de texto: asigna una etiqueta de intención a tickets de soporte, presumiblemente entre un conjunto cerrado de categorías (el número y los nombres de las clases no se detallan en la información disponible).
- Enrutamiento de tickets: adecuado para decidir a qué cola o equipo derivar una consulta entrante.
- Inferencia de baja latencia: latencia P95 de 119 ms en el split de evaluación, lo que permite uso en línea.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo discriminativo de clasificación.
- Capacidades multilingües: no disponibles; el nombre `uncased` de la base sugiere entrenamiento principalmente en inglés, pero no se confirma en la información proporcionada.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Enrutamiento automático de tickets de soporte: clasificar cada ticket entrante en una categoría de intención y derivarlo al equipo correspondiente, aprovechando la latencia P95 de 119 ms para procesamiento en línea.
- Triaje y priorización en helpdesk: asignar etiquetas de intención para ordenar la cola de atención según tipo de consulta y reducir el tiempo de primera respuesta.
- Etiquetado asistido de grandes volúmenes históricos: aplicar el clasificador sobre tickets antiguos para generar etiquetas y construir datasets de entrenamiento o análisis de tendencias.
- Filtrado previo a un LLM generativo: usar el clasificador como primera etapa para descartar o enrutar consultas antes de invocar un modelo mayor, reduciendo coste y latencia del sistema completo.
- Enrutamiento en chatbots de autoservicio: identificar la intención del usuario en el primer turno para seleccionar el flujo de conversación o la base de conocimiento adecuada.
- Monitorización y analítica de soporte: agregar las intenciones predichas para medir la distribución de motivos de contacto por periodo, canal o producto.
- Despliegue en entornos con recursos limitados: al ser un DistilBERT, puede servirse en CPU o en GPU de gama baja, lo que facilita su integración en infraestructuras modestas (siempre que se valide el rendimiento real en el dominio objetivo).

## Benchmarks y rendimiento

Los únicos datos publicados son los resultados del barrido interno sobre el split `holdout`, ordenados por macro-F1, latencia P95 y `run_id`:

| Run | Macro-F1 | Accuracy | P95 Latency (ms) |
|---|---|---|---|
| run_0008 (seleccionado) | 0.8731 | 0.9051 | 119 |
| run_0007 | 0.8731 | 0.9064 | 128 |
| run_0011 | 0.8731 | 0.9070 | 131 |
| run_0005 | 0.8665 | 0.9022 | 173 |
| run_0009 | 0.8590 | 0.8975 | 96 |
| run_0012 | 0.8420 | 0.8788 | 138 |
| run_0003 | 0.8420 | 0.8790 | 142 |
| run_0001 | 0.8112 | 0.8427 | 220 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de la arquitectura base (DistilBERT, ~66 M de parámetros según el modelo original, no confirmado en la información proporcionada), la inferencia en FP32 requiere del orden de cientos de MB, y menos aún en FP16 o cuantizado. Estas cifras son estimaciones basadas en la arquitectura base, no datos publicados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobredimensionada; el modelo está pensado para ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: sí, con margen amplio, aunque no se aportan mediciones oficiales.
- Opciones de despliegue: compatible con el ecosistema `transformers`; puede servirse con Text Generation Inference no aplica (es clasificación), pero sí con pipelines de `transformers`, ONNX Runtime, TorchServe o FastAPI con `transformers`. No se confirma soporte de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput: latencia P95 de 119 ms reportada en el split de evaluación; no se publica throughput ni latencia en hardware concreto.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor con modelos alternativos. Como referencia de categoría, se indican alternativas genéricas de clasificación de texto de tamaño similar, sin datos de rendimiento comparables en la información disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Support Intent Classifier (este modelo) | no disponible (base DistilBERT) | no disponible | apache-2.0 | Hugging Face |
| distilbert-base-uncased | ~66 M (dato del modelo original) | 512 tokens (dato del modelo original) | apache-2.0 | Hugging Face |
| bert-base-uncased | ~110 M (dato del modelo original) | 512 tokens (dato del modelo original) | apache-2.0 | Hugging Face |
| Modelos de clasificación de intenciones comparables | no disponible | no disponible | no disponible | no disponible |

No se han publicado métricas comparativas con estos modelos en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo afinado sobre un dataset privado (`helpdesk-intents-v2`) sin descripción, el riesgo de sesgo hacia las clases y el dominio de entrenamiento es alto.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea fuera de distribución: tickets con vocabulario, idioma o formato distinto al de entrenamiento pueden recibir etiquetas incorrectas.
- Idiomas soportados no declarados; la base `uncased` sugiere inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado y debe validarse.
- Número de clases, nombres de etiquetas y mapeo de salida no documentados: es imprescindible inspeccionar `config.json` y el tokenizer antes de usarlo en producción.
- El repositorio tiene un tamaño de 0.0 GB y 33 descargas, lo que sugiere que los pesos podrían no estar completamente subidos o que el artefacto es muy pequeño; conviene verificar la integridad de los ficheros.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de soporte; el uso en producción recae bajo responsabilidad del integrador.
- La selección del modelo se basó en macro-F1 y latencia sobre un único split `holdout`; no se reporta validación cruzada ni intervalos de confianza, por lo que la robustez de la métrica es desconocida.
- No hay información sobre el preprocesado requerido (longitud máxima, truncado, normalización), lo que puede afectar a la reproducibilidad de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/support-intent-classifier-release
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
