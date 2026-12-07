# Yuto04/bert-tiny-ticket-priority

## Resumen

bert-tiny-ticket-priority es un clasificador de texto de tres clases (urgencia baja, media y alta) obtenido mediante fine-tuning del modelo prajjwal1/bert-tiny. Lo publica el usuario Yuto04 en Hugging Face bajo licencia MIT. El modelo resuelve una tarea muy concreta: asignar un nivel de prioridad a tickets de soporte, presumiblemente en un contexto de helpdesk o gestión de incidencias.

La relevancia de este modelo no reside en su capacidad bruta, sino en su extrema ligereza. bert-tiny es una variante reducida de BERT con solo dos capas y una dimensión oculta de 128, lo que lo hace adecuado para inferencia en CPU, entornos con recursos limitados o como componente de un pipeline de clasificación previa antes de modelos mayores. El fine-tuning se realizó durante 5 épocas con una tasa de aprendizaje de 3e-5, según indica la model card.

No obstante, la información publicada es mínima: no se detallan los datos de entrenamiento, el tamaño del dataset, las métricas de evaluación por clase ni los idiomas soportados. La model card solo reporta una pérdida de evaluación de 0.41, sin contexto sobre qué significa ese valor en términos de precisión o F1. Cualquier evaluación rigurosa requeriría reproducir el entrenamiento o validar el modelo sobre un conjunto propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) |
| Parametros totales | no disponible (bert-tiny tiene aproximadamente 4,4 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (bert-tiny soporta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa; compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (formato estándar de transformers) |

## Arquitectura y entrenamiento

El modelo se basa en prajjwal1/bert-tiny, una arquitectura transformer encoder con 2 capas, 2 cabezas de atención y una dimensión oculta de 128, lo que resulta en aproximadamente 4,4 millones de parámetros. Sobre esta base se añadió una cabeza de clasificación para tres clases (urgencia baja, media y alta). El fine-tuning se realizó durante 5 épocas con una tasa de aprendizaje de 3e-5, según la model card.

No se especifica el dataset utilizado, el número de ejemplos, la composición de las clases ni si se aplicaron técnicas de aumento de datos o balanceo. Tampoco se indica si hubo validación cruzada o si se usó una partición de validación separada. La única métrica reportada es una pérdida de evaluación de 0.41, que por sí sola no permite inferir la calidad del clasificador en términos de precisión, recall o F1 por clase.

## Capacidades

- Clasificación de texto en tres categorías de urgencia: baja, media y alta.
- Inferencia rápida y ligera gracias al reducido tamaño del modelo base.
- Compatible con la librería transformers y con el pipeline de text-classification.
- No soporta tool calling ni function calling.
- No está diseñado para generación de texto, razonamiento multi-paso ni agentes.
- Capacidades multilingües no documentadas; probablemente limitado al idioma de los datos de entrenamiento, que no se especifica.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje automático de tickets de soporte: el modelo asigna un nivel de urgencia a cada ticket entrante, permitiendo priorizar la cola de atención. Su tamaño reducido permite ejecutarlo en CPU y procesar lotes grandes con bajo coste.
- Enrutamiento en helpdesk: clasificar tickets como baja, media o alta urgencia para dirigirlos a distintos equipos o colas de trabajo, reduciendo el tiempo de respuesta manual.
- Filtrado previo en pipelines de atención al cliente: usar el modelo como primera etapa para separar incidencias críticas antes de pasarlas a un modelo mayor o a un agente humano.
- Monitorización de incidencias en producción: clasificar automáticamente alertas o mensajes de error en función de su urgencia para activar escalados.
- Análisis de feedback de usuarios: etiquetar reseñas o mensajes de soporte según su nivel de criticidad para priorizar la revisión.
- Prototipado rápido: servir como baseline ligero en experimentos de clasificación de urgencia antes de invertir en modelos mayores o en anotación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es una pérdida de evaluación de 0.41, sin contexto sobre el conjunto de validación ni comparación con otras aproximaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa; el modelo ocupa aproximadamente 17 MB en disco.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problemas. Cualquier GPU consumer (GTX 1050, RTX 2060, etc.) es más que suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, TorchScript, o integración en servicios ligeros (FastAPI, Flask).
- Latencia y throughput: no disponibles, pero por el tamaño del modelo se espera latencia de milisegundos en CPU y throughput alto en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-tiny-ticket-priority | ~4,4 M (bert-tiny) | no disponible (hasta 512 en base) | Clasificación de urgencia (3 clases) | MIT | Hugging Face |
| prajjwal1/bert-tiny | ~4,4 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | ~66 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento específicas para la tarea de clasificación de urgencia, ya que no se han publicado métricas más allá de la pérdida de evaluación.

## Limitaciones y advertencias

- No se documentan los datos de entrenamiento, por lo que se desconoce el dominio, el idioma y la distribución de clases; el modelo puede generalizar mal fuera del contexto original.
- La única métrica reportada es la pérdida de evaluación (0.41), insuficiente para evaluar la calidad real del clasificador.
- Riesgo de alucinación no aplica directamente (es un clasificador, no un generador), pero sí de clasificaciones erróneas en casos límite.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de género, idioma o dominio.
- Licencia MIT permite uso comercial, pero el modelo base prajjwal1/bert-tiny tiene licencia Apache 2.0; conviene verificar la compatibilidad.
- Sin garantías de robustez en producción: se recomienda validar con un conjunto propio antes de desplegarlo.
- No se especifican los idiomas soportados; probablemente limitado al idioma de los datos de entrenamiento.

## Enlaces

- [Hugging Face: Yuto04/bert-tiny-ticket-priority](https://huggingface.co/Yuto04/bert-tiny-ticket-priority)
- [Modelo base: prajjwal1/bert-tiny](https://huggingface.co/prajjwal1/bert-tiny)
