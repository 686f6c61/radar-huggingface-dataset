# tahamajs/bert-comp-svd-llm-compressor-sst2

## Resumen

`tahamajs/bert-comp-svd-llm-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, generado con el motor `SVDLLMCompressor` (familia `low_rank`) de la librería NeuralOps. La compresión aplica descomposición SVD con blanqueamiento de activaciones mediante Cholesky (técnica SVD-LLM, ICLR 2025) y posterior recuperación con LoRA, reduciendo el modelo de 109,5 M a 32,6 M de parámetros (ratio físico de 3,36x, -70,2 %). El checkpoint publicado corresponde al rango `k=32`, seleccionado como punto Pareto dentro de una evaluación multi-rango (k=256, 128, 64, 32).

El modelo es relevante como referencia práctica de compresión agresiva de transformers pequeños: ilustra el compromiso entre reducción de parámetros y degradación de accuracy, y documenta explícitamente el efecto de la recuperación LoRA sobre un modelo severamente comprimido. No obstante, el resultado final (68,81 % de accuracy en SST-2 frente al 91,63 % del modelo profesor) evidencia una pérdida sustancial de calidad, muy por debajo de lo que se esperaría de un BERT-base íntegro.

Se trata de un artefacto de investigación y demostración de la herramienta NeuralOps, no de un clasificador listo para producción. La licencia es MIT y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta 768), con topología comprimida por SVD de bajo rango |
| Parametros totales | 32.585.474 (comprimido); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` sin cuantización declarada) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); requiere reconstrucción de la topología NeuralOps antes de cargar el state dict |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, adaptado a clasificación binaria de secuencias (`BertForSequenceClassification`, `num_labels=2`). Sobre ese modelo se aplica `SVDLLMCompressor`, que descompone las matrices de pesos mediante SVD con blanqueamiento de activaciones por Cholesky (SVD-LLM), imponiendo un rango fijo `k=32` en las capas comprimidas. El resultado es una topología física distinta de la original, con 32,6 M de parámetros.

El proceso de recuperación ("healing") usa LoRA con rango `r=8`, 50 pasos y tasa de aprendizaje `2e-4`, con un presupuesto de 45 segundos por configuración, ejecutado en una NVIDIA RTX 3090 (24 GB). La evaluación se realizó sobre el split de validación de GLUE SST-2 (872 muestras). Cabe señalar una anomalía en los datos publicados: en `k=32` el accuracy tras LoRA (68,81 %) es superior al zero-shot (50,00 %), mientras que en los rangos mayores la recuperación LoRA empeora el resultado (por ejemplo, k=256 pasa de 59,52 % a 53,56 %), lo que sugiere un comportamiento inestable del procedimiento de healing entre configuraciones.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, orientada específicamente a la tarea SST-2.
- Inferencia de forward pass estándar mediante `transformers` tras reconstruir la topología comprimida.
- Carga simplificada mediante la API `load_surgeried_model` de NeuralOps Hub.
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni tool calling: es un clasificador, no un modelo generativo.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Multilingüismo limitado al inglés (vocabulario `bert-base-uncased`).

## Casos de uso

- Evaluación comparativa de técnicas de compresión: sirve como punto de referencia reproducible para medir el impacto de SVD-LLM con distintos rangos sobre una tarea de clasificación estándar.
- Docencia e investigación en model compression: permite ilustrar en un caso real el compromiso entre ratio de compresión (3,36x) y degradación de accuracy (-22,82 puntos frente al profesor).
- Pruebas de integración de la librería NeuralOps: útil para validar pipelines de `compress_model`, serialización de topologías comprimidas y carga de checkpoints "surgeridos".
- Clasificación de sentimiento de baja criticidad en entornos con restricciones severas de memoria: con 32,6 M de parámetros el modelo ocupa una fracción del espacio del BERT original, aunque su precisión (68,81 %) limita su uso a escenarios tolerantes a error.
- Benchmark de infraestructura de inferencia: modelo pequeño y determinista útil para medir latencia y throughput de frameworks (PyTorch, ONNX) sin la variabilidad de un modelo generativo.
- Filtrado aproximado de grandes volúmenes de reseñas en inglés donde el coste computacional prime sobre la exactitud, aceptando la tasa de error documentada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo / configuración | Ratio físico | Params comprimidos | SST-2 zero-shot | SST-2 tras LoRA | Delta vs profesor |
|---|---:|---:|---:|---:|---:|
| Profesor (bert-base-uncased) | 1,00x | 109.483.778 | 91,63 % | — | — |
| k=256 | 1,56x | 70.260.482 | 59,52 % | 53,56 % | -38,07 % |
| k=128 | 2,25x | 48.731.906 | 52,41 % | 50,92 % | -40,71 % |
| k=64 | 2,88x | 37.967.618 | 51,38 % | 50,92 % | -40,71 % |
| k=32 (publicado) | 3,36x | 32.585.474 | 50,00 % | 68,81 % | -22,82 % |

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras) en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 32,6 M de parámetros del checkpoint comprimido (más overhead de activaciones y tokenizer); holgadamente por debajo de 2 GB en la práctica.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor usó una RTX 3090 únicamente para el proceso de compresión y healing, no por requisito de inferencia.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch + `transformers` con reconstrucción previa vía NeuralOps; exportación a ONNX posible tras la reconstrucción (no documentada por el autor); no se declara soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| bert-comp-svd-llm-compressor-sst2 (k=32) | 32,6 M | 512 | 68,81 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 | 91,63 % (declarado) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos BERT-base afinados en SST-2 de la comunidad | ~109 M | 512 | típicamente >90 % | variable | Hugging Face |

La comparación con DistilBERT resulta especialmente pertinente: con 66 M de parámetros (frente a los 32,6 M del checkpoint comprimido) ofrece un punto intermedio de compresión sin la degradación observada aquí. No se dispone de datos de benchmarks de las alternativas en la información proporcionada más allá del profesor.

## Limitaciones y advertencias

- Degradación severa de accuracy: 68,81 % frente al 91,63 % del profesor, una pérdida de 22,82 puntos que invalida su uso en aplicaciones donde la precisión sea requisito.
- Inestabilidad del procedimiento de healing: en k=256, 128 y 64 la recuperación LoRA empeora el resultado respecto al zero-shot, lo que cuestiona la robustez del pipeline documentado.
- Sesgos: hereda los sesgos de `bert-base-uncased` y de los datos de GLUE SST-2 (reseñas de películas en inglés, dominio muy acotado); no se documenta ninguna mitigación.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de clasificaciones erróneas sistemáticas fuera del dominio SST-2.
- Limitación de idioma: solo inglés; el tokenizador uncased no está adaptado a otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base (Apache 2.0) y la calidad del resultado desaconsejan producción.
- Requiere la librería NeuralOps y una reconstrucción explícita de la topología antes de cargar los pesos; no es un checkpoint cargable directamente con `from_pretrained` estándar.
- Los resultados del model-index están marcados como no verificados (`verified: false`) y proceden exclusivamente del autor.
- El repositorio tiene un tamaño de 0,1 GB y muy poca tracción (93 descargas, 0 likes), sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-svd-llm-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/svd_llm_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
