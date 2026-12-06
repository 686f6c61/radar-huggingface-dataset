# tahamajs/bert-comp-huffman-coder-sst2

## Resumen

`tahamajs/bert-comp-huffman-coder-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado para clasificacion de sentimiento en GLUE SST-2 y posteriormente procesado con el motor de compresion `huffman_coder` (`HuffmanCompressor`) de la libreria NeuralOps. Lo publica el usuario tahamajs como parte de un zoo de modelos comprimidos y "sanados" con LoRA, orientado a estudiar el compromiso entre ratio de compresion y precision downstream en tareas de clasificacion de texto.

El modelo resuelve una tarea concreta: clasificacion binaria de sentimiento (positivo/negativo) en resenas en ingles. Su interes no esta en la tarea en si, sino en el metodo: demuestra el uso de un perfilador de entropia Huffman a nivel de modelo y de una rutina de recuperacion con LoRA cuando la compresion degrada la precision. En este caso concreto, el checkpoint empaquetado corresponde al rango `k=32` y no aplica recuperacion LoRA (`LoRA Recovery Applied: False`).

Arquitecturalmente es un transformer encoder BERT-Base de 12 capas y dimension oculta 768, con 109.483.778 parametros. El resultado declarado es 91,51% de accuracy en la particion de validacion de GLUE SST-2 (872 muestras), frente al 91,63% del modelo profesor, una diferencia de -0,12 puntos. El ratio de compresion fisica declarado es 1,00x, es decir, sin reduccion real de parametros en el checkpoint publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | Compresion por entropia Huffman (`huffman_coder`); no se detallan otros formatos de cuantizacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch), `config.json`, `compression_summary.json`, assets de tokenizer BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La base es BERT-Base uncased, un transformer encoder bidireccional de 12 capas, 768 dimensiones ocultas y 109.483.778 parametros, preentrenado por Google y afinado aqui para clasificacion de secuencias con dos etiquetas sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `huffman_coder` de NeuralOps, que actua como perfilador y simulador de compresion por entropia a nivel de modelo, y se serializa el resultado con `compression_method: "huffman_coder"` y `compression_rank: 32` en la configuracion.

El pipeline de NeuralOps evalua varios rangos (`k=256, 128, 64, 32`) sobre la particion de validacion de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090. La politica de recuperacion aplica LoRA con `r=8`, 50 pasos y `lr=2e-4` (presupuesto de 45 segundos) solo cuando la compresion zero-shot degrada mas de 2,0 puntos de accuracy y reduce mas de 1,10x. En este modelo no se activo esa recuperacion: los cuatro rangos reportan identico resultado (91,51% zero-shot y 91,51% tras healing), lo que sugiere que el compresor no produjo una reduccion efectiva de parametros en esta configuracion. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto de resenas.
- Clasificacion de secuencias cortas y medias propio de BERT-Base (hasta 512 tokens en el modelo base).
- Inferencia en modo evaluacion (`model.eval()`) con logits de dos clases.
- Carga mediante `transformers` (`BertForSequenceClassification`) reconstruyendo primero la topologia comprimida con `compress_model`.
- Carga simplificada mediante la API `load_surgeried_model` de NeuralOps Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento de resenas de producto en ingles: el modelo clasifica cada resena como positiva o negativa; es adecuado por su precision del 91,51% en SST-2 y su bajo coste computacional frente a modelos generativos.
- Moderacion de comentarios y feedback de usuarios: permite filtrar automaticamente opiniones negativas en volumen alto con un modelo de 109M de parametros que se ejecuta en CPU o GPU modesta.
- Monitorizacion de reputacion de marca: procesar menciones y resenas en ingles por lotes para agregar sentimiento a lo largo del tiempo.
- Enrutado previo en pipelines de NLP: usar la salida de sentimiento como senal para decidir si un texto requiere revision humana o un modelo mayor.
- Investigacion sobre compresion de modelos: servir como punto de referencia reproducible para comparar el motor `huffman_coder` de NeuralOps con otras tecnicas de cuantizacion o poda.
- Benchmarking de infraestructura: al ser un BERT-Base estandar, sirve para medir latencia y throughput de despliegues (vLLM, TGI, ONNX Runtime) en tareas de clasificacion.
- Educacion y prototipado: ejemplo minimo de carga de un checkpoint comprimido con NeuralOps y de inferencia con `transformers`.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint publicado, `k=32`) | 91,51% |
| GLUE SST-2, validacion, accuracy (profesor BERT-Base) | 91,63% |
| Diferencia frente al profesor | -0,12 puntos |
| Muestras de evaluacion | 872 |

Evaluacion multi-rango declarada por el autor:

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras healing | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0%) | 91,51% | 91,51% | -0,12% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 91,51% | 91,51% | -0,12% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 91,51% | 91,51% | -0,12% |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0%) | 91,51% | 91,51% | -0,12% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 0,44 GB solo para pesos (109,5M parametros x 4 bytes), mas activaciones y overhead; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En FP16/BF16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso CPU para lotes pequenos. El autor reporta evaluacion en NVIDIA GeForce RTX 3090 (24 GB), muy por encima de lo necesario.
- Cabe en GPU consumer: si, practicamente en cualquiera con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con reconstruccion previa via NeuralOps (`compress_model`), API `load_surgeried_model` de NeuralOps Hub, y exportacion a ONNX Runtime o TorchScript para servir clasificacion. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-huffman-coder-sst2` | 109,5M | no disponible (base BERT: 512) | 91,51% (declarado) | MIT | Hugging Face, libreria NeuralOps |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,5M | 512 | 91,63% (declarado por el autor) | Apache 2.0 (modelo base) | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, transformers |
| `roberta-base` afinado en SST-2 | 125M | 512 | no disponible en la informacion proporcionada | MIT (modelo base) | Hugging Face, transformers |

La comparativa se limita a arquitecturas encoder de tamano similar; no se dispone de resultados homogeneos de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado no logra reduccion real de parametros (ratio 1,00x, -0,0%), por lo que no aporta beneficio de tamano frente al modelo base; su valor es principalmente metodologico.
- La precision declarada (91,51%) procede del autor y figura como no verificada (`verified: false`) en el model-index.
- Solo soporta ingles; no es adecuado para clasificacion de sentimiento en castellano u otros idiomas.
- Es un modelo de clasificacion binaria: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas en textos ironicos, sarcasticos, dominios muy distintos a resenas o entradas fuera de distribucion.
- Sesgos heredados de BERT-Base y de SST-2 (resenas de cine en ingles), incluidos sesgos demograficos y de dominio.
- La carga requiere reconstruir la topologia comprimida con `compress_model` antes de cargar el state dict; un `from_pretrained` directo con `transformers` puede fallar o dar resultados incorrectos.
- La licencia MIT se aplica al checkpoint publicado; conviene revisar las condiciones del modelo base y del dataset GLUE SST-2 para uso comercial.
- El codigo de NeuralOps y la API `load_surgeried_model` deben auditarse antes de usarlos en produccion, dado que el ecosistema es reciente y con pocas descargas (93 en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-huffman-coder-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/huffman_coder.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
