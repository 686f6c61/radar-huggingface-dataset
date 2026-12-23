# tahamajs/bert-comp-erc-svd-sst2

## Resumen

`tahamajs/bert-comp-erc-svd-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y comprimido mediante el motor `erc_svd` (`ERCCompressor`) de la librería NeuralOps. Se trata de un ejercicio de investigación sobre compresión de modelos: el autor aplica una SVD con truncamiento de error frobenius acotado a rango `k=128` y posteriormente un "LoRA healing" (adaptadores de rango 8) para intentar recuperar la precisión perdida.

El modelo resultante tiene 45.792.002 parámetros frente a los 109.483.778 del BERT-base original, lo que supone una reducción del 58,17 % y una ratio de compresión física de 2,391x. El artefacto empaquetado ocupa unos 0,1 GB en el repositorio de Hugging Face.

Su relevancia es metodológica más que práctica: documenta una evaluación multi-rango (k=256, 128, 64 y 32) sobre la partición de validación de SST-2 (872 muestras) y publica telemetría de compresión. El resultado es una caída severa de precisión: 50,92 % de accuracy frente al 91,63 % del modelo profesor, es decir, un delta de -40,71 puntos, lo que lo sitúa cerca del azar en una tarea binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta D=768) comprimido con ERC-SVD |
| Parametros totales | 45.792.002 (checkpoint comprimido, k=128); profesor original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el repositorio incluye factores de bajo rango y adaptadores LoRA horneados en `pytorch_model.bin` |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), más `config.json`, `compression_summary.json` y activos de tokenizador (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con D=768 que se ha afinado en la tarea de clasificación de sentimiento binaria de GLUE SST-2. Sobre ese checkpoint se aplica el compresor `erc_svd` (registrado como `erc` y `erc_svd`), que implementa una SVD con truncamiento de error frobenius acotado, reduciendo las matrices de pesos a rango `k=128`.

El procedimiento de evaluación descrito por el autor aplica un "LoRA healing" de rango 8 (50 pasos, `lr=2e-4`, presupuesto de 45 segundos) cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. En el rango k=128 la precisión zero-shot es 53,67 % y tras el healing queda en 50,92 %. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2 ni si hubo RLHF o DPO (en una tarea de clasificación de sentimiento no sería esperable).

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre textos en inglés, con salida de logits de dos clases (0=Negative, 1=Positive).
- Inferencia mediante `BertForSequenceClassification` de Transformers tras reconstruir la topología comprimida con `compress_model` de NeuralOps.
- Carga de un solo paso mediante la API `load_surgeried_model` del hub de NeuralOps.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación de sentimiento en inglés para prototipos de bajo coste: el modelo puede desplegarse en CPU o GPU modesta para etiquetar reseñas o tuits en dos clases, aunque la precisión de 50,92 % lo hace apto solo para experimentación.
- Validación de pipelines de compresión: sirve como referencia reproducible para comparar la calidad de distintos métodos de compresión de BERT (ERC-SVD frente a cuantización o poda) sobre la misma tarea y partición.
- Investigación en "LoRA healing": el checkpoint permite estudiar si adaptadores de bajo rango pueden recuperar precisión tras una compresión agresiva, comparando las cifras publicadas de k=256, 128, 64 y 32.
- Benchmark de infraestructura de inferencia: con 45,8 M de parámetros y un binario de ~0,1 GB, es útil para medir latencia y throughput en entornos de despliegue (vLLM, TGI, ONNX Runtime) sin consumir recursos significativos.
- Docencia y divulgación sobre SVD truncada: el repositorio incluye `compression_summary.json` con telemetría completa, lo que facilita explicar el compromiso entre ratio de compresión y precisión.
- Filtrado previo de datos en pipelines de anotación: como clasificador rápido y barato, puede usarse para pre-etiquetar grandes volúmenes de texto antes de una revisión humana, siempre que se acepte su baja precisión.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| bert-comp-erc-svd-sst2 (k=128, LoRA) | GLUE SST-2 (validation) | Accuracy | 50,92 % |
| Profesor `bert-base-uncased` (referencia del autor) | GLUE SST-2 | Accuracy | 91,63 % |

Evaluación multi-rango publicada en la model card (RTX 3090, 872 muestras de validación):

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy tras LoRA | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 57,00 % | 50,92 % | -40,71 % |
| 128 (checkpoint publicado) | 2,39x | 45.792.002 (-58,2 %) | 53,67 % | 50,92 % | -40,71 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 50,92 % | 49,08 % | -42,55 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 52,06 % | 49,08 % | -42,55 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 45,8 M de parámetros (aproximadamente 183 MB de pesos), más el overhead de activaciones para secuencias de hasta 512 tokens; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; el autor evaluó la compresión en una NVIDIA GeForce RTX 3090 (24 GB), pero no es necesaria para inferencia.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4090 o incluso en CPU.
- Opciones de despliegue: la carga requiere la librería NeuralOps (`compress_model` o `load_surgeried_model`) junto con Transformers; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de healing se describe con un presupuesto de 45 segundos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-erc-svd-sst2 (k=128) | 45,8 M | no disponible (base: 512) | 50,92 % | MIT | Hugging Face, requiere NeuralOps |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 | 91,63 % (según el autor) | Apache 2.0 | Hugging Face, Transformers |
| DistilBERT-base-uncased | 66 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face, Transformers |
| RoBERTa-base | 125 M | 512 | no disponible en la información | MIT | Hugging Face, Transformers |

La comparación directa con el profesor muestra que la compresión a k=128 sacrifica 40,71 puntos de accuracy, un resultado muy por debajo de lo que cabría esperar de un modelo de tamaño similar (DistilBERT, con 66 M de parámetros, mantiene precisiones competitivas en SST-2). El checkpoint es, por tanto, una demostración de la metodología de compresión más que una alternativa práctica al profesor.

## Limitaciones y advertencias

- Precisión muy baja: 50,92 % en una tarea binaria equivale prácticamente a clasificación aleatoria; no debe usarse en producción para decisiones reales de sentimiento.
- El "LoRA healing" empeora el resultado en el rango k=128 (de 53,67 % zero-shot a 50,92 % tras healing), lo que sugiere un procedimiento de recuperación mal calibrado o insuficiente.
- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y de GLUE SST-2 (reseñas de películas en inglés); no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica como generador, pero la clasificación errónea es sistemática dado el nivel de precisión.
- Limitaciones de idioma: solo inglés; no hay evidencia de comportamiento en castellano.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0 y el uso debe respetar ambas licencias.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida con `compress_model` antes de cargar el state dict con `strict=False`, lo que complica la integración en pipelines estándar de Transformers.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El tamaño del repositorio (0,1 GB) y el número de descargas (43) indican un uso muy limitado; no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-erc-svd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación ERC-SVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/erc_svd.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
