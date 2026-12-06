# tahamajs/bert-comp-dynamic-rank-sst2

## Resumen

bert-comp-dynamic-rank-sst2 es un checkpoint comprimido y posteriormente "curado" con LoRA del modelo google-bert/bert-base-uncased, afinado para clasificación de sentimiento en GLUE SST-2. Lo publica el autor tahamajs dentro de su proyecto NeuralOps, una librería de compresión de modelos que aplica técnicas de descomposición SVD con rango dinámico (dynamic_entropy_svd_factory) para reducir el número de parámetros de un transformer manteniendo, en la medida de lo posible, su comportamiento en la tarea downstream.

El modelo parte de BERT-base (109.483.778 parámetros, 12 capas, dimensión oculta 768) y lo reduce físicamente a 45.782.786 parámetros en el rango de showcase k=128, lo que supone una compresión de 2,391x y una reducción del 58,18%. Tras la compresión, el autor aplica un proceso de "healing" con adaptadores LoRA de rango 8 para recuperar parte de la precisión perdida. El resultado final alcanza un 73,62% de accuracy en la partición de validación de SST-2, frente al 91,63% del modelo profesor original.

Es relevante ahora porque ilustra una línea de trabajo práctica: comprimir modelos ya entrenados en lugar de reentrenar desde cero, y hacerlo con telemetría de compromiso entre ratio de compresión y precisión (curva Pareto) sobre varios rangos. El repositorio incluye el checkpoint serializado, la configuración con metadatos de compresión y un resumen de telemetría de todos los rangos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), comprimido mediante SVD de rango dinámico |
| Parametros totales | 45.782.786 (checkpoint comprimido, k=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en pytorch_model.bin; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado), config.json, compression_summary.json, assets de tokenizer bert-base-uncased |
| Modelo base | google-bert/bert-base-uncased (109.483.778 parámetros) |
| Tarea | Clasificación de texto (sentimiento, 2 etiquetas) |
| Dataset de evaluación | nyu-mll/glue, configuración sst2, split validation (872 muestras) |
| Ratio de compresión | 2,391x (-58,18% de parámetros) |
| Librería | neuralops |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder BERT-base estándar, con 12 capas y dimensión oculta 768, preentrenado por Google y afinado posteriormente en SST-2. Sobre ese modelo, NeuralOps aplica el compresor dynamic_rank (implementado como dynamic_entropy_svd_factory en neuralops/compression/svd/dynamic_rank.py), que descompone las matrices de pesos mediante SVD y selecciona un rango k por capa de forma dinámica, guiándose por la entropía de los valores singulares. El checkpoint publicado corresponde al rango k=128.

No se documentan en la información disponible los detalles del preentrenamiento original de BERT (número de tokens, composición del corpus, uso de MLM/NSP), ni los hiperparámetros del afinamiento en SST-2 previo a la compresión. Sí se detalla el proceso de recuperación: cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "healing" con LoRA de rango 8 durante 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, orientada específicamente a la tarea SST-2.
- Generación de representaciones contextuales de frases y textos cortos en inglés, reutilizables para otras tareas de clasificación si se reajustan las cabezas.
- Inferencia de bajo coste: al tener un 58,18% menos de parámetros que BERT-base, reduce requisitos de memoria y cómputo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés (el vocabulario y el preentrenamiento del modelo base son monolingües en inglés).
- No se documentan capacidades de generación de texto libre ni de código; es un modelo discriminativo de clasificación.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés como positivas o negativas; su tamaño reducido permite desplegarlo en servicios de moderación o analítica con coste de inferencia bajo, aunque con una precisión del 73,62% conviene validar el umbral en el dominio concreto.
- Monitorización de opiniones en redes sociales: al ser un BERT comprimido, se puede ejecutar en lotes grandes sobre streams de texto en inglés; la ventana de contexto heredada de BERT-base limita el análisis a fragmentos cortos, lo que encaja con tuits y comentarios.
- Clasificación por lotes en CPU: con 45,8 millones de parámetros y pesos en fp32, el checkpoint cabe en memoria de servidores sin GPU; útil para pipelines ETL que etiquetan grandes volúmenes de texto sin infraestructura acelerada.
- Filtrado previo en pipelines de anotación: usar el modelo como primer clasificador para descartar o priorizar muestras antes de una revisión humana, reduciendo el coste de anotación en proyectos de etiquetado de sentimiento.
- Prototipado e investigación en compresión de modelos: el repositorio incluye telemetría de varios rangos (k=256, 128, 64, 32) y el código de reconstrucción, lo que lo convierte en un caso de estudio reproducible para comparar técnicas SVD y LoRA healing.
- Evaluación comparativa de robustez: sirve como baseline comprimido frente a BERT-base completo en experimentos que midan la pérdida de precisión por compresión en tareas GLUE, con datos ya publicados de la curva Pareto.
- Enseñanza y demostraciones: el ejemplo de carga con la API load_surgeried_model y el script de reconstrucción permiten mostrar en clase o en tutoriales cómo se comprime y recupera un transformer sin reentrenar desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre GLUE SST-2, split validation (872 muestras), evaluados en RTX 3090:

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63%) |
|---|---|---|---|---|---|
| 256 | 2,39x | 45.782.786 (-58,2%) | 52,41% | 73,62% (LoRA) | -18,01% |
| 128 (checkpoint publicado) | 2,39x | 45.782.786 (-58,2%) | 52,41% | 73,62% (LoRA) | -18,01% |
| 64 | 3,08x | 35.500.034 (-67,6%) | 51,15% | 50,92% (LoRA) | -40,71% |
| 32 | 3,65x | 30.023.426 (-72,6%) | 50,11% | 61,70% (LoRA) | -29,93% |

El profesor BERT-base afinado en SST-2 alcanza un 91,63% de accuracy según el autor. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable dado que el modelo está especializado en clasificación de sentimiento.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 87,4 MB en disco; en fp32 ocupa aproximadamente 183 MB de memoria de pesos (45,78 M de parámetros x 4 bytes), más activaciones y overhead del runtime. Cabe holgadamente en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU moderna sirve; el autor evaluó en una RTX 3090 (24 GB), pero el modelo es sobredimensionado para ese hardware. Una RTX 3060, T4 o incluso una GPU integrada son suficientes para inferencia en lotes pequeños.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales, e incluso en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: la carga requiere la librería neuralops para reconstruir la topología comprimida (compress_model con method "dynamic_rank" y rank 128) antes de cargar el state dict; también existe la API load_surgeried_model del hub de NeuralOps. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos no es estándar y requiere la reconstrucción previa.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput en la información disponible; el autor solo menciona un presupuesto de 45 segundos para el proceso de healing con LoRA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-dynamic-rank-sst2 (k=128) | 45,78 M (comprimido) | no disponible | 73,62% (validation, declarado) | MIT | Hugging Face, requiere neuralops |
| google-bert/bert-base-uncased (profesor afinado) | 109,48 M | 512 tokens (típico de BERT) | 91,63% (declarado por el autor) | Apache 2.0 | Hugging Face, transformers estándar |
| DistilBERT-base-uncased | 66 M | 512 tokens | no disponible en esta información | Apache 2.0 | Hugging Face, transformers estándar |
| RoBERTa-base | 125 M | 512 tokens | no disponible en esta información | MIT | Hugging Face, transformers estándar |

La comparación directa más justa es contra el profesor BERT-base, ya que el checkpoint comprimido pierde 18,01 puntos de accuracy. Frente a DistilBERT, que también reduce parámetros (66 M) pero mediante destilación, no hay datos de accuracy en la información disponible para establecer una comparación cuantitativa; en cualquier caso, el enfoque de NeuralOps es comprimir un modelo ya entrenado, no destilar.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 73,62% frente al 91,63% del profesor, una caída de 18,01 puntos. El modelo comprimido no es un sustituto directo del original en producción sin validación adicional.
- Resultados no verificados: la accuracy declarada en el model-index tiene verified: false; no hay evaluación independiente publicada.
- Curva Pareto irregular: el rango k=64 rinde peor (50,92%) que k=32 (61,70%), lo que sugiere inestabilidad del proceso de healing LoRA y dificulta elegir un punto de compresión de forma fiable.
- Dependencia de la librería neuralops: el checkpoint no se carga con transformers estándar; requiere reconstruir la topología comprimida y cargar el state dict con strict=False, lo que añade fragilidad al despliegue.
- Idiomas: solo inglés; el vocabulario y el preentrenamiento del modelo base son monolingües.
- Dominio restringido: afinado exclusivamente en SST-2 (reseñas de cine); el rendimiento en otros dominios de sentimiento (productos, finanzas, redes sociales) no está documentado.
- Riesgo de alucinación: limitado en un clasificador binario, pero puede producir etiquetas erróneas con alta confianza en textos fuera de distribución.
- Sesgos: no se documenta ningún análisis de sesgos; al heredar de BERT-base, es probable que arrastre sesgos de género, raza y origen presentes en el corpus de preentrenamiento, aunque no hay mediciones publicadas.
- Licencia MIT: permite uso comercial, pero conviene revisar también las condiciones del modelo base (BERT-base es Apache 2.0) y del dataset GLUE/SST-2.
- Fecha del repositorio: creado en noviembre de 2026 según los metadatos, lo que conviene contrastar con la fecha real de publicación antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-comp-dynamic-rank-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Implementación del compresor dynamic_rank: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dynamic_rank.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (config sst2): https://huggingface.co/datasets/nyu-mll/glue
