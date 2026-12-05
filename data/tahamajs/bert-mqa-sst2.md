# tahamajs/bert-mqa-sst2

## Resumen

bert-mqa-sst2 es un checkpoint de clasificación de sentimiento derivado de google-bert/bert-base-uncased, publicado por Taha Majlesi (tahamajs) dentro del proyecto NeuralOps Attention Zoo. El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del encoder BERT por el mecanismo mqa (multi-query attention) implementado en la librería NeuralOps, con el objetivo de estudiar atención subcuadrática (complejidad efectiva O(N) u O(N log N)) sobre una arquitectura transformer estándar de 110 millones de parámetros.

Se trata de un artefacto de investigación, no de un modelo listo para producción. El autor lo publica como sonda de destilación: entrena únicamente los pesos de atención y la cabeza de clasificación mediante un protocolo de destilación de representaciones en caché (NeuralOps Cached Representation Distillation), y serializa solo esos tensores en FP16 (unos 55 MB), reconstruyendo el resto del modelo base congelado en tiempo de carga. La evaluación se limita a la tarea SST-2 del benchmark GLUE.

Su relevancia es metodológica: demuestra un flujo de trabajo de sustitución modular de atención y destilación con huella de VRAM muy baja (5,8 GB de pico en una RTX 3090), pero los resultados empíricos son muy pobres (50,92 % de accuracy en SST-2, equivalente a la clase mayoritaria), por lo que no debe confundirse con un modelo de sentimiento utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención multi-query (mqa) en las 12 capas |
| Parametros totales | 110 M (modelo base BERT-base); pesos entrenados publicados: solo atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base admite 512 tokens; la model card no lo especifica para este checkpoint) |
| Tipos de cuantizacion | Pesos publicados en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16), con código remoto de carga (modeling_neuralops_bert.py) |
| Tarea | Clasificación de texto binaria (SST-2: negativo/positivo) |
| Librería | neuralops (con compatibilidad declarada para transformers con trust_remote_code) |
| Dataset de evaluación | GLUE / SST-2 (split de validación, 872 muestras) |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased (12 capas, 768 dimensiones ocultas, 12 cabezas en la configuración original) y reemplaza la atención multi-cabeza estándar por multi-query attention, en la que las claves y los valores se comparten entre cabezas, reduciendo el coste de memoria de la caché KV y acercando la complejidad operativa a O(N) u O(N log N) frente a O(N²). El repositorio no vuelve a subir los 450 MB del modelo base: solo almacena los pesos de atención especializados y el adaptador de tarea, y un shim de código remoto inicializa los pesos congelados de bert-base-uncased y aplica encima los parámetros destilados.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation en dos etapas: primero alineación de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea. Según la model card, se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con 184 pasos de optimización, 149,8 segundos de duración, un throughput efectivo de 10.060,9 tokens/s y un pico de VRAM de 5.825 MB, sin asignación de VRAM para el profesor gracias a la caché offline de representaciones. No se documentan el volumen de tokens de entrenamiento, la composición del corpus más allá de GLUE/SST-2, ni si hubo RLHF o DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos cortos, el caso de uso previsto por el autor.
- Ejecución como AutoModelForSequenceClassification de transformers con trust_remote_code=True, o mediante la API load_pretrained_bert / load_surgeried_model de NeuralOps.
- Carga modular de solo atención: reconstruye el modelo base congelado y aplica los pesos destilados, lo que permite estudiar el efecto del cambio de mecanismo de atención de forma aislada.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No documenta tool calling, function calling ni uso como agente.
- Multilingüismo: no; únicamente inglés.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigación sobre atención subcuadrática: servir de punto de partida reproducible para comparar mqa frente a MHA en un encoder BERT con el mismo presupuesto de entrenamiento (184 pasos, ~150 s en una RTX 3090).
- Docencia y experimentación con destilación modular: el repositorio ilustra el patrón de publicar solo los tensores de atención y reconstruir el base en carga, útil para asignaturas o talleres de eficiencia en transformers.
- Prueba de concepto de sustitución de atención en pipelines existentes: permite validar que el shim de código remoto y el flujo de carga de NeuralOps funcionan antes de invertir en un entrenamiento completo.
- Benchmarking de infraestructura: con 5,8 GB de pico de VRAM y 10.060 tokens/s medidos, sirve como carga de referencia para medir el rendimiento de GPUs de gama consumer en tareas de clasificación corta.
- Exploración de serialización eficiente de pesos: el formato attention_only_fp16 de ~55 MB frente a los 450 MB del base es un ejemplo práctico para diseñar repositorios de checkpoints con delta de pesos.
- No es adecuado para análisis de sentimiento en producción, atención al cliente, moderación de contenido ni ninguna tarea donde se requiera precisión superior a la clase mayoritaria.

## Benchmarks y rendimiento

Evaluación declarada por el autor sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (bert-base-uncased) | Estudiante mqa pre-KD | Modelo destilado mqa | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 50,92 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,7432 | no aplica |

Telemetría de entrenamiento declarada: 149,8 s, 184 pasos, 10.060,9 tokens/s, 5.825 MB de VRAM pico en RTX 3090. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base BERT-base en FP32 ocupa aproximadamente 440 MB de pesos; en FP16, unos 220 MB. Con activaciones para secuencias de 128-512 tokens, la inferencia cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor validó el entrenamiento en una RTX 3090 de 24 GB, pero la inferencia funciona en RTX 3060, RTX 4060, T4, L4 o superiores.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: transformers con trust_remote_code=True, API de NeuralOps (load_pretrained_bert, load_surgeried_model). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (10.060,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-mqa-sst2 | 110 M (atención publicada ~55 MB) | no disponible | 50,92 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| textattack/bert-base-uncased-SST-2 | 110 M | 512 tokens | ~92-93 % (referencia habitual en la literatura, no verificada en esta ficha) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66 M | 512 tokens | ~91 % (referencia habitual, no verificada en esta ficha) | Apache 2.0 | Hugging Face |

La comparación relevante es que el checkpoint mqa queda 40,7 puntos por debajo de su propio profesor en SST-2, mientras que las alternativas destiladas estándar de BERT para SST-2 mantienen la precisión en torno al 91-93 %. Para cualquier uso práctico de clasificación de sentimiento, estas alternativas son preferibles.

## Limitaciones y advertencias

- Rendimiento degenerado: 50,92 % de accuracy en SST-2 equivale prácticamente a predecir siempre la clase mayoritaria; el modelo no discrimina sentimiento de forma fiable.
- La destilación no mejoró al estudiante (delta +0,00 %), lo que sugiere que el protocolo o el presupuesto de entrenamiento (184 pasos) no bastan para recuperar la capacidad del profesor.
- Entropía cruzada de validación de 0,7432 frente a 0,2428 del profesor: las probabilidades de salida están mal calibradas.
- Solo inglés y solo clasificación binaria de sentimiento; no admite otras tareas sin reentrenar la cabeza.
- Requiere trust_remote_code=True y la librería neuralops, lo que añade dependencia de código de terceros y riesgo de seguridad en entornos de producción.
- Licencia MIT permite uso comercial, pero el modelo base bert-base-uncased tiene licencia Apache 2.0; conviene verificar la compatibilidad al redistribuir.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí de predicciones erróneas sistemáticas y de sesgos heredados del corpus SST-2 (reseñas de películas en inglés, dominio muy acotado).
- El repositorio tiene 142 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados declarados.
- No hay información sobre el volumen de datos de entrenamiento ni sobre evaluación fuera de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-mqa-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
