# tahamajs/bert-comp-wanda-sst2

## Resumen

`bert-comp-wanda-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y procesado con el compresor `wanda` (`WandaCompressor`, poda por producto de magnitudes de pesos y normas de activacion) de la libreria NeuralOps, desarrollada por tahamajs. El repositorio forma parte del "Compressor Zoo" de NeuralOps y se serializa en el rango Pareto seleccionado `k=32`.

El modelo resuelve la tarea de clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos cortos del dominio SST-2. Es relevante como referencia reproducible de un pipeline de compresion y evaluacion: la model card documenta la comparativa multi-rango (`k=256, 128, 64, 32`) frente al modelo profesor y el procedimiento de "LoRA healing" con `r=8` y 50 pasos.

Conviene senalar un dato critico antes de evaluarlo: en todos los rangos evaluados la reduccion fisica de parametros es del 0,00% (ratio 1,00x) y la accuracy se mantiene en 87,84%, 3,79 puntos por debajo del profesor (91,63%). En la practica, el artefacto empaquetado contiene el modelo completo de BERT-Base, no una version realmente podada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERT-Base uncased): 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (herencia de `bert-base-uncased`) |
| Tipos de cuantizacion | no disponible (los artefactos empaquetados son un `pytorch_model.bin` de precision estandar; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); no se publican safetensors ni GGUF |
| Modelo base | `google-bert/bert-base-uncased` |
| Metodo de compresion | `wanda` (`WandaCompressor`, familia `pruning`) via NeuralOps |
| Rango seleccionado | `k=32` (LoRA recovery aplicado: False) |
| Ratio de compresion fisico | 1,00x (reduccion de 0,00%) |
| Libreria | `neuralops` |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de `google-bert/bert-base-uncased`: un transformer encoder bidireccional de 12 capas con dimension oculta 768, adaptado anadiendo una cabeza de clasificacion de secuencias con `num_labels=2` para sentimiento binario. El modelo se ha afinado sobre la configuracion `sst2` del dataset `nyu-mll/glue` (particion de validacion de 872 muestras segun la model card).

Sobre el modelo afinado se aplica `WandaCompressor`, que poda pesos segun el producto de las magnitudes del peso y las normas de las activaciones de entrada. La model card describe un protocolo de evaluacion multi-rango (`k=256, 128, 64, 32`) en una NVIDIA GeForce RTX 3090 (24 GB): cuando la compresion en modo zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un "healing" con LoRA de rango `r=8`, 50 pasos y `lr=2e-4` en un presupuesto de 45 segundos. No se documentan datos de entrenamiento adicionales del modelo base (numero de tokens, composicion del corpus, RLHF o DPO); esa informacion corresponde a `google-bert/bert-base-uncased` y no aparece en la informacion proporcionada.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (negativo/positivo) sobre textos cortos tipo SST-2.
- Inferencia encoder-only de una sola pasada, sin generacion autoregresiva.
- Salida de logits y etiqueta predicha mediante `BertForSequenceClassification`.
- Soporte de `pipeline_tag: text-classification` en el hub de Hugging Face.
- Carga directa mediante la API `load_surgeried_model` de `neuralops.hub`, que devuelve modelo y tokenizador en una linea.
- Reconstruccion del topologia comprimida con `neuralops.core.compression_pipeline.compress_model` y `strict=False` al cargar el state dict.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo think.

## Casos de uso

- Analisis de resenas de productos en ingles: el modelo clasifica comentarios cortos de e-commerce como positivos o negativos aprovechando el afinado sobre SST-2; adecuado por coste bajo de inferencia en CPU o GPU pequena.
- Monitorizacion de menciones en redes sociales: pipeline de clasificacion por lotes de tuits o comentarios con BERT-Base como encoder, con latencia de milisegundos por muestra en GPU.
- Filtrado previo en sistemas de feedback de soporte: separar rapidamente mensajes negativos para escalado humano, usando la salida de dos clases como senal de enrutamiento.
- Referencia en experimentos de compresion: reproducir la comparativa multi-rango de NeuralOps (256/128/64/32) y medir accuracy frente al profesor de 91,63% en la validacion de SST-2.
- Baseline en investigacion de poda: punto de partida para comparar `WandaCompressor` con otros metodos (magnitud, SVD, cuantizacion) sobre un estado dict ya empaquetado y con telemetria (`compression_summary.json`).
- Validacion de pipelines de inferencia hub: prueba de integracion con `load_surgeried_model` y del flujo de reconstruccion con `compress_model` antes de usar checkpoints con ratios de compresion mayores.
- Clasificacion de titulares o encabezados en ingles en dashboards editoriales, donde la ventana de BERT-Base es suficiente para textos cortos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint empaquetado, `k=32`) | 87,84% |
| GLUE SST-2, validacion, accuracy (zero-shot, `k=32`) | 87,84% |
| Accuracy recuperada tras LoRA healing (`k=32`) | 87,84% |
| Baseline del profesor (`google-bert/bert-base-uncased` afinado) | 91,63% |
| Delta frente al profesor | -3,79% |

Evaluacion multi-rango declarada por el autor:

| Rango (`k`) | Ratio fisico | Parametros comprimidos | Reduccion | Acc zero-shot | Acc con healing | Paridad vs profesor |
|---|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 | 0,0% | 87,84% | 87,84% | -3,79% |
| 128 | 1,00x | 109.483.778 | 0,0% | 87,84% | 87,84% | -3,79% |
| 64 | 1,00x | 109.483.778 | 0,0% | 87,84% | 87,84% | -3,79% |
| 32 | 1,00x | 109.483.778 | 0,0% | 87,84% | 87,84% | -3,79% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 440 MB en fp32 para los pesos (109,48 M de parametros, coherente con los 451,9 MB de pesos declarados); en fp16 aproximadamente 220 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evalua sobre NVIDIA GeForce RTX 3090 (24 GB).
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, incluso GTX 1060 6 GB, y corre en CPU.
- Opciones de despliegue: inferencia via Transformers (`BertForSequenceClassification`), API `neuralops.hub.load_surgeried_model` o pipeline de reconstruccion con `compress_model`. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, dado que solo se publica `pytorch_model.bin`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo menciona un presupuesto de 45 segundos para el paso de LoRA healing de 50 pasos, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (val) | Licencia | Formato |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-wanda-sst2` | 109.483.778 | no disponible | 87,84% (declarado) | MIT | `pytorch_model.bin` |
| `google-bert/bert-base-uncased` (modelo base) | 109.483.778 | no disponible en la informacion | no disponible en la informacion | Apache 2.0 (modelo base) | safetensors / PyTorch |
| Baseline del profesor citado en la model card | 109.483.778 | no disponible | 91,63% | no disponible | no disponible |
| Alternativas BERT-Base afinadas en SST-2 publicadas en el hub | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos numericos es frente al profesor declarado en la propia model card: el checkpoint empaquetado rinde 3,79 puntos de accuracy por debajo, sin reduccion de parametros que lo justifique.

## Limitaciones y advertencias

- Aviso de integridad del artefacto: la model card declara ratio de compresion 1,00x y reduccion de parametros de 0,00% en todos los rangos (256, 128, 64 y 32). El checkpoint empaquetado contiene los 109.483.778 parametros completos; no es una version realmente comprimida.
- Resultados no verificados: el campo `verified` del `model-index` es `false`, por lo que la accuracy de 87,84% es un dato declarado por el autor.
- Delta del -3,79% frente al profesor de 91,63%: en produccion, el punto de partida para clasificacion SST-2 no es este checkpoint, sino un afinado estandar del modelo base.
- Solo ingles (`language: en`) y dominio restringido a sentimiento binario en textos cortos; no es un modelo de proposito general ni soporta otra tarea de clasificacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en sarcasmo, negaciones complejas o textos fuera de la distribucion de SST-2.
- Sesgos: no se documentan analisis de sesgo ni de fairness en la model card; los heredados de `bert-base-uncased` (corpus en ingles, predominantemente texto web de determinados dominios y registro) siguen presentes.
- Dependencia de la libreria `neuralops`: la carga requiere esta libreria y el paso previo de reconstruccion con `compress_model`; no es un checkpoint estandar que funcione solo con `AutoModel`.
- Carga con `strict=False`: al no coincidir exactamente todas las claves del state dict, conviene verificar explicitamente las claves faltantes y sobrantes antes de desplegar.
- Licencia MIT del repositorio; revisar la licencia del modelo base (`google-bert/bert-base-uncased`) y las condiciones de uso del dataset GLUE SST-2 si se emplea en produccion comercial.
- Descargas y difusion muy bajas (34 descargas, 0 likes en la informacion disponible): poca evidencia externa de uso en produccion.
