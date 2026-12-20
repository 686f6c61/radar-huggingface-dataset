# tahamajs/bert-comp-kronecker-tt-lora-sst2

## Resumen

`bert-comp-kronecker-tt-lora-sst2` es un checkpoint de `google-bert/bert-base-uncased` comprimido fisicamente mediante la tecnica `kronecker_tt_lora` del zoo de compresion de la libreria NeuralOps, y posteriormente recuperado con adaptadores LoRA tras la perdida de precision. Lo publica el usuario `tahamajs` en Hugging Face como parte de un catalogo experimental de modelos comprimidos orientados a investigacion sobre reduccion de parametros en transformers.

El modelo parte de BERT-Base (12 capas, dimension oculta 768, 109.483.778 parametros) afinado para clasificacion de sentimiento binaria en GLUE SST-2. Tras aplicar la descomposicion Kronecker-TT-LoRA con rango `k=256`, el checkpoint resultante conserva 38.741.762 parametros, lo que supone una reduccion del 64,61 % y una ratio de compresion fisica de 2,826x. Sobre esa version comprimida se aplico un "LoRA healing" de rango 8 durante 50 pasos para intentar recuperar parte de la precision perdida.

Su relevancia es fundamentalmente metodologica: documenta de forma transparente el coste en precision de una compresion agresiva (de 91,63 % a 62,73 % en SST-2) y sirve como referencia reproducible para estudiar tecnicas de descomposicion tensorial aplicadas a modelos de lenguaje pequenos. No es un modelo pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 38.741.762 (checkpoint comprimido); base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-Base estandar admite 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizer estandar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder bidireccional BERT-Base con 12 capas y dimension oculta 768, originalmente preentrenado por Google con enmascaramiento de tokens y prediccion de siguiente frase, y afinado para clasificacion binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `kronecker_tt_lora` (familia `tensor_decomp`, registro `COMPRESSOR_REGISTRY`) de NeuralOps, que descompone los tensores de pesos mediante una combinacion de factorizacion Kronecker y tren tensorial (TT) con rango `k=256`.

El proceso de compresion se evaluo en una GPU NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). Cuando la compresion zero-shot degradaba la precision mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplicaba un "LoRA healing" de rango 8 durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. Los rangos `k=128` y `k=64` fallaron con `FAIL_CRASH` durante la evaluacion; solo `k=256` y `k=32` produjeron checkpoints validos, y el empaquetado en este repositorio es el de `k=256`. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE SST-2.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) en ingles, con 2 etiquetas de salida.
- Inferencia de representaciones contextuales de frases cortas y medianas propias de BERT-Base.
- Tokenizacion WordPiece en minusculas mediante el vocabulario estandar de `bert-base-uncased`.
- Carga mediante la API de NeuralOps (`load_surgeried_model`) o reconstruyendo la topologia comprimida con `compress_model` y cargando el state dict.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint sirve como referencia reproducible para comparar tecnicas de descomposicion tensorial (Kronecker, TT, LoRA) sobre un mismo modelo base y medir el compromiso entre ratio de compresion y precision en SST-2.
- Docencia y formacion en tecnicas de reduccion de parametros: permite mostrar en un caso real el efecto de un "LoRA healing" tras una compresion agresiva (de 50,11 % zero-shot a 62,73 % tras healing).
- Validacion de pipelines de NeuralOps: util para comprobar que la reconstruccion de la topologia comprimida y la carga del state dict funcionan correctamente en un entorno de desarrollo.
- Analisis de sensibilidad al rango en descomposiciones Kronecker-TT: los datos publicados para `k=256`, `128`, `64` y `32` permiten estudiar que rangos son viables y cuales colapsan.
- Clasificacion de sentimiento en prototipos de bajo presupuesto: con 74,1 MB de pesos, puede desplegarse en entornos muy limitados cuando no se requiere alta precision.
- Benchmarking de tooling de compresion: util para comparar el rendimiento de distintas librerias de compresion sobre un modelo BERT estandar y un dataset publico bien conocido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| `bert-comp-kronecker-tt-lora-sst2` (k=256, con LoRA healing) | GLUE SST-2 (validacion) | Accuracy | 62,73 % |
| `bert-comp-kronecker-tt-lora-sst2` (k=256, zero-shot) | GLUE SST-2 (validacion) | Accuracy | 50,11 % |
| `bert-comp-kronecker-tt-lora-sst2` (k=32, con LoRA healing) | GLUE SST-2 (validacion) | Accuracy | 50,92 % |
| Teacher baseline (`bert-base-uncased` afinado) | GLUE SST-2 (validacion) | Accuracy | 91,63 % |

La diferencia respecto al modelo profesor es de -28,90 puntos porcentuales en el checkpoint empaquetado y de -40,71 puntos en la variante `k=32`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 74,1 MB en disco y el repositorio completo 0,2 GB; con 38,7 millones de parametros en fp32 se necesitan aproximadamente 155 MB de VRAM para los pesos, mas el overhead de activaciones (del orden de unos cientos de MB para secuencias de hasta 512 tokens).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; el autor evaluo la compresion en una NVIDIA GeForce RTX 3090 (24 GB), pero no es necesaria para inferencia.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna (RTX 20/30/40, GTX 16xx, incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; el despliegue documentado es mediante la libreria NeuralOps y `transformers` con reconstruccion de la topologia comprimida.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-kronecker-tt-lora-sst2` (k=256) | 38,7 M | no disponible | 62,73 % | MIT | Hugging Face (84 descargas) |
| `google-bert/bert-base-uncased` (teacher afinado) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased (referencia) | 66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa directa con otros modelos comprimidos de BERT no esta disponible en la informacion proporcionada. Frente al modelo profesor, el checkpoint ofrece una reduccion de 2,83x en parametros a cambio de una perdida de 28,9 puntos de precision en SST-2.

## Limitaciones y advertencias

- Precision muy inferior al modelo profesor: 62,73 % frente a 91,63 % en GLUE SST-2, lo que lo hace inadecuado para uso en produccion.
- Solo soporta ingles; no hay capacidades multilingues.
- La evaluacion se realizo sobre 872 muestras de validacion de SST-2, un conjunto pequeno; los resultados no estan verificados de forma independiente.
- Los rangos `k=128` y `k=64` fallaron con `FAIL_CRASH` durante la evaluacion, lo que indica que la tecnica de compresion no es estable en todo el rango de hiperparametros.
- El checkpoint requiere reconstruir la topologia comprimida con NeuralOps antes de cargar el state dict; no es un modelo `transformers` estandar cargable con `AutoModelForSequenceClassification.from_pretrained` directamente.
- El "LoRA healing" se aplico con un presupuesto de solo 45 segundos y 50 pasos, por lo que la recuperacion de precision es limitada.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0 y sus terminos deben respetarse.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si existe riesgo de clasificaciones erroneas sistematicas dado el bajo rendimiento.
- El repositorio tiene solo 84 descargas y 1 like; no hay evidencia de uso extendido ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-kronecker-tt-lora-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `kronecker_tt_lora`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/kronecker_tt_lora.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
