# tahamajs/bert-comp-admm-compressor-sst2

## Resumen

`tahamajs/bert-comp-admm-compressor-sst2` es un checkpoint de BERT-base derivado de `google-bert/bert-base-uncased`, ajustado para clasificación de sentimiento binario en GLUE SST-2 y procesado con el motor de compresión `ADMMCompressor` de la librería NeuralOps. El autor es tahamajs, responsable del proyecto NeuralOps, un framework de compresión de modelos que combina poda estructurada conjunta y cuantización uniforme mediante el algoritmo ADMM (Alternating Direction Method of Multipliers).

El modelo se presenta como parte de un "model zoo" de checkpoints comprimidos y sanados con LoRA. En este caso concreto, el checkpoint serializado corresponde al rango de compresión `k=32`, pero la tabla de evaluación multi-rango del autor muestra que los ratios físicos de compresión son de `1.00x` en todos los rangos evaluados (256, 128, 64 y 32), con una reducción de parámetros del 0,0 %. Es decir, el checkpoint conserva los 109.483.778 parámetros del BERT-base original, por lo que la compresión física efectiva es nula pese a la nomenclatura del repositorio.

La relevancia del modelo es principalmente metodológica: sirve como artefacto de referencia para reproducir el pipeline de compresión de NeuralOps, no como un modelo de producción con ventajas de eficiencia sobre el original. La precisión declarada en SST-2 es del 83,26 %, frente al 91,63 % del profesor BERT-base, lo que supone una pérdida de paridad de 8,37 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, dimensión oculta 768 |
| Parametros totales | 109.483.778 (sin reducción respecto al base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de BERT-base) |
| Tipos de cuantizacion | Cuantización uniforme integrada en el motor ADMMCompressor; no se detallan bits ni esquemas alternativos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, preentrenado por Google y posteriormente ajustado en GLUE SST-2. Sobre ese modelo, el autor aplica el `ADMMCompressor`, que combina poda estructurada conjunta y cuantización uniforme bajo el formalismo ADMM. Según la model card, el pipeline evalúa cuatro rangos (`k=256, 128, 64, 32`) y aplica un proceso de "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos) cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. En este checkpoint, sin embargo, el ratio físico es `1.00x` y la reducción de parámetros es del 0,0 %, por lo que el healing no se aplicó (`LoRA Recovery Applied: False`) y la precisión zero-shot y la "sanada" coinciden en 83,26 %.

No se especifican en la información disponible el número de tokens de ajuste en SST-2, la composición del dataset más allá de la referencia a `nyu-mll/glue` (config `sst2`), ni si hubo RLHF o DPO (no aplicable en un clasificador). La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 con 872 muestras.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) en inglés, con dos etiquetas de salida (`num_labels=2`).
- Ajuste fino sobre GLUE SST-2, orientado a textos cortos de reseñas.
- Inferencia estándar de BERT-base: representaciones contextuales de hasta 512 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo "thinking" ni capacidades de visión o audio.
- Multilingüismo limitado al inglés (modelo uncased entrenado principalmente en inglés).
- Integración con el hub de NeuralOps mediante `load_surgeried_model` para carga en una línea.

## Casos de uso

- Clasificación de reseñas de productos en inglés: el modelo puede etiquetar polaridad positiva o negativa en textos cortos, aprovechando el ajuste específico en SST-2 y su ventana de 512 tokens para reseñas de longitud media.
- Filtrado de comentarios en foros y comunidades: permite descartar o priorizar mensajes según sentimiento en pipelines de moderación, con la ventaja de que el checkpoint es ligero (451,9 MB) y puede ejecutarse en CPU para volúmenes moderados.
- Análisis de sentimiento en encuestas de satisfacción: clasificación por lotes de respuestas abiertas en inglés, con umbral de confianza ajustable a partir de los logits de dos clases.
- Reproducción de experimentos de compresión: sirve como artefacto de referencia para validar el pipeline `ADMMCompressor` de NeuralOps y comparar el comportamiento del modelo comprimido frente al profesor.
- Docencia e investigación en compresión de modelos: útil para ilustrar el efecto de la poda ADMM y el healing con LoRA en un clasificador BERT estándar, dado que el autor publica telemetría por rango en `compression_summary.json`.
- Baseline en pipelines de clasificación de texto: puede integrarse como clasificador de referencia en sistemas de etiquetado de opiniones antes de sustituirlo por modelos más grandes o específicos.
- Preprocesado para sistemas de recomendación: extracción de polaridad de reseñas para alimentar motores de ranking o de detección de toxicidad combinada con otras señales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`):

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| bert-comp-admm-compressor-sst2 (k=32) | GLUE SST-2 | validation | Accuracy | 83,26 % |
| BERT-base profesor (referencia del autor) | GLUE SST-2 | validation | Accuracy | 91,63 % |

Evaluación multi-rango del autor (mismos resultados en todos los rangos, ratio físico `1.00x`):

| Rank (k) | Ratio físico | Params comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 | 83,26 % | 83,26 % | -8,37 % |
| 128 | 1,00x | 109.483.778 | 83,26 % | 83,26 % | -8,37 % |
| 64 | 1,00x | 109.483.778 | 83,26 % | 83,26 % | -8,37 % |
| 32 | 1,00x | 109.483.778 | 83,26 % | 83,26 % | -8,37 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB de pesos más activaciones; en la práctica, menos de 2 GB con un batch pequeño.
- VRAM estimada en FP16: alrededor de 0,25 GB de pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El autor evaluó en una RTX 3090 (24 GB), pero el modelo no requiere ese hardware.
- Cabe en GPU consumer y también en CPU para inferencia por lotes de tamaño moderado.
- Opciones de despliegue: PyTorch con `transformers` y el pipeline de NeuralOps (`load_surgeried_model`); no se distribuyen pesos en GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. vLLM y TGI no están documentados para este checkpoint en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (BERT-base) se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-comp-admm-compressor-sst2 | 109,5 M | 512 | 83,26 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor, ajustado) | 109,5 M | 512 | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased (referencia de la categoría) | ~66 M | 512 | no disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada más allá del profesor declarado por el autor; la comparación con DistilBERT se ofrece solo por categoría y tamaño, sin cifras de precisión verificadas.

## Limitaciones y advertencias

- El checkpoint no aplica compresión física real: el ratio es `1.00x` y la reducción de parámetros es del 0,0 %, pese a la nomenclatura de "compressed" del repositorio.
- La precisión declarada (83,26 %) está 8,37 puntos por debajo del profesor BERT-base (91,63 %), una degradación notable para un clasificador de sentimiento.
- Los resultados del model-index están marcados como no verificados (`verified: false`); conviene reproducirlos antes de usarlos como referencia.
- Modelo exclusivamente en inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o de dominio distinto a SST-2.
- Sesgos heredados de BERT-base uncased y del corpus de reseñas de SST-2; pueden aparecer sesgos de dominio y de registro lingüístico.
- La licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0; conviene revisar ambas condiciones.
- El formato de pesos es `pytorch_model.bin`, lo que requiere `torch.load` y la reconstrucción previa de la topología con NeuralOps; no es un checkpoint estándar cargable directamente con `from_pretrained` sin ese paso.
- La carga depende de la librería NeuralOps y de su API (`compress_model`, `load_surgeried_model`), lo que añade una dependencia externa al pipeline de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-admm-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor ADMM: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/admm_compressor.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
