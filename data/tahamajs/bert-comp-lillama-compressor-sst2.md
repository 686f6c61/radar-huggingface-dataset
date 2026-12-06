# tahamajs/bert-comp-lillama-compressor-sst2

## Resumen

`bert-comp-lillama-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido fisicamente y posteriormente "sanado" mediante LoRA, publicado por el usuario tahamajs dentro del ecosistema de la libreria NeuralOps. El modelo parte de un BERT-Base afinado en GLUE SST-2 (clasificacion de sentimiento binaria en ingles) y aplica el compresor experimental `lillama_compressor` (clase `LiLLaMADistiller`), que reduce el numero de parametros de 109,48 millones a 29,86 millones mediante una descomposicion SVD de la covarianza de activaciones (destilacion local).

El checkpoint empaquetado corresponde al rango `k=32`, que ofrece una ratio de compresion fisica de 3,67x (reduccion del 72,7% de parametros). Tras el proceso de "healing" con adaptadores LoRA (r=8, 50 pasos, lr=2e-4), el modelo alcanza un 71,79% de accuracy en la particion de validacion de GLUE SST-2, frente al 91,63% del profesor original, lo que supone una perdida de 19,84 puntos porcentuales.

Se trata de un artefacto de caracter experimental orientado a investigacion sobre compresion de modelos y a la reproducibilidad del pipeline de NeuralOps, no a un modelo listo para produccion. Su relevancia radica en documentar el comportamiento de la compresion de bajo rango en un transformer pequeno y en servir como referencia dentro del "compressor zoo" del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimension oculta 768 |
| Parametros totales | 29.859.842 (comprimido); 109.483.778 (profesor original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y adaptadores LoRA integrados); tokenizer en formato BERT estandar (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura base es BERT-Base uncased: un transformer encoder de 12 capas con 768 dimensiones ocultas y 109.483.778 parametros, afinado previamente para clasificacion de sentimiento binaria en GLUE SST-2. Sobre este profesor se aplica el compresor `lillama_compressor` (implementado como `LiLLaMADistiller` en `neuralops/compression/experimental/lillama_compressor.py`), que realiza una destilacion local basada en la descomposicion SVD de la matriz de covarianza cruzada de activaciones. El resultado es una topologia fisicamente comprimida, no una simple poda o cuantizacion.

El proceso de recuperacion se activa cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x. En ese caso se aplican adaptadores LoRA con rango 8, durante 50 pasos con learning rate 2e-4 y un presupuesto de 45 segundos, ejecutados sobre una NVIDIA GeForce RTX 3090 (24 GB). La evaluacion Pareto cubre los rangos k=256, 128, 64 y 32 sobre las 872 muestras de validacion de SST-2. El checkpoint publicado corresponde a k=32, con los factores de bajo rango y los adaptadores LoRA ya integrados en el state dict. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, heredada del afinamiento en GLUE SST-2.
- Generacion de logits de clasificacion a traves de `BertForSequenceClassification` con `num_labels=2`.
- Inferencia sobre texto corto en ingles con el tokenizer estandar de `bert-base-uncased`.
- Carga y reconstruccion mediante el pipeline de NeuralOps (`compress_model` con `method: "lillama_compressor"` y `rank: 32`) y a traves de la API `neuralops.hub.load_surgeried_model`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking"; no es un modelo generativo.
- Capacidad multilingue limitada al ingles, segun el campo `language: en` de la model card.

## Casos de uso

- Investigacion sobre compresion de modelos: sirve como referencia reproducible para comparar la ratio de compresion y la perdida de accuracy del compresor `lillama_compressor` frente al profesor BERT-Base en SST-2.
- Reproduccion de experimentos del compressor zoo de NeuralOps: permite validar el pipeline `compress_model` + carga de state dict con `strict=False` y comprobar la telemetria de `compression_summary.json`.
- Clasificacion de sentimiento en ingles de baja latencia en entornos con recursos limitados: con 29,86 millones de parametros y 57,1 MB de pesos, el modelo cabe holgadamente en CPU y en GPUs de gama baja, aunque con una precision muy inferior a la del profesor.
- Pruebas de integracion de la API `neuralops.hub.load_surgeried_model`: util para desarrolladores que quieran verificar la carga en una linea de un checkpoint "surgerido" desde Hugging Face.
- Benchmarking de tecnicas de "healing" con LoRA: el repositorio documenta la evolucion de accuracy entre zero-shot y healed en cuatro rangos, lo que permite estudiar la relacion entre ratio de compresion y recuperacion.
- Docencia y divulgacion sobre destilacion por SVD de covarianza de activaciones: el codigo y la telemetria publicados permiten ilustrar el metodo con un caso concreto y medible.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre GLUE SST-2, particion de validacion, 872 muestras, evaluados en RTX 3090.

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8%) | 71,22% | 50,92% | -40,71% |
| 128 | 2,39x | 45.792.002 (-58,2%) | 53,33% | 68,92% | -22,71% |
| 64 | 3,11x | 35.170.562 (-67,9%) | 49,08% | 54,47% | -37,16% |
| 32 (publicado) | 3,67x | 29.859.842 (-72,7%) | 49,20% | 71,79% | -19,84% |

El checkpoint publicado (k=32) obtiene 71,79% de accuracy en validacion de GLUE SST-2, frente al 91,63% del profesor BERT-Base afinado. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un modelo de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo comprimido (29,86 millones de parametros, ~57,1 MB de pesos serializados); el profesor BERT-Base en fp32 requiere aproximadamente 440 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo no la necesita.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: la carga requiere reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el state dict; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI, ya que el formato `pytorch_model.bin` con factores de bajo rango y LoRA integrados no es compatible con esos motores sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-lillama-compressor-sst2` (k=32) | 29,86 M | no disponible | 71,79% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor afinado) | 109,48 M | 512 tokens (BERT estandar) | 91,63% | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 tokens (estandar) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 tokens (BERT estandar) | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT y con el checkpoint de TextAttack se ofrece como referencia de categoria (clasificacion SST-2 en ingles); sus cifras de accuracy no se han verificado en la informacion disponible y no deben tomarse como dato comparativo directo.

## Limitaciones y advertencias

- Perdida de accuracy sustancial: 71,79% frente al 91,63% del profesor, una diferencia de 19,84 puntos porcentuales en validacion de SST-2.
- Modelo experimental: la propia model card lo etiqueta como `experimental`; no esta pensado para produccion.
- Requiere el codigo de NeuralOps para reconstruir la topologia antes de cargar los pesos; no es un checkpoint `transformers` estandar y no funciona con `from_pretrained` convencional.
- Solo ingles y solo clasificacion de sentimiento binaria; no realiza generacion de texto, razonamiento ni otras tareas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas en dominios alejados de SST-2 (resenas de cine); no se documenta evaluacion fuera de dominio.
- Sesgos heredados de BERT-Base uncased y del corpus SST-2; no se documenta analisis de sesgo en la informacion disponible.
- Licencia MIT, compatible con uso comercial, pero el caracter experimental y la degradacion de accuracy desaconsejan su uso en produccion sin validacion adicional.
- El proceso de healing LoRA se ejecuto con un presupuesto de solo 45 segundos y 50 pasos, lo que puede explicar la variabilidad de resultados entre rangos (por ejemplo, k=256 healed cae a 50,92%).
- No se especifica la longitud de contexto soportada en la model card; se asume la de BERT-Base, pero no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-lillama-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/lillama_compressor.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
