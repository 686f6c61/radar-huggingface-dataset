# tahamajs/bert-comp-slim-compressor-sst2

## Resumen

`bert-comp-slim-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) y ajustado sobre GLUE SST-2. Lo publica el autor tahamajs como parte del proyecto NeuralOps, una librería de compresión de modelos, y su rasgo distintivo es que los pesos han pasado por el motor `slim_compressor` (SLiMCompressor: compresión de matrices de bajo rango integrada con cuantización, dispersión 2:4 y corrección de residuo por SVD) con rango Pareto seleccionado k=256.

El resultado es un caso de estudio más que un modelo de producción: el rango k=256 no produce reducción física de parámetros (ratio de compresión 1,00x, 0,0 % ahorrado) y la precisión en la validación de SST-2 cae al 67,55 % frente al 91,63 % del modelo profesor, una pérdida de 24,08 puntos. El autor documenta además los rangos k=128, k=64 y k=32, con precisiones aún menores (58,37 %, 51,95 % y 55,05 %), lo que convierte al repositorio en una referencia útil para estudiar el compromiso entre rango de compresión y degradación de rendimiento, no como un clasificador listo para desplegar.

Es relevante ahora porque ejemplifica una tendencia creciente: publicar checkpoints comprimidos acompañados de telemetría reproducible (`compression_summary.json`) y de un pipeline de reconstrucción explícito, en lugar de pesos listos para usar con `from_pretrained`. La licencia es MIT y el repositorio ocupa 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | Cuantizacion integrada en el motor SLiMCompressor; no se detallan esquemas (INT8/INT4) en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); sin GGUF ni safetensors publicados |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un encoder transformer de 12 capas con atención bidireccional completa, dimensión oculta 768 y 109.483.778 parámetros. Sobre esa base se aplica el motor `SLiMCompressor` (Structured Low-Rank Integrated Matrix Compression), registrado en `COMPRESSOR_REGISTRY` como `slim` y `slim_compressor`, que combina cuantización, dispersión estructurada 2:4 y corrección de residuo mediante SVD. El checkpoint serializado corresponde al rango k=256, con `LoRA Recovery Applied: False`, es decir, sin adaptadores LoRA de recuperación aplicados en el artefacto final.

El ajuste de la tarea se realizó sobre GLUE SST-2 (clasificación binaria de sentimiento, 2 etiquetas). Según la model card, el pipeline de evaluación aplica curación con LoRA de rango r=8 (50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x; en este checkpoint dicha curación no se aplicó, ya que el ratio físico es 1,00x. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de tipo reseña.
- Inferencia de texto corto a medio mediante tokenizador `bert-base-uncased` (vocabulario estándar WordPiece).
- Integración con la API universal de NeuralOps (`load_surgeried_model`) y con el pipeline de `compress_model` para reconstruir la topología comprimida.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al inglés; el vocabulario uncased no cubre otros idiomas de forma fiable.
- Telemetría de compresión embebida en `compression_summary.json` para auditar el compromiso rango/precisión.

## Casos de uso

- Investigación sobre compresión de modelos: el repositorio permite reproducir la curva de Pareto (k=256, 128, 64, 32) y medir la degradación de precisión frente al profesor de 91,63 %, útil para validar metodologías de low-rank más dispersión 2:4 y corrección SVD.
- Docencia y divulgación técnica: sirve como ejemplo ejecutable de un pipeline de compresión con reconstrucción explícita (`compress_model` + `load_state_dict`), mostrando por qué un ratio de compresión de 1,00x no aporta ahorro real.
- Clasificación de sentimiento en prototipos de bajo coste: con 67,55 % de precisión en SST-2, solo es aceptable en escenarios exploratorios o como línea base interna, no en producción orientada al usuario.
- Filtrado aproximado de reseñas en pipelines de datos: para descartar casos claramente positivos o negativos en un corpus grande, donde el coste de un falso positivo es bajo y se prioriza el throughput.
- Benchmark de infraestructura: al ser un BERT-base de 109 M de parámetros, sirve para medir latencia y throughput de motores de inferencia en GPU consumer (el autor reporta evaluación en una RTX 3090 de 24 GB).
- Auditoría de artefactos de compresión: `compression_summary.json` y `config.json` (con `compression_method` y `compression_rank`) permiten verificar que un checkpoint publicado cumple las promesas de reducción de parámetros antes de adoptarlo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en NVIDIA GeForce RTX 3090 (24 GB):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision curada | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 67,55 % | 67,55 % | -24,08 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 58,37 % | 58,37 % | -33,26 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 51,95 % | 51,95 % | -39,68 % |
| 32 | 1,00x | 109.483.778 (-0,0 %) | 55,05 % | 55,05 % | -36,58 % |

La métrica oficial del `model-index` es accuracy = 67,55 en GLUE SST-2 validation. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 para los pesos (109 M de parámetros) más overhead de activaciones; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPU consumer de gama media y baja (RTX 3060, RTX 4060, GTX 1660).
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers` (`BertForSequenceClassification`) más la librería `neuralops` para reconstruir la topología comprimida; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` sin GGUF limita el despliegue en runtimes ligeros.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo menciona un presupuesto de 45 s para la curación LoRA, no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-slim-compressor-sst2` (k=256) | 109.483.778 | no disponible (base: 512) | 67,55 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor referenciado) | 109.483.778 | 512 | 91,63 % (baseline del autor) | Apache 2.0 | Hugging Face, `transformers` |
| `textattack/bert-base-uncased-SST-2` | ~109 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` |

La comparativa relevante es directa: el checkpoint comprimido pierde 24,08 puntos de precisión frente a su propio profesor sin obtener ninguna reducción de parámetros (1,00x), por lo que en términos de eficiencia y calidad no compite con el modelo base ni con los checkpoints estándar de SST-2 de la comunidad.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 67,55 % frente a 91,63 % en SST-2, lo que lo sitúa cerca de un clasificador trivial en una tarea binaria.
- Sin ahorro real de parámetros: el ratio de compresión es 1,00x (0,0 % de reducción) en todos los rangos evaluados, por lo que el beneficio de despliegue es nulo.
- Riesgo de alucinación no aplicable a clasificación, pero sí de etiquetado erróneo sistemático en reseñas con matices, ironía o sentimiento mixto.
- Idioma: solo inglés; el tokenizador `uncased` degrada el rendimiento en otros idiomas.
- Longitud de contexto: no documentada en la ficha; hereda el límite de 512 tokens de BERT-base, insuficiente para documentos largos.
- Dependencia de la librería `neuralops` para reconstruir la topología antes de cargar los pesos; no es un checkpoint cargable directamente con `AutoModel.from_pretrained`.
- Licencia MIT permisiva para uso comercial, pero el estado degradado del modelo desaconseja su uso en producción.
- Métricas declaradas por el autor y marcadas como `verified: false`; no hay validación independiente.
- BERT-base uncased presenta sesgos de género, raza y edad documentados en la literatura; no se han auditado en este checkpoint.
- El repositorio tiene 42 descargas y 0 likes, sin evidencia de adopción comunitaria ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-slim-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/slim_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
