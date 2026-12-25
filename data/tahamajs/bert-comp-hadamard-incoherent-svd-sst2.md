# tahamajs/bert-comp-hadamard-incoherent-svd-sst2

## Resumen

`bert-comp-hadamard-incoherent-svd-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y comprimido fisicamente mediante el compresor `hadamard_incoherent_svd` de la libreria NeuralOps. El autor es `tahamajs` y el modelo forma parte del "Compressor Zoo" del proyecto NeuralOps, un catalogo de checkpoints comprimidos y recuperados con LoRA.

El modelo aplica una rotacion de Hadamard incoherente sobre las matrices de peso antes de la SVD, de modo que los valores atipicos se reparten de forma uniforme entre canales y la truncacion de rango bajo introduce menos error. En el rango seleccionado (`k=32`) los parametros se reducen de 109,48 M a 29,32 M (-73,22 %, ratio fisico 3,734x) y los pesos ocupan 56,0 MB. Tras una fase de "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`) el modelo alcanza 72,13 % de accuracy en la particion de validacion de GLUE SST-2 (872 muestras), frente al 91,63 % del profesor sin comprimir.

Su relevancia es metodologica: sirve como referencia reproducible de compresion agresiva de un encoder BERT para clasificacion de sentimiento, con telemetria completa por rango (`k=256, 128, 64, 32`) y artefactos de reconstruccion. No es un modelo de proposito general ni un generador: es un clasificador binario de sentimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), con capas lineales factorizadas en representaciones SVD de rango `k=32` |
| Parametros totales | 29.319.202 comprimidos (modelo base: 109.483.778; reduccion del 73,22 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible; la compresion es por factorizacion SVD de rango bajo (`k=32`), no por cuantizacion de enteros |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict PyTorch serializado); assets de tokenizer `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y se comprime con `HadamardIncoherentSVDCompressor` (familia `svd`, clave de registro `hadamard_incoherent_svd`). El procedimiento rota los pesos con una matriz de Hadamard (`W_rot = W H`), calcula la SVD truncada (`SVD(W_rot) = U_r S_r V_r^T`) y pliega la rotacion de vuelta en `V_r^T <- V_r^T H^T`, de forma que no se anaden parametros en tiempo de inferencia. Segun la model card, esta tecnica reduce el error de truncacion y de cuantizacion entre un 40 % y un 65 %.

El checkpoint se evaluo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). Cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un ajuste LoRA dirigido de rango 8 (50 pasos, `lr=2e-4`, presupuesto de 45 s). En `k=32` la accuracy zero-shot es 47,36 % y tras el LoRA healing sube a 72,13 %. Los datos de preentrenamiento y afinado originales del modelo base no se detallan en la informacion proporcionada; el dataset declarado es `nyu-mll/glue`, configuracion `sst2`.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre texto corto tipo resena.
- Inferencia de encoder bidireccional con representaciones contextuales de 768 dimensiones, reutilizables para tareas derivadas mediante cabezas adicionales.
- Ejecucion en CPU o GPU de gama media gracias al reducido numero de parametros (29,3 M) y al peso de 56 MB.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Soporte multilingue limitado al ingles (tokenizer `bert-base-uncased`, vocabulario en minusculas).

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una probabilidad binaria por texto y su tamano de 56 MB permite desplegarlo en contenedores ligeros o funciones serverless con arranque rapido.
- Filtrado de toxicidad o polaridad en pipelines de moderacion: clasificar mensajes entrantes antes de pasarlos a un modelo mayor reduce coste computacional en la primera etapa de cribado.
- Clasificacion por lotes en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, es adecuado para procesar grandes volumenes de resenas offline sin depender de aceleradores de datacenter.
- Prototipado de investigacion en compresion de modelos: el repositorio incluye `compression_summary.json` con telemetria de los rangos `k=256, 128, 64 y 32`, lo que permite reproducir curvas de Pareto entre ratio de compresion y accuracy.
- Base para destilacion o ajuste fino ligero: al conservar la topologia BERT y el tokenizer estandar, se puede reentrenar con cabezas nuevas sobre dominios especificos con un coste de memoria bajo.
- Evaluacion comparativa de tecnicas SVD: sirve como linea base cuantificada (72,13 % en SST-2 con 29,3 M de parametros) para medir el efecto de otras estrategias de compresion como cuantizacion o poda estructurada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy | 72,13 % |
| Profesor sin comprimir (`bert-base-uncased` afinado) | 91,63 % |
| Delta frente al profesor | -19,50 % |
| Accuracy zero-shot antes de LoRA healing (`k=32`) | 47,36 % |

Evaluacion multi-rango declarada por el autor (RTX 3090, 872 muestras de validacion):

| Rango (`k`) | Ratio fisico | Parametros comprimidos | Zero-shot | Con LoRA healing | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,64x | 66.838.530 (-39,0 %) | 59,75 % | 50,92 % | -40,71 % |
| 128 | 2,41x | 45.398.914 (-58,5 %) | 52,87 % | 50,92 % | -40,71 % |
| 64 | 3,16x | 34.679.106 (-68,3 %) | 53,21 % | 50,92 % | -40,71 % |
| 32 (checkpoint publicado) | 3,73x | 29.319.202 (-73,2 %) | 47,36 % | 72,13 % | -19,50 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (29,3 M de parametros, unos 117 MB de pesos) mas el estado de activaciones; el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB) por comodidad, no por necesidad.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores, y tambien en CPU.
- Opciones de despliegue: el flujo documentado usa `transformers` (`BertForSequenceClassification`) junto con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topologia comprimida y cargar el state dict con `strict=False`. No se documentan exportaciones a GGUF, ONNX, vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. La model card solo indica un presupuesto de 45 s para el ajuste LoRA healing, no mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-hadamard-incoherent-svd-sst2` | 29,3 M (comprimido) | no disponible | 72,13 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor, afinado en SST-2) | 109,5 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, `transformers` |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |

La comparativa se limita a los datos aportados: no se dispone de cifras de SST-2 para las alternativas de la tabla salvo el profesor declarado por el autor.

## Limitaciones y advertencias

- La accuracy de 72,13 % supone una caida de 19,50 puntos frente al profesor (91,63 %); el checkpoint no es apto para produccion con requisitos de precision altos sin validacion adicional.
- Los resultados del model-index estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- La evaluacion se realizo sobre 872 muestras de la particion de validacion de SST-2; no se reportan resultados en el conjunto de test ni en dominios fuera de resenas.
- El modelo solo procesa ingles; el rendimiento en otros idiomas no esta caracterizado y el tokenizer en minusculas pierde informacion de mayusculas.
- La carga requiere reconstruir primero la topologia comprimida con la libreria NeuralOps (`compress_model` con `hadamard_incoherent_svd`, `rank=32`) y despues cargar el state dict con `strict=False`; no es un checkpoint estandar de `transformers` cargable directamente.
- La licencia MIT del checkpoint no exime de respetar las condiciones del modelo base `google-bert/bert-base-uncased` (Apache 2.0).
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion proporcionada; al derivar de BERT-base-uncased y de SST-2 (resenas de cine), hereda los sesgos de dominio del dataset.
- Solo se publican 38 descargas y 0 likes; el ecosistema y el soporte de la libreria `neuralops` son reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-hadamard-incoherent-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/hadamard_incoherent_svd.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
