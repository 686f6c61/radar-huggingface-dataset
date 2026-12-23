# tahamajs/bert-comp-soka-compressor-sst2

## Resumen

`bert-comp-soka-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y posteriormente comprimido mediante el motor `soka_compressor` (`LowRankCompressor`, familia `low_rank`) de la libreria NeuralOps. La compresion aplica una descomposicion de bajo rango sobre las matrices lineales del transformer, reduciendo el modelo a 35.165.954 parametros (una reduccion del 67,88 % y una ratio de compresion fisica de 3,113x) en el rango seleccionado `k=64`.

Tras la compresion, el autor aplica un "LoRA healing" (adaptadores LoRA de rango `r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) para recuperar parte de la precision perdida por la poda de rango. El resultado es un clasificador de sentimiento binario (positivo/negativo) en ingles que alcanza un 73,05 % de accuracy en la validacion de GLUE SST-2, frente al 91,63 % del modelo profesor sin comprimir.

Su relevancia es fundamentalmente metodologica: sirve como caso reproducible de compresion fisica de modelos transformer con recuperacion posterior mediante LoRA, evaluado en cuatro rangos (`k=256, 128, 64, 32`) y empaquetado con telemetria completa (`compression_summary.json`) y pesos serializados en `pytorch_model.bin`. No es un modelo de proposito general, sino una pieza de investigacion sobre eficiencia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768, comprimido con descomposicion de bajo rango SoKA (`LowRankCompressor`) |
| Parametros totales | 35.165.954 (comprimido, k=64); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `pytorch_model.bin`; no se documentan formatos cuantizados) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json` y `compression_summary.json`; no se distribuye GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas con embeddings de 768 dimensiones, afinado para clasificacion de secuencias con `num_labels=2` sobre GLUE SST-2 (analisis de sentimiento binario). Sobre esa base se aplica el compresor `soka_compressor` (SoKA: Second-Order Knowledge-Aware Low-Rank Linear Compressor), registrado en `COMPRESSOR_REGISTRY` como `soka` y perteneciente a la familia `low_rank` de NeuralOps. El compresor sustituye las matrices lineales por factores de bajo rango de rango `k`, lo que reduce fisicamente el numero de parametros del checkpoint.

El procedimiento de recuperacion documentado es el siguiente: cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplica un LoRA healing dirigido con rango `r=8`, 50 pasos de entrenamiento, tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos. Las evaluaciones se realizaron fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). El checkpoint empaquetado corresponde al rango `k=64` con LoRA healing aplicado.

## Capacidades

- Clasificacion de sentimiento binaria en ingles (0 = negativo, 1 = positivo) sobre textos cortos, segun la tarea GLUE SST-2.
- Inferencia de secuencia unica mediante `BertForSequenceClassification`, con logits de dos clases.
- Ejecucion en CPU y GPU tras reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model`.
- Carga directa desde el Hub mediante la API `neuralops.hub.load_surgeried_model`.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido: es exclusivamente un clasificador discriminativo.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por texto, adecuado para pipelines de moderacion o agregacion de opiniones donde el coste de inferencia importa mas que la precision maxima.
- Filtrado de retroalimentacion en soporte tecnico: clasificar tickets o mensajes entrantes como positivos o negativos para priorizar colas de atencion, aprovechando el reducido tamano del checkpoint (67,2 MB) para despliegue en contenedores ligeros.
- Monitorizacion de redes sociales: procesamiento por lotes de menciones en ingles para detectar polaridad negativa y disparar alertas, con la ventaja de que el modelo comprimido reduce el consumo de memoria frente al BERT-base original.
- Referencia de investigacion en compresion de modelos: reproducir el pipeline de compresion y LoRA healing de NeuralOps con `compression_summary.json` como telemetria, util para comparar rangos `k=256, 128, 64, 32` en experimentos de eficiencia.
- Evaluacion de tecnicas de bajo rango: servir como linea base comprimida en estudios que midan el impacto de la descomposicion SoKA frente a otras tecnicas de poda o cuantizacion sobre GLUE SST-2.
- Prototipado academico de clasificadores ligeros: usar el checkpoint como punto de partida para experimentos de destilacion o afinado adicional en tareas de sentimiento con presupuesto de hardware limitado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados de forma independiente):

| Modelo / configuracion | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Healed Acc | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (`bert-base-uncased` SST-2) | 1,00x | 109.483.778 | 91,63 % | 91,63 % | 0,00 |
| `k=256` | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 50,92 % (LoRA) | -40,71 |
| `k=128` | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 50,92 % (LoRA) | -40,71 |
| `k=64` (checkpoint publicado) | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 73,05 % (LoRA) | -18,58 |
| `k=32` | 3,67x | 29.857.538 (-72,7 %) | 50,00 % | 50,92 % (LoRA) | -40,71 |

Metrica declarada en el `model-index`: accuracy de 73,05 en GLUE SST-2, split `validation`, config `sst2`, tarea `text-classification` (clasificacion de sentimiento). El valor figura como no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,2 MB en disco (`pytorch_model.bin`), por lo que la inferencia en FP32 requiere del orden de unos cientos de MB de memoria, incluyendo activaciones y el tokenizador; no se documenta una cifra oficial.
- GPU recomendadas: el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o mas, e incluso en CPU.
- Cabe en GPU consumer: si, en cualquier RTX o GTX moderna; la carga en CPU es viable para inferencia por lotes pequenos.
- Opciones de despliegue: la model card documenta la reconstruccion con `neuralops.core.compression_pipeline.compress_model` y la carga con `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no distribuirse en GGUF ni safetensors, el despliegue con esos motores no esta documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Notas |
|---|---:|---|---:|---|---|
| `tahamajs/bert-comp-soka-compressor-sst2` (k=64) | 35,17 M | no disponible | 73,05 % | MIT | Comprimido con SoKA + LoRA healing |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,48 M | 512 tokens (base) | 91,63 % | Apache 2.0 | Referencia sin comprimir citada por el autor |
| `tahamajs/bert-comp-soka-compressor-sst2` (k=256) | 67,02 M | no disponible | 50,92 % | MIT | Mismo pipeline, mayor rango, peor recuperacion |
| `tahamajs/bert-comp-soka-compressor-sst2` (k=32) | 29,86 M | no disponible | 50,92 % | MIT | Mismo pipeline, menor rango, sin recuperacion efectiva |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada; la comparativa se limita a las variantes del mismo pipeline y al modelo profesor.

## Limitaciones y advertencias

- La accuracy de 73,05 % supone una caida de 18,58 puntos porcentuales respecto al profesor (91,63 %); el modelo no es competitivo en precision frente a un BERT-base afinado sin comprimir.
- Los resultados de los rangos `k=256`, `k=128` y `k=32` tras LoRA healing caen a 50,92 %, practicamente el azar en una tarea binaria, lo que sugiere que la recuperacion solo funciono en `k=64`; el autor no explica por que.
- El benchmark declarado figura como no verificado en el `model-index`; no hay evaluacion independiente.
- Solo soporta ingles y textos de clasificacion binaria; no hay generacion, razonamiento ni tool calling.
- La longitud de contexto no esta declarada en la model card; debe asumirse la del modelo base (512 tokens) con cautela.
- La carga requiere reconstruir la topologia comprimida con la libreria NeuralOps antes de aplicar el `state_dict` con `strict=False`; no es un checkpoint estandar de `transformers` cargable directamente.
- El checkpoint se distribuye unicamente en `pytorch_model.bin`; no hay safetensors ni GGUF, lo que complica el despliegue en motores de inferencia habituales.
- Licencia MIT: permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` esta bajo Apache 2.0, por lo que conviene verificar la compatibilidad en produccion.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios distintos de SST-2 (resenas de pelicula) por falta de generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-soka-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/soka_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
