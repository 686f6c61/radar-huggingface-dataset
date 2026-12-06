# shiri7/lab6-trained

## Resumen

lab6-trained es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, publicado por el usuario shiri7 en Hugging Face. Se trata de un modelo encoder-only de tipo DistilBERT con 66.958.086 parámetros, entrenado para una tarea de clasificación de texto cuyo dataset no se especifica en la model card. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, y es compatible con Transformers y con Text Embeddings Inference.

El modelo resuelve una tarea de clasificación concreta (posiblemente multiclase, a juzgar por la brecha entre accuracy y F1 macro) y presenta resultados moderados en el conjunto de evaluación: accuracy de 0,8730, F1 macro de 0,6490 y F1 weighted de 0,8666. La diferencia entre F1 macro y F1 weighted sugiere un desequilibrio de clases en el dataset de evaluación, con clases minoritarias peor clasificadas.

Su relevancia es limitada fuera del contexto académico o de laboratorio del que parece provenir (el nombre "lab6" sugiere un ejercicio de laboratorio). No obstante, al estar basado en DistilBERT, es un modelo ligero y rápido, adecuado para tareas de clasificación de bajo coste computacional y despliegue en CPU o GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base opera tipicamente con 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles; idiomas de entrenamiento no documentados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder-only de 6 capas y 66 millones de parámetros, destilado de BERT-base. La arquitectura emplea atención bidireccional y está orientada a tareas de comprensión del lenguaje, no a generación autoregresiva. El modelo se entrena con un cabezal de clasificación sobre la representación del token [CLS].

Los hiperparámetros de entrenamiento documentados son: learning rate de 5e-05, batch size de 8 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas. El entrenamiento se realizó con Transformers 5.14.1, PyTorch 2.9.1+cu128, Datasets 5.0.0 y Tokenizers 0.22.2. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en clasificación encoder-only). Tampoco se especifica ninguna innovación técnica adicional.

## Capacidades

- Clasificación de texto: tarea principal del modelo, con un cabezal de clasificación sobre la representación del encoder.
- Comprensión del lenguaje: al derivar de DistilBERT, puede capturar relaciones semánticas y contextuales en el texto de entrada.
- Inferencia ligera: 66 millones de parámetros permiten ejecución rápida en CPU y GPUs de consumo.
- Compatibilidad con Text Embeddings Inference: el modelo está etiquetado como compatible con TEI, lo que facilita su despliegue como servicio.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso, al ser un encoder-only.
- Capacidades multilingües: no documentadas; el modelo base es uncased en inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías a mensajes de usuarios en un pipeline de atención al cliente, aprovechando su bajo coste de inferencia para procesar grandes volúmenes.
- Moderación de contenido: clasificación de textos en categorías predefinidas (spam, ofensivo, etc.) en entornos con recursos limitados, dado su tamaño reducido.
- Análisis de sentimiento: si el dataset de entrenamiento lo permite, puede adaptarse a clasificación de polaridad en reseñas o comentarios.
- Filtrado de documentos: clasificación de documentos entrantes en un sistema de gestión documental para enrutarlos al departamento correspondiente.
- Detección de intenciones en chatbots: clasificación de la intención del usuario en un asistente conversacional simple, con latencia baja en CPU.
- Prototipado académico: servir como punto de partida para experimentos de fine-tuning en tareas de clasificación con datasets pequeños, gracias a su licencia permisiva y su ligereza.
- Etiquetado automático a gran escala: procesamiento por lotes de corpus de texto para preetiquetar datos antes de una revisión humana.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el conjunto de evaluación son los siguientes:

| Metrica | Valor |
|---|---|
| Loss | 0,5870 |
| Accuracy | 0,8730 |
| F1 macro | 0,6490 |
| F1 weighted | 0,8666 |

Evolución durante el entrenamiento:

| Epoca | Step | Validation loss | Accuracy | F1 macro | F1 weighted |
|---|---|---|---|---|---|
| 1.0 | 547 | 0,4970 | 0,8571 | 0,5884 | 0,8556 |
| 2.0 | 1094 | 0,5870 | 0,8730 | 0,6490 | 0,8666 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El model-index del autor no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66 millones de parámetros, aproximadamente 268 MB de pesos); en fp16 o cuantizado, considerablemente menos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona sin problemas en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque el hardware de gama alta no aporta ventajas significativas por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: Transformers (pipeline de text-classification), Text Embeddings Inference (etiquetado como compatible), ONNX Runtime, y potencialmente TorchServe o FastAPI con el pipeline de Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lab6-trained | 66,9 M | no disponible | Clasificacion de texto | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens (tipico) | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base (MLM) | MIT | Hugging Face |

La comparación directa con modelos de clasificación específicos no está disponible, ya que no se documenta la tarea ni el dataset de entrenamiento. Frente a su modelo base, lab6-trained añade un cabezal de clasificación entrenado, pero no se dispone de métricas comparables con alternativas de la misma tarea.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce la composición, el dominio y el equilibrio de clases, lo que impide evaluar su generalización.
- Brecha entre accuracy y F1 macro (0,8730 frente a 0,6490): indica posible desequilibrio de clases y bajo rendimiento en clases minoritarias.
- Riesgo de alucinación: no aplica en sentido estricto al ser un clasificador, pero puede producir etiquetas erróneas con alta confianza en entradas fuera de distribución.
- Idiomas: no se documentan los idiomas soportados; el modelo base es uncased en inglés, por lo que el rendimiento en castellano es incierto.
- Contexto: no se documenta la longitud máxima; DistilBERT base suele limitarse a 512 tokens, lo que restringe entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo parece un ejercicio de laboratorio sin validación en producción.
- Sin información sobre sesgos: no se documentan evaluaciones de sesgo ni de robustez.
- Model card incompleta: secciones de descripción, usos previstos y datos de entrenamiento marcadas como "More information needed".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiri7/lab6-trained
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de Transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
