# tahamajs/bert-comp-saes-svd-v2-sst2

## Resumen

`bert-comp-saes-svd-v2-sst2` es un checkpoint de BERT-base comprimido fisicamente y posteriormente "sanado" mediante LoRA, publicado por el usuario tahamajs dentro del proyecto NeuralOps (Compressor Zoo). Parte de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificacion de sentimiento binaria) y le aplica el compresor `SAESSVDCompressorV2` (Spectrum-Aware Error-Suppressed Singular Value Decomposition) con rango Pareto `k=128`, logrando una reduccion de parametros del 58,17 % (de 109.483.778 a 45.792.002) y una ratio de compresion fisica de 2,391x.

El interes del modelo no esta en su calidad absoluta, sino en su valor como artefacto de investigacion sobre compresion de transformers: documenta una evaluacion multi-rango (k=256, 128, 64, 32) con y sin "healing" LoRA, y demuestra que la descomposicion SVD agresiva degrada severamente la precision (52,41 % zero-shot en k=128) y que un ajuste LoRA de solo 50 pasos recupera hasta 73,51 %, todavia 18,12 puntos por debajo del profesor original (91,63 %).

Es relevante ahora porque ejemplifica una linea de trabajo activa: reducir el coste de despliegue de modelos BERT en produccion mediante compresion estructural, con telemetria reproducible y artefactos serializados listos para integrarse en pipelines de PyTorch. La licencia MIT y el formato de pesos estandar facilitan su uso experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimension oculta 768), comprimido con SAES-SVD v2 |
| Parametros totales | 45.792.002 (comprimido); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstruccion de topologia con NeuralOps |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con 768 dimensiones ocultas, afinado previamente para clasificacion de sentimiento binaria en GLUE SST-2. Sobre ese checkpoint, el compresor `SAESSVDCompressorV2` aplica una descomposicion en valores singulares con supresion de error consciente del espectro, reduciendo el rango de las matrices de peso a `k=128`. El resultado es un state dict con factores de bajo rango, buffers de cuantizacion y adaptadores LoRA de healing integrados, que debe cargarse sobre una topologia BERT reconstruida mediante `compress_model` de la libreria NeuralOps.

El proceso de "healing" consistio en un ajuste LoRA con rango `r=8`, 50 pasos, learning rate `2e-4` y un presupuesto de 45 segundos, aplicado selectivamente cuando la compresion zero-shot degradaba la precision mas de 2,0 puntos con una reduccion superior a 1,10x. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). No se documentan detalles sobre el dataset de entrenamiento original mas alla de GLUE SST-2, ni sobre el numero de tokens, composicion o tecnicas de RLHF/DPO.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, tarea especifica para la que fue afinado.
- Generacion de logits de clasificacion a partir de texto tokenizado con el vocabulario estandar `bert-base-uncased`.
- Inferencia en modo evaluacion (`model.eval()`) sobre CPU o GPU via PyTorch.
- Carga mediante la API universal `load_surgeried_model` de NeuralOps Hub, que devuelve modelo y tokenizer en una linea.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles; no se declaran otros idiomas.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificacion.

## Casos de uso

- Clasificacion de sentimiento en produccion con restricciones de memoria: el checkpoint comprimido ocupa 87,5 MB frente a los aproximadamente 440 MB del BERT-base original, adecuado para entornos con VRAM o RAM limitadas donde el modelo completo no cabe.
- Investigacion sobre compresion de transformers: sirve como referencia reproducible para comparar tecnicas SVD, cuantizacion o pruning contra la linea base documentada (91,63 % del profesor, 73,51 % del comprimido sanado).
- Despliegue en dispositivos edge o contenedores ligeros: la reduccion del 58,17 % en parametros permite servir la tarea SST-2 en instancias pequenas de CPU, aunque con la penalizacion de precision documentada.
- Benchmarking de pipelines de healing LoRA: el modelo incluye telemetria multi-rango (`compression_summary.json`) que permite validar implementaciones propias de NeuralOps o de tecnicas equivalentes.
- Filtrado rapido de resenas o comentarios en ingles dentro de pipelines de preprocesamiento, aceptando la precision reducida como compromiso por velocidad y tamano.
- Educacion y demostraciones: ejemplo didactico de como la descomposicion SVD agresiva afecta al rendimiento y como el ajuste LoRA parcial lo recupera, con cifras concretas y reproducibles.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision sanada (LoRA) | Delta vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 72,94 % | -18,69 % |
| 128 (checkpoint publicado) | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 73,51 % | -18,12 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 68,81 % | -22,82 % |
| 32 | no disponible | no disponible | fallo/crash | no disponible | no disponible |

Evaluacion sobre GLUE SST-2 validation split (872 muestras) en NVIDIA GeForce RTX 3090 (24 GB).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido (87,5 MB de pesos mas activaciones y tokenizer); el modelo original BERT-base requiere aproximadamente 440 MB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor valido en RTX 3090, pero el modelo cabe holgadamente en GTX 1650, RTX 3050, T4 o incluso CPU.
- Cabe en cualquier GPU consumer actual y en la mayoria de entornos CPU sin GPU dedicada.
- Opciones de despliegue: PyTorch nativo con la libreria NeuralOps (`compress_model` + `load_state_dict`), o la API `load_surgeried_model` del Hub de NeuralOps. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-saes-svd-v2-sst2` (k=128) | 45,8 M | no disponible | 73,51 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT y el BERT afinado de textattack es orientativa: no se dispone de sus cifras exactas en la informacion proporcionada, solo de su existencia como alternativas de la misma categoria (clasificacion SST-2 en ingles, tamano similar o inferior).

## Limitaciones y advertencias

- Penalizacion de precision severa: 73,51 % frente al 91,63 % del profesor, un delta de -18,12 puntos. No es apto para produccion con requisitos de calidad altos.
- Requiere reconstruir la topologia BERT antes de cargar el state dict; no es un checkpoint plug-and-play con `AutoModel.from_pretrained`.
- Dependencia de la libreria NeuralOps y de su version concreta del compresor `saes_svd_v2`; cambios en la implementacion pueden romper la carga.
- Solo ingles y solo clasificacion binaria de sentimiento; no generaliza a otras tareas sin reajuste.
- Riesgo de alucinacion no aplicable en sentido estricto (no es generativo), pero si de clasificaciones erroneas sistematicas por la compresion.
- Sesgos heredados de `bert-base-uncased` y de GLUE SST-2 (resenas de peliculas en ingles, dominio limitado).
- El rank k=32 fallo con crash durante la evaluacion, lo que sugiere inestabilidad del compresor en regimenes muy agresivos.
- Licencia MIT permite uso comercial, pero el modelo base subyacente es Apache 2.0; conviene revisar ambas.
- Cifras de benchmark declaradas por el autor y no verificadas de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-saes-svd-v2-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor SAES-SVD v2: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/saes_svd_v2.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
