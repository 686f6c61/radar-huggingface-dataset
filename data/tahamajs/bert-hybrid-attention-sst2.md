# tahamajs/bert-hybrid-attention-sst2

## Resumen

`tahamajs/bert-hybrid-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés publicado por Taha Majlesi (tahamajs) dentro del proyecto NeuralOps. Parte de `bert-base-uncased` (110 M de parámetros) y sustituye los bloques de atención softmax cuadrática de sus 12 capas por un mecanismo propietario denominado `hybrid_attention`, que el autor describe como de complejidad subcuadrática, O(N) u O(N log N), frente al O(N²) de la atención multi-cabeza estándar.

El modelo se ha destilado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento) mediante el protocolo "Cached Representation Distillation" de NeuralOps, con el profesor `bert-base-uncased` congelado y sin asignación de VRAM para el mismo durante el entrenamiento. El repositorio no almacena los pesos completos de BERT, sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), que se combinan en tiempo de carga con los pesos base congelados descargados de `bert-base-uncased`.

Es relevante ahora por dos motivos: por un lado, es un ejemplo práctico de serialización modular de pesos de atención y de destilación con profesor offline; por otro, sus resultados empíricos son muy limitados. El propio autor reporta un 50,92 % de accuracy en SST-2 tras la destilación, frente al 91,63 % del profesor BERT-base, lo que sitúa al modelo prácticamente en el nivel de un clasificador aleatorio (50 %) para una tarea binaria. Debe tratarse, por tanto, como una prueba de concepto de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención sustituida por `hybrid_attention` (subcuadrática, O(N) u O(N log N)) |
| Parametros totales | 110 M (base BERT-base); se publican solo los pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la de `bert-base-uncased`, 512 tokens, aunque la model card no lo explicita) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones (GGUF, INT8, etc.) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16); requiere `trust_remote_code=True` y la librería `neuralops` |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Dataset de evaluación | GLUE SST-2 (split de validación, 872 muestras) |
| Modelo base | `google-bert/bert-base-uncased` |
| Hardware de entrenamiento | NVIDIA GeForce RTX 3090 24 GB (clúster Sharif HPC) |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar (12 capas, 768 de dimensión oculta, 12 cabezas) en el que se han reemplazado los bloques de self-attention cuadrática por el mecanismo `hybrid_attention` de la librería NeuralOps. El autor afirma que este mecanismo reduce la complejidad operativa efectiva a O(N) u O(N log N), aunque no se detalla en la model card la formulación matemática concreta ni la composición exacta del mecanismo híbrido (por ejemplo, mezcla de atención local/global, lineal o tipo kernel). Los pesos base de BERT permanecen congelados; solo se entrenan los parámetros de atención y la cabeza de clasificación.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de subespacio oculto y una segunda etapa de KL sobre logits más entropía cruzada de la tarea. El profesor se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante la destilación. Los datos reportados son: 202 pasos de optimización, 49,7 segundos de entrenamiento, throughput efectivo de 33 298,2 tokens/s y pico de VRAM de 12 029 MB en una RTX 3090. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre texto de entrada.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Carga modular mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- Reconstrucción en tiempo de carga: los pesos de atención destilados se aplican sobre los pesos base congelados de `bert-base-uncased`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling: es exclusivamente un clasificador.
- No se documentan capacidades de agente ni multi-step reasoning.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar mecanismos de atención lineal o híbrida frente a softmax cuadrática en una tarea controlada como SST-2.
- Estudio de destilación con profesor offline: el protocolo de representaciones cacheadas permite reproducir experimentos de destilación sin necesidad de mantener el profesor en VRAM, útil en laboratorios con GPUs de 24 GB.
- Prueba de serialización modular de pesos: el formato `attention_weights.safetensors` (~55 MB) es un ejemplo de cómo publicar solo los parámetros entrenados y reconstruir el modelo completo en carga, reduciendo el tamaño del repositorio.
- Benchmarking de latencia y memoria: al ser un clasificador pequeño, permite medir el impacto real del mecanismo `hybrid_attention` en throughput y VRAM frente a BERT-base estándar en la misma GPU.
- Docencia y divulgación: útil para explicar en un curso o artículo la diferencia entre atención cuadrática y subcuadrática con un ejemplo ejecutable de principio a fin.
- Integración en pipelines de clasificación de sentimiento con fines de validación técnica, siempre que se acepte su baja precisión (50,92 % en SST-2) y se use como prueba, no como clasificador de producción.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, evaluados sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hybrid_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 49,08 % | 50,92 % | +1,83 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,7200 | — |

Telemetría de entrenamiento reportada: 202 pasos, 49,7 s, 33 298,2 tokens/s, pico de 12 029 MB de VRAM en RTX 3090. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo (BERT-base + pesos de atención) ocupa aproximadamente 440 MB en FP32 y unos 220 MB en FP16; en la práctica, con activaciones y tokenizador, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entrenó en una RTX 3090 de 24 GB, pero para inferencia es sobredimensionada.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la librería `neuralops`; también la API `neuralops.hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato modular de pesos y el código remoto lo dificultan).
- Latencia y throughput: no se han publicado mediciones de inferencia; solo se reporta throughput de entrenamiento (33 298,2 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hybrid-attention-sst2` | 110 M (solo se publican ~55 MB de pesos de atención) | No disponible (heredado 512) | 50,92 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face, estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual en la comunidad) | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92 % (referencia habitual) | Apache 2.0 | Hugging Face, estándar |

La comparativa deja claro que el checkpoint NeuralOps no es competitivo en precisión frente a alternativas estándar de la misma tarea; su interés es arquitectónico y metodológico. Los valores de los modelos alternativos son referencias habituales de la comunidad y no se han verificado en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy baja: 50,92 % en SST-2 equivale prácticamente a un clasificador aleatorio en una tarea binaria; no es apto para uso en producción.
- El delta de +1,83 % respecto al estudiante pre-KD indica que la destilación apenas recupera capacidad; el modelo no ha convergido a un rendimiento útil.
- Solo inglés; no se documenta soporte multilingüe.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que introduce dependencia de código remoto y reduce la portabilidad frente a un `transformers` estándar.
- El formato modular de pesos (solo atención + cabeza) impide su uso directo con herramientas como vLLM, llama.cpp, Ollama o TGI sin trabajo adicional de reconstrucción.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de calibración; la entropía cruzada post-KD (0,7200) es alta para una tarea binaria.
- Sesgos: no se documentan análisis de sesgo; al heredar de `bert-base-uncased`, puede arrastrar sesgos del corpus original (BookCorpus + Wikipedia en inglés).
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0, que debe respetarse igualmente.
- No hay garantía de reproducibilidad completa: no se especifican hiperparámetros, semillas ni el número total de tokens de entrenamiento.
- La fecha de creación del repositorio (2026-11-09) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-hybrid-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/glue/viewer/sst2
