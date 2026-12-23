# tahamajs/bert-comp-slicegpt-sst2

## Resumen

`tahamajs/bert-comp-slicegpt-sst2` es un checkpoint de `google-bert/bert-base-uncased` (BERT-Base, 12 capas, dimensión oculta 768, 109,48 M de parámetros) ajustado a la tarea GLUE SST-2 de análisis de sentimiento binario y posteriormente comprimido de forma física mediante el compresor `slicegpt` (`PCAActivationAwareSVDCompressor`) de la librería NeuralOps. El checkpoint corresponde al rango de truncamiento `k=64`, con 35,17 M de parámetros resultantes, lo que supone una reducción del 67,88 % y una ratio de compresión física de 3,11x. Sobre el modelo comprimido se aplicó un proceso de "healing" con LoRA de rango 8 (50 pasos, `lr=2e-4`, presupuesto de 45 segundos).

El interés de esta ficha no reside en su calidad predictiva, sino en su valor como artefacto de investigación sobre compresión de modelos: documenta de forma reproducible la metodología PCA-ASVD, el pipeline de evaluación multi-rango (`k=256, 128, 64, 32`) y el impacto real de la compresión agresiva en la precisión. Los resultados son contundentes: el modelo profesor alcanza 91,63 % de accuracy en la partición de validación de SST-2, mientras que el checkpoint comprimido se queda en 50,92 % (49,08 % en zero-shot), una caída de 40,71 puntos que lo sitúa en el nivel de un clasificador binario aleatorio. Es, por tanto, una pieza útil para estudiar los límites de las técnicas de compresión post-entrenamiento, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768), con capas lineales sustituidas por factorizaciones de bajo rango (PCA-ASVD) |
| Parametros totales | 35.170.562 (modelo comprimido, `k=64`); el modelo base `bert-base-uncased` tiene 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-Base admite 512 tokens, pero la ficha no lo declara) |
| Tipos de cuantizacion | No disponible (la compresión es de bajo rango, no de cuantización numérica; el tag `quantization` se refiere a la familia del compresor en NeuralOps) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch serializado) |

## Arquitectura y entrenamiento

El punto de partida es `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimensión 768, preentrenado con objetivos de modelado de lenguaje enmascarado y predicción de siguiente oración, y ajustado posteriormente a SST-2 con una cabeza de clasificación de dos etiquetas (negativo/positivo). Sobre ese modelo se aplica el compresor `slicegpt`, cuya implementación es `PCAActivationAwareSVDCompressor` (PCA-ASVD). Para cada capa lineal objetivo, el algoritmo recoge en línea la matriz de covarianza de las activaciones de entrada `C = E[X^T X]`, calcula una rotación ortogonal `Q` mediante descomposición espectral de `C`, rota los pesos (`W_pca = W @ Q`), trunca a las `keep` coordenadas principales y almacena la factorización de rango `keep` como `U = W_pca[:, :keep]` y `V = Q[:, :keep]^T`.

El proceso de evaluación se realizó físicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) con la partición de validación de SST-2 (872 muestras). La política de NeuralOps aplica un "healing" con LoRA de rango 8 cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. Para `k=64` el resultado zero-shot fue 49,08 % y tras el healing LoRA subió a 50,92 %. Los rangos `k=256`, `k=128` y `k=32` aparecen marcados como `FAIL_CRASH` en la tabla del autor, sin más detalle sobre la causa.

## Capacidades

- Clasificación de sentimiento binario en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto corto, en el dominio de reseñas de GLUE SST-2.
- Tokenización basada en el vocabulario `bert-base-uncased` (vocab.txt, tokenizer.json, tokenizer_config.json incluidos en el repositorio).
- Inferencia estándar con `BertForSequenceClassification` tras reconstruir la topología comprimida con `compress_model` de NeuralOps y cargar el state dict.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito: es un encoder de clasificación.
- Capacidad multilingüe: no disponible (solo inglés).
- La precisión medida (50,92 %) está en el entorno del azar para una tarea binaria, por lo que la capacidad discriminativa efectiva es prácticamente nula.

## Casos de uso

- Investigación sobre compresión post-entrenamiento: el checkpoint sirve como caso de estudio reproducible para medir cuánta precisión se pierde al truncar capas lineales de BERT con PCA-ASVD a rango 64, comparando directamente contra el profesor de 91,63 %.
- Validación de pipelines de compresión en NeuralOps: permite verificar que la reconstrucción del grafo comprimido (`compress_model` + `load_state_dict`) funciona de extremo a extremo y que los artefactos (`config.json`, `compression_summary.json`) son coherentes con el state dict.
- Benchmark de infraestructura de inferencia: con 35,17 M de parámetros y 67,2 MB de pesos, es un candidato ligero para medir latencia y throughput en CPU, GPUs de gama baja o entornos embebidos, aunque sus predicciones no sean utilizables.
- Docencia y divulgación: ilustra de forma cuantitativa por qué una ratio de compresión de 3,11x puede destruir la utilidad de un modelo de clasificación, y por qué el healing con LoRA de presupuesto corto (45 s, 50 pasos) no recupera la pérdida.
- Pruebas de integración de la API `load_surgeried_model` de NeuralOps Hub: el repositorio incluye un ejemplo de carga en una línea, útil para testear el flujo de descarga y montaje de modelos comprimidos.
- Análisis de sensibilidad al rango: la telemetría multi-rango (`k=256, 128, 64, 32`) permite estudiar empíricamente el punto de colapso de la factorización, aunque los rangos superiores e inferiores fallen en este caso concreto.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| `bert-comp-slicegpt-sst2` (k=64, healed) | GLUE SST-2 | validation | Accuracy | 50,92 % |
| `bert-comp-slicegpt-sst2` (k=64, zero-shot) | GLUE SST-2 | validation | Accuracy | 49,08 % |
| Profesor `bert-base-uncased` fine-tuned SST-2 | GLUE SST-2 | validation | Accuracy | 91,63 % |

Tabla de evaluación multi-rango publicada por el autor:

| Rank (k) | Ratio fisica | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | — | — | FAIL_CRASH | — | — |
| 128 | — | — | FAIL_CRASH | — | — |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 32 | — | — | FAIL_CRASH | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,2 MB (repositorio de 0,1 GB), por lo que la inferencia en fp32 ocupa del orden de 140 MB de pesos más activaciones; cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobredimensionada; el modelo se evaluó en una RTX 3090 (24 GB) únicamente por comodidad del pipeline de compresión, no por requisitos de memoria.
- Cabe en GPU consumer: sí, en prácticamente todas, y también en CPU.
- Opciones de despliegue: no se documentan exportaciones a GGUF, ONNX o TensorRT. El flujo oficial es PyTorch con `transformers` más la librería `neuralops` para reconstruir la topología comprimida antes de cargar el state dict. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-slicegpt-sst2` | 35,17 M (comprimido) | No disponible | 50,92 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor fine-tuned SST-2) | 109,48 M | 512 tokens (modelo base) | 91,63 % (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparación relevante es contra el propio profesor: el checkpoint comprimido reduce parámetros un 67,9 % pero pierde 40,71 puntos de accuracy, un intercambio que ningún caso de uso de clasificación real puede aceptar. Frente a alternativas destiladas como DistilBERT (66,96 M de parámetros, sin pérdida catastrófica documentada), la propuesta de este repositorio no es competitiva en calidad.

## Limitaciones y advertencias

- Precisión prácticamente aleatoria: 50,92 % en una tarea binaria equivale a adivinar. El modelo no es apto para uso en producción ni para clasificación real de sentimiento.
- El healing con LoRA de rango 8 y 50 pasos solo recupera 1,84 puntos (de 49,08 % a 50,92 %), muy lejos del profesor; el presupuesto de 45 segundos es claramente insuficiente para este nivel de truncamiento.
- Los rangos `k=256`, `k=128` y `k=32` fallan con `FAIL_CRASH` según la tabla del autor, sin causa documentada; esto sugiere inestabilidad del pipeline de compresión en este modelo y dificulta la reproducibilidad.
- La métrica declarada en el `model-index` está marcada como `verified: false`; no hay verificación independiente.
- Solo inglés; no hay soporte multilingüe.
- La licencia MIT del repositorio es permisiva, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0, por lo que conviene revisar la compatibilidad y las obligaciones de atribución en uso comercial.
- El tag `quantization` puede inducir a error: la técnica aplicada es factorización de bajo rango con rotación PCA, no cuantización numérica de pesos.
- Requiere la librería `neuralops` para reconstruir la arquitectura comprimida antes de cargar los pesos; no es un checkpoint cargable directamente con `transformers` sin ese paso.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque hereda los sesgos del corpus de preentrenamiento de BERT-Base.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-slicegpt-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/slicegpt.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/glue
