# RamsesCamas/clasificador-tickets-distilbeto

## Resumen

El modelo `RamsesCamas/clasificador-tickets-distilbeto` es un clasificador de texto en español obtenido mediante fine-tuning de DistilBETO (`dccuchile/distilbert-base-spanish-uncased`) sobre tickets de soporte de una empresa ficticia. Lo desarrolla el usuario RamsesCamas como material didáctico de la Clase 16 del Bootcamp AI Engineer con Python (2ª edición) de Código Facilito.

El modelo resuelve una tarea acotada de clasificación multiclase en cinco categorías: falla, solicitud, proveedor, facturacion y otro. Recibe el campo `descripcion` del ticket truncado a 128 tokens y devuelve la categoría predicha. Su relevancia es práctica más que de investigación: sirve como ejemplo reproducible de fine-tuning de un encoder pequeño (67,3 millones de parámetros) con exportación a ONNX para inferencia sin PyTorch.

El repositorio ocupa 0,8 GB e incluye pesos en safetensors y un `model.onnx` ejecutable con onnxruntime, junto con `tokenizer.json` para la librería tokenizers. El autor reporta un 96,3 % de acierto en validación (300 tickets generados por un LLM) y 96/100 en un conjunto de prueba escrito a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 67.325.957 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (truncado segun la model card) |
| Tipos de cuantizacion | no disponible (se menciona un modelo base cuantizado en los tags del Hub, sin detalle) |
| Idiomas soportados | es |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/distilbert-base-spanish-uncased`, un encoder DistilBERT preentrenado en español, y añade una cabeza de clasificación para cinco clases. La arquitectura es un transformer encoder de tipo BERT destilado, sin componente generativo ni decodificador.

Según la model card, el fine-tuning se realizó con 1200 tickets de entrenamiento escritos por un LLM y 300 tickets de validación generados por el mismo LLM, más un conjunto de prueba de 100 tickets escritos a mano. No se detallan hiperparámetros, número de épocas, tasa de aprendizaje, función de pérdida, ni si hubo técnicas de regularización o aumento de datos. Tampoco se indica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las cinco categorías. No se documenta uso de RLHF, DPO ni decodificación especulativa, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de texto en español en cinco categorías: `falla`, `solicitud`, `proveedor`, `facturacion` y `otro`.
- Entrada basada en el campo `descripcion` del ticket, truncado a 128 tokens.
- Inferencia con onnxruntime usando `model.onnx` y `tokenizer.json`, sin necesidad de PyTorch.
- Inferencia con safetensors y la librería estándar de transformers (formato alternativo presente en el repo).
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta agentes ni planificación.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Multilingüe: no; solo español, según los metadatos.

## Casos de uso

- Clasificación automática de tickets de soporte: el modelo asigna una de las cinco categorías a cada ticket a partir de su descripción, lo que permite enrutar automáticamente las solicitudes al equipo correspondiente (por ejemplo, `facturacion` al área contable y `falla` a soporte técnico).
- Etiquetado previo en pipelines de atención al cliente: como primer filtro antes de un sistema de asignación o de un modelo generativo, reduce el volumen de tickets que requieren revisión humana.
- Prototipado educativo de fine-tuning: sirve como ejemplo reproducible de ajuste de un encoder pequeño en español con exportación a ONNX, útil en cursos y talleres.
- Despliegue ligero en entornos sin GPU: al correr con onnxruntime y contar con 67,3 millones de parámetros, puede ejecutarse en CPU en servicios con recursos limitados.
- Clasificación por lotes en procesos internos: si se dispone de un histórico de tickets en español con las mismas cinco categorías, el modelo puede etiquetar grandes volúmenes en batch para análisis posteriores.
- Filtrado de ruido en bandejas de entrada: la categoría `otro` permite separar tickets que no encajan en las cuatro categorías principales y derivarlos a revisión manual.
- Integración en flujos de CI/CD de demo: al ser un repositorio pequeño (0,8 GB) y con formato ONNX, es adecuado para pruebas de integración de pipelines de clasificación en entornos de desarrollo.

## Benchmarks y rendimiento

Los únicos resultados reportados en la model card son los siguientes:

| Conjunto | Tamaño | Origen de los datos | Resultado |
|---|---|---|---|
| Entrenamiento | 1200 | Generados por un LLM | no disponible |
| Validación | 300 | Generados por el mismo LLM | 96,3 % |
| Prueba | 100 | Escritos a mano | 96/100 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 67,3 millones de parámetros, la inferencia en fp32 ocupa aproximadamente 270 MB de pesos, más el overhead de activaciones y tokenizador; en la práctica cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con onnxruntime. En GPU, cualquier tarjeta consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: onnxruntime (formato recomendado por la model card), transformers con safetensors, y servidores de inferencia compatibles con ONNX o con modelos de clasificación de transformers (por ejemplo, TGI o FastAPI con onnxruntime). No se menciona soporte de llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RamsesCamas/clasificador-tickets-distilbeto` | 67,3 M | 128 tokens | Clasificación de tickets en 5 categorías | no disponible | Hugging Face (repo público) |
| `dccuchile/distilbert-base-spanish-uncased` (modelo base) | 67,3 M | 512 tokens (típico de DistilBERT) | Encoder preentrenado en español, sin cabeza de clasificación | no disponible | Hugging Face |
| `dccuchile/bert-base-spanish-wwm-uncased` | ~110 M | 512 tokens (típico de BERT) | Encoder preentrenado en español | no disponible | Hugging Face |

La comparativa se limita al modelo base y a un encoder similar en español, ya que no se dispone de información sobre otros clasificadores de tickets comparables. El modelo ajustado hereda el tamaño del base (67,3 M) y añade una cabeza de clasificación de cinco clases; el contexto efectivo declarado es de 128 tokens, menor que el contexto típico de 512 tokens del encoder base.

## Limitaciones y advertencias

- Solo conoce las cinco categorías definidas (`falla`, `solicitud`, `proveedor`, `facturacion`, `otro`) y tickets similares a los de entrenamiento; fuera de ese dominio las predicciones no son fiables.
- El entrenamiento y la validación se hicieron con tickets generados por un LLM; el conjunto de prueba escrito a mano es pequeño (100 ejemplos), por lo que la generalización a tickets reales de producción está poco validada.
- El truncado a 128 tokens puede perder información relevante en tickets largos.
- Solo soporta español; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en tickets ambiguos o fuera de distribución.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con datos sintéticos de una empresa ficticia, los sesgos del LLM generador pueden trasladarse al clasificador.
- Licencia: no disponible. El autor advierte explícitamente de que hay que revisar la licencia del modelo base antes de usar el modelo en producción.
- Restricciones de uso comercial: no disponibles; dependen de la licencia del modelo base y de la del propio repositorio, que no se especifica.
- El repositorio tiene 0 descargas y 0 likes, y se creó en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan hiperparámetros de entrenamiento ni métricas por clase (precisión, recall, F1), lo que dificulta evaluar el rendimiento en categorías concretas.

## Enlaces

- Hugging Face: https://huggingface.co/RamsesCamas/clasificador-tickets-distilbeto
- Modelo base: https://huggingface.co/dccuchile/distilbert-base-spanish-uncased
- Código Facilito (Bootcamp AI Engineer con Python, 2ª edición): https://codigofacilito.com
