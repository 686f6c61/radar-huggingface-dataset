# P1g/fraud-message-detector-model

## Resumen

Fraud Message Detector (Thai) es un modelo de clasificación de texto en tailandés especializado en detectar mensajes de estafa y fraude. Lo desarrolla el usuario P1g como fine-tuning del modelo WangchanBERTa de VISTEC-AI, un transformer encoder basado en RoBERTa adaptado al tailandés mediante SentencePiece. El modelo resuelve un problema concreto: clasificar un mensaje entrante en dos categorías (mensaje normal o mensaje fraudulento), con un enfoque de evaluación que prioriza el recall sobre la precisión para minimizar los falsos negativos.

El modelo cuenta con aproximadamente 105 millones de parámetros y un repositorio de 0,4 GB en formato safetensors. Se distribuye con licencia Apache-2.0 y está pensado como herramienta de aviso al usuario, no como sistema de bloqueo automático. Su relevancia práctica radica en el contexto de fraude por SMS y mensajería en Tailandia, donde los patrones de estafa por enlaces y falsos premios son frecuentes.

El modelo se publicó en noviembre de 2026 y acumula 61 descargas. Es un fine-tuning ligero y de propósito específico, no un modelo generativo: no admite conversación, tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (WangchanBERTa, basado en RoBERTa) |
| Parametros totales | 105.245.954 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandés (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `airesearch/wangchanberta-base-att-spm-uncased`, un encoder tipo RoBERTa con tokenizador SentencePiece entrenado específicamente para tailandés por VISTEC-AI. Sobre esa base se aplica una cabeza de clasificación de secuencias con dos etiquetas (0 = mensaje normal, 1 = estafa/fraude). El tamaño de 105 millones de parámetros corresponde a la variante base.

Los datos de entrenamiento combinan un conjunto de estudio de la Universidad de Rangsit (dataset público de SMS fraudulentos, spam y OTP en tailandés) con mensajes adicionales preparados para el proyecto. El dataset completo no se publica por posible contenido de información personal. No se documenta el número de tokens de entrenamiento, la composición exacta ni si se aplicaron técnicas de ajuste adicionales como DPO o RLHF; al tratarse de una tarea de clasificación, lo habitual es un ajuste supervisado con entropía cruzada, pero no se confirma en la información disponible.

La decisión metodológica destacable es el uso de F2 como métrica principal, que pondera el recall por encima de la precisión porque el coste de dejar pasar una estafa se considera mayor que el de marcar erróneamente un mensaje normal.

## Capacidades

- Clasificación binaria de texto tailandés: mensaje normal frente a mensaje de estafa o fraude.
- Detección de patrones típicos de fraude: falsos premios, enlaces sospechosos, solicitudes de datos, mensajes de OTP.
- Salida de probabilidades por clase mediante softmax sobre los logits.
- Procesamiento de mensajes individuales con truncado a la longitud máxima del tokenizador.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No soporta otros idiomas distintos del tailandés (no evaluado en otros tipos de texto).

## Casos de uso

- Filtro de avisos en aplicaciones de mensajería: el modelo clasifica cada SMS o mensaje entrante y muestra una advertencia al usuario cuando la probabilidad de estafa supera un umbral configurable, sin bloquear el mensaje automáticamente.
- Moderación en plataformas de chat: integrado como paso previo en un pipeline de moderación para marcar conversaciones sospechosas y derivarlas a revisión humana.
- Campañas de concienciación: análisis por lotes de corpus de mensajes para cuantificar la prevalencia de patrones de fraude en una base de datos de SMS.
- Investigación académica sobre fraude en tailandés: uso como línea base o componente de comparación en estudios de detección de scam, dado su fine-tuning sobre un dataset público de Rangsit.
- Aplicación web de demostración: el autor publica una app completa en GitHub que sirve como referencia de integración con Transformers en Python.
- Enrutado en atención al cliente: clasificar mensajes de usuarios antes de asignarlos a un agente humano o a un flujo automatizado, señalando los que presentan indicios de ingeniería social.
- Análisis de incidentes: procesar exportaciones de conversaciones para identificar mensajes fraudulentos recibidos por una víctima y documentar el caso.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test de 269 mensajes (142 de estafa, 127 normales):

| Metrica | Valor |
|---|---|
| F2 (metrica principal) | 91,9% |
| Recall | 90,8% |
| Precision | 96,3% |
| F1 | 93,5% |
| Accuracy | 93,3% |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU viable: con 105 millones de parámetros, el modelo en fp32 ocupa aproximadamente 0,4 GB, por lo que puede ejecutarse sin GPU para volúmenes moderados.
- VRAM estimada en GPU: menos de 1 GB en fp32; en fp16 aproximadamente 0,2 GB, más el overhead del runtime.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060 o superiores; no requiere A100 ni H100.
- Despliegue mediante la librería Transformers (PyTorch) con `AutoModelForSequenceClassification`; también es compatible con ONNX Runtime y con servicios de inferencia tipo TGI o endpoints gestionados que soporten text-classification.
- Latencia y throughput: no disponibles en la información proporcionada; para un encoder base de este tamaño se espera latencia de milisegundos por mensaje en CPU moderna y mayor throughput en GPU con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| P1g/fraud-message-detector-model | 105 M | no disponible | Clasificación de fraude en tailandés | Apache-2.0 | Hugging Face |
| airesearch/wangchanberta-base-att-spm-uncased | ~110 M | no disponible | Modelo base de lenguaje tailandés (masked LM) | no disponible | Hugging Face |
| Otros detectores de scam en tailandés | no disponible | no disponible | Clasificación | no disponible | no disponible |

El modelo base no es un detector de fraude, sino un encoder de propósito general para tailandés; la comparación relevante es que este fine-tuning añade la cabeza de clasificación binaria y el ajuste específico sobre mensajes de estafa. No se dispone de información sobre alternativas comparables publicadas.

## Limitaciones y advertencias

- Puede clasificar erróneamente patrones de estafa nuevos no vistos durante el entrenamiento.
- Está diseñado como herramienta de aviso, no para bloquear mensajes automáticamente; el autor lo indica explícitamente.
- Entrenado solo con mensajes en tailandés; el rendimiento en otros idiomas o tipos de texto no está evaluado.
- El dataset de entrenamiento no se publica por posible información personal, lo que dificulta la reproducibilidad y la auditoría de sesgos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- El conjunto de test es pequeño (269 mensajes), por lo que las métricas tienen un margen de error considerable y pueden no generalizar a dominios distintos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base WangchanBERTa y del dataset de Rangsit.
- No se documentan sesgos demográficos ni lingüísticos específicos; al ser un corpus de SMS, puede estar sesgado hacia los patrones de fraude más comunes en ese canal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/P1g/fraud-message-detector-model
- Modelo base WangchanBERTa: https://huggingface.co/airesearch/wangchanberta-base-att-spm-uncased
- Aplicación web (GitHub): https://github.com/rachatamj/fraud-message-detector
- Dataset de SMS fraudulentos de Rangsit University: https://github.com/0-Mini-Peak-1/Thai-SMS-Scam-Spam-OTP-Dataset
- Repositorio thai2transformers de VISTEC-AI: https://github.com/vistec-AI/thai2transformers
