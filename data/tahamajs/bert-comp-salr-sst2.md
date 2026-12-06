# tahamajs/bert-comp-salr-sst2

## Resumen

`tahamajs/bert-comp-salr-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el autor tahamajs dentro del proyecto NeuralOps. El modelo aplica el compresor `salr` (SALRCompressor), una tecnica de compresion de bajo rango que combina SVD con poda de cuellos de botella, seleccionando el rango `k=64` como punto de Pareto. El resultado es una reduccion fisica del 67,88 % de parametros (de 109,48 M a 35,17 M), lo que equivale a una tasa de compresion de 3,11x.

El interes de esta ficha no reside en el rendimiento del modelo, sino en su valor como artefacto de investigacion sobre compresion de modelos. La precision declarada en la validacion de SST-2 es del 49,08 %, frente al 91,63 % del modelo profesor original, lo que supone una perdida de paridad de 42,55 puntos. El autor documenta que los rangos `k=256`, `k=128` y `k=32` fallaron con `FAIL_CRASH` durante la evaluacion, por lo que unicamente el checkpoint `k=64` fue serializado y publicado.

El modelo esta pensado para desarrolladores e investigadores que trabajen en tecnicas de compresion, destilacion o recuperacion mediante LoRA, y que quieran reproducir o auditar el pipeline de NeuralOps. No es un modelo apto para produccion en analisis de sentimiento, dado que su precision esta practicamente al nivel del azar en una tarea binaria (50 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimension oculta 768) |
| Parametros totales | 35.165.954 (comprimido desde 109.483.778 del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de bert-base-uncased, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye como `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, preentrenado por Google y afinado originalmente en GLUE SST-2. Sobre ese modelo profesor, NeuralOps aplica el compresor `salr` (Structure-Aware / Sparse Low-Rank), que combina descomposicion en valores singulares (SVD) con poda de cuellos de botella para reducir el rango efectivo de las matrices de pesos. El checkpoint publicado corresponde al rango `k=64`, con un recuento final de 35.165.954 parametros.

El pipeline de recuperacion aplica LoRA healing cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x. En este caso se aplico un adaptador LoRA con `r=8`, 50 pasos de entrenamiento, tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos sobre una NVIDIA RTX 3090. La evaluacion se realizo sobre las 872 muestras de validacion de SST-2. Curiosamente, el ajuste LoRA redujo la precision respecto al zero-shot (de 49,89 % a 49,08 %), lo que sugiere que el healing no aporto mejora en este rango. No se documentan datos sobre el numero de tokens de entrenamiento ni la composicion del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, segun la cabecera de pipeline `text-classification`.
- Generacion de logits sobre dos clases mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia en CPU o GPU a traves del pipeline de reconstruccion de NeuralOps (compresion en memoria + carga del state dict).
- Carga mediante la API universal `load_surgeried_model` de NeuralOps Hub.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Reproduccion de experimentos de compresion: el checkpoint permite reconstruir la topologia comprimida con `compress_model` y cargar los pesos para auditar el pipeline SALR en un entorno controlado.
- Investigacion sobre LoRA healing: sirve como caso de estudio de un escenario donde el ajuste LoRA no recupera la precision del profesor, util para analizar cuando esta tecnica es efectiva y cuando no.
- Benchmarking de compresores: punto de comparacion para evaluar otras tecnicas de bajo rango (SVD puro, poda estructurada, cuantizacion) sobre BERT-base en SST-2.
- Pruebas de integracion de la libreria NeuralOps: validacion de la API `load_surgeried_model` y del registro `COMPRESSOR_REGISTRY` en pipelines de CI.
- Docencia sobre compresion de modelos: ejemplo tangible de la relacion entre tasa de compresion y perdida de precision en una tarea downstream concreta.
- Analisis de robustez ante colapso de rendimiento: util para estudiar por que rangos extremos (`k=256`, `k=128`, `k=32`) fallan con `FAIL_CRASH` y que condiciones provocan el colapso.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Precision de validacion | GLUE SST-2 (validation, 872 muestras) | 49,08 % |

Comparativa interna documentada por el autor:

| Modelo / configuracion | Precision SST-2 | Parametros | Ratio de compresion |
|---|---|---|---|
| Profesor (`bert-base-uncased` afinado) | 91,63 % | 109.483.778 | 1x |
| `salr` k=64 zero-shot | 49,89 % | 35.165.954 | 3,11x |
| `salr` k=64 con LoRA healing | 49,08 % | 35.165.954 | 3,11x |

Los rangos `k=256`, `k=128` y `k=32` no produjeron resultados validos (`FAIL_CRASH`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 35,17 M de parametros del checkpoint comprimido; el modelo profesor temporal necesario para la reconstruccion requiere aproximadamente 0,45 GB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo sobre una NVIDIA RTX 3090 (24 GB), aunque el modelo es muy inferior a ese limite.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la carga requiere la libreria NeuralOps (`compress_model` + `load_state_dict`); no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-salr-sst2` | 35,17 M | No disponible | 49,08 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (afinado SST-2) | 109,48 M | 512 | 91,63 % (profesor declarado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT se incluye como referencia de compresion por destilacion, pero no se dispone de su metrica SST-2 en la informacion proporcionada para contrastar directamente. No se dispone de datos de otros compresores NeuralOps en la model card.

## Limitaciones y advertencias

- Precision del 49,08 % en una tarea binaria: practicamente equivalente a la aleatoriedad, lo que invalida su uso en produccion para analisis de sentimiento.
- Perdida de paridad de 42,55 puntos respecto al modelo profesor (91,63 %).
- El ajuste LoRA healing empeoro ligeramente la precision zero-shot (de 49,89 % a 49,08 %), lo que cuestiona la eficacia del pipeline de recuperacion en este rango.
- Los rangos `k=256`, `k=128` y `k=32` fallaron con `FAIL_CRASH`, lo que indica inestabilidad del compresor en configuraciones alternativas.
- Solo soporta ingles; no hay capacidades multilingues.
- La carga requiere la libreria NeuralOps y un paso de reconstruccion de la topologia comprimida antes de cargar los pesos; no es un checkpoint plug-and-play con `transformers`.
- La licencia MIT permite uso comercial, pero el rendimiento del modelo hace inviable ese escenario en la practica.
- Riesgo elevado de alucinacion y sesgos heredados del modelo base y del dataset SST-2 (criticas de cine en ingles).
- Los resultados de benchmark estan declarados por el autor y no han sido verificados de forma independiente (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-salr-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor SALR: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/salr.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
