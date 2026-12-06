# tahamajs/bert-comp-nmf-compressor-sst2

## Resumen

bert-comp-nmf-compressor-sst2 es un checkpoint comprimido de google-bert/bert-base-uncased, ajustado previamente a la tarea de clasificacion de sentimiento GLUE SST-2 y comprimido fisicamente mediante la tecnica NMFCompressor de la libreria NeuralOps. El autor, tahamajs, empaqueta el modelo como parte de un zoo de modelos comprimidos y "curados" con LoRA, orientado a estudiar el compromiso entre ratio de compresion y precision en tareas de clasificacion de texto.

El modelo parte de los 109.483.778 parametros del BERT-Base original (12 capas, dimension oculta 768) y los reduce a 67.016.450 parametros en el rango de descomposicion k=256, lo que supone una reduccion del 38,79 % (ratio de compresion fisica de 1,634x). Sobre esa topologia comprimida se aplica un ajuste LoRA de recuperacion (r=8, 50 pasos, lr=2e-4) para mitigar la perdida de precision provocada por la compresion de bajo rango.

La relevancia del modelo es fundamentalmente metodologica: demuestra un flujo de compresion fisica de pesos con descomposicion no negativa (NMF) y reparacion posterior mediante LoRA, evaluado en un split de validacion de 872 muestras. No es un modelo de proposito general ni compite con BERT-Base en precision: su interes esta en servir de referencia reproducible para investigacion sobre compresion de modelos y en su integracion con el ecosistema NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimension oculta 768, con capas lineales comprimidas por NMF de bajo rango |
| Parametros totales | 67.016.450 (checkpoint comprimido en k=256); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado); assets de tokenizer en vocab.txt, tokenizer.json, tokenizer_config.json |
| Libreria | neuralops |
| Compresor | NMFCompressor (familia low_rank), clave de registro nmf_compressor |
| Rango de compresion (k) | 256 |
| Ratio de compresion | 1,634x (-38,79 % de parametros) |
| Recuperacion LoRA | si (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) |
| Tamano del repositorio | 0,3 GB |
| Pesos empaquetados | 289,9 MB |

## Arquitectura y entrenamiento

El modelo base es BERT-Base uncased, un transformer encoder de 12 capas y 768 dimensiones ocultas preentrenado por Google. Sobre ese checkpoint se realizo un ajuste supervisado en GLUE SST-2 (clasificacion binaria de sentimiento), alcanzando una precision de referencia del 91,63 % en validacion (linea base del profesor). Posteriormente se aplico el compresor NMFCompressor, que descompone las magnitudes de las capas lineales en factores de bajo rango no negativos preservando el patron de signo del peso original. La compresion se materializa fisicamente: el checkpoint empaquetado contiene los factores de bajo rango ya integrados, no una mascara sobre los pesos originales.

La evaluacion se realizo sobre el split de validacion de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Se exploraron cuatro rangos (k=256, 128, 64 y 32). Cuando la compresion en zero-shot degradaba la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplicaba un ajuste LoRA dirigido (r=8, 50 pasos, lr=2e-4) para recuperar parte del rendimiento. El checkpoint publicado corresponde al rango k=256, seleccionado como punto de Pareto por equilibrar ratio de compresion y precision curada. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de GLUE SST-2 ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0=negativo, 1=positivo) sobre texto de entrada.
- Generacion de logits de clasificacion mediante la cabeza BertForSequenceClassification con num_labels=2.
- Inferencia en modo evaluacion (model.eval()) con pesos comprimidos y adaptadores LoRA integrados.
- Carga directa desde Hugging Face Hub mediante la API universal load_surgeried_model de NeuralOps, que devuelve modelo y tokenizer en una linea.
- Reconstruccion manual de la topologia comprimida con compress_model y carga del state dict con strict=False.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles (vocabulario bert-base-uncased).
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificacion.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto en positivo o negativo con una precision declarada del 81,19 % en SST-2, adecuada para triaje automatizado donde no se requiere maxima precision.
- Filtrado previo en pipelines de moderacion de contenido: dado su reducido tamano (67 M de parametros, 289,9 MB de pesos), puede desplegarse en entornos con recursos limitados para descartar rapidamente texto claramente negativo o positivo antes de pasar a un modelo mayor.
- Investigacion sobre compresion de modelos: sirve como referencia reproducible para comparar la tecnica NMFCompressor frente a otras estrategias de bajo rango, ya que el repositorio incluye compression_summary.json con telemetria de los cuatro rangos evaluados.
- Docencia y experimentacion con LoRA: el flujo completo (compresion, evaluacion zero-shot, ajuste LoRA de recuperacion) esta documentado y es replicable en una unica GPU consumer de 24 GB, lo que lo hace util para cursos de eficiencia de modelos.
- Prototipado rapido de clasificadores de sentimiento: la carga en una linea con load_surgeried_model permite integrar el modelo en notebooks o scripts de validacion sin gestion manual de la topologia comprimida.
- Benchmarking de infraestructura de inferencia: al ser un modelo pequeno y de licencia MIT, puede usarse para medir latencia y throughput de frameworks de despliegue en tareas de clasificacion de texto sin incurrir en costes de modelos grandes.
- Estudio del compromiso precision/compresion: los cuatro puntos de Pareto (k=256, 128, 64, 32) permiten analizar como degrada la precision al aumentar el ratio de compresion, con datos de 872 muestras por configuracion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision curada (LoRA) | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (publicado) | 1,63x | 67.016.450 (-38,8 %) | 69,61 % | 81,19 % | -10,44 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 51,61 % | 75,92 % | -15,71 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 50,92 % | 78,56 % | -13,07 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,92 % | 76,95 % | -14,68 % |

Metrica oficial del model-index: accuracy de 81,19 en GLUE SST-2, split validation, tarea text-classification, no verificada. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 289,9 MB en precision original; en FP32 requiere aproximadamente 0,3 GB de pesos mas activaciones, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 de 24 GB, pero el modelo no necesita esa capacidad.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos diez anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la carga esta pensada para la libreria NeuralOps (load_surgeried_model) o mediante transformers con reconstruccion manual de la topologia comprimida; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-nmf-compressor-sst2 (k=256) | 67.016.450 | no disponible | 81,19 % (declarado) | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor ajustado a SST-2) | 109.483.778 | 512 tokens | 91,63 % (declarado como linea base) | Apache 2.0 | Hugging Face |
| bert-comp-nmf-compressor-sst2 (k=32) | 29.857.538 | no disponible | 76,95 % (declarado) | MIT | Hugging Face |

La comparativa se limita a las variantes del propio zoo NeuralOps y al modelo profesor, ya que la informacion proporcionada no incluye datos de otros modelos de compresion comparables (por ejemplo, destilaciones de BERT o variantes podadas). No disponible para alternativas externas.

## Limitaciones y advertencias

- Perdida de precision significativa: el checkpoint publicado rinde 10,44 puntos por debajo del profesor en SST-2 (81,19 % frente a 91,63 %), lo que puede ser inaceptable en produccion donde se exija alta exactitud.
- Resultados no verificados: la metrica de 81,19 % procede del model-index del autor y no ha sido validada de forma independiente.
- Evaluacion limitada: solo se evaluo en el split de validacion de GLUE SST-2 con 872 muestras; no hay datos de otros dominios, tareas o idiomas.
- Idioma restringido al ingles: el vocabulario y el ajuste son de bert-base-uncased; el rendimiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea en textos ambiguos, sarcasticos o de dominio alejado del corpus SST-2 (resenas de peliculas).
- Sesgos heredados del modelo base y del dataset SST-2, no documentados ni mitigados en la informacion disponible.
- Dependencia de la libreria NeuralOps: la carga correcta requiere reconstruir la topologia comprimida con compress_model antes de cargar el state dict con strict=False; un uso incorrecto puede producir pesos sin cargar de forma silenciosa.
- Licencia MIT permite uso comercial, pero el modelo base google-bert/bert-base-uncased esta bajo Apache 2.0, cuyas condiciones deben respetarse igualmente.
- No apto para generacion de texto, agentes, tool calling ni tareas multimodales.
- Sin garantias de mantenimiento: el repositorio tiene 104 descargas y 0 likes, y no se documenta soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-nmf-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor NMF: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/nmf_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
