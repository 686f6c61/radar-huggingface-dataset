# tahamajs/bert-regla-attention-sst2

## Resumen

`tahamajs/bert-regla-attention-sst2` es un checkpoint de BERT-Base (110M parámetros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `regla_attention` de su librería NeuralOps, con complejidad efectiva O(N) u O(N log N) frente a la O(N²) de la multi-head attention estándar. El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento en inglés) mediante un protocolo propio de destilación de representaciones en caché.

La relevancia del artefacto es más metodológica que de rendimiento: demuestra un flujo de serialización modular en el que solo se publican los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga desde `bert-base-uncased`. El resultado empírico es modesto: 66,51 % de accuracy en SST-2 frente al 91,63 % del profesor, sin mejora tras la destilación.

El repositorio tiene 93 descargas, 0 likes y un tamaño de 0,2 GB. Está pensado como pieza del "Subquadratic Attention Zoo" del autor, una colección de variantes de atención subcuadrática sobre BERT para experimentación académica, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `regla_attention` (subcuadrática, O(N) u O(N log N)) en las 12 capas |
| Parametros totales | 110M (BERT-Base); el repo solo publica los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | Pesos publicados en FP16 (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), más código remoto (`modeling_neuralops_bert.py`) con `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax cuadrática por `regla_attention`, un mecanismo propietario de la librería NeuralOps que el autor describe como de complejidad subcuadrática (O(N) u O(N log N)). La serialización es modular: el repositorio contiene únicamente los parámetros de atención entrenados y la cabeza de clasificación en FP16 (~55 MB); el resto de pesos del BERT base se cargan congelados desde el checkpoint original en tiempo de inferencia mediante un shim de código remoto.

El entrenamiento usa el "NeuralOps Cached Representation Distillation Protocol", que cachea offline las representaciones del profesor (BERT-Base) para no asignar VRAM al profesor durante el ajuste. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) sobre el clúster HPC de Sharif, con una duración total de 77,1 s, 1 paso de optimización declarado (etapa 1 de alineamiento de subespacio oculto, etapa 2 de KL sobre logits más entropía cruzada de la tarea), throughput efectivo de 106,2 tokens/s y pico de VRAM de 7227 MB. No se documentan el volumen de tokens de entrenamiento ni la composición del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, tarea SST-2 de GLUE.
- Clasificación de secuencias en general vía `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a través de la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- Capacidad multilingüe limitada al inglés.
- No se documenta modo thinking ni capacidades especiales adicionales.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa; útil como línea base para comparar mecanismos de atención subcuadrática frente a softmax estándar.
- Investigación en eficiencia de atención: sirve para reproducir el protocolo de destilación en caché del autor y medir el impacto de `regla_attention` sobre un transformer preentrenado conocido.
- Docencia y experimentación con atención subcuadrática: al publicar solo ~55 MB de pesos de atención, es un artefacto ligero para estudiar serialización modular y carga con código remoto.
- Moderación de comentarios a escala en inglés: con complejidad O(N) u O(N log N) podría procesar secuencias largas con menor coste teórico, aunque la calidad medida (66,51 % de accuracy) limita su uso real.
- Benchmark interno de pipelines de clasificación: como referencia de un modelo de 110M con licencia MIT para pruebas de integración con Hugging Face Transformers y la librería NeuralOps.
- Prototipado de investigación sobre destilación sin VRAM de profesor: el protocolo de representaciones cacheadas es reutilizable para otros pares profesor-alumno.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD (`regla_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 66,51 % | 66,51 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,5639 | Convergida |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo requiere cargar BERT-Base (110M parámetros, ~440 MB en FP32) más los ~55 MB de pesos de atención en FP16; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna; el autor usó una RTX 3090 (24 GB) para el entrenamiento, pero la inferencia no necesita ese nivel.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090, etc., e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se midieron 106,2 tokens/s y un pico de 7227 MB de VRAM en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-regla-attention-sst2` | 110M (solo atención publicada) | No disponible | 66,51 % | MIT | Hugging Face |
| `bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63 % (en esta evaluación) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned en SST-2 | 125M | 512 tokens | No disponible en la información | MIT | Hugging Face |

La comparativa se limita al profesor y a alternativas de referencia de la misma categoría; no se dispone de cifras de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy inferior al profesor: 66,51 % frente a 91,63 % de accuracy en SST-2, sin mejora tras la destilación (delta de +0,00 %).
- El propio autor indica que el alumno pre-KD estaba "no calibrado" y que la destilación solo lo llevó a una entropía cruzada de 0,5639, lejos del 0,2428 del profesor.
- Solo inglés; no hay soporte multilingüe documentado.
- Solo clasificación de secuencias; no genera texto ni soporta tool calling, agentes o razonamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en el entorno de inferencia; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en producción.
- Dependencia de la librería NeuralOps y de su API de carga; no es un checkpoint estándar de Transformers.
- Riesgo de alucinación no aplica (no genera texto), pero sí de clasificaciones erróneas por el bajo accuracy.
- Licencia MIT permite uso comercial, pero el rendimiento medido desaconseja su uso en producción sin un ajuste adicional.
- Solo 93 descargas y 0 likes: ecosistema mínimo, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-regla-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
