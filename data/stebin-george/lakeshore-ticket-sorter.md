# Stebin-george/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto basado en DistilBERT, desarrollado por el usuario Stebin-george. Su función es sugerir una de cuatro colas de soporte (billing, bike_fault, station, account) a partir de un mensaje corto de un cliente. El modelo no asigna automáticamente la cola, sino que devuelve una puntuación para cada categoría y deja la decisión final al agente de soporte.

Se trata de un fine-tuning completo de `distilbert-base-uncased`, con 66.956.548 parámetros y una ventana de contexto heredada del modelo base (512 tokens). El repositorio ocupa 0,3 GB y los pesos están en formato safetensors. Está entrenado únicamente en inglés y liberado bajo licencia Apache 2.0.

Su relevancia es acotada: es un modelo de clasificación de dominio muy específico, entrenado sobre 300 mensajes sintéticos generados por un script, con un conjunto de test de 240 mensajes y 40 mensajes escritos a mano. Sirve como referencia de fine-tuning ligero de DistilBERT para clasificación de tickets, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors en precisión completa) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (no solo de la cabeza de clasificación) de DistilBERT, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. La cabeza de clasificación se adapta a cuatro etiquetas: billing, bike_fault, station y account.

El entrenamiento se realizó sobre 300 mensajes de una muestra estratificada del split de entrenamiento (semilla 2026), generados por el script `tickets_data.py`. Aproximadamente uno de cada ocho mensajes no menciona su tema y uno de cada diez mezcla dos temas. Los 240 mensajes de test y los 40 mensajes escritos a mano no se usaron ni para entrenar ni para elegir la tasa de aprendizaje. La model card menciona una comparación con una línea base de etiqueta más frecuente y con una regresión logística sobre TF-IDF, pero no se documenta el uso de RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto en cuatro categorías de soporte: billing, bike_fault, station y account.
- Devuelve una puntuación por cada cola, lo que permite al agente ver la confianza relativa entre categorías.
- Diseñado para mensajes cortos de clientes en inglés.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de tickets en un sistema de helpdesk: el agente pega el mensaje del cliente y el modelo sugiere la cola con mayor puntuación, que el agente confirma o corrige manualmente.
- Enrutamiento asistido en bandeja de entrada compartida: se muestran las cuatro puntuaciones para que el operador elija la cola adecuada cuando el mensaje es ambiguo.
- Priorización de cola de facturación: mensajes con alta puntuación en billing se pueden marcar para revisión por el equipo financiero antes que el resto.
- Detección de mensajes mixtos: al observar puntuaciones altas en dos categorías, el agente sabe que el ticket puede requerir división o escalado.
- Prototipado rápido de clasificadores de soporte: sirve como punto de partida para equipos que quieran evaluar el enfoque de fine-tuning de DistilBERT antes de invertir en datos reales.
- Filtrado previo en pipelines de atención al cliente: el modelo puede ejecutarse en CPU para preetiquetar lotes de mensajes y reducir el trabajo manual de clasificación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (240 mensajes), con entrenamiento sobre la muestra de 300 de la semilla 2026:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Etiqueta mayoritaria (baseline) | 0.287 | 0.112 |
| TF-IDF + regresión logística | 0.863 | 0.862 |
| DistilBERT solo cabeza | 0.812 | 0.811 |
| DistilBERT fine-tuning completo | 0.896 | 0.895 |

La media de accuracy de validación sobre tres semillas con 300 ejemplos de entrenamiento fue: mayoritaria 0.292, TF-IDF 0.874, solo cabeza 0.733 y fine-tuning completo 0.908.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 67 millones de parámetros; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por mensaje. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: Hugging Face Transformers, pipeline de text-classification, ONNX Runtime, TorchScript; también es convertible a GGUF para llama.cpp aunque no se distribuye en ese formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | 512 | Clasificación de tickets (4 clases) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,4 M | 512 | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Clasificación de tickets (4 clases) | no disponible | Referencia en la model card |

No se dispone de información sobre otros modelos de clasificación de tickets comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos, generados por un script que repite un conjunto reducido de patrones de frase; el rendimiento sobre clientes reales puede ser inferior al reportado.
- Los mensajes vagos tienen una etiqueta que no se puede inferir del texto, por lo que la accuracy perfecta es imposible por diseño.
- El modelo solo entiende inglés; mensajes en otros idiomas no están soportados.
- La ventana de contexto es de 512 tokens, adecuada para mensajes cortos pero no para hilos largos de conversación.
- Es una sugerencia, no una asignación automática: la model card indica explícitamente que el agente debe revisar la propuesta.
- Solo se entrenó con 300 ejemplos; la varianza entre semillas es apreciable (accuracy de validación entre 0.733 y 0.908 según configuración).
- Riesgo de sesgo y de alucinación no documentado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la calidad sobre datos reales no está validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stebin-george/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
