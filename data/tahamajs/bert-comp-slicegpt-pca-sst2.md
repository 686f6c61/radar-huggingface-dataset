# tahamajs/bert-comp-slicegpt-pca-sst2

## Resumen

`tahamajs/bert-comp-slicegpt-pca-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido fisicamente y posteriormente "sanado" con LoRA, especializado en clasificacion de sentimiento binaria sobre GLUE SST-2. Lo desarrolla el autor independiente `tahamajs` dentro del proyecto NeuralOps, una libreria de compresion de modelos que agrupa distintos compresores bajo una API comun (`COMPRESSOR_REGISTRY`). El modelo no es un BERT nuevo ni reentrenado desde cero: es el BERT-Base original de Google (109,5 M de parametros, 12 capas, dimension oculta 768) pasado por el compresor `SliceGPTPCACompressor` con rango Pareto `k=128`.

La relevancia del artefacto es metodologica: demuestra una tuberia de compresion fisica real (no solo poda de mascaras) basada en proyeccion PCA consciente de activaciones y sustitucion de capas densas por factorizaciones SVD de bajo rango (`SVDLinear`), reduciendo el recuento de parametros de `d_out*d_in` a `(d_out+d_in)*keep`. El resultado empaquetado tiene 34.956.916 parametros (-68,07 %), un ratio de compresion fisica de 3,13x y un peso de 66,8 MB.

El coste es notable: la precision en SST-2 cae del 91,63 % del profesor al 73,39 % tras el healing LoRA, una perdida de 18,24 puntos. Es, por tanto, un modelo de interes para investigacion en compresion y para entornos con restricciones severas de memoria donde un clasificador de sentimiento de calidad media sea suficiente, no un sustituto directo del BERT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768), con capas lineales sustituidas por factorizaciones SVD de bajo rango |
| Parametros totales | 34.956.916 (comprimido); profesor original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float, sin cuantizacion declarada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstruccion de topologia con NeuralOps antes de cargar |
| Rango de compresion (`k`) | 128 (checkpoint empaquetado); evaluados tambien 256, 64 y 32 |
| Ratio de compresion fisica | 3,13x (-68,1 % de parametros) |
| Tamano del repositorio | 0,1 GB |
| Libreria | `neuralops` |
| Tarea | `text-classification` (sentimiento binario) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: encoder transformer de 12 capas con atencion multi-cabeza y 768 dimensiones ocultas. Sobre ella, el compresor `SliceGPTPCACompressor` aplica una proyeccion de coordenadas principales (PCA) consciente de las activaciones y un recorte de dimensiones sobre las capas `Linear` y `Conv1D`. A diferencia de la poda clasica, cada peso denso recortado se reemplaza por una factorizacion SVD de bajo rango, de modo que el recuento de parametros cae realmente en el grafo computacional y no solo en una mascara dispersa. El checkpoint empaquetado corresponde a `k=128`, con los factores de bajo rango, los buffers de cuantizacion y los adaptadores LoRA ya integrados en el `state_dict`.

El entrenamiento original es el fine-tuning estandar de BERT-Base sobre GLUE SST-2 (el profesor alcanza 91,63 % de accuracy en validacion). Sobre el modelo comprimido, NeuralOps aplica un "healing" LoRA selectivo: cuando la compresion zero-shot degrada mas de 2,0 puntos con una reduccion superior a 1,10x, se entrena un adaptador de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En el rango `k=128` el zero-shot cae a 51,38 % y el healing LoRA lo recupera hasta 73,39 %. La evaluacion fisica se realizo sobre una NVIDIA GeForce RTX 3090 (24 GB) usando el split de validacion de SST-2 (872 muestras). No se documentan en la informacion disponible detalles sobre el dataset de calibracion de activaciones, la composicion exacta del corpus de healing ni si hubo RLHF/DPO (no aplicable a un clasificador).

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles, con dos etiquetas de salida (`num_labels=2`).
- Clasificacion de texto corto en general, al ser un encoder BERT fine-tuneado sobre SST-2.
- Extraccion de representaciones contextuales del ingles (utilizable como encoder congelado si se reconstruye la topologia).
- Inferencia por lotes en CPU y GPU tras la reconstruccion del modelo con NeuralOps.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles (vocabulario `bert-base-uncased`).
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Clasificacion de resenas de producto en ingles a gran escala: el modelo ocupa 66,8 MB y 35 M de parametros, por lo que puede desplegarse en contenedores pequenos o en CPU para etiquetar volumenes altos de resenas con una precision del 73,39 % en SST-2, suficiente para triaje y enrutamiento.
- Moderacion de comentarios y deteccion de toxicidad aproximada: como clasificador binario rapido, puede actuar como primer filtro en un pipeline antes de un modelo mayor, reduciendo coste computacional en la etapa inicial.
- Analisis de sentimiento en tiempo real en edge: al caber en memoria de dispositivos modestos, permite inferencia local en navegador o movil sin enviar datos a la nube, util para privacidad.
- Etiquetado asistido y weak supervision: usar sus predicciones como etiquetas debiles para entrenar o calibrar otros modelos, aceptando el ruido del 73 % de accuracy.
- Benchmark de pipelines de compresion: sirve como referencia reproducible para comparar `slicegpt_pca` frente a otras tecnicas de compresion en la misma tarea y hardware (RTX 3090).
- Investigacion en tecnicas de healing: el checkpoint con LoRA integrado permite estudiar la recuperacion de accuracy tras compresion agresiva y comparar rangos (`k=256`, `128`, `32`).
- Clasificacion de encuestas y feedback abierto en ingles: con contexto corto, procesa respuestas de formularios y las agrega por polaridad en dashboards.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados de forma independiente; `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation) | Accuracy | 73,39 % |
| GLUE SST-2, profesor BERT-Base | Accuracy | 91,63 % |
| GLUE SST-2, zero-shot tras compresion (`k=128`) | Accuracy | 51,38 % |
| GLUE SST-2, healing LoRA (`k=128`) | Accuracy | 73,39 % |
| GLUE SST-2, healing LoRA (`k=32`) | Accuracy | 60,21 % |

Evaluacion multi-rango declarada por el autor (872 muestras de validacion, RTX 3090):

| Rango (`k`) | Ratio fisico | Parametros | Zero-shot | Healed | Delta vs profesor |
|---|---|---|---|---|---|
| 256 | 3,13x | 34.956.916 (-68,1 %) | 51,38 % | 73,39 % | -18,24 |
| 128 (empaquetado) | 3,13x | 34.956.916 (-68,1 %) | 51,38 % | 73,39 % | -18,24 |
| 64 | — | — | fallo/crash | — | — |
| 32 | 3,70x | 29.603.984 (-73,0 %) | 50,80 % | 60,21 % | -31,42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el checkpoint comprimido (35 M de parametros, ~140 MB de pesos); en la practica el cuello de botella es el proceso de reconstruccion, que instancia primero el BERT-Base completo (~440 MB en float32) antes de comprimir.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; el autor valido en NVIDIA GeForce RTX 3090 (24 GB), pero es sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en CPU.
- Opciones de despliegue: la carga requiere la libreria NeuralOps (`compress_model` + `load_state_dict`) y PyTorch/Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador BERT no es el objetivo habitual de esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. El healing LoRA se entreno con un presupuesto de 45 segundos en RTX 3090, dato que no equivale a latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-slicegpt-pca-sst2` | 34.956.916 (comprimido) | No disponible | 73,39 % | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face |
| BERT-Base fine-tuneado estandar en SST-2 | ~110 M | 512 tokens | ~92-93 % (referencia habitual) | Apache 2.0 | Hugging Face |
| DistilBERT fine-tuneado en SST-2 | ~66 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa directa con alternativas comprimidas de la misma familia no esta disponible en la informacion proporcionada. Frente a DistilBERT, que reduce parametros mediante destilacion y conserva precision alta, este checkpoint ofrece menor huella (35 M) a costa de una perdida de accuracy considerable.

## Limitaciones y advertencias

- Perdida de accuracy severa: 73,39 % frente al 91,63 % del profesor (-18,24 puntos); no es apto para produccion donde se espere calidad cercana al BERT original.
- El rango `k=64` provoco un fallo/crash durante la evaluacion, lo que sugiere inestabilidad del compresor en ciertos rangos.
- Solo ingles: el vocabulario y el fine-tuning estan limitados a `en`.
- Clasificador binario de dos etiquetas: no genera texto, no razona y no soporta instrucciones.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de predicciones erroneas y sobreconfiadas en dominios distintos de resenas (SST-2 son resenas de pelicula); la generalizacion fuera de dominio no esta evaluada.
- Sesgos heredados de BERT-Base y de SST-2 (dominio cinematografico, posible sesgo de anotacion); no se documenta analisis de sesgo.
- Dependencia de la libreria NeuralOps para cargar el modelo: no es un checkpoint `transformers` estandar y `AutoModel` no lo cargara directamente sin reconstruir la topologia.
- Licencia MIT permite uso comercial, pero el modelo base BERT-Base es Apache 2.0; conviene revisar ambas.
- Los resultados de benchmarks estan declarados por el autor y no verificados (`verified: false`); deben tratarse como orientativos.
- Fecha de creacion y actualizacion (noviembre de 2026) posterior a la fecha actual del conocimiento disponible; el artefacto puede no estar estable.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-slicegpt-pca-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/slicegpt_pca.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
- Paper de referencia SliceGPT: no disponible en la informacion proporcionada
