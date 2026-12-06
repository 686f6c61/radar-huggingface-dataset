# tahamajs/bert-comp-tomoe-compressor-sst2

## Resumen

`bert-comp-tomoe-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el usuario tahamajs dentro del ecosistema de la librería NeuralOps. El modelo aplica el compresor `ToMoECompressor` (familia `low_rank`), que sustituye dinámicamente capas densas feed-forward y de proyección por equivalentes con estructura tipo mezcla de expertos, reduciendo el número de parámetros de 109,48 millones a 77,97 millones (un 28,79 % menos, ratio físico de compresión 1,404x) con rango de compresión seleccionado k=128.

El interés del modelo no reside en su calidad predictiva —de hecho, su precisión en SST-2 es del 52,41 %, apenas por encima del azar y muy lejos del 91,63 % del profesor original— sino en su valor como artefacto de investigación sobre compresión de modelos y técnicas de recuperación mediante LoRA. El autor documenta una evaluación Pareto multi-rango (k=256, 128, 64 y 32) con métricas de precisión antes y después del "healing" con LoRA de rango 8, lo que lo convierte en un caso de estudio reproducible sobre el compromiso entre tamaño y rendimiento en BERT.

Se trata, por tanto, de un modelo experimental y no de un clasificador listo para producción. Su licencia MIT y su reducido tamaño (151,5 MB de pesos) lo hacen accesible para experimentación en hardware modesto, pero su degradación severa de precisión debe tenerse muy en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base comprimido con `ToMoECompressor` (estructura MoE-ficada de bajo rango) |
| Parametros totales | 77.965.346 (comprimido); base original 109.483.778 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en precisión completa, `pytorch_model.bin`) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción de topología NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta D=768 y 109,48 millones de parámetros, ya afinado sobre GLUE SST-2. Sobre esa base se aplica el compresor `tomoe_compressor` de NeuralOps, que reemplaza capas densas feed-forward y de proyección por equivalentes con estructura de mezcla de expertos y factorización de bajo rango. Con rango k=128 se obtiene un checkpoint de 77,97 millones de parámetros (reducción del 28,79 %, ratio 1,404x).

El proceso de recuperación ("healing") emplea LoRA de rango r=8 durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, aplicado cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se detalla la composición del dataset de entrenamiento más allá de GLUE SST-2 ni si hubo RLHF/DPO (no aplicable a una tarea de clasificación).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, con dos etiquetas de salida.
- Generación de logits para las dos clases mediante `BertForSequenceClassification`.
- Inferencia sobre secuencias de hasta 512 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada al inglés (tokenizador `bert-base-uncased`).
- Capacidad predictiva severamente degradada: 52,41 % de precisión frente al 91,63 % del profesor.

## Casos de uso

- Investigación en compresión de modelos: sirve como punto de comparación reproducible para estudiar el impacto del rango k en la precisión de un BERT afinado, con telemetría completa en `compression_summary.json`.
- Estudio de técnicas de recuperación con LoRA: permite analizar cómo el healing de rango 8 recupera (o no) precisión tras la compresión, comparando los cuatro rangos evaluados.
- Docencia y divulgación: ejemplo didáctico de cómo una compresión agresiva destruye la capacidad predictiva de un clasificador, útil para explicar los límites de las técnicas de bajo rango.
- Pruebas de integración de la librería NeuralOps: valida el flujo `compress_model` + `load_surgeried_model` en pipelines propios antes de aplicarlo a modelos mayores.
- Benchmarking de infraestructura: al ser un modelo pequeño (151,5 MB), permite medir latencia y throughput en GPUs de consumo sin grandes requisitos de memoria.
- Prototipado de clasificadores de sentimiento en entornos con restricciones de memoria muy estrictas, siempre que se acepte una precisión cercana al azar y se valide exhaustivamente en el dominio objetivo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint empaquetado, k=128) | 52,41 % |
| GLUE SST-2 Validation Accuracy (profesor, bert-base-uncased) | 91,63 % |
| Zero-shot (sin LoRA) | 49,08 % |
| Parity delta frente al profesor | -39,22 % |

Evaluación Pareto multi-rango sobre 872 muestras de validación:

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Parity vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,10x | 99.816.482 (-8,8 %) | 49,08 % | 49,08 % | -42,55 % |
| 128 (empaquetado) | 1,40x | 77.965.346 (-28,8 %) | 49,08 % | 52,41 % (LoRA) | -39,22 % |
| 64 | 2,13x | 51.423.266 (-53,0 %) | 49,08 % | 49,20 % (LoRA) | -42,43 % |
| 32 | 2,87x | 38.152.226 (-65,2 %) | 49,08 % | 49,08 % (LoRA) | -42,55 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido (77,97 M de parámetros, ~312 MB en fp32); holgado en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; el autor evaluó en NVIDIA RTX 3090 (24 GB), aunque el modelo es sobradamente pequeño para GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: requiere la librería NeuralOps para reconstruir la topología (`compress_model` con `tomoe_compressor` y rango 128) y cargar el state dict con `strict=False`. No es directamente compatible con vLLM, TGI, llama.cpp u Ollama sin conversión previa, ya que el checkpoint no es un BERT estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-tomoe-compressor-sst2` | 77,97 M (comprimido) | 512 | 52,41 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,48 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face |

La comparación revela que el checkpoint comprimido ofrece una reducción de parámetros modesta (28,8 %) a costa de una pérdida de precisión catastrófica (39 puntos), muy superior a la que logran técnicas de destilación como DistilBERT con tamaños similares. Los datos de DistilBERT se incluyen como referencia pública y no proceden de la información proporcionada.

## Limitaciones y advertencias

- Precisión de 52,41 % en SST-2: apenas supera la clasificación aleatoria (50 %) en una tarea binaria; el modelo no es fiable para uso real.
- El healing con LoRA solo mejora 3,33 puntos en k=128 y no recupera precisión en los demás rangos, lo que sugiere una degradación estructural difícil de revertir.
- Requiere la librería NeuralOps y un proceso manual de reconstrucción de topología; no es un checkpoint estándar de `transformers` cargable con `from_pretrained` directamente.
- Solo inglés; sin capacidades multilingües.
- Ventana de contexto limitada a 512 tokens, heredada de BERT-base.
- Riesgo elevado de predicciones erróneas y de comportamiento inconsistente en dominios distintos de SST-2.
- Sesgos heredados de `bert-base-uncased` (datos de entrenamiento web en inglés), no evaluados por el autor.
- Licencia MIT permite uso comercial, pero la calidad del modelo hace desaconsejable cualquier despliegue en producción sin validación exhaustiva.
- Las métricas son declaradas por el autor y no están verificadas (`verified: false`).
- No se documentan resultados de calibración, robustez ni evaluación fuera de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-tomoe-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/tomoe_compressor.py
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
