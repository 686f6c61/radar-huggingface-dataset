# tahamajs/bert-comp-swift-svd-act-sst2

## Resumen

`bert-comp-swift-svd-act-sst2` es un checkpoint de BERT-Base comprimido físicamente y posteriormente "curado" con LoRA, publicado por el autor tahamajs dentro del proyecto NeuralOps. Parte de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificación de sentimiento binaria) y aplica el compresor `swift_svd_act` (`SwiftSVDActivationCompressor`), que sustituye capas `nn.Linear`/`Conv1D` densas por módulos `SVDLinear` factorizados, alineando los subespacios con las covarianzas entrada-salida empíricas del calibrado.

El checkpoint serializado corresponde al rango de compresión `k=32`, que reduce los parámetros de 109,48 M a 29,86 M (una reducción del 72,73 %, ratio físico de 3,667x). Tras la compresión se aplica un "healing" LoRA con r=8 y 50 pasos para intentar recuperar precisión.

Es relevante ahora como artefacto de investigación sobre compresión de modelos: demuestra la infraestructura de NeuralOps, pero el resultado es un caso de estudio de fallo, no un modelo listo para producción. La precisión final en SST-2 es del 50,92 %, frente al 91,63 % del profesor original, y la precisión zero-shot es del 49,08 %, prácticamente equivalente a la clase mayoritaria. El "healing" LoRA apenas recupera 1,84 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta 768) con capas lineales sustituidas por módulos SVDLinear factorizados (compresor `swift_svd_act`) |
| Parametros totales | 29.859.842 (checkpoint comprimido serializado, k=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, típicamente 512 tokens, no confirmado en la información) |
| Tipos de cuantizacion | no disponible (el artefacto es un state dict en `pytorch_model.bin`; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), reconstrucción mediante `neuralops` + `transformers` |

## Arquitectura y entrenamiento

La base es BERT-Base uncased (109.483.778 parámetros, 12 capas, D=768), afinado previamente en GLUE SST-2. Sobre ese modelo se aplica `SwiftSVDActivationCompressor`, que captura covarianzas cruzadas entrada-salida empíricas sobre datos de calibración, deriva subespacios alineados con las activaciones y proyecta los pesos sobre el subespacio principal, reemplazando las capas densas por módulos SVDLinear de bajo rango. El checkpoint publicado usa rango k=32.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). El pipeline aplica healing LoRA (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresión zero-shot degrada más de 2,0 puntos con una reducción superior a 1,10x. En la tabla multi-rango (k=256, 128, 64, 32) se observa que tanto la precisión zero-shot (49,08–49,20 %) como la curada (50,92 %) son prácticamente idénticas en todos los rangos, lo que sugiere que la compresión destruye la señal útil independientemente del rango elegido. No se documentan detalles sobre el dataset de calibración, número de tokens de entrenamiento ni composición del corpus más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, heredada de la tarea SST-2.
- Generación de logits de clasificación mediante `BertForSequenceClassification` con `num_labels=2`.
- Reconstrucción programática del modelo mediante la API de NeuralOps (`compress_model` con `swift_svd_act` y `rank=32`) y carga del state dict con `strict=False`.
- Carga de un solo paso mediante la API universal `neuralops.hub.load_surgeried_model` (mencionada en la model card, aunque el ejemplo aparece truncado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta capacidades multilingües: solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de compresión: sirve como referencia para validar el pipeline `SwiftSVDActivationCompressor` de NeuralOps y comparar el comportamiento de la compresión SVD activation-aware frente a otras técnicas.
- Estudio de degradación por compresión: permite analizar por qué un ratio de 3,667x colapsa la precisión en una tarea de clasificación simple, útil para calibrar expectativas sobre límites prácticos de compresión.
- Benchmark de "healing" LoRA: el checkpoint permite medir cuánto recupera un adaptador LoRA r=8 entrenado 50 pasos tras una compresión agresiva (en este caso, +1,84 puntos sobre zero-shot).
- Docencia sobre compresión de modelos: ejemplo didáctico de cómo una reducción de parámetros del 72,7 % puede destruir la utilidad de un clasificador, con telemetría detallada en `compression_summary.json`.
- Pruebas de integración de la librería NeuralOps: validar la API de carga, la reconstrucción de topología y la serialización de checkpoints comprimidos en entornos de CI.
- Auditoría de artefactos publicados: caso práctico para revisar model cards con métricas declaradas no verificadas (`verified: false`) y detectar discrepancias entre el discurso y los resultados reales.
- No recomendado para clasificación de sentimiento en producción: con un 50,92 % de precisión, el modelo no supera a un clasificador trivial de clase mayoritaria.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index (no verificados, `verified: false`), sobre GLUE SST-2 validation (872 muestras):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision curada (LoRA) | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 49,08 % | 50,92 % | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 49,20 % | 50,92 % | -40,71 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 49,08 % | 50,92 % | -40,71 % |
| 32 (publicado) | 3,67x | 29.859.842 (-72,7 %) | 49,08 % | 50,92 % | -40,71 % |

Profesor original (`google-bert/bert-base-uncased` afinado en SST-2): 91,63 % de precisión en validación. El checkpoint publicado (k=32) obtiene 50,92 % de precisión, con un delta de paridad de -40,71 puntos. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,1 GB en el repositorio y el state dict serializado pesa unos 57,1 MB, por lo que la inferencia en FP32 requiere menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobradamente pequeño para GPUs de gama baja (GTX 1060 6 GB, RTX 3060, etc.).
- Cabe holgadamente en cualquier GPU consumer y también en CPU para inferencia puntual.
- Opciones de despliegue: la carga requiere la librería `neuralops` junto con `transformers` y `torch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` con topología SVD personalizada dificulta su uso en servidores de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada; el autor menciona un presupuesto de 45 s para el healing LoRA, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-swift-svd-act-sst2` (k=32) | 29,86 M (comprimido) | no disponible | 50,92 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,48 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |

La comparación con DistilBERT se ofrece como referencia de categoría (clasificador BERT pequeño para SST-2), pero no se dispone de su precisión exacta en la información proporcionada. El modelo comprimido no supera a ninguna alternativa práctica: pierde 40,71 puntos frente al profesor y su precisión es inferior incluso a la de un clasificador trivial.

## Limitaciones y advertencias

- Precisión inutilizable en producción: 50,92 % en SST-2, prácticamente equivalente a la clase mayoritaria; el modelo no distingue sentimiento positivo de negativo de forma fiable.
- El healing LoRA no rescata el rendimiento: recupera solo 1,84 puntos sobre zero-shot y el resultado es idéntico en todos los rangos evaluados (k=256 a k=32), lo que indica un colapso estructural de la representación.
- Métricas declaradas por el autor y no verificadas (`verified: false`); deben tomarse como referencia, no como resultado validado de forma independiente.
- Solo inglés; no soporta otros idiomas.
- Dependencia de la librería `neuralops` para reconstruir la topología comprimida; no es un checkpoint estándar de `transformers` y no se integra directamente en pipelines convencionales.
- Riesgo elevado de alucinación y predicciones erróneas por la degradación de la representación interna.
- Licencia MIT: permite uso comercial, pero el estado del modelo hace inviable cualquier aplicación real.
- No se documentan sesgos específicos más allá de los heredados de BERT-Base uncased (sesgos de género, raza y dominio del corpus original).
- El repositorio es un artefacto de investigación de NeuralOps, no un modelo mantenido para uso general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-swift-svd-act-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor `swift_svd_act`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/swift_svd_act.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
