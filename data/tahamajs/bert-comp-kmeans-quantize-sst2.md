# tahamajs/bert-comp-kmeans-quantize-sst2

## Resumen

`bert-comp-kmeans-quantize-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificacion de sentimiento binaria en GLUE SST-2, publicado por el autor tahamajs dentro del proyecto NeuralOps (Compressor Zoo). El modelo aplica cuantizacion por clustering KMeans (`kmeans_quantize`, familia `kmeans_factory`) sobre los pesos del transformer, reduciendo el numero de parametros de 109,48 M a 24,57 M (reduccion del 77,56 %, ratio de compresion fisico de 4,456x) con un rank de showcase `k=32`.

El checkpoint resultante mantiene una precision de validacion de 91,74 % en GLUE SST-2, ligeramente por encima del baseline del profesor (91,63 %, delta +0,11 %). Se distribuye como un state dict de PyTorch (`pytorch_model.bin`, 209,0 MB) que requiere reconstruir la topologia comprimida con la libreria NeuralOps antes de cargar los pesos.

Su relevancia practica es acotada pero concreta: sirve como referencia reproducible de compresion agresiva de modelos BERT para clasificacion de texto en entornos con restricciones de memoria o despliegue en CPU, y como ejemplo del flujo de cuantizacion KMeans con posible curacion LoRA implementado en NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimension oculta D=768), tarea de clasificacion de secuencias con 2 etiquetas |
| Parametros totales | 24.567.554 tras compresion (baseline original: 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base admite hasta 512 tokens, pero la model card no lo declara explicitamente) |
| Tipos de cuantizacion | KMeans quantization (`kmeans_quantize`, `kmeans_factory`), clustering 1D Lloyd-Max vectorizado con estimacion de gradiente STE; rank de showcase `k=32` |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.bin`), requiere reconstruccion con NeuralOps; assets de tokenizer estandar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, D=768) y se comprime mediante el motor `kmeans_quantize` de NeuralOps, que aplica clustering KMeans 1D vectorizado (Lloyd-Max) sobre los tensores de pesos con estimacion de gradiente STE. El checkpoint empaquetado corresponde al rank `k=32`, con 24.567.554 parametros y un ratio de compresion fisico de 4,456x (77,56 % de reduccion). La model card evalua los ranks `k=256`, `k=128`, `k=64` y `k=32`, reportando en los cuatro casos el mismo conteo de parametros y la misma precision, lo que sugiere que el pipeline colapsa a una representacion equivalente en ese rango.

El afinado se realiza sobre GLUE SST-2 (dataset `nyu-mll/glue`, configuracion `sst2`, split de validacion con 872 muestras). La evaluacion se ejecuto fisicamente en una NVIDIA GeForce RTX 3090 (24 GB). NeuralOps aplica curacion LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresion zero-shot degrada la precision mas de 2,0 % con una reduccion superior a 1,10x; en este checkpoint la model card indica `LoRA Recovery Applied: False`, es decir, la precision zero-shot (91,74 %) ya iguala a la reportada como curada. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de afinado ni el uso de RLHF/DPO.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, con 2 etiquetas de salida.
- Generacion de logits por secuencia para integracion en pipelines de `text-classification`.
- Inferencia en modo evaluacion (`model.eval()`) sobre entradas tokenizadas con el vocabulario `bert-base-uncased`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision, audio ni generacion de texto libre.
- Capacidad multilingue limitada al ingles (etiqueta `language: en`).
- Compatible con carga mediante la API `load_surgeried_model` de NeuralOps Hub, que devuelve modelo y tokenizer en una sola llamada.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto en positivo o negativo con una precision reportada de 91,74 % en SST-2, adecuado para tableros de opinion a escala moderada donde el coste de inferencia importa.
- Clasificacion de tickets de soporte: se puede usar como primer filtro para separar quejas de felicitaciones o feedback neutro antes de enrutar a un agente humano, aprovechando el reducido tamano del checkpoint (24,57 M de parametros).
- Monitorizacion de marca en redes sociales: procesamiento por lotes de menciones en ingles para agregar polaridad por periodo o campana, con despliegue en CPU si no hay GPU disponible.
- Filtrado previo en pipelines de moderacion de contenido: deteccion de tono negativo en comentarios antes de aplicar reglas mas costosas o modelos generativos.
- Evaluacion comparativa de tecnicas de compresion: sirve como referencia reproducible para medir el impacto de `kmeans_quantize` frente a otros metodos del Compressor Zoo de NeuralOps sobre la misma tarea.
- Prototipado academico de cuantizacion KMeans: el repositorio incluye `compression_summary.json` con telemetria de los ranks `[256, 128, 64, 32]`, util para estudios de Pareto entre ratio de compresion y precision.
- Clasificacion en entornos embebidos o de borde: el state dict de 209,0 MB y el bajo conteo de parametros permiten ejecutar inferencia en dispositivos con memoria limitada, siempre que se pueda instalar la libreria NeuralOps.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (modelo comprimido, `k=32`) | 91,74 % |
| Teacher Baseline SST-2 Accuracy (`bert-base-uncased` afinado) | 91,63 % |
| Parity Delta vs Teacher | +0,11 % |
| Zero-Shot Accuracy | 91,74 % |
| Healed Accuracy | 91,74 % |
| Split de evaluacion | GLUE SST-2 validation (872 muestras) |
| Hardware de evaluacion | NVIDIA GeForce RTX 3090 (24 GB) |

Evaluacion multi-rank reportada por el autor (todos los ranks muestran los mismos valores):

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Parity vs Teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |
| 128 | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |
| 64 | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |
| 32 (showcase) | 4,46x | 24.567.554 (-77,6 %) | 91,74 % | 91,74 % | +0,11 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 24,57 M de parametros y pesos en precision estandar, el checkpoint ocupa 209,0 MB en disco, por lo que la huella en memoria es muy reducida (del orden de cientos de MB incluyendo activaciones para secuencias cortas).
- GPU recomendadas: el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el tamano del modelo permite ejecucion en GPUs consumer de gama baja (por ejemplo, RTX 3060 o inferiores) y en CPU.
- Cabe en GPU consumer: si, con amplio margen, dado el reducido conteo de parametros.
- Opciones de despliegue: la carga requiere la libreria NeuralOps para reconstruir la topologia comprimida (`compress_model` con `kmeans_quantize` y `rank=32`) y despues cargar el state dict; tambien existe la API `load_surgeried_model` de NeuralOps Hub. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-kmeans-quantize-sst2` | 24,57 M (comprimido) | no disponible (base BERT: 512) | 91,74 % (declarado, no verificado) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (baseline del autor) | 109,48 M | 512 | 91,63 % (teacher reportado) | Apache 2.0 (modelo base) | Hugging Face, transformers |
| BERT-base afinado en SST-2 (referencia generica) | ~109 M | 512 | no disponible en la informacion proporcionada | variable segun checkpoint | Hugging Face |

La comparativa se limita al modelo base declarado por el autor; no se dispone de datos de otros checkpoints comprimidos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica de 91,74 % esta marcada como `verified: false` en el model-index; procede del propio autor y no ha sido replicada de forma independiente.
- Los cuatro ranks evaluados (`k=256, 128, 64, 32`) reportan identicos conteos de parametros y precision, lo que resulta llamativo y sugiere que la evaluacion multi-rank puede no estar discriminando correctamente entre configuraciones; conviene tratarlo con cautela.
- El modelo solo soporta ingles (`language: en`); su uso en otros idiomas no esta respaldado por la documentacion.
- La carga no es directa con `AutoModelForSequenceClassification.from_pretrained`: es necesario reconstruir la topologia comprimida con NeuralOps y cargar el state dict con `strict=False`, lo que anade una dependencia externa y un paso extra en produccion.
- Al ser un clasificador de sentimiento binario, no genera texto ni razona; no debe emplearse en tareas generativas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en dominios alejados de SST-2 (resenas de pelicula), especialmente con sarcasmo, negaciones complejas o texto fuera de dominio.
- La licencia MIT se aplica al repositorio del modelo, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir.
- El proyecto NeuralOps y el checkpoint tienen un uso muy bajo (47 descargas, 0 likes), por lo que no hay evidencia comunitaria de robustez en produccion.
- Los resultados de busqueda web proporcionados no guardan relacion con el modelo (tratan sobre programacion de publicaciones en X/Twitter) y no aportan informacion tecnica adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-comp-kmeans-quantize-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `kmeans_quantize`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/kmeans_quantize.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
