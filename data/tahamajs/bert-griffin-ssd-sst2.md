# tahamajs/bert-griffin-ssd-sst2

## Resumen

bert-griffin-ssd-sst2 es un checkpoint de clasificación de sentimiento derivado de google-bert/bert-base-uncased en el que el autor (Taha Majlesi, proyecto NeuralOps) ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo griffin_ssd, una atención subcuadrática con complejidad efectiva O(N) u O(N log N). El modelo se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE y se distribuye como pesos modulares de solo atención en FP16 (unos 55 MB), que se recombinan en tiempo de carga con los pesos congelados del BERT base original.

La relevancia del checkpoint es fundamentalmente metodológica: demuestra que es posible reemplazar la atención cuadrática de un transformer preentrenado por un mecanismo alternativo y recuperar prácticamente el rendimiento del profesor (91,40 % frente a 91,63 % de accuracy en SST-2) mediante un protocolo de destilación de representaciones en caché que no requiere mantener el profesor en VRAM. El entrenamiento completo se ejecutó en una única RTX 3090 en 49,6 segundos y 170 pasos de optimización.

Se trata de un modelo de nicho, orientado a investigación sobre mecanismos de atención eficientes y a la validación empírica del zoo de atención de NeuralOps, no a un uso generalista de generación de texto. Su ámbito es la clasificación binaria de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática griffin_ssd en las 12 capas (sustituye a la MHA softmax cuadrática) |
| Parametros totales | 110 M (base BERT-base-uncased); los pesos distribuidos son solo de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de bert-base-uncased, típicamente 512 tokens; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16); requiere trust_remote_code y la librería neuralops |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased (12 capas, 110 M de parámetros, encoder bidireccional) y reemplaza en cada capa el bloque de multi-head attention estándar por el mecanismo griffin_ssd, que combina componentes de tipo Griffin (convolución y recurrencia lineal) con state space duality (SSD), logrando un escalado subcuadrático O(N) u O(N log N) frente al O(N²) de la atención softmax. El resto de la arquitectura (embeddings, feed-forward, normalizaciones) se mantiene congelado desde el modelo base.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol: primero una fase de alineamiento de subespacio oculto y después una fase de destilación de logits (KL) combinada con entropía cruzada de la tarea. Las representaciones del profesor se cachean offline, de modo que no se asigna VRAM al profesor durante el ajuste. Los datos de entrenamiento corresponden a la tarea SST-2 de GLUE. El proceso completo consumió 170 pasos, 49,6 segundos y un pico de 10.859 MB de VRAM en una RTX 3090, con un throughput efectivo de 28.051,6 tokens/s.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, con una única etiqueta de salida por secuencia.
- Comprensión de secuencias cortas y medias de texto en inglés, heredada del encoder BERT-base.
- Inferencia eficiente en memoria y cómputo gracias a la atención subcuadrática, relevante en secuencias largas.
- Carga modular: los pesos de atención se aplican sobre el BERT base congelado en tiempo de ejecución mediante el shim de código remoto.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión ni audio.
- No se documentan capacidades multilingües más allá del inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa con un accuracy del 91,40 % en SST-2, suficiente para monitorización de opiniones a escala.
- Moderación de comentarios y detección de toxicidad indirecta: como clasificador binario rápido, puede filtrar grandes volúmenes de texto en inglés antes de pasar a modelos más costosos.
- Investigación en mecanismos de atención eficientes: sirve como referencia reproducible para comparar griffin_ssd frente a atención softmax en una tarea GLUE estándar, con el protocolo de destilación documentado.
- Validación de pipelines de destilación sin VRAM de profesor: el protocolo de representaciones cacheadas permite reproducir el experimento en una sola GPU de consumo, útil para laboratorios con recursos limitados.
- Clasificación en streaming o entornos de baja latencia: al sustituir la atención cuadrática por una lineal, el coste por token crece de forma más suave con la longitud, lo que favorece el procesamiento de lotes largos en CPU o GPU modestas.
- Benchmark de referencia para el zoo de atención de NeuralOps: permite comparar otros mecanismos del zoo (por ejemplo, variantes lineales o híbridas) sobre la misma base BERT y la misma tarea SST-2.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (griffin_ssd) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 88,99 % | 91,40 % | +2,41 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2570 | No disponible |

Telemetría de entrenamiento: 49,6 s, 170 pasos, 28.051,6 tokens/s, pico de 10.859 MB de VRAM en RTX 3090.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB (110 M de parámetros), más el overhead de activaciones y del tokenizador; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; el autor validó el entrenamiento en una RTX 3090 de 24 GB, pero la inferencia es viable en GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe holgadamente en GPU de consumo, incluidas las de gama baja y media.
- Opciones de despliegue: Hugging Face Transformers con trust_remote_code=True, la API neuralops.hub.load_surgeried_model o load_pretrained_bert del zoo de BERT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo requiere código remoto personalizado para reconstruir la atención.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de entrenamiento reportado es de 28.051,6 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-griffin-ssd-sst2 | 110 M (55 MB en pesos de atención) | No disponible | 91,40 % | MIT | Hugging Face, requiere neuralops |
| bert-base-uncased (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face, transformers estándar |
| DistilBERT-base-uncased-finetuned-sst-2 | 66 M | 512 tokens | No disponible en esta información | Apache 2.0 | Hugging Face, transformers estándar |

La comparación directa con DistilBERT no puede completarse porque no se dispone de su accuracy SST-2 en la información proporcionada. El modelo del autor iguala prácticamente al profesor BERT-base con un mecanismo de atención subcuadrático, lo que constituye su principal argumento frente a las alternativas estándar.

## Limitaciones y advertencias

- Ámbito muy restringido: solo clasificación binaria de sentimiento en inglés; no es un modelo de propósito general.
- Riesgo de alucinación bajo en la tarea de clasificación, pero el modelo puede asignar sentimiento erróneo en dominios distintos de SST-2 (por ejemplo, opiniones con ironía o vocabulario técnico).
- Sesgos heredados de bert-base-uncased y de la distribución de SST-2 (reseñas de películas), lo que puede degradar el rendimiento en otros dominios.
- Dependencia de código remoto (trust_remote_code=True) y de la librería neuralops: no funciona con un pipeline estándar de transformers sin ese shim, lo que complica el despliegue en producción y la auditoría de seguridad.
- Los pesos publicados son solo de atención y cabeza de clasificación; es necesario descargar bert-base-uncased por separado para reconstruir el modelo, lo que añade una dependencia externa.
- La licencia MIT permite uso comercial, pero el código remoto y la librería neuralops deben revisarse por separado antes de integrarlos en producción.
- No se documentan límites de longitud de contexto específicos para griffin_ssd; conviene validar el comportamiento en secuencias cercanas al máximo de BERT (512 tokens).
- Modelo de investigación con 123 descargas y 0 likes en el momento de la ficha: sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-griffin-ssd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
