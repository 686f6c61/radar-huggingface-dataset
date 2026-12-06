# tahamajs/bert-comp-erc-svd-sst2

## Resumen

`bert-comp-erc-svd-sst2` es un checkpoint comprimido y "curado" con LoRA de `google-bert/bert-base-uncased`, afinado para clasificación de sentimiento en GLUE SST-2 y comprimido mediante el motor `erc_svd` (`ERCCompressor`) de la librería NeuralOps. El autor es tahamajs y el modelo se publica bajo licencia MIT. El interés no radica en su calidad predictiva, sino en que sirve como artefacto de referencia del zoo de compresión NeuralOps: demuestra una reducción física de parámetros del 58,17 % (ratio 2,391x) sobre BERT-base.

La arquitectura subyacente es un transformer encoder BERT-base (12 capas, dimensión oculta 768, 109.483.778 parámetros) con una cabeza de clasificación binaria de 2 etiquetas. La compresión ERC-SVD (Error-Controlled SVD con truncamiento acotado del error de Frobenius) reduce el checkpoint a 45.792.002 parámetros en el rango de exhibición k=128, y se aplica un "healing" LoRA de r=8 para intentar recuperar precisión.

El dato crítico es que el modelo comprimido obtiene un 50,92 % de accuracy en la validación de SST-2, frente al 91,63 % del profesor original. Es decir, el modelo no es apto para uso en producción como clasificador de sentimiento: su valor es como evidencia empírica de que la compresión agresiva sin un esquema de recuperación adecuado degrada severamente la tarea downstream. Cabe señalar que la model card reporta que el healing LoRA incluso empeora el resultado zero-shot (53,67 % → 50,92 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768) con cabeza de clasificación de 2 etiquetas |
| Parametros totales | 45.792.002 (checkpoint comprimido en k=128); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets del tokenizador `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones ocultas, afinado sobre GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint se aplica el compresor `ERCCompressor` (registro `erc_svd`) de NeuralOps, que realiza una SVD con control de error de truncamiento de Frobenius acotado, eligiendo el rango k de forma que el error de reconstrucción se mantenga bajo un umbral. El rango de exhibición empaquetado es k=128, con un ratio de compresión físico de 2,391x y una reducción del 58,17 % de parámetros.

Cuando la compresión zero-shot degrada la accuracy en más de 2,0 puntos y el ratio supera 1,10x, el pipeline aplica un "healing" LoRA dirigido (r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos). La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se detalla en la información disponible la composición del dataset de afinado ni si hubo RLHF/DPO (no aplicable en un encoder de clasificación). La innovación técnica destacable es el propio esquema ERC-SVD con truncamiento acotado y el healing LoRA selectivo, más que el modelo en sí.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, con dos logits de salida.
- Inferencia estándar de encoder BERT: representaciones contextuales de tokens y de secuencia (CLS).
- No soporta generación de texto, razonamiento multi-paso ni matemáticas: es un modelo discriminativo, no generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (vocabulario `bert-base-uncased`).
- No dispone de modo thinking, visión ni audio.
- El modelo se carga mediante la API de NeuralOps (`load_surgeried_model`) o reconstruyendo la topología comprimida con `compress_model` y cargando el state dict con `strict=False`.

## Casos de uso

- Referencia de compresión en investigación: usar el checkpoint como línea base reproducible para comparar esquemas de compresión (SVD, cuantización, pruning) sobre BERT-base en SST-2, aprovechando que la model card publica telemetría multi-rango (k=256, 128, 64, 32).
- Validación de pipelines NeuralOps: probar la carga vía `load_surgeried_model` y la reconstrucción con `compress_model` para verificar que el tooling de compresión funciona de extremo a extremo antes de aplicarlo a modelos mayores.
- Estudio de "healing" LoRA: analizar por qué el adaptador LoRA r=8 empeora la accuracy zero-shot (53,67 % → 50,92 %) y experimentar con hiperparámetros de recuperación.
- Docencia sobre compromiso precisión/compresión: ilustrar con cifras concretas (91,63 % profesor vs. 50,92 % comprimido) el coste real de la compresión agresiva en tareas downstream.
- Pruebas de integración de infraestructura: al ocupar 0,1 GB y 45,8 M de parámetros, sirve como modelo ligero para validar despliegues de clasificación en entornos de CI antes de escalar a checkpoints mayores.
- No recomendado para clasificación de sentimiento en producción: la accuracy del 50,92 % equivale prácticamente a azar en una tarea binaria, por lo que cualquier uso real requeriría el profesor original o un checkpoint comprimido con mucha menor pérdida.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en GLUE SST-2, split de validación (872 muestras), evaluados en RTX 3090:

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy con healing | Paridad vs. profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 57,00 % | 50,92 % (LoRA) | -40,71 % |
| 128 (empaquetado) | 2,39x | 45.792.002 (-58,2 %) | 53,67 % | 50,92 % (LoRA) | -40,71 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 50,92 % | 49,08 % (LoRA) | -42,55 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 52,06 % | 49,08 % (LoRA) | -42,55 % |

El model-index declara 50,92 % de accuracy en GLUE SST-2 validation para el checkpoint empaquetado (k=128). El profesor original obtiene 91,63 %. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 45,8 M de parámetros en fp32 el checkpoint ocupa aproximadamente 183 MB, y en fp16 unos 92 MB. El repo completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la vía documentada es NeuralOps (`load_surgeried_model`) o `transformers` con reconstrucción de topología vía `compress_model`; no se documenta soporte directo para vLLM, llama.cpp, Ollama o TGI, ya que el checkpoint requiere la topología comprimida de NeuralOps para cargarse correctamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-erc-svd-sst2` (k=128) | 45,8 M (comprimido) | no disponible | 50,92 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, transformers estándar |
| BERT-base afinado estándar en SST-2 | ~109,5 M | 512 tokens | ~92-93 % (referencia habitual de la literatura, no verificada aquí) | Apache 2.0 | Hugging Face |

La comparación relevante es contra el profesor: el checkpoint comprimido pierde más de 40 puntos de accuracy a cambio de un ratio de 2,39x, lo que lo sitúa muy por debajo de alternativas de compresión más conservadoras (destilación, cuantización int8) que en BERT-base suelen preservar la mayor parte del rendimiento.

## Limitaciones y advertencias

- Rendimiento muy degradado: 50,92 % de accuracy en una tarea binaria equivale prácticamente a clasificación aleatoria; no es apto para producción.
- El healing LoRA empeora el resultado respecto al zero-shot (53,67 % → 50,92 %), lo que sugiere un problema en el esquema de recuperación o en el presupuesto de entrenamiento (50 pasos).
- Sesgos conocidos: hereda los sesgos del corpus de preentrenamiento de `bert-base-uncased` (texto web en inglés) y del dataset SST-2, que está dominado por reseñas de películas.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas sistemáticas dado el bajo rendimiento.
- Limitaciones de idioma: solo inglés; el tokenizador `bert-base-uncased` no maneja bien otros idiomas.
- Limitación de contexto: no se documenta la longitud efectiva; el modelo base admite 512 tokens, pero el checkpoint comprimido no especifica su comportamiento más allá de la evaluación en SST-2.
- Restricciones de licencia: MIT permite uso comercial, pero el estado degradado del modelo hace inviable ese uso en la práctica.
- Caveat de producción: la carga requiere reconstruir la topología comprimida con NeuralOps y cargar el state dict con `strict=False`; no es un checkpoint estándar de `transformers` y puede fallar silenciosamente si la topología no coincide.
- El checkpoint usa `pytorch_model.bin` (pickle), lo que implica riesgos de seguridad habituales al cargar pesos de terceros; se recomienda `torch.load` con `weights_only` cuando sea posible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-erc-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor ERC-SVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/erc_svd.py
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
