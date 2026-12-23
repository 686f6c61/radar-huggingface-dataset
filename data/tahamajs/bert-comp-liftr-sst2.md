# tahamajs/bert-comp-liftr-sst2

## Resumen

`bert-comp-liftr-sst2` es un checkpoint experimental de `google-bert/bert-base-uncased` fine-tuneado en GLUE SST-2 (clasificacion de sentimiento binaria en ingles) y comprimido fisicamente con el motor `liftr` de la libreria NeuralOps. El autor, `tahamajs`, lo publica como pieza de un "compressor zoo" orientado a estudiar compresion de modelos y recuperacion mediante LoRA (lo que el autor denomina "LoRA healing"). El checkpoint serializado corresponde al rank `k=32` de una evaluacion multi-rank (`k=256, 128, 64, 32`).

La relevancia de esta ficha es sobre todo metodologica: sirve como caso de estudio reproducible de compresion estructural sobre un transformer encoder de 109,5 M de parametros, con telemetria publicada en `compression_summary.json`. Sin embargo, los resultados son muy pobres: la accuracy en la particion de validacion de SST-2 es del 50,92 % frente al 91,63 % del modelo profesor, una caida de 40,71 puntos que deja el modelo practicamente al nivel de azar en una tarea binaria. El propio autor etiqueta el modelo como `experimental`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder), 12 capas, dimension oculta D=768 |
| Parametros totales | 109.483.778 (modelo base `google-bert/bert-base-uncased`); 59.901.698 tras compresion (-45,29 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base usa 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), acompanado de `config.json`, `compression_summary.json` y assets del tokenizer `bert-base-uncased` |
| Tamano del repositorio | 0,1 GB (pesos reportados: 115,8 MB) |
| Pipeline | `text-classification` |
| Libreria | `neuralops` |
| Metodo de compresion | `liftr` (`liftr_compressor_entry`, familia `experimental`), rank `k=32` |
| Ratio de compresion | 1,83x fisico (-45,3 % de parametros) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con D=768 y 109.483.778 parametros, fine-tuneado para clasificacion de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese punto de partida se aplica el compresor `liftr` de NeuralOps, que reduce el numero de parametros a 59.901.698 (ratio fisico 1,83x, -45,29 %). El autor reporta que, cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x, se aplica un "LoRA healing" dirigido con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos.

La evaluacion multi-rank se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). Los ranks `256`, `64` y `32` convergen todos al mismo recuento de parametros comprimidos (59.901.698) y a la misma accuracy curada (50,92 %), mientras que el rank `128` aparece como `FAIL_CRASH`. El checkpoint empaquetado en el repositorio es el de `k=32`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; al tratarse de un encoder de clasificacion, no aplica el paradigma de ajuste por preferencias.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles, con dos etiquetas (0 = negativo, 1 = positivo).
- Inferencia sobre entradas tokenizadas con el vocabulario `bert-base-uncased`.
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstruyendo la topologia comprimida con `compress_model` y cargando el state dict con `strict=False`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo "thinking".
- No tiene capacidades multimodales (ni vision ni audio).
- Capacidad multilingue limitada al ingles, heredada de `bert-base-uncased`.
- El rendimiento efectivo es practicamente aleatorio en la tarea objetivo (50,92 % de accuracy en una clasificacion binaria), por lo que sus capacidades practicas de clasificacion son muy limitadas.

## Casos de uso

- Estudio reproducible de compresion estructural: el repositorio incluye `compression_summary.json` con telemetria de los ranks `256`, `128`, `64` y `32`, lo que permite analizar el efecto del rank en el ratio de compresion y en la accuracy sin reentrenar.
- Validacion de pipelines de "LoRA healing": util para comprobar el comportamiento de la rutina de recuperacion (`r=8`, 50 pasos, `lr=2e-4`, 45 s) sobre un modelo ya degradado y comparar el delta de paridad frente al profesor.
- Pruebas de integracion de la libreria NeuralOps: sirve como smoke test de `compress_model`, `load_surgeried_model` y de la carga de state dicts comprimidos con `strict=False`.
- Benchmarking de infraestructura de inferencia: al ocupar 115,8 MB en disco y ~60 M de parametros, es adecuado para medir latencia y throughput en GPUs de consumo (por ejemplo, RTX 3090) sin coste de memoria apreciable.
- Docencia y divulgacion sobre cuantizacion y compresion de bajo rango: permite ilustrar de forma tangible la diferencia entre ratio de compresion fisico y degradacion de rendimiento.
- Filtrado previo de sentimiento en pipelines de datos en ingles: solo como experimento, dado que la accuracy del 50,92 % no es fiable para produccion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | 50,92 % |

Evaluacion multi-rank reportada por el autor (RTX 3090, 872 muestras de validacion de SST-2):

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,83x | 59.901.698 (-45,3 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 128 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 64 | 1,83x | 59.901.698 (-45,3 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 32 (checkpoint publicado) | 1,83x | 59.901.698 (-45,3 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |

Linea base del profesor (`google-bert/bert-base-uncased` fine-tuneado en SST-2): 91,63 % de accuracy. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para ~60 M de parametros activos; el checkpoint en disco ocupa 115,8 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier modelo moderno; tambien es viable en CPU.
- Opciones de despliegue: la carga documentada usa `transformers` (`BertForSequenceClassification`) junto con `neuralops` (`compress_model` y `load_surgeried_model`) y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no distribuirse en GGUF, llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-liftr-sst2` | 59.901.698 (comprimido) | no disponible | 50,92 % | MIT | Hugging Face (43 descargas) |
| `google-bert/bert-base-uncased` (profesor fine-tuneado en SST-2) | 109.483.778 | 512 tokens (modelo base) | 91,63 % (segun el autor) | Apache 2.0 (modelo base) | Hugging Face |
| Modelos BERT-Base fine-tuneados en SST-2 de la comunidad | ~109 M | 512 tokens | no disponible en la informacion proporcionada | variable | Hugging Face |

La comparativa se limita al profesor y al propio checkpoint comprimido, porque la busqueda web no devolvio informacion sobre modelos comparables de la misma categoria. La diferencia clave es la caida de 40,71 puntos de accuracy a cambio de un ratio de compresion de 1,83x, lo que en la practica invalida el uso del checkpoint para clasificacion real.

## Limitaciones y advertencias

- Degradacion severa de rendimiento: 50,92 % de accuracy en una tarea binaria implica un comportamiento cercano al azar; el modelo no es apto para uso en produccion.
- El autor etiqueta el modelo como `experimental` y el compresor `liftr` pertenece a la familia `experimental` de NeuralOps.
- El rank `128` falla con `FAIL_CRASH` durante la evaluacion, lo que sugiere inestabilidad del pipeline de compresion en ciertos rangos.
- Los resultados de benchmarks estan marcados como `verified: false` en el `model-index`; no han sido verificados de forma independiente.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de `bert-base-uncased`, hereda los sesgos del corpus de entrenamiento original (no documentados aqui).
- Riesgo de alucinacion: no aplica en sentido estricto al ser un clasificador, pero la salida es poco fiable por la baja accuracy.
- Limitacion de idioma: solo ingles.
- Restricciones de licencia: MIT para el checkpoint; el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0), que conviene revisar antes de un uso comercial.
- Dependencia de la libreria `neuralops` para reconstruir la topologia comprimida; no es un checkpoint estandar de `transformers` cargable directamente con `from_pretrained`.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de ajuste, lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-liftr-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `liftr`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/liftr.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
