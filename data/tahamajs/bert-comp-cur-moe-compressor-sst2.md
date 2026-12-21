# tahamajs/bert-comp-cur-moe-compressor-sst2

## Resumen

`bert-comp-cur-moe-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) fine-tuneado para analisis de sentimiento en GLUE SST-2 y comprimido fisicamente mediante el compresor `cur_moe_compressor` de la libreria NeuralOps. Lo publica el usuario tahamajs como parte de un "compressor zoo" que documenta el efecto de distintos rangos de compresion sobre la precision downstream.

El modelo parte de los 109,48 millones de parametros del BERT-Base original y, tras aplicar el compresor CUR-MoE con rango k=32, conserva 103,25 millones de parametros (-5,69 %, ratio de compresion fisica 1,06x). La model card reporta una precision de 80,39 % en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor sin comprimir, lo que supone una perdida de paridad de 11,24 puntos.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para estudiar el compromiso entre ratio de compresion y calidad en clasificacion de texto, y como ejemplo de integracion de compresion low-rank en el ecosistema NeuralOps. No es un modelo de proposito general ni un checkpoint listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimension oculta 768), con compresion low-rank CUR-MoE aplicada |
| Parametros totales | 103.250.882 (modelo comprimido en k=32); 109.483.778 en el BERT-Base original |
| Parametros activos | no disponible (no es un MoE disperso en inferencia; `cur_moe_compressor` es el nombre del metodo de compresion) |
| Longitud de contexto | no disponible en la informacion proporcionada (el BERT-Base subyacente admite 512 tokens) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `pytorch_model.bin`, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), mas `config.json`, `compression_summary.json` y activos de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura base es BERT-Base uncased: 12 capas de encoder transformer con atencion multi-cabeza, 768 dimensiones ocultas y 109.483.778 parametros. Sobre ese checkpoint se aplica el compresor `cur_moe_compressor` (familia `low_rank`, implementado en `neuralops/compression/low_rank/cur_moe_compressor.py`), que reduce los pesos mediante factorizacion de bajo rango con un rango seleccionado k=32. El checkpoint serializado incluye los factores low-rank y los buffers correspondientes; en k=32 no se aplico LoRA healing (`LoRA Recovery Applied: False`).

El proceso de evaluacion descrito en la model card explora cuatro rangos (k=256, 128, 64 y 32) sobre la particion de validacion de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica LoRA healing con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. El modelo base fue fine-tuneado previamente sobre GLUE SST-2; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (en una tarea de clasificacion de sentimiento no seria el procedimiento habitual).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos cortos, segun el pipeline `text-classification`.
- Generacion de logits por secuencia mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia determinista y ligera: el modelo es un encoder, no genera texto libre.
- Integracion con el ecosistema NeuralOps mediante `load_surgeried_model` y la funcion `compress_model` para reconstruir la topologia comprimida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles (vocabulario `bert-base-uncased`).

## Casos de uso

- Clasificacion de resenas de producto en ingles: el modelo asigna una probabilidad de sentimiento positivo o negativo a cada resena; su tamano reducido (103 M de parametros) permite desplegarlo en CPU o GPU de gama media para lotes grandes.
- Moderacion de comentarios en foros o redes: filtrado preliminar de mensajes con carga negativa antes de revision humana, aprovechando la baja latencia de un encoder BERT.
- Analisis de encuestas abiertas: procesamiento por lotes de respuestas textuales cortas para agregar polaridad por pregunta o segmento de cliente.
- Etiquetado debil para construir datasets: uso del modelo como anotador automatico de sentimiento en corpus no etiquetados, con posterior validacion manual.
- Baseline de investigacion en compresion de modelos: referencia reproducible para comparar tecnicas de compresion low-rank y LoRA healing sobre un mismo profesor (BERT-Base SST-2) y un mismo split de evaluacion.
- Clasificacion en entornos con restricciones de memoria: el checkpoint de 197 MB y los 103 M de parametros encajan en GPUs consumer y en instancias CPU con RAM moderada, lo que facilita prototipado local.
- Filtrado previo en pipelines de analisis de opinion mas complejos: primera etapa rapida que descarta textos claramente neutros o irrelevantes antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Modelo / configuracion | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot SST-2 | Precision con LoRA healing | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-Base SST-2 | 1,00x | 109.483.778 (0 %) | 91,63 % | no aplica | 0,00 % |
| k=256 | 1,40x | 78.026.498 (-28,7 %) | 61,24 % | 50,92 % | -40,71 % |
| k=128 | 1,67x | 65.582.850 (-40,1 %) | 61,81 % | 54,47 % | -37,16 % |
| k=64 | 1,70x | 64.542.978 (-41,0 %) | 53,67 % | 75,00 % | -16,63 % |
| k=32 (checkpoint publicado) | 1,06x | 103.250.882 (-5,7 %) | 80,39 % | 80,39 % | -11,24 % |

La evaluacion se realizo en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). El checkpoint empaquetado en este repositorio corresponde a k=32. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 (103 M de parametros) y alrededor de 0,25 GB en FP16; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: el flujo documentado usa PyTorch y la libreria `neuralops` (`load_surgeried_model` o reconstruccion con `compress_model` y carga manual del `state_dict`). No se documentan exportaciones a ONNX, GGUF, Ollama, vLLM ni TGI; al ser un encoder BERT estandar, seria tecnicamente posible exportarlo, pero no esta soportado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor menciona un presupuesto de 45 segundos para el LoRA healing durante la evaluacion, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-cur-moe-compressor-sst2` (k=32) | 103,25 M | no disponible (BERT-Base: 512) | 80,39 % | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor fine-tuneado SST-2) | 109,48 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, `transformers` |
| BERT-Base sin comprimir con fine-tuning SST-2 estandar | 109,48 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| DistilBERT-base-uncased fine-tuneado SST-2 | 66 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |

La comparativa se limita a los datos disponibles: el checkpoint comprimido pierde 11,24 puntos de precision frente a su profesor a cambio de solo un 5,69 % de reduccion de parametros, por lo que en terminos de eficiencia pura no supera a alternativas como DistilBERT (66 M de parametros) si se dispone de un checkpoint fine-tuneado equivalente. Su valor diferencial es la trazabilidad del metodo de compresion y la integracion con NeuralOps.

## Limitaciones y advertencias

- Precision notablemente inferior al profesor: 80,39 % frente a 91,63 % en SST-2, con una paridad de -11,24 puntos; no es adecuado para produccion sin una evaluacion propia.
- El modelo solo clasifica sentimiento binario en ingles; no generaliza a otras tareas ni idiomas.
- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y del corpus GLUE SST-2 (resenas de cine en ingles); no se documenta ningun analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir etiquetas erroneas con alta confianza en dominios alejados de SST-2.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificacion con atribucion; el modelo base `bert-base-uncased` es Apache 2.0.
- Caveats de produccion: la carga requiere reconstruir la topologia comprimida con `compress_model` antes de aplicar el `state_dict` (`strict=False`), lo que introduce dependencia de la version de `neuralops`; no hay variantes cuantizadas ni exportaciones a formatos de inferencia estandar.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.
- El repositorio tiene muy poca traccion (63 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que el soporte de la comunidad es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-cur-moe-compressor-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cur_moe_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
- Paquete PyPI de NeuralOps: https://pypi.org/project/neuralops/
