# tahamajs/bert-nystrom-attention-sst2

## Resumen

`tahamajs/bert-nystrom-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 millones de parámetros), en el que el autor ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `nystrom_attention` de la librería NeuralOps. El resultado es un modelo con complejidad operativa subcuadrática (O(N) u O(N log N) en lugar de O(N²)) que conserva el tokenizador y la arquitectura base de BERT, pero con una atención aproximada de bajo rango.

El modelo se ha destilado con el protocolo "Cached Representation Distillation" de NeuralOps sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento, 872 muestras de validación), partiendo de un estudiante pre-destilación con 81,42 % de precisión y alcanzando 87,73 % tras la destilación, frente al 91,63 % del profesor `bert-base-uncased`. La ejecución física del entrenamiento se realizó en una única NVIDIA GeForce RTX 3090 de 24 GB durante 49,6 segundos y 221 pasos de optimización.

Su relevancia radica en dos aspectos: por un lado, demuestra un flujo de sustitución modular de mecanismos de atención con solo ~55 MB de pesos específicos de atención y cabeza de clasificación en FP16, sin necesidad de re-subir los 450 MB del modelo base; por otro, sirve como referencia reproducible para investigar el compromiso entre eficiencia subcuadrática y precisión en tareas de comprensión de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención Nyström (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (base BERT-Base; los pesos propios del repo son solo de atención y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, sin confirmación explícita en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atención (`attention_weights.safetensors`); no se documentan otras |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo atención y cabeza, ~55 MB); el backbone base se carga desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parámetros con atención softmax estándar. El autor reemplaza los bloques de multi-head attention por `nystrom_attention`, una aproximación de bajo rango que reduce la complejidad de O(N²) a O(N) u O(N log N) mediante landmarks seleccionados sobre la matriz de atención. Esta sustitución es modular: el repositorio solo serializa los parámetros de atención y de la cabeza de clasificación, y el shim de código remoto (`modeling_neuralops_bert.py`) reconstruye el backbone congelado desde `bert-base-uncased` y aplica encima los pesos destilados.

El entrenamiento sigue el protocolo "Cached Representation Distillation" de NeuralOps, con dos etapas: una primera de alineación de representaciones ocultas en subespacio y una segunda de destilación por KL sobre logits combinada con entropía cruzada de la tarea. El profesor no se mantiene en memoria durante el entrenamiento (caché offline de representaciones), lo que permitió ejecutar todo el proceso en 221 pasos, 49,6 segundos, con pico de 7.854 MB de VRAM y un throughput efectivo de 36.507,5 tokens/s en una RTX 3090 de 24 GB. El conjunto de evaluación es el split de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación binaria de sentimiento en inglés (salida 0 = negativo, 1 = positivo).
- Atención subcuadrática aproximada (Nyström) que reduce el coste computacional frente a softmax cuadrática.
- Carga modular: solo se descargan ~55 MB de pesos de atención y cabeza; el backbone se inicializa desde el modelo base.
- Compatible con `AutoModelForSequenceClassification` de Hugging Face Transformers mediante `trust_remote_code=True`.
- Compatible con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo discriminativo de clasificación.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria directamente utilizable en pipelines de monitorización, con la ventaja de que el coste de atención crece de forma subcuadrática en secuencias largas.
- Clasificación de tickets de soporte en inglés para enrutar quejas frente a mensajes neutros o positivos, aprovechando la ventana de contexto heredada de BERT-Base.
- Investigación en eficiencia de transformers: sirve como referencia reproducible para comparar variantes de atención subcuadrática (Nyström, lineal, dispersa) sobre la misma tarea y el mismo profesor (`bert-base-uncased`).
- Experimentos de destilación de conocimiento: el protocolo de caché offline de representaciones y los datos de telemetría (221 pasos, 7.854 MB de VRAM, 36.507 tokens/s) permiten reproducir y comparar configuraciones de KD en una sola GPU de consumo.
- Filtrado de contenido en inglés en pipelines de moderación o curación de datasets, donde se requiere un clasificador ligero y de baja huella de memoria (~55 MB descargados).
- Prototipado rápido en entornos con VRAM limitada: la carga modular permite montar el modelo sobre el backbone congelado en GPUs de 8-16 GB sin necesidad de servir el checkpoint completo.
- Evaluación comparativa de arquitecturas de atención en entornos académicos o de I+D, usando SST-2 como tarea de referencia y la precisión como métrica principal.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nystrom_attention`) | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 81,42 % | 87,73 % | +6,31 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,3874 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-Base en FP32 ocupa ~440 MB de pesos; en FP16 ~220 MB. Los pesos de atención y cabeza añaden ~55 MB. Con activaciones y batch pequeño, la inferencia cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquiera con soporte CUDA y al menos 4 GB de VRAM; el autor documenta entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 7.854 MB, por lo que una RTX 3060/3070 o superior es suficiente para reproducir el entrenamiento.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con ≥4 GB (RTX 3050, RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub.bert_zoo`, `neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 36.507,5 tokens/s durante el entrenamiento en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nystrom-attention-sst2` | 110 M (backbone) + ~55 MB de pesos propios | No disponible (heredado de BERT-Base) | 87,73 % | MIT | Hugging Face Hub |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face Hub |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face Hub |
| `roberta-base` fine-tuned SST-2 | 125 M | 512 | No disponible en la información proporcionada | MIT | Hugging Face Hub |

La comparativa se limita a lo documentado en la información disponible; no se han publicado cifras de los modelos alternativos en la model card.

## Limitaciones y advertencias

- Solo clasificación binaria de sentimiento en inglés; no es un modelo generativo ni multilingüe.
- Precisión inferior al profesor `bert-base-uncased` en SST-2 (87,73 % frente a 91,63 %): una pérdida de ~3,9 puntos que puede ser inaceptable en producción sensible.
- La atención Nyström es una aproximación de bajo rango; puede degradar el rendimiento en tareas que requieran dependencias de largo alcance precisas.
- Requiere `trust_remote_code=True` y la librería NeuralOps para cargar el shim de código remoto; esto introduce una dependencia de código de terceros en el pipeline de producción.
- El repositorio no contiene el backbone completo: la carga depende de que `bert-base-uncased` esté disponible en el Hub o en caché local.
- La model card no documenta sesgos, tasas de alucinación (no aplica a un clasificador, pero sí posibles errores de etiquetado) ni análisis de robustez fuera de SST-2.
- Los datos de entrenamiento se limitan a GLUE SST-2; no hay evidencia de generalización a otros dominios o idiomas.
- El autor y la organización (Hoosha AI) publican el modelo en 2026; la madurez y el soporte a largo plazo de la librería NeuralOps no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-nystrom-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
