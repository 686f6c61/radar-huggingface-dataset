# tahamajs/bert-comp-fwsvd-compressor-sst2

## Resumen

`tahamajs/bert-comp-fwsvd-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, comprimido físicamente mediante el motor `fwsvd_compressor` (`FWSVDCompressor`) de la librería NeuralOps y evaluado sobre GLUE SST-2. El modelo conserva la topología BERT-Base (encoder transformer de 12 capas con dimensión oculta D=768) sustituyendo capas `nn.Linear` densas por factorizaciones `SVDLinear` de rango bajo, seleccionadas en el rango k=256 tras una evaluación Pareto sobre k=256, 128, 64 y 32.

La aportación principal es la reducción física de parámetros: de 109.483.778 a 100.058.882 (-8,61 %), lo que equivale a una ratio de compresión de 1,094x, con una precisión de validación en SST-2 del 90,94 % frente al 91,63 % del profesor original (delta de paridad -0,69 %). Es un ejemplo de compresión post-entrenamiento guiada por información de Fisher, sin necesidad de reentrenamiento completo, orientado a quien necesite reducir huella de memoria en inferencia de clasificación de texto.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de compresión de modelos y demuestra que la factorización SVD ponderada por Fisher mantiene degradaciones por debajo del 1 % en tareas de clasificación cuando el rango se elige de forma laxa (k=256). El repositorio ocupa 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, D=768, con capas `nn.Linear` sustituidas por `SVDLinear` (factorización SVD de rango k=256) |
| Parametros totales | 100.058.882 comprimidos (reducción del 8,61 % frente a los 109.483.778 del BERT-Base original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende de la configuración heredada de `bert-base-uncased`; el autor no la declara) |
| Tipos de cuantizacion | No disponible (el checkpoint se serializa con pesos de baja precisión resultantes de la factorización SVD; no se especifican esquemas de cuantización como int8, int4 ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (enlace: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE) |
| Formato de pesos | `pytorch_model.bin` (state dictionary serializado con factores de bajo rango), `config.json`, `compression_summary.json` y vocabulario `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura base es BERT-Base `uncased` de Google: un transformer bidireccional de 12 capas, 768 de dimensión oculta y 109.483.778 parámetros, afinado para clasificación de sentimiento binaria (2 labels) sobre GLUE SST-2. Sobre esta base se aplica `FWSVDCompressor` (Fisher-Weighted SVD Compressor), un método de compresión post-entrenamiento que precondiciona las matrices de pesos con la información empírica de Fisher (F = (1/M) Σ g_i g_i^T) o con el blanqueamiento de la covarianza de activaciones (C_X = (1/M) X^T X + λI) antes de la factorización SVD, y reemplaza cada `nn.Linear` denso por una capa `SVDLinear` de rango bajo.

En el rango presentado (k=256) no se aplicó LoRA healing (`LoRA Recovery Applied: False`), porque la caída de precisión en zero-shot no superó los umbrales que activan el mecanismo del pipeline (>2,0 % de pérdida junto con >1,10x de reducción). El autor documenta que en los rangos más agresivos (k=128, 64 y 32) sí se aplicó LoRA healing con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 s, con el objetivo de recuperar precisión tras la factorización. La evaluación física se realizó en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se detallan otros datos de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Clasificación de texto binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea GLUE SST-2.
- Inferencia ligera: al ser un modelo BERT-Base comprimido, puede ejecutarse en entornos con recursos modestos y en CPU.
- Reconstrucción reproducible del modelo mediante la API `compress_model` de NeuralOps (`fwsvd_compressor`, rank k=256) y carga del state dictionary.
- Capacidad de servir como punto de referencia para experimentos de compresión: el repo incluye `compression_summary.json` con telemetría de múltiples rangos (256, 128, 64, 32) para comparar compromisos precisión/tamaño.
- Soporte de tool calling, agentes, razonamiento multi-paso, generación de texto abierta, multilingüismo y visión: no disponibles; es un modelo encoder especializado en clasificación.

## Casos de uso

- Moderación de opiniones en inglés: clasificar comentarios de usuarios como positivos o negativos en tiempo real; la factorización SVD de rango 256 reduce la huella de memoria a ~100 M parámetros sin comprometer la precisión de forma apreciable (-0,69 % frente al profesor).
- Análisis de satisfacción de cliente sobre encuestas: procesar respuestas cortas textuales en inglés para obtener polaridad agregada; el checkpoint mantiene el 90,94 % de precisión en SST-2, un estándar habitual de entrenamiento y validación.
- Clasificación de reseñas en e-commerce: integrar el modelo en un pipeline de inferencia batch o streaming donde el coste de GPU deba minimizarse, aprovechando la reducción del 8,6 % de parámetros.
- Investigación en compresión de modelos: reproducir el método `FWSVDCompressor` y comparar con los rangos k=128, 64 y 32 documentados en el repositorio, que aplican LoRA healing con degradaciones controladas (-5,16 %, -11,35 % y -12,50 % de paridad).
- Validación de pipelines de despliegue: servir el checkpoint mediante `BertForSequenceClassification` con la topología SVD reconstruida y comprobar latencia/uso de memoria frente al BERT-Base original en CPU o GPUs consumidoras.
- Docencia y demostración de técnicas de compresión: el README incluye scripts de ejemplo (reconstrucción con `compress_model`, carga del state dict y predicción con el tokenizer estándar de BERT), lo que facilita su uso en materiales formativos sobre compresión de transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor mediante `model-index` (accuracy en GLUE SST-2, split validation; no verificados de forma independiente).

| Modelo | Rango k | Ratio de compresión | Parámetros | GLUE SST-2 Validation Acc | Paridad vs. profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| `bert-comp-fwsvd-compressor-sst2` (checkpoint) | 256 | 1,09x | 100.058.882 | 90,94 | -0,69 |
| Variante k=128 (zero-shot) | 128 | 1,21x | 90.615.554 | 80,50 | -11,13 |
| Variante k=128 (LoRA healing) | 128 | 1,21x | 90.615.554 | 86,47 | -5,16 |
| Variante k=64 (zero-shot) | 64 | 1,27x | 85.893.890 | 66,17 | -25,46 |
| Variante k=64 (LoRA healing) | 64 | 1,27x | 85.893.890 | 80,28 | -11,35 |
| Variante k=32 (zero-shot) | 32 | 1,31x | 83.533.058 | 56,88 | -34,75 |
| Variante k=32 (LoRA healing) | 32 | 1,31x | 83.533.058 | 79,13 | -12,50 |

Solo el checkpoint k=256 se empaqueta en este repositorio; las demás filas provienen de la tabla Pareto del README. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,2 GB y el modelo tiene ~100 M parámetros, por lo que la inferencia en precisión estándar ronda 0,4-0,6 GB de memoria del proceso; en CPU es viable sin GPU.
- GPU recomendadas: el autor documenta la evaluación en NVIDIA GeForce RTX 3090 (24 GB), que es mucho más de lo necesaria para la inferencia de un clasificador de ~100 M parámetros.
- Cabe en cualquier GPU consumidora: RTX 3060, 3070, 3080, 4060, 4090, así como en GPUs de 4 GB o menos.
- Opciones de despliegue: `transformers` con `BertForSequenceClassification` reconstruido vía `neuralops.core.compression_pipeline.compress_model`; el README menciona también la API `neuralops.hub.load_surgeried_model`. No se especifican despliegues con vLLM, llama.cpp, Ollama o TGI; dado que el checkpoint está en formato `pytorch_model.bin` y depende de la reconstrucción de la topología SVD, su portabilidad a esos motores no está documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GLUE SST-2 Acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-fwsvd-compressor-sst2` (este modelo) | 100,06 M | No disponible | 90,94 (declarado) | MIT | Hugging Face (35 descargas) |
| BERT-Base (`google-bert/bert-base-uncased`) | 109,48 M | No disponible (estándar de BERT-Base: 512 tokens) | 91,63 (línea base del autor) | Apache 2.0 | Hugging Face |
| Variante NeuralOps k=128 con LoRA healing | 90,62 M | No disponible | 86,47 (declarado) | MIT | Documentada en el README; no hay checkpoint empaquetado |
| Variante NeuralOps k=64 con LoRA healing | 85,89 M | No disponible | 80,28 (declarado) | MIT | Documentada en el README; no hay checkpoint empaquetado |

El compromiso que muestra la tabla es claro: k=256 es la única variante donde la compresión no sacrifica precisión de forma material (menos de 1 punto porcentual frente al profesor); rangos más agresivos ahorran un 17-24 % de parámetros a costa de 5-12,5 puntos de precisión incluso con LoRA healing.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación binaria de sentimiento en inglés; no sirve para generación de texto, razonamiento, código ni tareas multilingües.
- El resultado de 90,94 % no está verificado de forma independiente (`verified: false` en el model-index); conviene reproducirlo en el propio entorno antes de usarlo como argumento de calidad.
- La comparativa Pareto del README se evaluó sobre 872 muestras de validación de SST-2 y en una única GPU (RTX 3090), lo que limita la generalización de las cifras a otros dominios o conjuntos de datos.
- Existe un delta de paridad de -0,69 % frente al profesor; en tareas out-of-domain la degradación puede ser mayor que en SST-2.
- El checkpoint requiere reconstruir la topología comprimida con la librería NeuralOps antes de cargar los pesos (`load_state_dict(..., strict=False)` en el ejemplo del autor); la carga directa con `transformers` sin ese paso fallará o descartará pesos silenciosamente. La dependencia de una librería externa añade riesgo de mantenimiento.
- No se documentan sesgos conocidos ni riesgos de alucinación de forma explícita; al ser un clasificador, el riesgo de alucinación no aplica en el sentido de generación, pero sí el de predicciones erróneas por sesgo del corpus SST-2 (reseñas de películas).
- Licencia MIT, sin restricciones de uso comercial aparentes; no obstante, el modelo base `bert-base-uncased` se distribuye bajo Apache 2.0, por lo que conviene revisar la compatibilidad al redistribuir.
- El repositorio registra 35 descargas y 0 likes, con un ecosistema de usuarios muy reducido; no hay evidencia comunitaria de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-fwsvd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación `fwsvd_compressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/fwsvd_compressor.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
