# ssc1145141919810/distilbert-emotion-6class-26801980078

## Resumen

`distilbert-emotion-6class-26801980078` es un modelo de clasificación de texto en inglés obtenido por ajuste fino completo de `distilbert-base-uncased` sobre el conjunto de datos `emotion` (CARER, Saravia et al., EMNLP 2018). Lo publica el usuario `ssc1145141919810` como resultado de un trabajo académico (HW2 de la asignatura de fundamentos de inteligencia artificial, con número de estudiante 26801980078) y corresponde a la mejor combinación de hiperparámetros de un barrido de 10 configuraciones.

El modelo resuelve una tarea concreta de clasificación multiclase en seis emociones: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`. Con 66.958.086 parámetros y un repositorio de 0,3 GB, es un clasificador ligero pensado para inferencia rápida en CPU o GPU de gama baja, no para generación de texto. Su relevancia es acotada: sirve como referencia reproducible de un pipeline de ajuste fino de DistilBERT y como ejemplo de clasificador de emociones en inglés con métricas publicadas en la model card.

No se trata de un modelo generativo ni conversacional: no tiene ventana de contexto en el sentido de los LLM, no soporta tool calling ni agentes, y su salida es una etiqueta de emoción con una puntuación por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) para clasificación de secuencias |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de `distilbert-base-uncased`; no se indica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | emotion (CARER, Saravia et al., EMNLP 2018) |
| Etiquetas | sadness, joy, love, anger, fear, surprise |
| Tamaño del repositorio | 0,3 GB |
| Descargas / likes | 33 / 1 |

## Arquitectura y entrenamiento

El modelo es un `DistilBERT` estándar con una cabeza de clasificación de secuencias sobre la representación del token `[CLS]`, ajustado con todos los parámetros (no congelados) sobre `distilbert-base-uncased`. DistilBERT es un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT-base, con aproximadamente la mitad de parámetros que el original y una velocidad de inferencia mayor a coste de una ligera pérdida de calidad.

El ajuste fino se realizó sobre el dataset `emotion` de Hugging Face (CARER), con 16.000 ejemplos de entrenamiento y 2.000 de validación. La model card documenta el barrido de 10 configuraciones y señala que la publicada es la mejor: `learning_rate=2e-5`, `num_train_epochs=3`, `batch_size=16` y `weight_decay=0.01`. No se menciona uso de RLHF, DPO ni ninguna innovación técnica adicional; el resto de configuraciones del barrido no se subió al repositorio.

## Capacidades

- Clasificación de texto en inglés en seis clases de emoción: `sadness`, `joy`, `love`, `anger`, `fear` y `surprise`.
- Salida de logits y probabilidades por clase mediante la pipeline `text-classification` de `transformers`.
- Procesamiento de entradas de hasta 512 tokens (límite de la arquitectura base).
- Compatible con `text-embeddings-inference` y con endpoints compatibles según las etiquetas del Hub.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes ni capacidades multimodales.
- No dispone de modo de razonamiento ni de etiquetas think.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Análisis de sentimiento y emociones en redes sociales: clasificar publicaciones o comentarios en inglés en una de las seis emociones para monitorizar la reacción de una audiencia ante un lanzamiento o una campaña.
- Moderación de comunidades: detectar mensajes con carga de `anger` o `fear` como señal previa para revisión humana en foros y chats en inglés.
- Encuestas de satisfacción: etiquetar respuestas abiertas de clientes en inglés y agregar la distribución de emociones por producto o periodo.
- Investigación académica en procesamiento de lenguaje natural: reproducir el ajuste fino de DistilBERT sobre CARER y comparar hiperparámetros con los resultados publicados en la model card.
- Filtrado de datasets: etiquetar grandes volúmenes de texto en inglés para construir subconjuntos equilibrados por emoción antes de entrenar otros modelos.
- Sistemas de alerta temprana en atención al cliente: puntuar tickets en inglés y enrutar los que presenten alta probabilidad de `anger` o `sadness` a un agente humano con prioridad.
- Clasificación por lotes en CPU: al ser un modelo de 67 millones de parámetros, permite procesar miles de textos por minuto en CPU sin necesidad de GPU, lo que lo hace adecuado para tareas de etiquetado offline.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validación de `emotion` (2.000 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9425 |
| Weighted F1 | 0,9426 |
| Macro F1 | 0,9163 |
| Eval loss | 0,1487 |

No se han publicado resultados de benchmarks adicionales (GLUE, MMLU u otros) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB solo para pesos (67 M de parámetros), más activaciones; en la práctica cabe holgadamente en cualquier GPU con 1 GB o más.
- En FP16 o con cuantización a 8 bits, el consumo de pesos baja a unos 135 MB o 67 MB respectivamente.
- Cabe en GPU de consumo como GTX 1060, RTX 2060, RTX 3060, RTX 4090, así como en CPU sin GPU dedicada.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference`, endpoints de Hugging Face compatibles, y exportación a ONNX o cuantización con herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera inferencia en milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.
- El repositorio ocupa 0,3 GB, por lo que el almacenamiento necesario es mínimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-emotion-6class-26801980078 | 66.958.086 | 512 tokens | Clasificación de 6 emociones en inglés | Apache 2.0 | Hugging Face (33 descargas) |
| distilbert-base-uncased | 66.955.266 | 512 tokens | Modelo base sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Modelo base sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| roberta-base | ~125 M | 512 tokens | Modelo base sin cabeza de clasificación | MIT | Hugging Face |

No se dispone de datos de benchmarks de estos modelos sobre el dataset `emotion` en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento. La comparación se limita a tamaño, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo entrenado únicamente en inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será deficiente.
- Entrenado sobre un dataset académico de 16.000 ejemplos; puede presentar sesgos propios de CARER en la distribución de emociones y en el dominio de los textos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o con emociones mixtas, ya que el modelo asigna una única etiqueta.
- Longitud máxima de 512 tokens; los textos más largos se truncan, lo que puede perder información relevante.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo se publica como resultado de un trabajo académico sin garantías de mantenimiento ni soporte.
- El repositorio solo contiene la mejor configuración del barrido; no se publican los otros nueve modelos ni el informe completo, lo que limita la reproducibilidad del experimento.
- No se documentan métricas por clase ni matrices de confusión, por lo que no se conoce el rendimiento desagregado en emociones minoritarias como `surprise`.
- No apto para generación de texto, razonamiento, agentes ni tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/ssc1145141919810/distilbert-emotion-6class-26801980078
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset emotion (CARER): https://huggingface.co/datasets/emotion
- Paper CARER (Saravia et al., EMNLP 2018): no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
