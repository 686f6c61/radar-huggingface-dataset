# tahamajs/bert-mla-attention-sst2

## Resumen

`bert-mla-attention-sst2` es un checkpoint de clasificación de sentimiento binaria (tarea SST-2 de GLUE) desarrollado por tahamajs sobre la base de `google-bert/bert-base-uncased`. El modelo sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `mla_attention` de la librería NeuralOps, con complejidad operativa subcuadrática (O(N) o O(N log N) frente a O(N²)). El checkpoint se ha destilado desde el modelo profesor `bert-base-uncased` mediante el protocolo de destilación offline de NeuralOps.

La relevancia práctica del modelo reside en su formato de serialización modular: el repositorio almacena únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, aproximadamente 55 MB), y el código remoto (`modeling_neuralops_bert.py`) reconstruye los pesos congelados de BERT-Base desde el hub al cargar. Esto reduce la huella de descarga de unos 450 MB a 55 MB, a costa de requerir `trust_remote_code=True` y la librería `neuralops`.

Se trata de un modelo de nicho, orientado a investigación en mecanismos de atención eficientes y a la validación del protocolo de destilación de NeuralOps, no a un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `mla_attention` subcuadrática en las 12 capas |
| Parametros totales | 110 M (base BERT-Base); pesos serializados en el repo: solo atención y cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no especifica longitud máxima; BERT-Base estándar es 512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos de atención; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + reconstrucción dinámica de pesos base BERT-Base |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (110 M de parámetros, 12 capas, encoder bidireccional) y reemplaza la atención multi-cabeza estándar por `mla_attention`, un mecanismo con escalado subcuadrático declarado como O(N) u O(N log N). Solo se entrenan y serializan los pesos de atención y la cabeza de clasificación; el resto del backbone permanece congelado y se inicializa desde el hub en tiempo de carga.

El entrenamiento se realizó en un clúster HPC de la Sharif University of Technology sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 271 pasos de optimización, 48,8 segundos de duración total y un throughput efectivo de 45 463,2 tokens/s. El proceso consta de dos fases: alineación de representaciones ocultas en subespacio (Stage 1) y destilación por divergencia KL sobre logits más entropía cruzada de la tarea (Stage 2). La destilación emplea caché offline de representaciones del profesor, por lo que el modelo profesor no ocupa VRAM durante el entrenamiento; el pico de memoria fue de 23 021 MB. El conjunto de evaluación es la partición de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Inferencia con `transformers` usando `trust_remote_code=True`, o mediante la API modular `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Atención subcuadrática en todas las capas, orientada a reducir el coste computacional en secuencias largas.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- No se documentan capacidades multilingües: el modelo está entrenado y evaluado únicamente en inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Validación de mecanismos de atención eficiente: el checkpoint sirve como referencia reproducible para comparar `mla_attention` frente a atención softmax estándar en una tarea de clasificación acotada (SST-2), con métricas publicadas de profesor y estudiante.
- Análisis de sentimiento en reseñas de producto o comentarios en inglés: el modelo clasifica secuencias binarias con una precisión declarada del 89,22 % en validación SST-2, suficiente para prototipos de moderación o monitorización de opiniones.
- Investigación en destilación de conocimiento: el protocolo de dos fases y la caché offline de representaciones permiten reproducir el experimento en una única GPU de consumo (RTX 3090) en menos de un minuto.
- Integración en pipelines de CI/CD como test de regresión: al pesar 55 MB y cargarse con `trust_remote_code`, puede incluirse en suites de pruebas que verifiquen que los cambios en la librería NeuralOps no degradan la precisión en SST-2.
- Enseñanza y demostración de serialización modular de pesos: el repo ilustra cómo distribuir solo los parámetros adaptados (atención y cabeza) sobre un backbone congelado, reduciendo el tamaño de descarga de 450 MB a 55 MB.
- Benchmarking de inferencia con atención subcuadrática: útil para medir latencia y memoria en secuencias largas frente a BERT-Base estándar, aunque el modelo solo se ha evaluado en SST-2 con secuencias cortas.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`mla_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 75,57 % | 89,22 % | +13,65 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,3183 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La exactitud del modelo destilado queda 2,41 puntos por debajo del profesor en SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-Base completo en FP16 ocupa aproximadamente 220 MB de pesos, más activaciones; el checkpoint descargado son 55 MB de pesos de atención y cabeza. En FP32 el backbone ronda los 440 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento documentado se ejecutó en una RTX 3090 de 24 GB con un pico de 23 021 MB, pero la inferencia no requiere esa memoria.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `neuralops`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 45 463,2 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-mla-attention-sst2` | 110 M (base) | No disponible | 89,22 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo destilado pierde 2,41 puntos de exactitud frente al profesor BERT-Base, a cambio de un mecanismo de atención subcuadrática y una huella de descarga de 55 MB frente a los 450 MB del backbone completo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el modelo hereda los sesgos del corpus de entrenamiento de BERT-Base y de SST-2 (reseñas de películas en inglés).
- Riesgo de alucinación: no aplica directamente por ser un clasificador, pero la calibración es peor que la del profesor (entropía cruzada de 0,3183 frente a 0,2428), por lo que las probabilidades de salida deben interpretarse con cautela.
- Limitaciones de contexto e idioma: solo inglés; la longitud máxima de contexto no está documentada en la model card.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el código remoto y la librería `neuralops` se distribuyen por separado y sus licencias deben verificarse.
- Caveat de producción: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; además depende de la librería `neuralops` y de descargar `bert-base-uncased` en tiempo de carga, por lo que no es un artefacto autocontenido.
- El modelo solo se ha evaluado en SST-2; no hay evidencia de rendimiento en otras tareas de clasificación o en dominios distintos al de reseñas de películas.
- El repositorio tiene 39 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-mla-attention-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
