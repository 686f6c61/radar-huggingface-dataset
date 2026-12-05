# tahamajs/bert-comp-svd-linear-sst2

## Resumen

`bert-comp-svd-linear-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido físicamente mediante descomposición en valores singulares (SVD) sobre las capas lineales y posteriormente "curado" con LoRA. Lo publica el autor `tahamajs` como parte del ecosistema NeuralOps (Compressor Zoo) y está ajustado para clasificación de sentimiento binaria sobre GLUE SST-2.

El modelo parte de los 109.483.778 parámetros del BERT-Base original y los reduce a 72.914.690 parámetros (un 33,4% menos, ratio de compresión físico de 1,502x) fijando el rango SVD en `k=128`. La compresión se aplica sustituyendo capas `Linear`/`Conv1D` por `SVDLinearLayer`, lo que reduce el peso del checkpoint a 139,5 MB.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de cómo el truncamiento SVD degrada severamente la precisión (59,17% zero-shot frente al 91,63% del profesor) y cómo un ajuste LoRA de recuperación de solo 50 pasos y rango 8 la eleva hasta el 73,51%. No es un modelo para producción de alta precisión, sino una pieza de evaluación del pipeline de compresión NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base) con capas lineales sustituidas por `SVDLinearLayer` |
| Parametros totales | 72.914.690 (comprimido; original 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT-Base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado) + `config.json` + `compression_summary.json` |

## Arquitectura y entrenamiento

La base es un BERT-Base estándar: 12 capas, dimensión oculta D=768, ajustado previamente sobre GLUE SST-2. Sobre esa base se aplica el compresor `SVDLinearCompressor` (familia `svd`, clave de registro `svd_linear`), que reemplaza cada capa `Linear`/`Conv1D` por una `SVDLinearLayer` truncada al rango `k=128`. El checkpoint publicado corresponde al rango seleccionado en la evaluación Pareto multi-rango (k = 256, 128, 64, 32).

El proceso de recuperación ("LoRA healing") se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. En ese caso se aplica un ajuste LoRA de rango `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. Los adaptadores LoRA quedan integrados en el state dict serializado. No se especifican en la model card el número de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, tarea GLUE SST-2.
- Inferencia de texto corto a moderado con el tokenizador `bert-base-uncased`.
- No soporta tool calling ni function calling (modelo de clasificación, no generativo).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades de visión ni audio.
- Multilingüe: no, únicamente inglés.
- Capacidad especial: topología comprimida reconstruible mediante la API NeuralOps (`compress_model` + carga de state dict).

## Casos de uso

- **Evaluación de pipelines de compresión**: usar este checkpoint como referencia reproducible para medir el impacto real del truncamiento SVD y del LoRA healing en una tarea downstream concreta (SST-2), comparando los rangos k=256/128/64/32 con la telemetría incluida en `compression_summary.json`.
- **Prototipado de clasificadores de sentimiento de bajo coste**: en escenarios donde el peso del modelo (139,5 MB) y el número de parámetros importan más que la precisión máxima, el checkpoint ofrece una alternativa ligera frente al BERT-Base completo.
- **Investigación sobre compresión de modelos**: base para experimentar con variantes de SVD, rangos de truncamiento y estrategias de recuperación LoRA sobre un modelo de referencia bien conocido.
- **Docencia y divulgación**: ejemplo didáctico de cómo la descomposición en valores singulares degrada la precisión de un transformer y cómo el ajuste de bajo rango puede recuperar parte del rendimiento.
- **Validación de la librería NeuralOps**: caso de prueba para verificar la reconstrucción de topologías comprimidas mediante `load_surgeried_model` y la compatibilidad con `transformers`.
- **Clasificación de reseñas en entornos con recursos limitados**: filtrado de opiniones positivas/negativas en inglés donde el 73,51% de precisión sea aceptable y se priorice el ahorro de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en NVIDIA GeForce RTX 3090 (24 GB).

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision con LoRA | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,27x | 85.890.818 (-21,5%) | 69,27% | 49,08% | -42,55% |
| **128** | **1,50x** | **72.914.690 (-33,4%)** | **59,17%** | **73,51%** | **-18,12%** |
| 64 | 1,65x | 66.426.626 (-39,3%) | 51,38% | 50,92% | -40,71% |
| 32 | 1,73x | 63.182.594 (-42,3%) | 50,92% | 50,92% | -40,71% |

El checkpoint publicado corresponde a `k=128` (precisión final 73,51% frente al 91,63% del profesor). Destaca que rangos menores (64 y 32) colapsan a la clase mayoritaria (50,92%), y que el healing LoRA en `k=256` incluso empeora el resultado zero-shot.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 139,5 MB en disco; en FP32 en memoria ronda los 0,3 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en una RTX 3090 (24 GB), pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la carga requiere la librería NeuralOps para reconstruir la topología comprimida antes de cargar el state dict; no es compatible directamente con `AutoModelForSequenceClassification.from_pretrained` sin ese paso. Compatible con PyTorch estándar una vez reconstruido.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `bert-comp-svd-linear-sst2` (k=128) | 72,9 M | no disponible | 73,51% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,5 M | 512 | 91,63% | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

El modelo comprimido queda muy por debajo del profesor en precisión (-18,12 puntos) pese a un ahorro de parámetros moderado (33,4%). DistilBERT, con un tamaño similar (66 M), es la alternativa natural si se busca un modelo pequeño con precisión razonable, aunque no se dispone de su resultado exacto en SST-2 dentro de la información proporcionada.

## Limitaciones y advertencias

- Precisión final de 73,51% en SST-2, muy inferior al 91,63% del BERT-Base ajustado: no apta para producción que requiera alta exactitud.
- Los rangos k=64 y k=32 colapsan a la clase mayoritaria (50,92%), y el healing LoRA en k=256 degrada el resultado (49,08%), lo que evidencia inestabilidad del pipeline de recuperación.
- Solo inglés; no soporta otros idiomas.
- Modelo de clasificación binaria, no generativo: no sirve para generación de texto, código ni razonamiento.
- Riesgo de sesgos heredados del corpus de preentrenamiento de BERT-Base y del dataset SST-2 (reseñas de películas).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios alejados del de entrenamiento.
- La carga requiere la librería NeuralOps y un paso explícito de reconstrucción de topología; no es plug-and-play con `transformers`.
- Licencia MIT permite uso comercial, pero la precisión limitada desaconseja su uso en producción sin validación adicional.
- Los resultados del model-index figuran como `verified: false`: no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-svd-linear-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación `svd_linear.py`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/svd_linear.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
