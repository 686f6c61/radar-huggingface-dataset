# tahamajs/bert-comp-huffman-coder-sst2

## Resumen

`tahamajs/bert-comp-huffman-coder-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768), afinado sobre GLUE SST-2 y empaquetado con el motor de compresión `huffman_coder` (`HuffmanCompressor`) de la librería NeuralOps. El autor lo publica como parte de un "compressor zoo" orientado a estudiar compresión de modelos y recuperación mediante LoRA.

El interés del repositorio es metodológico más que de rendimiento: sirve como referencia de una tubería de compresión y evaluación multi-rango (`k=256, 128, 64, 32`) sobre un modelo base conocido, con telemetría reproducible en `compression_summary.json`. En el rango serializado (`k=32`) la compresión física es de 1.00x, es decir, no se reduce el número de parámetros (109.483.778, reducción del 0,00 %), y la precisión en la partición de validación de SST-2 es del 91,51 % frente al 91,63 % del modelo profesor.

Se trata, por tanto, de un clasificador binario de sentimiento (0 = negativo, 1 = positivo) con licencia MIT, pensado para ejecutarse con la librería `neuralops` y reconstruir la topología comprimida antes de cargar los pesos, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimension oculta 768), cabeza de clasificacion de secuencia con 2 etiquetas |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (modelo base BERT: 512 tokens) |
| Tipos de cuantizacion | Compresion `huffman_coder` (`HuffmanCompressor`, familia `quantization`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); assets de tokenizador BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

Datos adicionales del repositorio: tamano aproximado de 0,2 GB, libreria `neuralops`, pipeline `text-classification`, rango de compresion serializado `k=32`, ratio de compresion fisica 1,00x (0,0 % de ahorro) y pesos empaquetados de 208,9 MB.

## Arquitectura y entrenamiento

La arquitectura subyacente es `google-bert/bert-base-uncased`: un transformer encoder de 12 capas con 768 dimensiones ocultas y 109.483.778 parametros, sobre el que se anade una cabeza de clasificacion binaria para SST-2. El checkpoint parte de un modelo ya afinado en GLUE SST-2 y se procesa con el compresor `huffman_coder` de NeuralOps, un perfilador y simulador de compresion por entropia a nivel de modelo. La evaluacion se hizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras).

El procedimiento de NeuralOps evalua cuatro rangos (`k=256, 128, 64, 32`) y aplica "LoRA healing" (LoRA de rango `r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresion zero-shot degrada la precision mas de un 2,0 % junto con una reduccion superior a 1,10x. En este modelo no se activo ninguna de esas condiciones: en los cuatro rangos el ratio fisico es 1,00x, la precision zero-shot es 91,51 % y el campo `LoRA Recovery Applied` figura como `False`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (irrelevante en un clasificador de este tipo).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (GLUE SST-2): salida de 2 clases, 0 = negativo y 1 = positivo.
- Inferencia sobre texto corto y medio en ingles con el tokenizador `bert-base-uncased`.
- Integracion con la libreria `neuralops` mediante `compress_model` y `load_surgeried_model`.
- Reconstruccion de topologia comprimida antes de cargar el state dict (carga con `strict=False`).
- Telemetria de compresion reproducible a traves de `compression_summary.json`.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por texto y, al ser un BERT-base de 109 M de parametros, puede procesar lotes grandes en GPU de gama media con latencia baja.
- Moderacion de contenido y triaje de opiniones: clasificar rapidamente comentarios como positivos o negativos para priorizar revision humana o enrutar tickets.
- Monitorizacion de marca en redes sociales: puntuar menciones en ingles y agregar la polaridad por periodo para detectar cambios de tendencia.
- Filtrado previo en pipelines de datos: descartar o etiquetar resenas negativas antes de alimentar un sistema de analitica o un modelo mayor.
- Investigacion en compresion de modelos: usar el checkpoint y su `compression_summary.json` como referencia reproducible para comparar tecnicas de cuantizacion y compresion por entropia sobre un mismo modelo base.
- Validacion de infraestructura de despliegue: al ser un modelo pequeno y bien conocido, sirve como prueba de humo para verificar pipelines de inferencia (transformers, ONNX, servidores de clasificacion) antes de pasar a modelos mayores.
- Benchmark interno de regresion: comparar la precision de 91,51 % en SST-2 frente a versiones propias del mismo BERT para detectar degradaciones tras cambios en el preprocesado o en el tokenizador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| bert-comp-huffman-coder-sst2 | GLUE SST-2 | validation | Accuracy | 91,51 % |

Evaluacion multi-rango reportada por el autor (RTX 3090, 872 muestras de validacion de SST-2):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,51 % | 91,51 % | -0,12 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,51 % | 91,51 % | -0,12 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,51 % | 91,51 % | -0,12 % |
| 32 (serializado) | 1,00x | 109.483.778 (-0,0 %) | 91,51 % | 91,51 % | -0,12 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 0,45 GB de pesos (109,5 M de parametros x 4 bytes), mas activaciones; en FP16/BF16, unos 0,22 GB de pesos. El repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en precision reducida; el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo queda muy por debajo de esa capacidad.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, GTX 1660 o incluso CPU para lotes pequenos.
- Opciones de despliegue: la ruta documentada es `transformers` + `neuralops` (`compress_model` y `load_surgeried_model`); al ser un BERT-base estandar en topologia, tambien es exportable a formatos habituales (ONNX, TorchScript) una vez reconstruido el modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un BERT-base de 109 M de parametros en GPU moderna se espera del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-comp-huffman-coder-sst2 | 109.483.778 | No disponible (base BERT: 512) | 91,51 % (declarado, no verificado) | MIT | Hugging Face, requiere `neuralops` |
| google-bert/bert-base-uncased (profesor citado) | 109.483.778 | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, transformers |
| DistilBERT-base-uncased afinado en SST-2 | ~66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| RoBERTa-base afinado en SST-2 | ~125 M | 512 | No disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa se limita a parametros, contexto, licencia y disponibilidad porque la informacion proporcionada solo incluye la metrica de este checkpoint y la referencia del profesor.

## Limitaciones y advertencias

- Solo ingles: el tokenizador y el afinado corresponden a `bert-base-uncased` y a SST-2, por lo que el rendimiento fuera del ingles no esta garantizado.
- Clasificacion binaria de sentimiento: no genera texto, no responde preguntas y no admite instrucciones; cualquier otro uso requiere reentrenamiento de la cabeza.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos sarcasticos, negaciones complejas o dominios alejados de resenas de cine.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al heredar el preentrenamiento de `bert-base-uncased`, puede reproducir sesgos de genero, raza o dominio presentes en los datos de origen.
- La compresion aplicada no reduce parametros (ratio 1,00x), por lo que no debe esperarse ahorro de memoria ni de latencia respecto al BERT-base original.
- El checkpoint no se carga con `AutoModelForSequenceClassification.from_pretrained` de forma directa: hay que reconstruir la topologia con `neuralops` y cargar el state dict con `strict=False`, lo que anade una dependencia externa y un paso extra de integracion.
- La metrica de 91,51 % esta marcada como `verified: false` en el `model-index`; conviene reproducirla antes de usarla como referencia en produccion.
- Licencia MIT: permite uso comercial, pero se recomienda revisar tambien la licencia del modelo base (Apache 2.0) y las condiciones de la libreria NeuralOps.
- El repositorio tiene un uso muy bajo (51 descargas, 0 likes) y no consta validacion independiente de la tuberia de compresion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-huffman-coder-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/huffman_coder.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
