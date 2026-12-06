# tahamajs/bert-comp-kmeans-quantize-sst2

## Resumen

bert-comp-kmeans-quantize-sst2 es un checkpoint comprimido de google-bert/bert-base-uncased, afinado para clasificacion de sentimiento en GLUE SST-2 y comprimido mediante la tecnica kmeans_quantize (kmeans_factory) de la libreria NeuralOps. Lo publica el autor tahamajs como parte de un zoo de modelos comprimidos y "curados" con LoRA. El objetivo es demostrar que se puede reducir drasticamente el numero de parametros de un transformer encoder manteniendo la precision downstream.

Parte de un BERT-base (109.483.778 parametros, 12 capas, dimension oculta 768) y lo reduce a 24.567.554 parametros, lo que supone una reduccion del 77,56% y un ratio de compresion fisica de 4,456x. El checkpoint empaquetado corresponde al rank de cuantizacion k=32, seleccionado como showcase tras una evaluacion Pareto multi-rank (k=256, 128, 64 y 32).

La relevancia actual esta en el angulo de eficiencia: un encoder de clasificacion de 209 MB que alcanza 91,74% de accuracy en la validacion de SST-2, ligeramente por encima del baseline del profesor (91,63%). Es un modelo especializado, de un unico idioma (ingles) y una unica tarea (clasificacion binaria de sentimiento), pensado para despliegues con restricciones de memoria o latencia mas que para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), con cuantizacion por clustering KMeans de pesos |
| Parametros totales | 24.567.554 (comprimido); profesor original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de bert-base-uncased, 512 tokens) |
| Tipos de cuantizacion | kmeans_quantize (kmeans_factory, clustering 1D Lloyd-Max vectorizado con estimacion de gradiente STE) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado), config.json, compression_summary.json, assets de tokenizer bert-base-uncased |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, preentrenado por Google y afinado para clasificacion binaria en GLUE SST-2. Sobre ese checkpoint se aplica la compresion kmeans_quantize de NeuralOps, que sustituye los pesos por centroides de clustering KMeans (Lloyd-Max 1D vectorizado) con estimacion de gradiente mediante straight-through estimator. El resultado es un modelo con 24.567.554 parametros (reduccion del 77,56%, ratio 4,456x).

El proceso de evaluacion cubre cuatro ranks (k=256, 128, 64 y 32), todos con el mismo recuento de parametros comprimidos (24.567.554) y el mismo ratio fisico de 4,46x. La model card indica que cuando la compresion zero-shot degrada la precision mas de un 2,0% con una reduccion superior a 1,10x, NeuralOps aplica "LoRA healing" dirigido (r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos). En este checkpoint el campo "LoRA Recovery Applied" figura como False, y la precision zero-shot ya coincide con la final (91,74%). La evaluacion fisica se realizo en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de SST-2 (872 muestras).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, tarea para la que fue afinado en GLUE SST-2.
- Extraccion de representaciones contextuales de texto en ingles (encoder BERT-base subyacente).
- Inferencia de baja huella de memoria gracias a la compresion 4,456x (209 MB de pesos).
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning.
- Capacidades multilingues: solo ingles.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Moderacion de comentarios en ingles: clasificar rapidamente opiniones de usuarios en positivas o negativas para priorizar revision humana, aprovechando el bajo coste de inferencia del modelo comprimido.
- Analisis de sentimiento en resenas de producto: procesar lotes de resenas en ingles con un encoder de 24,5 M de parametros que cabe en cualquier GPU consumer y ofrece latencia baja.
- Enrutamiento de tickets de soporte: usar la prediccion de sentimiento como senal para escalar tickets negativos a agentes humanos, integrándolo en un pipeline de NLP ligero.
- Clasificacion en dispositivos con memoria limitada: desplegar el modelo en entornos edge o instancias CPU pequenas gracias a sus 209 MB de pesos y su reduccion del 77,56% de parametros.
- Filtrado previo en pipelines de datos: etiquetar grandes volumenes de texto en ingles como paso de preprocesado antes de modelos mayores, reduciendo coste computacional.
- Baseline de investigacion en compresion de modelos: servir como referencia reproducible para comparar tecnicas de cuantizacion (KMeans frente a otras) sobre BERT-base en SST-2.
- Deteccion de polaridad en redes sociales: clasificar menciones o posts en ingles para dashboards de monitorizacion de marca con throughput alto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente, campo "verified": false).

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation) | Accuracy | 91,74% |

Comparativa interna de ranks declarada por el autor (evaluacion fisica en RTX 3090, split de validacion SST-2, 872 muestras):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada | Delta vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 4,46x | 24.567.554 (-77,6%) | 91,74% | 91,74% | +0,11% |
| 128 | 4,46x | 24.567.554 (-77,6%) | 91,74% | 91,74% | +0,11% |
| 64 | 4,46x | 24.567.554 (-77,6%) | 91,74% | 91,74% | +0,11% |
| 32 (checkpoint publicado) | 4,46x | 24.567.554 (-77,6%) | 91,74% | 91,74% | +0,11% |

Nota: los cuatro ranks muestran identicos recuento de parametros y precision en la model card, lo que conviene tratar con cautela hasta verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 24,5 M de parametros (unos 98 MB de pesos); el repo ocupa 209 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobradamente pequeno para GPUs menores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: la carga requiere la libreria NeuralOps (neuralops.hub.load_surgeried_model o reconstruccion via compress_model) ademas de PyTorch y transformers; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-kmeans-quantize-sst2 | 24,5 M (comprimido) | no disponible (heredado 512) | 91,74% | MIT | Hugging Face (libreria neuralops) |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 | 91,63% (declarado) | Apache 2.0 | Hugging Face (transformers) |
| DistilBERT-base-uncased | 66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face (transformers) |

La comparativa con DistilBERT se ofrece como referencia de categoria (encoder comprimido para clasificacion), pero no se dispone de su resultado SST-2 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un unico idioma (ingles) y una unica tarea (clasificacion binaria de sentimiento); no es un modelo generalista.
- Riesgo de sesgo heredado de bert-base-uncased y del dataset SST-2 (resenas de pelicula), que puede no generalizar a otros dominios.
- Riesgo de alucinacion no aplica a generacion, pero si de clasificaciones erroneas en textos fuera de dominio o con sarcasmo/ironia.
- La carga no es directa con transformers: requiere reconstruir la topologia de compresion con NeuralOps antes de cargar el state dict (strict=False), lo que anade complejidad de despliegue.
- Los resultados de benchmark estan declarados por el autor y no verificados de forma independiente (verified: false); los cuatro ranks muestran metricas identicas, lo que conviene validar.
- Licencia MIT permite uso comercial, pero el modelo base google-bert/bert-base-uncased esta bajo Apache 2.0; conviene revisar ambas.
- Longitud de contexto no documentada explicitamente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-kmeans-quantize-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion kmeans_quantize: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/kmeans_quantize.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
