# tahamajs/bert-bam-umoe-sst2

## Resumen

`tahamajs/bert-bam-umoe-sst2` es un checkpoint experimental de clasificación de sentimiento binario (tarea SST-2 del benchmark GLUE) construido sobre `google-bert/bert-base-uncased` (110 M de parámetros). Su particularidad es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `bam_umoe` de la librería NeuralOps, con escalado subcuadrático declarado de O(N) u O(N log N) frente al O(N²) de la multi-head attention estándar.

El modelo se ha destilado mediante el protocolo de destilación de representaciones en caché de NeuralOps (alineamiento de subespacio oculto en dos etapas más KL sobre logits y entropía cruzada de tarea), ejecutado en una única RTX 3090 de 24 GB en 49,7 segundos y 211 pasos de optimización, sin asignar el profesor en VRAM. El resultado reportado es un 88,88 % de accuracy en la partición de validación de SST-2, recuperando 36,81 puntos respecto al estudiante sin destilar (52,06 %) y quedándose a 2,75 puntos del profesor BERT-base (91,63 %).

Es relevante por su enfoque de serialización modular: el repositorio solo publica los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), y el código remoto reconstruye los pesos congelados del BERT base al cargar. Esto convierte al checkpoint en una demostración práctica de atención subcuadrática aplicada a un transformer preentrenado, más que en un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atención sustituida por el mecanismo `bam_umoe` de NeuralOps, escalado O(N) u O(N log N) declarado |
| Parametros totales | 110M (base BERT-base-uncased; los pesos publicados en el repo son solo los de atención y cabeza, ~55 MB en FP16) |
| Parametros activos | No disponible (no es un MoE en el sentido habitual; `umoe` forma parte del nombre del mecanismo de atención, sin especificar recuento de expertos) |
| Longitud de contexto | No disponible (base BERT-base-uncased, típicamente 512 tokens; el autor no lo indica explícitamente para `bam_umoe`) |
| Tipos de cuantizacion | No disponible; los pesos de atención se publican en FP16 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); requiere código remoto (`modeling_neuralops_bert.py`) que inicializa los pesos congelados de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención cuadrática softmax de las 12 capas por el operador `bam_umoe` de NeuralOps. El autor declara una complejidad operativa efectiva subcuadrática (O(N) u O(N log N)), aunque no detalla el mecanismo interno del operador ni su formulación matemática. Los pesos base se mantienen congelados durante el proceso de destilación y el repositorio solo serializa los parámetros de atención adaptados y la cabeza de clasificación de dos clases.

El entrenamiento siguió el protocolo de destilación de representaciones en caché de NeuralOps, en dos fases: alineamiento de subespacio oculto (fase 1) y KL sobre logits más entropía cruzada de tarea (fase 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con 211 pasos de optimización, 49,7 segundos de duración, pico de VRAM de 8487 MB y throughput de 34 782 tokens/s, sin reservar VRAM para el profesor gracias al almacenamiento offline de representaciones. No se indica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE/SST-2, ni si se aplicaron técnicas de refuerzo como RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre secuencias de texto.
- Generación de representaciones contextuales reutilizables del encoder, útiles como extractor de características con atención subcuadrática.
- Integración con la API de Hugging Face `AutoModelForSequenceClassification` usando `trust_remote_code=True`.
- Carga modular mediante la API de alto nivel de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- No soporta, según la información disponible: generación de texto libre, razonamiento multi-paso, tool calling, agentes, visión, audio, ni capacidades multilingües declaradas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: clasificación de tuits, opiniones o comentarios con la cabeza binaria de SST-2; el modelo está específicamente ajustado a esta tarea y el throughput alto (34 782 tokens/s en entrenamiento en RTX 3090) permite procesar lotes grandes en inferencia.
- Filtrado previo en pipelines de moderación de contenido o monitorización de marca: usar la salida de sentiment como señal rápida de polaridad antes de un clasificador multietiqueta más pesado, aprovechando el bajo coste de cómputo del operador subcuadrático declarado.
- Investigación en atención subcuadrática: comparar el efecto de sustituir atención softmax por `bam_umoe` sobre un modelo preentrenado estándar, con la ventaja de cargar solo ~55 MB de pesos adaptados sobre el BERT base.
- Evaluación de técnicas de destilación sin profesor en VRAM: reproducir el protocolo NeuralOps (alineamiento de subespacio oculto más KL sobre logits) en un entorno con una sola GPU consumer de 24 GB.
- Experimentos de serialización eficiente de checkpoints: probar el patrón de repositorio donde solo los parámetros adaptados se publican y el código remoto reconstruye la base, útil como plantilla para otros modelos derivados.
- Extracción de embeddings para búsqueda semántica ligera en inglés: las representaciones del encoder con atención subcuadrática pueden emplearse en tareas de similitud de frases, aunque no se ha evaluado en ese tipo de benchmark en la información disponible.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante sin destilar (`bam_umoe`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 52,06 % | 88,88 % | +36,81 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,3569 | Convergido |

No se han publicado resultados de HumanEval, GSM8K, MMLU ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint publicado ocupa ~55 MB en FP16, pero al cargar también se instancian los pesos congelados de `bert-base-uncased` (110 M parámetros, ~450 MB en FP32). El total de inferencia en una GPU consumer es del orden de 1 a 2 GB, holgado para cualquier tarjeta con 4 GB o más.
- Entrenamiento reportado: pico de 8487 MB de VRAM en una RTX 3090 de 24 GB; no requiere asignar VRAM al profesor gracias a la caché offline de representaciones.
- GPU recomendadas: RTX 3090 (usada por el autor), RTX 4090, A100, H100 o incluso GPUs consumer de gama media con 4-6 GB; el modelo cabe sin problemas en una RTX 3060 o equivalente.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`), exportación a ONNX o TorchScript tras materializar el modelo. No se documenta integración con vLLM, llama.cpp, Ollama o TGI; al no ser un modelo generativo, son menos apropiados.
- Latencia y throughput estimados: el autor reporta 34 782 tokens/s durante el entrenamiento en RTX 3090; la latencia de inferencia no está documentada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-bam-umoe-sst2` | 110M | No disponible | 88,88 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 tokens | 91,63 % (reportado en la model card) | Apache 2.0 | Hugging Face, ampliamente disponible |
| Clasificadores SST-2 basados en BERT-base estándar | 110M | 512 tokens | Típicamente ~92-93 % | Variable | Hugging Face, disponible |
| DistilBERT-base-uncased fine-tuned en SST-2 | 66M | 512 tokens | En el entorno de ~91 % | Apache 2.0 | Hugging Face, disponible |

La diferencia de rendimiento entre el checkpoint `bam_umoe` y el profesor BERT-base es de 2,75 puntos porcentuales, lo habitual en un modelo destilado con un estudiante de atención sustituida. Frente a DistilBERT es 44 M de parámetros más grande, aunque con atención subcuadrática declarada.

## Limitaciones y advertencias

- Solo está entrenado y ajustado para clasificación binaria de sentimiento en inglés (SST-2); no debe emplearse para generación de texto ni para otras clasificaciones sin reajuste.
- La accuracy reportada procede de la partición de validación de GLUE SST-2 (872 muestras); no hay evaluación en otros conjuntos ni análisis de sesgo.
- Riesgo de alucinación bajo: es un clasificador, no un generador. El riesgo real es de falsos positivos y falsos negativos en el sentimiento, especialmente con sarcasmo, negaciones complejas o dominios ajenos a reseñas.
- La atención `bam_umoe` está implementada en código remoto (`modeling_neuralops_bert.py`): su uso depende de `trust_remote_code=True`, con la superficie de seguridad asociada. El repositorio pesa 0,4 GB porque incluye el shim completo.
- El modelo requiere descargar además los pesos congelados de `bert-base-uncased` (con licencia Apache 2.0); aunque el repo solo pese 55 MB en pesos adaptados, el despliegue completo necesita acceso a ambos.
- Sesgos lingüísticos y de dominio del BERT base subyacente: vocabulario entrenado sobre corpus en inglés mayoritariamente de dominio general y con los sesgos propios de BookCorpus y Wikipedia.
- No se han documentado evaluaciones de robustez (perturbaciones, adversariales), calibración de probabilidades más allá de la entropía cruzada, ni comportamiento con secuencias por encima de la ventana del BERT base.
- Aunque la licencia es MIT, la dependencia del código remoto y de la librería NeuralOps puede implicar requisitos de versionado adicionales para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-bam-umoe-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Benchmark GLUE: https://gluebenchmark.com/
