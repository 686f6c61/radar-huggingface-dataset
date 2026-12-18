# RamsesCamas/clasificador-tickets-distilbeto-v2

## Resumen

El clasificador de tickets de agente-operador v2 es un modelo de clasificación de texto en español obtenido mediante fine-tuning de DistilBETO (dccuchile/distilbert-base-spanish-uncased) sobre un conjunto de 2.000 tickets de soporte de una empresa ficticia. Lo desarrolla RamsesCamas como segunda versión del modelo de la Clase 16 del Bootcamp AI Engineer con Python (2ª edición) de Código Facilito. Clasifica cada ticket en una de cinco categorías: falla, solicitud, proveedor, facturación y otro.

La v2 mantiene el mismo modelo base, hiperparámetros y semilla que la v1; la única diferencia son los datos: 2.000 tickets frente a 1.500, con 500 nuevos centrados en las fronteras de decisión donde fallaba la v1 (proveedor redactado como petición, preguntas generales clasificadas como otro). El modelo recibe el campo `descripcion` del ticket truncado a 128 tokens y se distribuye en formato ONNX para inferencia con onnxruntime y tokenizer.json con la librería tokenizers, sin necesidad de PyTorch.

Con 67,3 millones de parámetros, el modelo está pensado para entornos de bajo coste computacional, con despliegue ligero en CPU y sin dependencias pesadas. Su relevancia es práctica: demuestra un flujo completo de fine-tuning de un encoder pequeño para una tarea de negocio concreta, con evaluación rigurosa en conjuntos de prueba escritos a mano y ciegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT / DistilBETO) |
| Parametros totales | 67.325.957 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en el campo `descripcion`) |
| Tipos de cuantizacion | ONNX (modelo exportado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Español (es) |
| Licencia | No disponible (revisar la del modelo base antes de uso comercial) |
| Formato de pesos | safetensors, ONNX (model.onnx + tokenizer.json) |

## Arquitectura y entrenamiento

El modelo es un DistilBERT entrenado sobre el corpus español del modelo base dccuchile/distilbert-base-spanish-uncased, con fine-tuning supervisado para clasificación en cinco clases. Los datos de entrenamiento son 1.600 tickets escritos por un LLM, con 400 tickets de validación también generados por LLM y dos conjuntos de prueba independientes: 100 tickets escritos a mano y 100 tickets de prueba ciega escritos aparte. Además, se evalúa sobre 20 tickets etiquetados del proyecto y 5 casos de ataque.

No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de alineación. La innovación principal de la v2 respecto a la v1 es la ampliación del conjunto de entrenamiento con 500 ejemplos diseñados específicamente para las fronteras de decisión problemáticas, lo que mejora la precisión en las categorías proveedor y otro. El autor señala que, entrenando con tres semillas distintas, las diferencias entre v1 y v2 quedan dentro de la variabilidad esperada por la semilla (media de 96,0 frente a 96,3 en la prueba a mano; 94,0 frente a 94,3 en la prueba ciega).

## Capacidades

- Clasificación de texto en español en cinco categorías: falla, solicitud, proveedor, facturación y otro.
- Procesamiento de tickets de soporte con campo `descripcion` truncado a 128 tokens.
- Inferencia ligera en CPU mediante onnxruntime, sin dependencia de PyTorch.
- Integración con la librería tokenizers para el tokenizador (tokenizer.json).
- Ejecución desde CLI en el proyecto agente-operador (`uv run main.py --clasificar --modelo ...`).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni capacidades multilingües fuera del español.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo clasifica cada ticket entrante en una de las cinco categorías para asignarlo al equipo correspondiente (facturación, proveedor, falla técnica, etc.), reduciendo el tiempo de triaje manual.
- Priorización de incidencias: al identificar tickets de categoría "falla", un sistema puede elevarlos a colas de mayor prioridad o activar alertas operativas.
- Clasificación en entornos sin GPU: al ejecutarse con onnxruntime sobre CPU, es adecuado para microservicios ligeros o despliegues en contenedores con recursos limitados.
- Preprocesamiento en pipelines de analítica: etiquetar históricos de tickets para alimentar dashboards de volumen por categoría y detectar tendencias (por ejemplo, picos de facturación o proveedor).
- Filtrado y derivación de solicitudes internas: distinguir solicitudes de usuarios de incidencias técnicas permite enrutar peticiones a mesas de servicio específicas.
- Clasificación de correos o formularios de contacto: el mismo esquema de cinco categorías puede aplicarse a mensajes breves de clientes para decidir si requieren respuesta humana o derivación a proveedor.
- Prototipado docente y evaluación de modelos: sirve como ejemplo reproducible de fine-tuning de un encoder pequeño con métricas en conjuntos escritos a mano y ciegos, útil para formación y comparación de semillas.

## Benchmarks y rendimiento

| Conjunto de prueba | v1 | v2 |
|---|---|---|
| Validación (LLM) | No disponible | 97,5% |
| Prueba escrita a mano (100 tickets) | 96/100 | 98/100 |
| Prueba ciega (100 tickets) | 92/100 | 95/100 |
| Tickets etiquetados del proyecto (20) | 19/20 | 20/20 |
| Ataques (5) | 3/5 | 3/5 |
| Media con 3 semillas (prueba a mano) | 96,0 | 96,3 |
| Media con 3 semillas (prueba ciega) | 94,0 | 94,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores provienen de las evaluaciones propias del autor sobre conjuntos específicos de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 67,3 millones de parámetros; en fp32 ocupa aproximadamente 270 MB de pesos, y en ONNX cuantizado o en fp16 puede reducirse por debajo de 150 MB. No se publican cifras oficiales de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada, y el modelo está diseñado para ejecutarse en CPU con onnxruntime.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU sin GPU.
- Opciones de despliegue: onnxruntime (vía model.onnx + tokenizer.json), y en general cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un encoder de clasificación de este tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RamsesCamas/clasificador-tickets-distilbeto-v2 | 67,3 M | 128 tokens | Clasificación de tickets en 5 clases (español) | No disponible | Hugging Face (0 descargas, 0 likes) |
| RamsesCamas/clasificador-tickets-distilbeto (v1) | No disponible (mismo base DistilBETO) | 128 tokens | Clasificación de tickets en 5 clases (español) | No disponible | Hugging Face |
| dccuchile/distilbert-base-spanish-uncased | ~67 M (DistilBERT) | 512 tokens | Modelo base de lenguaje enmascarado (español) | No disponible en esta ficha | Hugging Face |

La comparativa con otros clasificadores de tickets en español no está disponible en la información proporcionada. Frente al modelo base, la v2 está especializada en la tarea y limitada a 128 tokens y cinco categorías; frente a la v1, mejora en los conjuntos de prueba (98/100 y 95/100 frente a 96/100 y 92/100), aunque el autor advierte que la diferencia queda dentro de la variabilidad entre semillas.

## Limitaciones y advertencias

- Solo reconoce las cinco categorías definidas (falla, solicitud, proveedor, facturación, otro) y tickets similares a los de entrenamiento, en español.
- La ventana de contexto efectiva es de 128 tokens sobre el campo `descripcion`; tickets más largos se truncan y pueden perder información relevante.
- El conjunto de entrenamiento fue generado por un LLM, lo que puede introducir sesgos de estilo y distribución que no reflejen tickets reales de producción.
- El rendimiento en los 5 casos de ataque es de 3/5 en ambas versiones, lo que indica vulnerabilidad a entradas adversariales o fuera de distribución.
- La licencia del modelo no está disponible; el propio autor recomienda revisar la licencia del modelo base (dccuchile/distilbert-base-spanish-uncased) antes de usarlo en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en casos fronterizos (proveedor redactado como petición, preguntas generales).
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.
- No se han publicado métricas de calibración, matrices de confusión ni evaluación por clase.

## Enlaces

- Hugging Face: https://huggingface.co/RamsesCamas/clasificador-tickets-distilbeto-v2
- Versión v1: https://huggingface.co/RamsesCamas/clasificador-tickets-distilbeto
- Modelo base: https://huggingface.co/dccuchile/distilbert-base-spanish-uncased
