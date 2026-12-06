# tahamajs/bert-comp-mlorq-compressor-sst2

## Resumen

bert-comp-mlorq-compressor-sst2 es un checkpoint comprimido de google-bert/bert-base-uncased, afinado para clasificación de sentimiento en GLUE SST-2 y empaquetado por el autor tahamajs dentro del proyecto NeuralOps. El modelo aplica el motor de compresión MLoRQCompressor (Multi-Layer Optimal Rank and Quantization under Memory Budget), que reduce el número de parámetros mediante factorización de bajo rango con selección de rango por capa bajo una restricción de presupuesto de memoria.

El resultado es un BERT-Base de 12 capas y dimensión oculta 768 reducido de 109.483.778 a 24.549.122 parámetros, lo que supone una compresión física de 4,46x (-77,6 %). En la partición de validación de SST-2 (872 muestras) el checkpoint alcanza un 91,86 % de accuracy, ligeramente por encima del 91,63 % del profesor original, según los datos declarados por el autor.

Su relevancia es práctica: demuestra que es posible servir un clasificador BERT clásico con menos de una cuarta parte de sus parámetros manteniendo la precisión en una tarea downstream concreta. No obstante, es un artefacto de investigación ligado a la librería neuralops, con 75 descargas y sin verificación independiente de los resultados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta 768), comprimido con MLoRQCompressor (bajo rango) |
| Parametros totales | 24.549.122 (comprimido); base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-Base soporta 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible (el compresor contempla cuantización según su nombre, pero no se detalla el esquema aplicado) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado); tokenizer en vocab.txt, tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

La arquitectura de partida es BERT-Base uncased: un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, preentrenado por Google y afinado sobre GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica MLoRQCompressor, un motor de compresión de bajo rango que selecciona el rango óptimo por capa bajo un presupuesto de memoria, generando factores de bajo rango que sustituyen las matrices densas originales.

La model card describe una evaluación Pareto en los rangos k=256, 128, 64 y 32 sobre la partición de validación de SST-2 (872 muestras), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB. El rango k=128 aparece como FAIL_CRASH; los rangos 256, 64 y 32 reportan el mismo recuento de parámetros (24.549.122) y la misma accuracy (91,86 %), lo que resulta inconsistente con una compresión de rango variable y conviene tratar con cautela. El mecanismo de "LoRA healing" (adaptadores r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos) se aplica solo cuando la compresión zero-shot degrada más de 2,0 puntos; en el checkpoint empaquetado figura como no aplicado. No se detallan el número de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con dos etiquetas de salida.
- Generación de texto: no soportada (es un modelo encoder de clasificación).
- Razonamiento, código y matemáticas: no soportadas como tales.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: limitadas al inglés (vocabulario bert-base-uncased).
- Capacidades especiales: ninguna más allá de la compresión; no hay modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña en positiva o negativa con un coste de inferencia muy inferior al de BERT-Base completo, adecuado para procesar grandes volúmenes en lote.
- Moderación de comentarios en foros y redes: filtrado previo de mensajes con tono negativo para revisión humana, aprovechando la reducción de parámetros para desplegar en CPU.
- Monitorización de opinión de marca: clasificación continua de menciones en inglés recogidas de APIs sociales, con throughput alto gracias al menor tamaño del checkpoint.
- Enrutado en pipelines de NLP: usar la predicción de sentimiento como señal para derivar tickets de soporte a colas prioritarias o no prioritarias.
- Etiquetado asistido de datasets: preanotación de corpus de sentimiento en inglés que luego se revisan manualmente, reduciendo el coste de anotación.
- Investigación en compresión de modelos: servir como punto de comparación reproducible frente a destilación, pruning o cuantización en tareas GLUE, ya que el repositorio incluye telemetría de compresión en compression_summary.json.
- Despliegue en entornos con recursos limitados: al ocupar 168,6 MB de pesos, puede ejecutarse en instancias pequeñas o dispositivos edge, siempre que se reconstruya la topología con la librería neuralops.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| bert-comp-mlorq-compressor-sst2 (k=32) | GLUE SST-2, validation | Accuracy | 91,86 % |
| BERT-Base profesor (referencia del autor) | GLUE SST-2, validation | Accuracy | 91,63 % |

La model card reporta además los rangos k=256 y k=64 con el mismo 91,86 %, y k=128 como FAIL_CRASH. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 168,6 MB en pesos; en FP32 la inferencia requiere del orden de 0,3-0,5 GB contando activaciones para lotes pequeños, aunque no se publica una medición oficial.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB libres; el autor evaluó en una RTX 3090 (24 GB), pero el modelo es sobredimensionado para esa tarjeta.
- GPU de consumo: cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores; también es viable en CPU.
- Opciones de despliegue: la carga requiere la librería neuralops (load_surgeried_model o compress_model + load_state_dict); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-mlorq-compressor-sst2 | 24,5 M (comprimido) | no disponible | 91,86 % (declarado) | MIT | Hugging Face, requiere neuralops |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, transformers |
| DistilBERT-base-uncased | 66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face, transformers |

La comparación con DistilBERT se ofrece solo como referencia de tamaño; no se dispone de su resultado SST-2 en la información proporcionada para una comparación numérica rigurosa.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni sirve para otras tareas sin reentrenamiento.
- Los resultados (91,86 % de accuracy) están declarados por el autor y marcados como no verificados en el model-index.
- La tabla Pareto presenta inconsistencias: los rangos 256, 64 y 32 comparten recuento de parámetros y accuracy, y el rango 128 falla; conviene validar el checkpoint de forma independiente antes de usarlo en producción.
- La carga depende de la librería neuralops y de reconstruir la topología con compress_model antes de cargar el state dict; no es un checkpoint estándar de transformers.
- Riesgo de sesgo y alucinación: como clasificador entrenado en SST-2 (reseñas de películas), puede generalizar mal a otros dominios y heredar los sesgos del corpus original.
- El vocabulario uncased limita el tratamiento de mayúsculas y de texto no inglés.
- Licencia MIT permite uso comercial, pero el modelo base BERT tiene su propia licencia Apache 2.0 que debe respetarse.
- No hay garantías de mantenimiento: 75 descargas, 0 likes y un único autor.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-mlorq-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/mlorq_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
