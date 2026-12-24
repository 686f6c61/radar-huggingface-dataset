# tahamajs/bert-comp-uniql-compressor-sst2

## Resumen

`bert-comp-uniql-compressor-sst2` es un punto de control de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta de 768) afinado para clasificación de sentimiento en GLUE SST-2 y comprimido mediante el motor `uniql_compressor` (`UniQLCompressor`) de la librería NeuralOps. Es un modelo experimental de compresión de modelos, publicado por el usuario tahamajs en noviembre de 2026. Su objetivo es demostrar que se puede reducir físicamente el tamaño de un BERT-Base a una fracción de sus parámetros manteniendo cierta utilidad en la tarea downstream gracias a un ajuste posterior con LoRA.

La compresión aplica SVD truncada conjuntamente con cuantización uniforme a int8 sobre los factores U, S y Vt, instalando módulos `UniQLinear` reales en lugar de reescribir los pesos originales. El rango elegido (k=256) reduce el modelo a 24.549.122 parámetros (una reducción del 77,58 %, con una ratio de compresión física de 4,460x). Con la "curación" LoRA (healing) aplicada, el modelo alcanza un 75,80 % de exactitud en la validación de SST-2, frente al 91,63 % del modelo original.

El interés técnico radica en el compromiso explícito entre ratio de compresión y degradación de precisión: la ficha documenta la evaluación multi-rango (k=256, 128, 64, 32) y muestra que el rango más alto ofrece la menor pérdida (-15,83 puntos frente al profesor). Es una referencia útil para quienes investigan técnicas de reducción de modelos de lenguaje en entornos con restricciones de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder, 12 capas, dimensión oculta 768) |
| Parámetros totales | 24.549.122 en el modelo comprimido (109.483.778 en el modelo base original) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no especifica límite máximo) |
| Tipos de cuantización | Int8 uniforme sobre los factores U, S y Vt del desglose SVD |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); requiere reconstrucción del topology comprimido con NeuralOps para cargar |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` ya afinado para GLUE SST-2. Sobre esa base se aplica el compresor `uniql_compressor` (clase `UniQLCompressor`, familia `low_rank`), que realiza SVD truncada con cuantización uniforme de los factores U, S y Vt. Según la model card, el compresor instala módulos `UniQLinear` que almacenan los buffers int8 de U, S y Vt, de modo que tanto el número de parámetros como la huella de memoria se reducen aproximadamente en la proporción `(out + in) * r / (out * in)` respecto a la matriz original.

El rango de truncado evaluado por el autor abarca k=256, 128, 64 y 32; todos producen una ratio de compresión física de 4,46x, pero el rango de 256 conserva la mayor cantidad de información. Cuando la compresión zero-shot degrada la exactitud en más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un ajuste LoRA de r=8 (50 pasos, lr=2e-4, presupuesto de 45 segundos). Las evaluaciones se realizaron en una NVIDIA GeForce RTX 3090 con 24 GB sobre las 872 muestras de validación de GLUE SST-2. La model card no proporciona detalles sobre el dataset de preentrenamiento de BERT ni sobre la composición de los datos de ajuste más allá de SST-2.

## Capacidades

- Clasificación de texto binaria de sentimiento (positivo/negativo) en inglés, tarea GLUE SST-2.
- Inferencia sobre frases cortas o de longitud media típicas de redes sociales y reseñas.
- Generación de logits de dos clases que permiten integrarse en tuberías de análisis de sentimiento con umbral configurable.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo de clasificación, no un modelo generativo.
- Soporte multilingüe limitado al vocabulario `bert-base-uncased`, que apenas reconoce texto en idiomas distintos del inglés.
- Compatibilidad con la API universal de NeuralOps Hub (`load_surgeried_model`) según la model card.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases en inglés y devuelve etiquetas binarias, lo que permite alimentar dashboards de reputación con bajo coste computacional por inferencia (24,5 M de parámetros).
- Moderación de comentarios en foros: dado su tamaño reducido, puede ejecutarse en CPU para filtrar mensajes claramente negativos en un pipeline de moderación previa a la revisión humana.
- Investigación en compresión de modelos: es un artefacto de referencia para comparar técnicas de SVD con cuantización y ajuste LoRA sobre una línea base bien conocida.
- Selección automática de respuestas de encuestas de satisfacción: clasificar respuestas abiertas cortas en inglés y agruparlas por polaridad para informes agregados.
- Prototipado de tuberías de clasificación en entornos sin GPU: al requerir poca memoria (0,1 GB de tamaño de repositorio), puede cargarse en portátiles o contenedores pequeños para pruebas.
- Educacion técnica: sirve para explicar paso a paso cómo se reconstruye un modelo comprimido con `compress_model` y se carga un state dict con `strict=False`.

## Benchmarks y rendimiento

| Modelo | Rango k | Ratio de compresión | Parámetros | SST-2 exactitud zero-shot | SST-2 exactitud con LoRA | Pérdida frente a profesor |
|---|---:|---:|---:|---:|---:|---:|
| BERT-Base (profesor) | n/a | 1x | 109.483.778 | 91,63 % | n/a | 0 |
| Este modelo | 256 | 4,46x | 24.549.122 | 60,32 % | 75,80 % | -15,83 |
| Mismo compresor | 128 | 4,46x | 24.549.122 | 55,05 % | 52,87 % | -38,76 |
| Mismo compresor | 64 | 4,46x | 24.549.122 | 49,89 % | 51,61 % | -40,02 |
| Mismo compresor | 32 | 4,46x | 24.549.122 | 53,10 % | 47,59 % | -44,04 |

Los datos proceden del model-index y de la model card del autor; no están verificados de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM estimada: muy baja. Con 24,5 millones de parámetros en int8, el checkpoint ronda los 25 MB; el modelo base de 109,5 millones de parámetros en fp32 ocupa aproximadamente 440 MB, y en fp16 unos 220 MB.
- GPU recomendadas: cualquier GPU moderna con 2 GB o más de VRAM es suficiente. La model card indica que las evaluaciones se hicieron en una RTX 3090 de 24 GB, pero por tamaño caben en RTX 3060, RTX 4060, T4 o incluso iGPU.
- Cabe holgadamente en GPU de consumo (GTX 1060 en adelante) y en CPU.
- Opciones de despliegue: la model card proporciona un flujo de carga con `transformers.AutoTokenizer`, `BertForSequenceClassification`, `neuralops.core.compression_pipeline.compress_model` y `huggingface_hub.hf_hub_download`. No se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, ya que el checkpoint no se distribuye en GGUF ni safetensors.
- Latencia y throughput: no disponible. Dado el tamaño y la infraestructura de evaluación (RTX 3090), la inferencia es en la práctica de milisegundos por frase, pero la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 exactitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-uniql-compressor-sst2` | 24,5 M (comprimido) | no disponible | 75,80 % (autor) | MIT | Hugging Face, requiere reconstrucción con NeuralOps |
| `google-bert/bert-base-uncased` | 109,5 M | 512 tokens (configuración estándar BERT) | 91,63 % (profesor citado en la ficha) | Apache 2.0 | Hugging Face, uso directo con `transformers` |
| Modelos de sentimiento ligeros tipo DistilBERT | no disponible en esta búsqueda | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas reales de la misma categoría (DistilBERT, RoBERTa-base, MiniLM) no se cubre en la información proporcionada; solo se dispone del modelo base y de los datos del propio autor.

## Limitaciones y advertencias

- La exactitud en SST-2 es de 75,80 %, 15,83 puntos por debajo del modelo original de 91,63 %. No es una sustitución directa del profesor en producción de alta exigencia.
- La carga requiere construir previamente la topología comprimida con `compress_model(model, {"compressors": [{"method": "uniql_compressor", "rank": 256}]})` y luego cargar el state dict con `strict=False`; un `from_pretrained` directo no funcionará sin esa reconstrucción.
- El modelo está entrenado y evaluado en inglés; el vocabulario `uncased` no garantiza un rendimiento razonable en castellano u otros idiomas.
- No se han publicado análisis de sesgos, robustez adversarial ni comportamiento fuera de dominio.
- La exactitud declarada figura con `verified: false`, es decir, no está verificada de forma independiente.
- Es un artefacto experimental de demostración de NeuralOps, publicado con 45 descargas y 0 "me gusta" en la fecha de consulta; no hay evidencia de uso en producción.
- La licencia MIT es permisiva, pero el uso comercial de un checkpoint reconstruido depende también de la licencia del modelo base (Apache 2.0 de BERT) y de la librería NeuralOps.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tahamajs/bert-comp-uniql-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/uniql_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
- Documentación de `bert-base-uncased`: https://huggingface.co/docs/transformers/model_doc/bert
- Librería `huggingface_hub`: https://huggingface.co/docs/huggingface_hub
