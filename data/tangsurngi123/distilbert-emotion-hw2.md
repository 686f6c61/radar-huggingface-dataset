# Tangsurngi123/distilbert-emotion-hw2

## Resumen

`distilbert-emotion-hw2` es un modelo de clasificacion de texto en ingles basado en DistilBERT, afinado por el usuario Tangsurngi123 para la tarea de deteccion de emociones en textos cortos con seis clases (sadness, joy, love, anger, fear y surprise). Se trata de un trabajo academico de la asignatura de fundamentos de inteligencia artificial (entrega del alumno Chen Shiyi, numero de estudiante 24300190051) y no de un modelo de produccion con soporte continuado.

El modelo parte de la arquitectura DistilBERT (transformer encoder destilado de BERT-base) con 66.958.086 parametros y se ha afinado sobre el dataset `emotion` (16.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test) durante dos epocas con `lr=2e-5` y `batch_size=32`. Su relevancia es limitada: sirve como ejemplo reproducible de fine-tuning para clasificacion de emociones y como punto de partida didactico, no como alternativa a modelos de clasificacion de emociones mas maduros.

La licencia es Apache 2.0 y los pesos estan en formato safetensors. El repositorio ocupa aproximadamente 0,3 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (DistilBERT admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT afinado para clasificacion de secuencias con seis etiquetas. DistilBERT es un transformer encoder obtenido por destilacion de BERT-base, con aproximadamente la mitad de parametros que el modelo original y una velocidad de inferencia superior. La cabeza de clasificacion proyecta la representacion del token `[CLS]` a las seis clases de emocion.

El ajuste fino se realizo sobre el dataset `emotion` con 16.000 ejemplos de entrenamiento, 2.000 de validacion y 2.000 de test, usando una tasa de aprendizaje de `2e-5`, tamano de lote 32 y 2 epocas. No se documenta en la model card el uso de tecnicas de regularizacion adicionales, aumento de datos, RLHF/DPO ni decodificacion especulativa. Tampoco se detalla la composicion exacta del dataset ni el preprocesamiento aplicado.

## Capacidades

- Clasificacion de texto en ingles en seis emociones: sadness, joy, love, anger, fear y surprise.
- Inferencia directa mediante `transformers.pipeline("text-classification")`.
- Pensado para textos cortos (frases o mensajes breves), coherente con el dataset `emotion`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de vision, audio o generacion de texto libre.
- Capacidad multilingue limitada al ingles; no se documenta soporte para otros idiomas.

## Casos de uso

- Analisis de sentimiento y emociones en redes sociales: el modelo clasifica publicaciones cortas en ingles en una de las seis emociones, util para monitorizacion de marca o estudios de opinion a pequena escala.
- Moderacion de comentarios: permite detectar mensajes con carga de ira o miedo en foros y chats en ingles, con un umbral de confianza configurable sobre la salida del pipeline.
- Etiquetado automatico de encuestas abiertas: procesar respuestas breves de usuarios en ingles y agregar la distribucion de emociones por pregunta o segmento.
- Investigacion academica y docencia: ejemplo reproducible de fine-tuning de DistilBERT sobre un dataset publico, util para practicas de NLP.
- Clasificacion de resenas de productos: asignar una emocion dominante a resenas cortas en ingles para analitica basica de satisfaccion.
- Preprocesado para pipelines de analitica: usar la emocion predicha como caracteristica adicional en modelos posteriores de recomendacion o priorizacion de tickets.
- Filtrado previo de conversaciones: marcar mensajes con emociones negativas (anger, fear, sadness) para revision humana en sistemas de atencion al cliente en ingles.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el dataset `emotion`:

| Conjunto | Accuracy | Weighted F1 |
|---|---|---|
| Validacion | 93,55 % | 0,9355 |
| Test | 92,35 % | 0,9233 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 250-300 MB, dado que el modelo tiene unos 67 millones de parametros.
- VRAM estimada con cuantizacion a int8: aproximadamente 70-100 MB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, asi como en CPU.
- GPU recomendadas para produccion a gran escala: T4, L4, A10G, A100 o H100, aunque el modelo es lo suficientemente pequeno para ejecutarse en CPU con latencias aceptables para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline), TorchServe, ONNX Runtime, y exportacion a GGUF/llama.cpp si se convierte manualmente (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en emociones |
|---|---|---|---|---|---|
| Tangsurngi123/distilbert-emotion-hw2 | 66,96 M | no disponible (DistilBERT: 512) | en | apache-2.0 | 92,35 % accuracy en test (dataset `emotion`) |
| distilbert-base-uncased (base sin fine-tuning) | 66,96 M | 512 | en | apache-2.0 | no disponible para clasificacion de emociones |
| bhadresh-savani/distilbert-base-uncased-emotion (referencia comun) | ~67 M | 512 | en | apache-2.0 | no disponible en la informacion proporcionada |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | en | apache-2.0 | no disponible en la informacion proporcionada |

Las comparaciones con modelos de terceros se incluyen solo como referencia de categoria; los datos de rendimiento de esos modelos no estan disponibles en la informacion proporcionada y no se han inventado.

## Limitaciones y advertencias

- Modelo academico de uso puntual: no hay evidencia de mantenimiento, versionado ni soporte.
- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- Entrenado con solo 2 epocas sobre 16.000 ejemplos; puede presentar sobreajuste o sesgos derivados del dataset `emotion`, cuya composicion no se detalla.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- No se documenta calibracion de probabilidades ni umbrales recomendados para produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio no incluye pesos GGUF ni cuantizaciones listas para usar; habria que generarlas manualmente.
- La longitud maxima de entrada no se especifica en la model card; se asume el limite estandar de DistilBERT (512 tokens).

## Enlaces

- Hugging Face: https://huggingface.co/Tangsurngi123/distilbert-emotion-hw2
- Dataset `emotion` (referenciado en la model card): https://huggingface.co/datasets/emotion
- Documentacion de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
