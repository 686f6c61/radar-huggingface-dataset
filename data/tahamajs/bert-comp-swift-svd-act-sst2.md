# tahamajs/bert-comp-swift-svd-act-sst2

## Resumen

`tahamajs/bert-comp-swift-svd-act-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y posteriormente comprimido mediante el motor `swift_svd_act` (`SwiftSVDActivationCompressor`) de la libreria NeuralOps. El modelo pertenece al "Compressed & LoRA-Healed Model Zoo" del autor y se publica como ejemplo de compresion fisica de pesos con rango Pareto-seleccionado `k=32`.

La compresion sustituye las capas densas `nn.Linear`/`Conv1D` por modulos factorizados `SVDLinear`, reduciendo el recuento de parametros a 29.859.842 (-72,73 %, ratio de compresion fisica 3,67x) y el tamano del repositorio a unos 0,1 GB. Tras la compresion se aplica un "healing" con LoRA de rango 8 (50 pasos, lr=2e-4, presupuesto de 45 s) para intentar recuperar exactitud.

El resultado es relevante como caso de estudio negativo: la exactitud final en SST-2 es del 50,92 % frente al 91,63 % del profesor original, es decir, una perdida de paridad de -40,71 puntos, practicamente equivalente a un clasificador binario aleatorio. Es util para investigar limites de la compresion agresiva por SVD y para reproducir la metodologia de evaluacion multi-rango (k=256, 128, 64, 32) de NeuralOps, no para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768, con capas lineales factorizadas por SVD (`SVDLinear`) |
| Parametros totales | 29.859.842 en el checkpoint comprimido (modelo base: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base usa 512 tokens, pero no se declara en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones de ocultacion, afinado previamente para clasificacion de sentimiento binaria en GLUE SST-2 (etiquetas 0=negativo, 1=positivo). Sobre ese checkpoint se aplica el compresor `SwiftSVDActivationCompressor`: captura covarianzas cruzadas empiricas entrada-salida sobre datos de calibracion, deriva subespacios alineados con las activaciones, proyecta los pesos sobre el subespacio principal de activacion y sustituye cada capa densa por un modulo factorizado de rango `k`.

El checkpoint serializado corresponde al rango `k=32`, con ratio fisico de 3,67x y reduccion del 72,7 % de parametros. Cuando la compresion zero-shot degrada la exactitud mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un healing con LoRA de rango 8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. La evaluacion fisica se realizo en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). No se informa del numero de tokens de entrenamiento, de la composicion del dataset de calibracion ni de si hubo RLHF/DPO (no aplicable en un clasificador).

## Capacidades

- Clasificacion de texto binaria de sentimiento (positivo/negativo) en ingles, con salida de logits de dos clases.
- Inferencia sobre frases cortas y medias tokenizadas con el vocabulario `bert-base-uncased`.
- Ejecucion en CPU y GPU sin requisitos especiales gracias al reducido numero de parametros del checkpoint comprimido.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles (modelo `uncased`, sin normalizacion de mayusculas en el vocabulario).
- Capacidad predictiva efectivamente degradada: 50,92 % de exactitud en SST-2, cercana al azar.

## Casos de uso

- Estudio de compresion de modelos: reproducir el pipeline `swift_svd_act` con rango `k=32` sobre BERT-base y comparar la curva de exactitud frente a los rangos 256, 128 y 64 documentados en la model card.
- Investigacion sobre "healing" con LoRA: evaluar si un ajuste LoRA de rango 8 y 50 pasos recupera exactitud tras una compresion agresiva, usando este checkpoint como referencia negativa.
- Benchmarking de metodologias de compresion: servir como punto de comparacion para tecnicas alternativas (destilacion, pruning estructurado, cuantizacion) frente a la factorizacion SVD alineada con activaciones.
- Docencia y divulgacion: ilustrar en un curso o articulo el impacto de reducir un 72,7 % de parametros en un clasificador BERT sin un proceso de recuperacion adecuado.
- Validacion de infraestructura de despliegue: probar la carga de checkpoints comprimidos con `neuralops.hub.load_surgeried_model` y la reconstruccion del grafo `SVDLinear` en entornos de CI.
- Pruebas de regresion de la libreria NeuralOps: verificar que `compress_model` con `{"method": "swift_svd_act", "rank": 32}` reconstruye la topologia y carga el state dict con `strict=False`.
- No es adecuado para analisis de sentimiento real en produccion, atencion al cliente ni moderacion de contenido, dado su nivel de exactitud cercano al aleatorio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint `k=32` con LoRA healing) | 50,92 % |
| GLUE SST-2 Validation Accuracy (zero-shot, `k=32`) | 49,08 % |
| GLUE SST-2 Validation Accuracy (profesor `bert-base-uncased` afinado) | 91,63 % |
| Delta de paridad frente al profesor | -40,71 % |

Evaluacion multi-rango declarada por el autor (RTX 3090, 872 muestras de validacion de SST-2):

| Rango `k` | Ratio fisico | Parametros comprimidos (reduccion) | Exactitud zero-shot | Exactitud con healing |
|---|---|---|---|---|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 49,08 % | 50,92 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 49,20 % | 50,92 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 49,08 % | 50,92 % |
| 32 (checkpoint publicado) | 3,67x | 29.859.842 (-72,7 %) | 49,08 % | 50,92 % |

No hay mas resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido de 29,86 M de parametros (unos 120 MB de pesos) mas activaciones y tokenizer; el modelo base sin comprimir rondaria 0,44 GB en fp32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4060 o incluso GTX 1650.
- Cabe en GPU consumer y tambien en CPU: la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI. La carga requiere reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model` antes de aplicar el state dict; tambien existe la API `neuralops.hub.load_surgeried_model`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo indica que el presupuesto de healing LoRA fue de 45 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-swift-svd-act-sst2` | 29,86 M (comprimido, k=32) | No disponible | 50,92 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor de referencia) | 109,48 M | 512 tokens (modelo base) | 91,63 % (segun el autor) | Apache 2.0 (modelo base) | Hugging Face |
| Otros checkpoints del mismo zoo NeuralOps (k=256, 128, 64) | 67,03 M / 45,79 M / 35,17 M | No disponible | 50,92 % con healing | MIT | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks para modelos alternativos de terceros en la informacion proporcionada; la comparativa se limita a las variantes documentadas por el propio autor.

## Limitaciones y advertencias

- Exactitud de 50,92 % en SST-2 frente al 91,63 % del profesor: el checkpoint es funcionalmente equivalente a un clasificador binario aleatorio y no debe usarse en produccion.
- El healing con LoRA no recupera la degradacion: todos los rangos evaluados (256, 128, 64 y 32) convergen al mismo 50,92 %, lo que sugiere un fallo sistematico en el pipeline de compresion o de recuperacion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al heredar el vocabulario y los datos de `bert-base-uncased` y GLUE SST-2, arrastra los sesgos de genero, raza y dominio de esos corpus, amplificados por la perdida de capacidad.
- Riesgo de alucinacion: no aplica en sentido generativo, pero las predicciones son esencialmente no informativas.
- Limitaciones de idioma: solo ingles (`uncased`); no hay soporte multilingue.
- Restricciones de licencia: MIT para el checkpoint; el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, por lo que conviene revisar ambas al redistribuir.
- Caveat de produccion: la carga requiere la libreria NeuralOps y reconstruir la topologia comprimida antes de aplicar el state dict con `strict=False`; no es un checkpoint estandar de `transformers` y no funciona con `AutoModelForSequenceClassification.from_pretrained` directamente.
- El `model-index` marca el resultado como `verified: false`; los datos de exactitud son declarados por el autor y no han sido verificados de forma independiente.
- El repositorio tiene un tamano de 0,1 GB y solo 48 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-swift-svd-act-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor `swift_svd_act`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/swift_svd_act.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
