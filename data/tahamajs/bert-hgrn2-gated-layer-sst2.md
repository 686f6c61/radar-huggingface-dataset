# tahamajs/bert-hgrn2-gated-layer-sst2

## Resumen

`tahamajs/bert-hgrn2-gated-layer-sst2` es un checkpoint de BERT-Base (110M parametros) en el que se han sustituido los bloques de atencion softmax cuadratica de sus 12 capas por el mecanismo `hgrn2_gated_layer` de la libreria NeuralOps, un operador de atencion subcuadratica con complejidad efectiva O(N) u O(N log N). El modelo resultante se ha destilado desde el BERT-Base original (profesor) y ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE. Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps Attention Zoo.

La relevancia del checkpoint es doble: por un lado, demuestra empiricamente que es posible reemplazar la atencion cuadratica de un transformer preentrenado por un mecanismo lineal conservando el rendimiento en una tarea downstream (91,28% de accuracy frente al 91,63% del profesor, una diferencia de 0,35 puntos); por otro, propone un protocolo de serializacion modular que solo publica los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), reconstruyendo el resto del modelo base congelado en tiempo de carga.

El modelo esta pensado como pieza de investigacion y referencia para experimentos de eficiencia arquitectonica, no como un clasificador de produccion. Su licencia MIT y su reducido tamano de descarga lo hacen accesible para pruebas en GPU de consumo, aunque su integracion exige `trust_remote_code=True` y la libreria NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `hgrn2_gated_layer` (subcuadratica, O(N)/O(N log N)) en las 12 capas |
| Parametros totales | ~110M (base BERT-Base congelado) + pesos de atencion y cabeza de tarea destilados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens) |
| Tipos de cuantizacion | FP16 (pesos de atencion publicados); el resto de cuantizaciones no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + reconstruccion del base congelado desde `bert-base-uncased` |
| Libreria | `neuralops` (requiere `trust_remote_code=True` en Transformers) |
| Tarea | Clasificacion de texto (sentimiento binario, SST-2) |
| Tamano del repo | 0,6 GB |
| Hardware de entrenamiento | NVIDIA GeForce RTX 3090 24 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y reemplaza en las 12 capas el bloque de Multi-Head Attention cuadratica por `hgrn2_gated_layer`, un mecanismo de atencion con compuertas que reduce la complejidad computacional de O(N^2) a O(N) u O(N log N) en funcion de la implementacion. El resto de la arquitectura BERT (embeddings, feed-forward, normalizacion, pooler) se mantiene congelado y se inicializa desde el checkpoint original en tiempo de carga, de modo que el repositorio solo almacena los parametros de atencion especializados y la cabeza de clasificacion.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, un esquema de destilacion en dos etapas con el profesor cacheado offline (sin asignar VRAM al profesor durante el ajuste): primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de tarea. La ejecucion completa duro 74,9 segundos en una RTX 3090, con 12 pasos de optimizacion, throughput efectivo de 1312,6 tokens/s y un pico de VRAM de 12.628 MB. El dataset de evaluacion y ajuste es la particion de validacion de SST-2 (872 muestras binarias). No se detalla el numero de tokens de entrenamiento ni la composicion completa del corpus mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, especializada en la distribucion de SST-2.
- Comprension de secuencias cortas y medias en ingles heredada del preentrenamiento de BERT-Base.
- Inferencia con atencion subcuadratica, lo que reduce el coste computacional en secuencias largas respecto al BERT original.
- Carga modular via API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) o via `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.
- Generacion de texto: no; es exclusivamente un clasificador.

## Casos de uso

- Clasificacion de resenas de producto o opiniones en ingles: el modelo devuelve una etiqueta binaria de sentimiento con una precision cercana al BERT-Base original (91,28% en SST-2), adecuada para prototipos de analisis de opinion.
- Filtrado de comentarios en foros y redes: al ser un clasificador ligero (pesos de atencion de ~55 MB), puede desplegarse en un contenedor pequeno para moderacion preliminar de tono negativo.
- Investigacion en eficiencia arquitectonica: sirve como punto de referencia reproducible para comparar mecanismos de atencion subcuadratica frente a softmax en tareas GLUE, con el protocolo de destilacion documentado.
- Benchmarking de la libreria NeuralOps: permite validar la API `load_surgeried_model` y el shim `modeling_neuralops_bert.py` en pipelines propios antes de adoptar la libreria.
- Docencia y experimentacion con destilacion: el bajo coste de entrenamiento (74,9 s en una RTX 3090) lo hace util para demostrar destilacion con profesor cacheado en cursos o talleres.
- Preprocesado en pipelines de NLP: como paso previo de etiquetado de sentimiento antes de un modelo generativo mayor, reduciendo coste en cascada.
- Analisis de senales de mercado a partir de titulares en ingles: clasificacion rapida de tono de noticias financieras como feature auxiliar.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63% | 91,06% | 91,28% | +0,23% (vs pre-KD) / -0,35% (vs profesor) |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2281 | convergida |

Telemetria de entrenamiento (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 74,9 s |
| Pasos de optimizacion | 12 (2 etapas) |
| Throughput efectivo | 1312,6 tokens/s |
| VRAM pico | 12.628 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en FP32 ronda los 440 MB; en FP16, ~220 MB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- Pesos descargados: ~55 MB de atencion + cabeza, mas la descarga del base `bert-base-uncased` (~440 MB) la primera vez.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060, RTX 4090, A100, H100). Para lotes grandes, A100 o H100 aportan margen; para inferencia individual, una RTX 4090 es mas que suficiente.
- Cabe en GPU consumer: si, desde una GTX 1650 4 GB en adelante.
- Despliegue: Transformers con `trust_remote_code=True`, o la API de NeuralOps. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo y su shim de codigo remoto puede no ser compatible con esos servidores).
- Latencia y throughput: no disponible para inferencia; el throughput de entrenamiento reportado es de 1312,6 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hgrn2-gated-layer-sst2` | ~110M (atencion destilada) | no disponible (heredado 512) | 91,28% | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 | 91,63% (segun el autor) | Apache 2.0 | Hugging Face, Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | ~91,3% (referencia publica) | Apache 2.0 | Hugging Face, Transformers |

La comparativa con DistilBERT se ofrece como referencia de la categoria (clasificador SST-2 ligero); los numeros de DistilBERT no provienen de la informacion proporcionada y deben verificarse en su model card. No se dispone de comparaciones con otros modelos de atencion subcuadratica en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente para SST-2; su uso fuera de esa distribucion (dominios muy distintos, textos largos, jerga) puede degradar la precision sin aviso.
- Solo ingles; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinacion no aplica como generador, pero si de clasificaciones erroneas con alta confianza en entradas fuera de dominio.
- Sesgos heredados de BERT-Base y de SST-2 (resenas de peliculas); puede amplificar sesgos de genero, raza o tono presentes en el corpus original.
- Requiere `trust_remote_code=True` y la libreria NeuralOps; el shim de codigo remoto debe auditarse antes de usarlo en produccion.
- La licencia MIT cubre el checkpoint, pero el uso del base `bert-base-uncased` (Apache 2.0) y de la libreria NeuralOps debe verificarse por separado.
- El protocolo de destilacion se ejecuto con solo 12 pasos de optimizacion; la estabilidad del ajuste en otros datasets no esta documentada.
- El modelo no es generativo: no admite prompts abiertos ni tool calling.
- La fecha de creacion del repositorio (2026-11-09) y la referencia a una "Sharif HPC Cluster" no son verificables de forma independiente a partir de la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-hgrn2-gated-layer-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
