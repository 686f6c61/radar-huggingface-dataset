# tahamajs/bert-comp-swift-svd-sst2

## Resumen

`bert-comp-swift-svd-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el autor tahamajs dentro del ecosistema NeuralOps (compressor zoo). El modelo aplica el compresor `swift_svd` (`SwiftSVDCompressor`), que realiza una SVD truncada en forma cerrada con distribucion simetrica de valores singulares en raiz cuadrada, seguido de un "healing" con LoRA para recuperar parte de la precision perdida por la compresion.

El checkpoint empaquetado corresponde al rango `k=256`, que reduce el numero de parametros de 109.483.778 a 67.034.882 (-38,77 %, factor de compresion fisica 1,63x). La precision final declarada en la validacion de GLUE SST-2 es del 75,80 %, frente al 91,63 % del modelo profesor original, lo que supone una perdida de 15,83 puntos. Se trata, por tanto, de un artefacto de investigacion sobre compresion de modelos mas que de un clasificador listo para produccion.

La relevancia del modelo es metodologica: documenta una evaluacion Pareto multi-rango (k=256, 128, 64, 32) con metricas zero-shot y tras LoRA healing, lo que permite estudiar el compromiso entre tamano y precision en BERT. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimension oculta 768), comprimido mediante SVD truncada (`swift_svd`) |
| Parametros totales | 67.034.882 (comprimido, k=256); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones, afinado previamente en GLUE SST-2 (clasificacion binaria de sentimiento). Sobre ese checkpoint se aplica `SwiftSVDCompressor`, registrado como `swift_svd` en el `COMPRESSOR_REGISTRY` de NeuralOps: una SVD truncada rapida en forma cerrada con distribucion simetrica de valores singulares en raiz cuadrada, que reduce fisicamente el numero de parametros de las matrices del modelo.

Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, el pipeline aplica un healing con LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de GLUE SST-2. No se detalla en la informacion disponible la composicion del dataset de entrenamiento mas alla de GLUE SST-2, ni si hubo RLHF/DPO (no aplicable a una tarea de clasificacion).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre textos de resenas.
- Inferencia de texto corto a moderado propia de BERT-base (hasta 512 tokens, segun el modelo base).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles (tokenizer `bert-base-uncased`).
- El checkpoint incluye los adaptadores LoRA de healing ya integrados en los pesos.

## Casos de uso

- Investigacion en compresion de modelos: sirve como punto de referencia reproducible para comparar `swift_svd` con otras tecnicas (podas, cuantizacion, destilacion) sobre una tarea estandar como SST-2.
- Analisis Pareto tamano-precision: el `compression_summary.json` permite estudiar el compromiso entre factor de compresion y precision en los rangos k=256, 128, 64 y 32 sin reentrenar.
- Prototipado de pipelines de clasificacion de sentimiento en entornos con recursos limitados, aceptando la perdida de precision respecto al modelo profesor.
- Docencia y experimentacion con LoRA healing: el flujo de compresion + recuperacion con LoRA de rango 8 y 50 pasos es un ejemplo compacto y ejecutable en una sola GPU de consumo.
- Filtrado de resenas en ingles en herramientas internas donde el 75,8 % de accuracy sea suficiente y el ahorro de memoria (38,8 % menos parametros) sea prioritario.
- Base para experimentos de compresion sobre otras tareas GLUE, reutilizando el mismo compresor y la misma metodologia de evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la validacion de GLUE SST-2 (872 muestras):

| Modelo / rango | Ratio de compresion | Parametros (reduccion) | Accuracy zero-shot | Accuracy tras LoRA | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (bert-base-uncased SST-2) | 1,00x | 109.483.778 | 91,63 % | 91,63 % | 0,00 |
| `k=256` (checkpoint publicado) | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 75,80 % | -15,83 |
| `k=128` | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 61,47 % | -30,16 |
| `k=64` | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 50,92 % | -40,71 |
| `k=32` | 3,67x | 29.859.842 (-72,7 %) | 50,00 % | 68,12 % | -23,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 67 millones de parametros del checkpoint; el modelo base original ronda los 440 MB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluacion del autor se realizo en una RTX 3090 (24 GB), aunque el modelo es sobradamente pequeno para GPUs de consumo.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: el flujo oficial requiere la libreria NeuralOps (`neuralops.hub.load_surgeried_model` o `compress_model` + carga del state dict) sobre PyTorch y Transformers. No se documentan variantes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-swift-svd-sst2` (k=256) | 67,0 M | no disponible | 75,80 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face, Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face, Transformers |

La comparacion con DistilBERT es la mas directa por tamano (unos 67 M de parametros en ambos casos), pero no se dispone de su accuracy SST-2 en la informacion proporcionada para contrastar el compromiso precision-tamano.

## Limitaciones y advertencias

- Perdida de precision significativa: 15,83 puntos por debajo del modelo profesor en SST-2, con un 75,80 % de accuracy que puede no ser aceptable en produccion.
- El healing con LoRA no es monotono: k=32 (68,12 %) supera a k=64 (50,92 %) y k=128 (61,47 %), lo que sugiere inestabilidad en el proceso de recuperacion.
- Solo ingles; no se ha evaluado en otros idiomas.
- Entrenado y evaluado exclusivamente en GLUE SST-2; no se garantiza su comportamiento en otros dominios o tareas.
- Requiere la libreria NeuralOps para reconstruir la topologia comprimida antes de cargar los pesos; no es un checkpoint estandar de Transformers.
- Riesgo de alucinacion no aplicable a una tarea de clasificacion, pero si de clasificaciones erroneas en textos ambiguos o fuera de dominio.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0, cuyos terminos deben respetarse igualmente.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- Repositorio con 95 descargas y 0 likes en el momento de la consulta: poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-swift-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/swift_svd.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
