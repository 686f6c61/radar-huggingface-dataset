# tahamajs/bert-comp-kronecker-compressor-sst2

## Resumen

`bert-comp-kronecker-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y posteriormente comprimido de forma fisica mediante el compresor Kronecker de la libreria NeuralOps, en su rango seleccionado `k=128`. El resultado es un modelo de 48.436.994 parametros, lo que supone una reduccion del 55,76 % y una ratio de compresion fisica de 2,26x respecto al modelo base. Lo publica el autor `tahamajs` como parte de un "Compressed & LoRA-Healed Model Zoo" orientado a estudiar compromisos entre tamano y precision en modelos de clasificacion de texto.

El modelo resuelve una tarea concreta: clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre el esquema de etiquetas de SST-2. Su relevancia no esta en el rendimiento final, sino en servir como caso de estudio reproducible de compresion tensorial: el autor documenta una evaluacion Pareto multi-rango (`k=256, 128, 64, 32`) con y sin "LoRA healing", incluyendo el fallo observado en `k=32`.

La advertencia principal es que la precision final es muy baja: 49,08 % de accuracy en la particion de validacion de GLUE SST-2, frente al 91,63 % del profesor original. Es decir, el checkpoint es un artefacto de investigacion sobre compresion, no un clasificador de sentimiento apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (BERT, 12 capas, D=768), comprimido con Kronecker (`kronecker_compressor` / `kronecker_factory`, familia `tensor_decomp`) |
| Parametros totales | 48.436.994 tras compresion (base original: 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no se indica otro valor en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), serializacion completa con factores de bajo rango y adaptadores LoRA integrados; requiere reconstruccion previa de la topologia NeuralOps |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-base estandar (`google-bert/bert-base-uncased`), un transformer encoder de 12 capas con dimension oculta 768, adaptado a clasificacion de secuencias con `num_labels=2` para SST-2. Sobre ese modelo se aplica una descomposicion tensorial de tipo Kronecker, implementada en `neuralops/compression/tensor_decomp/kronecker_compressor.py`, que reduce el numero de parametros fisicos a 48.436.994 (2,260x de ratio de compresion, 55,76 % menos parametros) en el rango `k=128`.

El proceso de entrenamiento documentado combina el ajuste original en GLUE SST-2 con una fase de recuperacion tras la compresion. Cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplica "LoRA healing" dirigido con rango `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO (no aplicables a una tarea de clasificacion de este tipo).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) segun el esquema de GLUE SST-2.
- Codificacion de texto con el vocabulario estandar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Inferencia en PyTorch mediante `BertForSequenceClassification` tras reconstruir la topologia comprimida con `compress_model` y cargar el `state_dict` con `strict=False`.
- Carga de un solo paso mediante la API de hub de NeuralOps (`load_surgeried_model`).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un clasificador encoder puro.
- Capacidad multilingue: limitada al ingles.

## Casos de uso

- Investigacion sobre compresion de modelos: reproducir la curva Pareto del autor en `k=256, 128, 64, 32` para medir el impacto de la descomposicion Kronecker en una tarea de clasificacion acotada, comparando accuracy zero-shot frente a accuracy tras LoRA healing.
- Validacion de pipelines de compresion en CI: usar el checkpoint como prueba de regresion de la libreria NeuralOps, verificando que la reconstruccion de topologia y la carga de pesos con `strict=False` producen logits coherentes antes de aplicar la tecnica a modelos mayores.
- Docencia y experimentacion sobre descomposicion tensorial: ilustrar de forma practica la diferencia entre reduccion de parametros (55,76 %) y perdida de rendimiento (42,55 puntos de accuracy frente al profesor), con un ejemplo ejecutable en una GPU de consumo.
- Benchmarking de infraestructura de inferencia: al ser un modelo de ~48 M de parametros y ~92,5 MB de pesos, sirve para medir latencia y throughput de frameworks (PyTorch, ONNX Runtime, vLLM para clasificacion) sin consumir recursos significativos.
- Estudio de tecnicas de recuperacion de precision: analizar por que el LoRA healing de rango 8 y 50 pasos no recupera la precision del profesor en este caso, y disenar variantes con mayor presupuesto o mayor rango.
- Prototipado de clasificadores de bajo coste en entornos con restricciones de memoria: solo como punto de partida experimental, dado que la accuracy de 49,08 % esta cerca del azar en una tarea binaria y no es adecuada para decisiones reales.
- Analisis de sensibilidad al rango de compresion: comparar los puntos `k=256` (50,92 % curado) y `k=128`/`k=64` (49,08 % curado) para decidir el rango minimo viable en una arquitectura BERT-base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card y en la tabla Pareto de la misma. El profesor (`google-bert/bert-base-uncased` afinado en SST-2) marca 91,63 % de accuracy; el checkpoint publicado marca 49,08 %.

| Modelo / rango | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada (LoRA) | Diferencia vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-base SST-2 | 1,00x | 109.483.778 (0 %) | no disponible | 91,63 % | 0,00 % |
| `k=256` | 1,57x | 69.670.658 (-36,4 %) | 59,40 % | 50,92 % | -40,71 % |
| `k=128` (publicado) | 2,26x | 48.436.994 (-55,8 %) | 52,52 % | 49,08 % | -42,55 % |
| `k=64` | 2,90x | 37.820.162 (-65,5 %) | 51,38 % | 49,08 % | -42,55 % |
| `k=32` | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |

El valor de 49,08 % de accuracy en la particion de validacion de GLUE SST-2 (872 muestras) aparece tambien en el `model-index` con `verified: false`. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,4 GB en FP32 para los 48,4 M de parametros del checkpoint comprimido, mas el modelo base de 109,5 M de parametros que debe instanciarse para reconstruir la topologia (en torno a 0,9-1,0 GB en FP32). En la practica, el pico de memoria durante la carga es el del modelo base, no el del checkpoint final.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente. El autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB), pero no se requiere esa capacidad.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 2080 o inferiores; tambien en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch con `transformers` (`BertForSequenceClassification`) mas la libreria NeuralOps para reconstruir la topologia comprimida; la model card documenta tambien `neuralops.hub.load_surgeried_model`. No se documentan exportaciones a vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato temporal es el presupuesto de 45 segundos para la fase de LoRA healing (50 pasos, `lr=2e-4`) en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy GLUE SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-kronecker-compressor-sst2` | 48,4 M (comprimido) | 512 | 49,08 % | MIT | Hugging Face, 59 descargas |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,5 M | 512 | 91,63 % (segun el autor) | Apache-2.0 | Hugging Face |
| `google-bert/bert-base-uncased` sin ajustar | 109,5 M | 512 | no disponible en la informacion | Apache-2.0 | Hugging Face |
| `distilbert-base-uncased` (referencia de compresion destilada) | ~66 M | 512 | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparacion relevante es con el profesor: el checkpoint comprimido reduce parametros un 55,76 % pero cae 42,55 puntos porcentuales de accuracy, y la fase de LoRA healing no recupera el rendimiento (de hecho, en `k=128` la accuracy curada de 49,08 % es inferior a la zero-shot de 52,52 %). No se dispone de datos comparativos con otros modelos comprimidos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy por debajo de lo util: 49,08 % de accuracy en una clasificacion binaria equivale practicamente a adivinar; el modelo no debe usarse para decisiones reales de sentimiento.
- La fase de LoRA healing degrada el resultado en el rango publicado: 52,52 % zero-shot frente a 49,08 % curado, y el autor no documenta la causa.
- El rango `k=32` provoca un fallo (`FAIL_CRASH`) segun la tabla Pareto, lo que indica inestabilidad del compresor en rangos bajos.
- Sesgos conocidos: no se documentan analisis de sesgo; al derivar de `bert-base-uncased` en ingles, hereda los sesgos del corpus de preentrenamiento y del dataset GLUE SST-2 (resenas de peliculas).
- Riesgo de alucinacion: no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de predicciones erroneas sistematicas dado el bajo rendimiento.
- Limitaciones de idioma y contexto: solo ingles y ventana de 512 tokens; no hay soporte multilingue.
- Restricciones de licencia: MIT, con enlace a la licencia del repositorio NeuralOps; permite uso comercial, aunque el estado del modelo lo desaconseja en la practica.
- Caveat de produccion: la carga no es directa con `AutoModel.from_pretrained`; exige instanciar el modelo base, aplicar `compress_model` con `kronecker_compressor` y `rank=128` y cargar el `state_dict` con `strict=False`, lo que anade fragilidad y dependencia de la version de NeuralOps.
- Los resultados del `model-index` estan marcados como `verified: false`; no han sido verificados de forma independiente.
- El repositorio tiene un tamano de 0,2 GB y solo 59 descargas, sin likes, lo que refleja una validacion comunitaria practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-kronecker-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor Kronecker: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/kronecker_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
