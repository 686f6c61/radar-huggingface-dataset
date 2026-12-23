# tahamajs/bert-comp-aa-svd-compressor-sst2

## Resumen

`bert-comp-aa-svd-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificación binaria de sentimiento en inglés) y posteriormente comprimido mediante el operador `AASVDCompressor` (Activation-Aware SVD) de la librería NeuralOps, del mismo autor. El checkpoint empaquetado corresponde al rango seleccionado `k=256`, que reduce los parámetros de 109.483.778 a 100.058.882 (-8,61 %, ratio de compresión físico 1,094x) manteniendo una precisión de validación SST-2 del 90,14 % frente al 91,63 % del modelo profesor original.

El interés del modelo es metodológico más que de rendimiento bruto: sirve como referencia reproducible de compresión física de un transformer BERT con evaluación Pareto multi-rango (k=256, 128, 64 y 32) y con un mecanismo de "LoRA healing" (adaptadores LoRA de r=8, 50 pasos, lr=2e-4) que el pipeline aplica cuando la compresión zero-shot degrada más de 2,0 puntos con una reducción superior a 1,10x. Es relevante para quienes investigan compresión de modelos, despliegue en entornos con restricciones de memoria o pipelines de reducción de huella de modelos de clasificación.

El repositorio ocupa 0,2 GB e incluye pesos en `pytorch_model.bin`, `config.json` con metadatos de compresión, `compression_summary.json` con la telemetría de todos los rangos evaluados y los activos del tokenizador de `bert-base-uncased`. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta D=768), comprimido con AASVD (SVD sensible a activaciones) |
| Parametros totales | 100.058.882 (comprimido, k=256); 109.483.778 en el modelo base sin comprimir |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json` y `compression_summary.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base-uncased: un transformer encoder de 12 capas con D=768, preentrenado por Google y afinado por el autor para clasificación de secuencias con 2 etiquetas (negativo/positivo) sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `AASVDCompressor` (familia `svd`), que realiza una descomposición SVD ponderada por activaciones para eliminar componentes de baja importancia en las matrices de pesos, generando un modelo físicamente más pequeño en lugar de una máscara dispersa.

La evaluación se hizo sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. El pipeline evalúa cuatro rangos (k=256, 128, 64 y 32) y aplica LoRA healing (r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos) cuando la caída zero-shot supera el 2,0 % con reducción superior a 1,10x. En el rango empaquetado (k=256) no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`) porque la caída zero-shot fue de 1,49 puntos, por debajo del umbral. Los rangos más agresivos sí recibieron LoRA, con resultados mixtos: k=128 pasó de 84,98 % zero-shot a 69,95 % tras healing, y k=64 de 71,79 % a 49,08 %, lo que indica que el healing no compensó la pérdida en esos casos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de afinado ni si hubo RLHF/DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2, etiquetas 0=negativo, 1=positivo) mediante `BertForSequenceClassification` con `num_labels=2`.
- Codificación de texto con el vocabulario estándar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Inferencia estándar en PyTorch con `transformers`, cargando primero la topología comprimida con `compress_model` de NeuralOps y después el `state_dict` comprimido.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de `neuralops.hub`, que devuelve modelo y tokenizador en una línea.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, visión, audio ni modo de razonamiento; el modelo es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica cada texto en positivo o negativo con un 90,14 % de precisión en SST-2, suficiente para tableros de opinión o alertas de insatisfacción en lotes.
- Clasificación de tickets de soporte por tono: se puede integrar en un pipeline de atención al cliente para enrutar quejas con tono negativo a un equipo prioritario, usando el modelo como señal auxiliar junto a otras reglas.
- Monitorización de menciones en redes sociales: procesar en lotes comentarios en inglés y agregar la proporción de sentimiento negativo por periodo o por producto.
- Evaluación comparativa de técnicas de compresión: el repositorio incluye `compression_summary.json` con los cuatro rangos evaluados, lo que permite reproducir la curva de Pareto precisión/compresión y usarla como línea base en experimentos propios de SVD o pruning.
- Docencia e investigación en compresión de modelos: es un ejemplo autocontenido (0,2 GB, licencia MIT) para explicar SVD sensible a activaciones, LoRA healing y la diferencia entre reducción de parámetros y reducción de latencia real.
- Prototipado de clasificadores ligeros en entornos con VRAM limitada: al tener 100 millones de parámetros y pesos en fp32, cabe en GPU consumer y permite validar la tubería de carga comprimida antes de aplicar la misma técnica a modelos mayores.
- Filtrado previo en pipelines de datos: descartar o etiquetar reseñas negativas antes de pasarlas a un modelo generativo más costoso, reduciendo el número de llamadas al modelo grande.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados por un tercero). Evaluación sobre GLUE SST-2, split de validación, 872 muestras, en RTX 3090 de 24 GB.

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision tras LoRA healing | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 (empaquetado) | 1,09x | 100.058.882 (-8,6 %) | 90,14 % | 90,14 % (sin LoRA) | -1,49 % |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 84,98 % | 69,95 % (LoRA) | -21,68 % |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 71,79 % | 49,08 % (LoRA) | -42,55 % |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 47,82 % | 50,92 % (LoRA) | -40,71 % |

Métrica principal del checkpoint publicado: accuracy de 90,14 en GLUE SST-2 validación (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa unos 191 MB según la model card (0,2 GB de repositorio). En fp32, con 100 millones de parámetros, la inferencia requiere aproximadamente 0,4-0,5 GB de VRAM incluyendo activaciones para secuencias cortas; en fp16 bajaría a unos 0,25-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente. El autor evaluó la compresión en una NVIDIA GeForce RTX 3090 (24 GB), pero esa cifra corresponde al proceso de compresión y evaluación multi-rango, no a un requisito de inferencia.
- Cabe en GPU consumer: sí, en cualquier tarjeta consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia en lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers` más la librería NeuralOps (reconstrucción de la topología comprimida con `compress_model` y carga del `state_dict`); carga directa con `neuralops.hub.load_surgeried_model`. No se documentan exportaciones a ONNX, GGUF, vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. No se han publicado mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-aa-svd-compressor-sst2 (k=256) | 100.058.882 | no disponible (base: 512) | 90,14 % | MIT | Hugging Face, libreria NeuralOps |
| google-bert/bert-base-uncased (profesor, afinado SST-2) | 109.483.778 | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, transformers |
| BERT-base sin comprimir afinado en SST-2 (referencia de la literatura) | 109.483.778 | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y al profesor declarado por el autor; no se dispone de datos de otros modelos comprimidos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- La precisión de 90,14 % está declarada por el autor con `verified: false`; no hay verificación independiente.
- El modelo solo clasifica sentimiento binario en inglés sobre textos de dominio similar a SST-2 (reseñas de cine); su comportamiento fuera de dominio no está documentado.
- Los rangos de compresión más agresivos (k=128, 64 y 32) muestran degradaciones severas, y en los casos con LoRA healing el resultado empeoró respecto al zero-shot (por ejemplo, k=128 pasó de 84,98 % a 69,95 %). No se recomienda usar esos rangos en producción sin revalidación propia.
- La carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar el `state_dict`; no es un checkpoint estándar que `AutoModelForSequenceClassification.from_pretrained` pueda cargar directamente sin ese paso.
- La dependencia de la librería NeuralOps (código del autor, licencia MIT) añade un requisito de mantenimiento externo; no se documenta compatibilidad con versiones futuras de `transformers` ni con exportaciones a formatos de despliegue estándar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos, sarcásticos o con negaciones complejas, típico de los clasificadores BERT afinados en SST-2.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los sesgos del preentrenamiento de `bert-base-uncased` y del dataset SST-2 (reseñas de cine en inglés).
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base (`bert-base-uncased`, Apache 2.0) y del dataset GLUE/SST-2 si se redistribuye.
- El repositorio tiene 46 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-aa-svd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor AASVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/aa_svd_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
