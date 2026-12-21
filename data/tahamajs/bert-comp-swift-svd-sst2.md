# tahamajs/bert-comp-swift-svd-sst2

## Resumen

`tahamajs/bert-comp-swift-svd-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased`, comprimido fisicamente mediante la tecnica `swift_svd` (clase `SwiftSVDCompressor`) de la libreria NeuralOps y posteriormente "curado" con adaptadores LoRA. El modelo conserva la tarea original de SST-2 (clasificacion binaria de sentimiento) pero con un grafo de parametros reducido: pasa de 109.483.778 a 67.034.882 parametros, lo que supone una reduccion del 38,77 % y una ratio de compresion fisica de 1,633x en el rango seleccionado `k=256`.

El interes practico del modelo no es su precision absoluta, sino servir como caso de estudio reproducible de compresion de transformers: el autor publica la evaluacion Pareto en cuatro rangos (`k=256, 128, 64, 32`) con y sin LoRA healing, junto con el codigo de reconstruccion. Es relevante ahora porque demuestra que un BERT-Base comprimido con SVD truncado y recuperado con LoRA de rango 8 puede mantener una precision util (75,80 % en SST-2 frente al 91,63 % del profesor) con un coste de entrenamiento de solo 50 pasos y 45 segundos en una RTX 3090.

El modelo esta orientado a inferencia de clasificacion de texto en ingles, no a generacion, y su licencia MIT permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional, 12 capas, dimension oculta D=768) comprimido con SwiftSVDCompressor |
| Parametros totales | 67.034.882 (checkpoint comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de bert-base-uncased; la model card no la declara) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estandar de 12 capas y D=768, afinado originalmente sobre GLUE SST-2 con `num_labels=2`. Sobre ese modelo se aplica `SwiftSVDCompressor`, descrito por el autor como un operador neural de SVD truncado cerrado con distribucion simetrica de raiz cuadrada de valores singulares, registrado en `COMPRESSOR_REGISTRY` bajo la clave `swift_svd`. El rango seleccionado para el checkpoint publicado es `k=256`, lo que reduce los parametros a 67.034.882 (-38,77 %, ratio 1,633x).

El proceso de entrenamiento documentado es el siguiente: primero se comprime el modelo y se evalua en zero-shot; cuando la caida de precision supera el 2,0 % con una reduccion superior a 1,10x, NeuralOps aplica LoRA healing con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). Los parametros comprimidos y los adaptadores LoRA quedan horneados en el `pytorch_model.bin` serializado.

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre texto (tarea SST-2, etiquetas 0=negativo, 1=positivo).
- Extraccion de representaciones contextuales de BERT-Base, util para tareas derivadas de clasificacion.
- No soporta generacion de texto, razonamiento multi-paso, codigo ni matematicas: es un cabezal de clasificacion.
- No dispone de tool calling ni function calling.
- No dispone de modo thinking ni capacidades de vision o audio.
- Soporte multilingue limitado al ingles, heredado del vocabulario `bert-base-uncased`.
- Reconstruccion programatica del grafo comprimido mediante `neuralops.core.compression_pipeline.compress_model` y carga directa con `neuralops.hub.load_surgeried_model`.

## Casos de uso

- Clasificacion de resenas y comentarios en ingles: el modelo devuelve una etiqueta binaria de sentimiento sobre entradas cortas, adecuado para moderacion o analisis de opinion en productos y redes sociales donde el coste por inferencia importa mas que la precision maxima.
- Enrutado de tickets de soporte: como clasificador ligero de polaridad, puede etiquetar quejas frente a feedback positivo antes de derivar a un agente humano o a un modelo mayor.
- Filtrado previo en pipelines de analisis de sentimiento: al ocupar un 38,8 % menos de parametros que el BERT-Base original, encaja en entornos con memoria limitada como paso de pre-clasificacion.
- Investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas de SVD truncado y LoRA healing frente a destilacion o cuantizacion, con telemetria completa en `compression_summary.json`.
- Docencia y prototipado de NeuralOps: el snippet de reconstruccion permite demostrar el flujo completo de comprimir, curar y cargar un modelo sin reentrenar desde cero.
- Evaluacion de trade-offs en produccion: la tabla Pareto de `k=256, 128, 64, 32` permite elegir el punto de compresion segun el presupuesto de precision y latencia del despliegue.
- Benchmark de infraestructura de inferencia: al ser un modelo pequeno y bien caracterizado, es util para medir throughput y latencia en GPUs consumer antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validation accuracy (checkpoint `k=256` con LoRA) | 75,80 % |
| GLUE SST-2 accuracy zero-shot (`k=256`, sin LoRA) | 59,52 % |
| Teacher baseline (`google-bert/bert-base-uncased` afinado en SST-2) | 91,63 % |
| Parity delta frente al profesor | -15,83 % |

Evaluacion Pareto multi-rango publicada por el autor (split de validacion SST-2, 872 muestras, RTX 3090):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Acc zero-shot | Acc con LoRA | Parity vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 75,80 % | -15,83 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 61,47 % | -30,16 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 50,92 % | -40,71 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 50,00 % | 68,12 % | -23,51 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 67 millones de parametros en fp32 el peso ronda los 268 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeno para RTX 3060, RTX 4060 o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas.
- Opciones de despliegue: la carga documentada es mediante `transformers` + `neuralops` (reconstruccion con `compress_model` y `load_state_dict`), o mediante `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` no es directamente compatible con esos motores sin conversion.
- Latencia y throughput estimados: no disponibles. El unico dato temporal es el coste de LoRA healing (45 segundos, 50 pasos en RTX 3090), que no es una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-swift-svd-sst2` (k=256) | 67,0 M | no disponible | 75,80 % | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor afinado SST-2) | 109,5 M | no disponible | 91,63 % | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, transformers |

La comparativa directa con DistilBERT no puede cerrarse con datos de la informacion disponible: ambos rondan los 66-67 millones de parametros, pero no se han proporcionado metricas de DistilBERT en SST-2 en este contexto. Frente al BERT-Base profesor, el checkpoint comprimido pierde 15,83 puntos de precision a cambio de un 38,8 % menos de parametros.

## Limitaciones y advertencias

- Caida de precision notable: 75,80 % frente al 91,63 % del profesor, lo que lo hace inadecuado para aplicaciones donde se exija precision cercana al estado del arte en SST-2.
- El resultado de 75,80 % esta declarado por el autor y marcado como `verified: false`; no hay verificacion independiente.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasmo o dominio fuera de resenas.
- Limitado al ingles: el vocabulario `bert-base-uncased` no cubre otros idiomas.
- Longitud de contexto no documentada en la model card; se asume la de BERT-Base pero no se declara explicitamente.
- Dependencia de la libreria NeuralOps: la carga requiere reconstruir el grafo comprimido con `compress_model` antes de aplicar el state dict, por lo que no es un checkpoint plug-and-play en `transformers` puro.
- El formato `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA horneados complica la conversion a GGUF u otros formatos de inferencia optimizada.
- Uso comercial permitido por la licencia MIT, pero la calidad del modelo en produccion debe validarse en el dominio concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-swift-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion SwiftSVDCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/swift_svd.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
