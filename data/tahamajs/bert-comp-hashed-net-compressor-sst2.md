# tahamajs/bert-comp-hashed-net-compressor-sst2

## Resumen

`bert-comp-hashed-net-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con el motor de compresión `hashed_net_compressor` de la librería NeuralOps. El autor es `tahamajs`, y el modelo se publica como parte de un "Compressed & LoRA-Healed Model Zoo" experimental orientado a estudiar técnicas de compartición de parámetros mediante proyecciones hash pseudoaleatorias.

El modelo conserva los 109.483.778 parámetros del BERT-Base original (12 capas, dimensión oculta 768) y reporta una ratio de compresión física de 1.00x, es decir, sin reducción efectiva de parámetros en el rank de exhibición `k=32`. La accuracy declarada en la validación de SST-2 es del 91,63%, idéntica a la del profesor de referencia, lo que indica que en este checkpoint la compresión no aporta ahorro físico medible pero tampoco degrada la métrica.

Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline de compresión con "healing" LoRA opcional sobre un transformer encoder clásico, más que como un modelo listo para producción. La licencia MIT y el tamaño reducido del repositorio (0,2 GB) facilitan su inspección y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` sin variantes cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La base es un transformer encoder BERT-Base con 12 capas y dimensión oculta 768, preentrenado por Google y afinado por el autor sobre GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese modelo se aplica el compresor `hashed_net_compressor` (familia `hashed_net_factory`, marcada como experimental), que agrupa matrices de pesos en una tabla compacta de parámetros compartidos mediante proyecciones hash pseudoaleatorias. En el rank de exhibición `k=32` la ratio de compresión física es 1.00x, con una reducción de parámetros declarada del 0,00%.

El pipeline de NeuralOps evalúa varios ranks (`k=256, 128, 64, 32`) sobre la partición de validación de SST-2 (872 muestras) en una RTX 3090. Cuando la compresión zero-shot degrada más de 2,0 puntos con más de 1,10x de reducción, se activa un "healing" LoRA con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En este checkpoint el healing figura como no aplicado (`LoRA Recovery Applied: False`) porque no fue necesario: la accuracy se mantiene en el 91,63% del profesor en todos los ranks evaluados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de SST-2, ni si hubo RLHF/DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, con dos etiquetas de salida.
- Inferencia sobre textos de hasta 512 tokens con el tokenizador `bert-base-uncased`.
- Reconstrucción del grafo comprimido mediante `compress_model` de NeuralOps y carga del state dict serializado.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo "thinking", visión ni audio.
- Capacidad multilingüe limitada al inglés; el vocabulario `bert-base-uncased` no cubre otros idiomas de forma fiable.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica opiniones en inglés en dos clases con un accuracy de referencia del 91,63% en SST-2, adecuado para triaje automático de feedback a gran escala.
- Moderación de comentarios en foros en inglés: la ventana de 512 tokens permite procesar mensajes completos y derivar señales de polaridad para priorizar revisión humana.
- Etiquetado automático de datasets de opinión: sirve como anotador débil para preetiquetar corpus en inglés antes de una revisión manual, reduciendo coste de anotación.
- Investigación en compresión de modelos: el checkpoint y su `compression_summary.json` permiten reproducir la evaluación Pareto en ranks `k=256, 128, 64, 32` y comparar metodologías de compartición de parámetros.
- Docencia y experimentación con BERT: al ser un BERT-Base estándar con un pipeline de carga documentado, resulta útil para demostrar fine-tuning, compresión y evaluación en GLUE.
- Baseline interno para clasificación de sentimiento: su licencia MIT y su tamaño permiten integrarlo como referencia en pipelines de evaluación de modelos más grandes o especializados.
- Integración en servicios de análisis de marca: procesamiento batch de menciones en inglés para generar métricas de sentimiento agregadas por periodo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisica | Parametros comprimidos | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1.00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |
| 128 | 1.00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |
| 64 | 1.00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |
| 32 (exhibido) | 1.00x | 109.483.778 (-0,0%) | 91,63% | 91,63% | +0,00% |

La métrica principal es accuracy en la partición de validación de GLUE SST-2 (872 muestras). No se han publicado otros resultados (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB solo para pesos (109,5 M de parámetros), más activaciones; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- En FP16 o bfloat16 el peso se reduce a unos 0,22 GB, aunque el checkpoint distribuido está en FP32.
- GPU recomendadas: cualquier GPU moderna; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero también funciona en RTX 3060, RTX 4060, T4, A10, A100 o H100 sin aprovechar su capacidad completa.
- Cabe en GPU consumer y en CPU; el modelo es lo bastante pequeño para ejecutarse en portátiles sin GPU dedicada.
- Opciones de despliegue: PyTorch nativo con `transformers`, y reconstrucción del grafo comprimido mediante `neuralops.core.compression_pipeline.compress_model`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-hashed-net-compressor-sst2` | 109,5 M | 512 | 91,63% (declarado) | MIT | Hugging Face, requiere NeuralOps para reconstruir |
| `google-bert/bert-base-uncased` (fine-tuned SST-2 tipico) | 109,5 M | 512 | ~92-93% en literatura | Apache 2.0 (base) | Hugging Face, transformers estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | ~91% en literatura | Apache 2.0 | Hugging Face, transformers estándar |
| `roberta-base` fine-tuned SST-2 | 124,6 M | 512 | ~94-95% en literatura | MIT | Hugging Face, transformers estándar |

Nota: los valores de los modelos comparativos son referencias habituales de la literatura y no se han verificado en esta ficha; el único dato declarado por el autor es el 91,63% del modelo descrito. La principal diferencia práctica es que este checkpoint requiere el pipeline de NeuralOps para reconstruir la topología comprimida, mientras que los alternativos funcionan con `transformers` estándar.

## Limitaciones y advertencias

- La compresión declarada no reduce parámetros en el rank exhibido (1.00x), por lo que no aporta ventajas de tamaño frente al BERT-Base original.
- Requiere la librería NeuralOps y una reconstrucción explícita del grafo comprimido antes de cargar los pesos; no es un checkpoint plug-and-play con `transformers`.
- El modelo es experimental y el propio autor lo etiqueta como tal; no hay evidencia de uso en producción.
- Solo admite inglés; el rendimiento en otros idiomas no está garantizado.
- Es un clasificador binario de sentimiento, no un modelo generativo: no sirve para tareas de generación, código, matemáticas ni razonamiento.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de clasificaciones erróneas en dominios alejados de SST-2 (por ejemplo, sarcasmo, jerga o textos técnicos).
- Sesgos heredados de `bert-base-uncased` y del corpus SST-2 (reseñas de películas), que pueden no generalizar a otros dominios.
- La accuracy del 91,63% está declarada por el autor y no verificada de forma independiente.
- Licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base (Apache 2.0) y de los datos de entrenamiento.
- No se ofrecen pesos en safetensors ni GGUF, lo que limita su uso con herramientas de inferencia optimizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-hashed-net-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/hashed_net_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
