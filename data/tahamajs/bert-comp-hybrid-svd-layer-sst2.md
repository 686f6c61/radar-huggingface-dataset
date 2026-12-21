# tahamajs/bert-comp-hybrid-svd-layer-sst2

## Resumen

`bert-comp-hybrid-svd-layer-sst2` es un checkpoint de clasificacion de sentimiento derivado de `google-bert/bert-base-uncased`, afinado en GLUE SST-2 y posteriormente comprimido mediante el compresor `hybrid_svd_layer` (`HybridSVDCompressor`) de la libreria NeuralOps. El autor, `tahamajs`, publica este modelo como parte de un "Compressed & LoRA-Healed Model Zoo" orientado a estudiar el compromiso entre ratio de compresion y precision downstream.

El checkpoint serializado corresponde al rango Pareto `k=32`, con 35.222.334 parametros tras la compresion (una reduccion del 67,83 % respecto a los 109.483.778 parametros del BERT-base original, ratio fisico de 3,108x). Sobre ese modelo comprimido se aplico un "healing" con LoRA de rango 8 (50 pasos, lr=2e-4) para recuperar parte de la precision perdida por la compresion.

Su relevancia es fundamentalmente metodologica: documenta de forma reproducible como la descomposicion SVD por capas degrada la precision en SST-2 (del 91,63 % del profesor al 50,92 % en zero-shot con k=32) y hasta que punto el ajuste LoRA posterior la recupera (69,61 %). No es un modelo pensado para produccion, sino una pieza de evaluacion de tecnicas de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimension oculta D=768 |
| Parametros totales | 35.222.334 (comprimido, k=32); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (arquitectura base BERT-base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultacion, afinado previamente para clasificacion binaria de sentimiento en GLUE SST-2 (2 etiquetas). Sobre ese modelo se aplica `HybridSVDCompressor`, un compresor basado en pesos que descompone en rango bajo las capas Linear y Conv1D mediante SVD, reduciendo el numero de parametros fisicos del checkpoint.

El proceso de evaluacion recorre cuatro rangos (`k=256, 128, 64, 32`) sobre el split de validacion de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090. Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un ajuste LoRA de rango 8 (50 pasos, lr=2e-4, presupuesto de 45 segundos) para recuperar rendimiento. El checkpoint publicado corresponde a `k=32` con ese ajuste LoRA aplicado (`LoRA Recovery Applied: True`). No se documentan en la informacion disponible detalles sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre textos de tipo SST-2.
- Inferencia sobre frases cortas o de longitud moderada, heredada del tokenizador `bert-base-uncased`.
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstruccion manual del topologia comprimida con `compress_model` y `load_state_dict(strict=False)`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.
- Capacidades multilingues: no, solo ingles.

## Casos de uso

- Investigacion en compresion de modelos: sirve como punto de referencia reproducible para medir el impacto de SVD por capas en un clasificador BERT-base con una linea base conocida (91,63 % del profesor).
- Evaluacion de tecnicas de "healing" con LoRA: permite comparar la recuperacion de precision tras compresion agresiva (50,92 % zero-shot frente a 69,61 % con LoRA en k=32).
- Analisis de la curva Pareto rango-precision: el repositorio incluye telemetria de los rangos k=256, 128, 64 y 32, util para estudiar donde se situa el punto de rendimiento aceptable.
- Prototipado de pipelines de clasificacion de sentimiento en entornos con restricciones de memoria: al ocupar 67,3 MB de pesos, es viable en dispositivos muy limitados, aunque con precision reducida.
- Docencia y experimentacion con tecnicas de descomposicion de pesos: el codigo de carga y reconstruccion es explicito y facil de adaptar a otros clasificadores.
- Validacion de integracion con la libreria NeuralOps: util para comprobar el flujo `compress_model` + `load_surgeried_model` antes de aplicar la tecnica a modelos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validacion) | Accuracy | 69,61 % |

Tabla comparativa de rangos publicada en la model card (evaluacion fisica en RTX 3090, 872 muestras de validacion SST-2):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 68,58 % | -23,05 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 66,97 % | -24,66 % |
| 64 | 3,03x | 36.153.858 (-67,0 %) | 51,26 % | 50,92 % | -40,71 % |
| 32 (publicado) | 3,11x | 35.222.334 (-67,8 %) | 50,92 % | 69,61 % | -22,02 % |

Linea base del profesor (BERT-base afinado en SST-2): 91,63 % de accuracy.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 67,3 MB de pesos en el checkpoint publicado; con overhead de activaciones y framework, cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada. El autor evaluo en una RTX 3090 (24 GB) por comodidad, no por necesidad.
- Cabe en GPU consumer y tambien en CPU para inferencia puntual.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La carga se realiza mediante la libreria NeuralOps o reconstruyendo el modelo con `transformers` (`BertForSequenceClassification`) y cargando el state dict comprimido con `strict=False`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-hybrid-svd-layer-sst2` (k=32) | 35,2 M (comprimido) | no disponible (base: 512) | 69,61 % | MIT | Hugging Face, libreria NeuralOps |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,5 M | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, transformers |

El modelo publicado ofrece el menor numero de parametros de la comparativa, a costa de una caida de 22 puntos de accuracy respecto al profesor. DistilBERT afinado en SST-2 es una alternativa de compresion estructural con mayor precision esperada, aunque no se dispone de cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy reducida: 69,61 % en SST-2 frente al 91,63 % del profesor, una diferencia de -22,02 puntos. No es adecuado para uso en produccion.
- En el rango k=64 el ajuste LoRA no recupera precision (50,92 %, igual que zero-shot), lo que sugiere inestabilidad del proceso de healing segun el rango.
- Solo ingles y solo clasificacion binaria de sentimiento; no admite otras tareas sin reentrenamiento.
- La evaluacion se realizo sobre 872 muestras de validacion en una unica GPU; no hay verificacion independiente de los resultados (`verified: false` en el model-index).
- La carga requiere reconstruir la topologia comprimida con NeuralOps antes de aplicar el state dict; no es un checkpoint directamente compatible con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas por la degradacion de precision.
- Licencia MIT: permite uso comercial, pero el modelo no es apto para produccion por su precision.
- El repositorio tiene 57 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-hybrid-svd-layer-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/hybrid_svd_layer.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
