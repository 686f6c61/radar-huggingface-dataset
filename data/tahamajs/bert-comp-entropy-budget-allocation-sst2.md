# tahamajs/bert-comp-entropy-budget-allocation-sst2

## Resumen

`tahamajs/bert-comp-entropy-budget-allocation-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, comprimido físicamente mediante el motor `EntropyBudgetCompressor` (asignación global de rangos SVD guiada por entropía de activaciones) de la librería NeuralOps y ajustado con LoRA de recuperación («LoRA healing»). El modelo está entrenado sobre GLUE SST-2 y se publica como ejemplo de la «Compressor Zoo» del autor, con rango de compresión seleccionado k=128.

La relevancia del artefacto es metodológica más que de rendimiento: demuestra un pipeline reproducible de compresión de un transformer BERT-base de 109,5 M de parámetros hasta 45,8 M (−58,2 %, ratio físico 2,39x) con recuperación parcial de precisión mediante LoRA de rango 8. El resultado final es 75,92 % de accuracy en la partición de validación de SST-2, frente al 91,63 % del modelo profesor sin comprimir, lo que supone una degradación de 15,71 puntos.

Se trata, por tanto, de un modelo pequeño (repo de 0,1 GB, pesos de 87,5 MB), orientado a investigación en compresión de modelos, con licencia MIT y librería propietaria `neuralops`. No está pensado como sustituto de producción de un clasificador de sentimiento de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, dimensión oculta D=768; base `google-bert/bert-base-uncased` |
| Parametros totales | 45.792.002 (checkpoint comprimido); modelo profesor original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la arquitectura base BERT-base soporta hasta 512 tokens; el dato no se declara explícitamente para este checkpoint) |
| Tipos de cuantizacion | no disponible (la card menciona factores de bajo rango y buffers de cuantización en los artefactos, sin especificar tipos) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones con 109.483.778 parámetros, afinado previamente para clasificación binaria de sentimiento en GLUE SST-2, donde alcanza un 91,63 % de accuracy (línea base profesor declarada por el autor). Sobre ese checkpoint se aplica el compresor `entropy_budget_allocation` (`EntropyBudgetCompressor`, familia `svd`), que asigna rangos de forma global mediante entropía de activaciones blanqueadas, reduciendo la matriz de pesos a factores de bajo rango con rango k=128.

El proceso de compresión se evalúa en cuatro rangos (k=256, 128, 64 y 32) sobre la partición de validación de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un LoRA healing de rango r=8 con 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. El checkpoint publicado corresponde a k=128, que es el único rango donde el LoRA healing recupera de forma sustancial la precisión (de 52,41 % zero-shot a 75,92 % tras el healing).

Los artefactos empaquetados incluyen `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados), `config.json` con las etiquetas `compression_method: "entropy_budget_allocation"` y `compression_rank: 128`, y `compression_summary.json` con la telemetría de todos los rangos evaluados.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos, en el estilo de SST-2.
- Razonamiento semántico básico propio de BERT-base (representaciones contextuales bidireccionales).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (vocabulario `bert-base-uncased`).
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades.
- El modelo requiere reconstrucción previa de la topología comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar los pesos; no es un checkpoint estándar de `transformers`.

## Casos de uso

- Investigación en compresión de modelos: sirve como referencia reproducible para comparar el compresor `entropy_budget_allocation` frente a otras técnicas SVD o de poda sobre BERT-base, con telemetría completa en `compression_summary.json` para los rangos k=256, 128, 64 y 32.
- Estudio de LoRA healing: permite analizar por qué el rango k=128 recupera 23,5 puntos de accuracy tras 50 pasos de LoRA mientras k=256 y k=64 no lo hacen, un fenómeno útil para diseñar estrategias de recuperación post-compresión.
- Prototipado de clasificadores de sentimiento en entornos con recursos muy limitados: con 45,8 M de parámetros y 87,5 MB de pesos, el modelo cabe en CPU y en GPUs de gama baja, aunque su precisión (75,92 %) es insuficiente para producción.
- Validación de pipelines de despliegue con `neuralops.hub.load_surgeried_model`: el modelo se usa como caso de prueba de la API de carga del hub de NeuralOps, verificando que la reconstrucción de topología y la carga de pesos comprimidos funcionan de extremo a extremo.
- Educación y divulgación: ejemplo didáctico de cómo se combina SVD guiado por entropía con adaptadores LoRA para reducir el tamaño de un transformer sin reentrenar desde cero.
- Benchmark interno de infraestructura: al ser un modelo pequeño y determinista, puede emplearse para medir latencia y throughput de un entorno de inferencia (por ejemplo, comparar `transformers` en CPU frente a GPU) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la partición de validación de GLUE SST-2 (872 muestras):

| Modelo / configuracion | Ratio fisico | Parametros comprimidos | Accuracy zero-shot | Accuracy tras LoRA healing | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (BERT-base SST-2) | 1,00x | 109.483.778 | 91,63 % | — | 0,00 % |
| k=256 | 1,63x | 67.034.882 (−38,8 %) | 59,52 % | 49,08 % | −42,55 % |
| k=128 (publicado) | 2,39x | 45.792.002 (−58,2 %) | 52,41 % | 75,92 % | −15,71 % |
| k=64 | 3,11x | 35.170.562 (−67,9 %) | 51,38 % | 50,92 % | −40,71 % |
| k=32 | 3,67x | 29.859.842 (−72,7 %) | 50,00 % | 50,92 % | −40,71 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 87,5 MB en `pytorch_model.bin`; con overhead de activaciones y tokenizer, la inferencia en FP32 requiere del orden de 0,2-0,5 GB de VRAM, aunque el dato exacto no está declarado.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), muy sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o incluso en CPU.
- Opciones de despliegue: la carga requiere `neuralops` (reconstrucción con `compress_model` y carga del state dict con `strict=False`), o la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no ser un checkpoint estándar de `transformers` no es directamente desplegable en esos motores.
- Latencia y throughput estimados: no disponibles. El autor menciona un presupuesto de 45 segundos para el LoRA healing durante la evaluación, pero no publica métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 val acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-entropy-budget-allocation-sst2` (k=128) | 45,8 M | no disponible | 75,92 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 (modelo base) | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` (referencia típica de la comunidad) | 109,5 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparación con DistilBERT y con el BERT-base afinado de la comunidad se ofrece como referencia de categoría (clasificadores SST-2 de tamaño pequeño-medio); sus métricas exactas no se han incluido porque no forman parte de la información proporcionada. Frente al profesor, el checkpoint comprimido reduce parámetros un 58,2 % a costa de 15,71 puntos de accuracy, y no ofrece ventajas de despliegue estándar porque exige la librería `neuralops`.

## Limitaciones y advertencias

- Degradación significativa de precisión: 75,92 % frente al 91,63 % del profesor, una caída de 15,71 puntos que lo hace inadecuado para producción sin validación adicional.
- El LoRA healing solo funciona en el rango k=128; en k=256, k=64 y k=32 la accuracy tras healing cae por debajo del 51 %, cerca del azar en una tarea binaria. El resultado publicado no es extrapolable a otros rangos.
- Riesgo de alucinación y errores de clasificación: al ser un clasificador binario, los errores se manifiestan como falsos positivos o negativos en sentimiento, especialmente en textos ambiguos, sarcásticos o de dominio distinto a SST-2.
- Sesgos heredados de `bert-base-uncased` y de SST-2: el corpus de entrenamiento (reseñas de películas) está sesgado hacia ese dominio y hacia el inglés; el rendimiento fuera de ese registro no está evaluado.
- Limitación de idioma: solo inglés; no hay evaluación multilingüe.
- Restricciones de licencia: MIT para el checkpoint, pero el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse en redistribuciones.
- Dependencia de una librería no estándar: la carga requiere `neuralops` y reconstruir la topología comprimida antes de aplicar el state dict con `strict=False`; no es un checkpoint portable a `transformers`, vLLM, llama.cpp u Ollama sin trabajo adicional.
- Resultados no verificados: el campo `verified` del model-index es `false`; las métricas proceden únicamente del autor.
- Longitud de contexto no declarada explícitamente para el checkpoint comprimido; se asume la del BERT-base subyacente (512 tokens), pero conviene verificarlo antes de usarlo con entradas largas.
- Repositorio con muy poca tracción (57 descargas, 1 like en el momento de la consulta), lo que reduce la probabilidad de que haya sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-entropy-budget-allocation-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/entropy_budget_allocation.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
