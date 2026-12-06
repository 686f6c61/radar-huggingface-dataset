# tahamajs/bert-comp-ast-pruner-sst2

## Resumen

`bert-comp-ast-pruner-sst2` es un checkpoint de BERT-Base (versión `uncased`) afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con la técnica de poda `ASTPruner` del framework NeuralOps, desarrollado por el usuario tahamajs. El modelo forma parte del "NeuralOps Compressed & LoRA-Healed Model Zoo", un conjunto de checkpoints experimentales que ilustran el uso de pipelines de compresión sobre arquitecturas transformer estándar.

El modelo parte de `google-bert/bert-base-uncased` con 109.483.778 parámetros, 12 capas y dimensión oculta de 768. La compresión se aplica en el rango `k=32`, pero según la propia model card el ratio de compresión físico es de 1.00x (0,0 % de reducción), es decir, no se elimina ningún parámetro del modelo original. El resultado es un checkpoint que mantiene la topología completa de BERT-Base pero con pesos modificados por el proceso de poda.

La relevancia de esta ficha es doble: por un lado documenta una técnica de poda semi-estructurada (2:4 / N:M) con calibración de Jacobiano y estimador STE; por otro, sirve como advertencia empírica, ya que la precisión final en SST-2 cae al 51,38 % frente al 91,63 % del modelo profesor, una degradación de 40,25 puntos que lo sitúa cerca del azar en una tarea binaria. Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base, 12 capas, D=768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de BERT-Base) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción de topología con NeuralOps |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base `uncased`: un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con una cabeza de clasificación de 2 etiquetas para SST-2. El entrenamiento original corresponde al fine-tuning estándar de BERT-Base sobre GLUE SST-2, que alcanza un 91,63 % de precisión en validación (el "teacher baseline" citado en la model card).

Sobre ese modelo se aplica `ASTPruner`, un podador vectorizado semi-estructurado que combina patrones 2:4 y N:M, calibración empírica mediante Jacobiano, rotación de coordenadas PCA y un estimador straight-through (STE) suavizado. El pipeline evalúa cuatro rangos (`k=256, 128, 64, 32`) y, cuando la caída de precisión supera el 2,0 % con una reducción superior a 1,10x, activa un "healing" con LoRA de rango 8 (50 pasos, `lr=2e-4`, presupuesto de 45 s). En este checkpoint el healing no se aplicó (`LoRA Recovery Applied: False`) y el ratio de compresión resultante es 1.00x, por lo que todos los rangos colapsan al mismo resultado: 51,38 % de precisión. La evaluación se realizó físicamente en una NVIDIA RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, orientada específicamente a la tarea SST-2 de GLUE.
- Codificación de texto en inglés con la tokenización `bert-base-uncased` estándar (vocabulario WordPiece de 30.522 tokens).
- Capacidad de extracción de representaciones contextuales a nivel de token y de secuencia (aprovechable como encoder congelado, aunque degradado por la poda).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No soporta modo "thinking" ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado al inglés; el vocabulario `uncased` no está optimizado para otros idiomas.

## Casos de uso

- Investigación sobre poda de modelos: sirve como caso de estudio reproducible para medir el impacto de `ASTPruner` con distintos rangos sobre una tarea de clasificación estándar, comparando contra el baseline de 91,63 %.
- Docencia y divulgación sobre compresión: permite ilustrar en un notebook cómo un pipeline de poda mal calibrado puede degradar severamente la precisión, usando SST-2 como banco de pruebas controlado.
- Validación de infraestructura NeuralOps: útil para comprobar que el flujo de reconstrucción (`compress_model` + `load_state_dict` con `strict=False`) funciona correctamente antes de aplicar el pipeline a modelos mayores.
- Baseline negativo en experimentos de destilación o cuantización: al rendir cerca del azar (51,38 %), sirve como cota inferior frente a la que comparar técnicas de recuperación (LoRA healing, fine-tuning posterior, etc.).
- Pruebas de integración de la API `load_surgeried_model` del Hub de NeuralOps: permite verificar la carga de checkpoints "surgically compressed" en pipelines de CI sin depender de modelos grandes.
- Análisis de robustez ante distribuciones de pesos alteradas: útil para estudiar cómo responden las cabezas de clasificación cuando los pesos del encoder han sido transformados por rotaciones PCA y poda.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| GLUE SST-2 (validation) | Accuracy | 51,38 % | No |

Comparativa interna publicada en la model card (todos los rangos dan el mismo resultado):

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Healed Acc | Parity vs teacher (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1.00x | 109.483.778 (-0,0 %) | 51,38 % | 51,38 % | -40,25 % |
| 128 | 1.00x | 109.483.778 (-0,0 %) | 51,38 % | 51,38 % | -40,25 % |
| 64 | 1.00x | 109.483.778 (-0,0 %) | 51,38 % | 51,38 % | -40,25 % |
| 32 | 1.00x | 109.483.778 (-0,0 %) | 51,38 % | 51,38 % | -40,25 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 (109 M de parámetros) y en torno a 0,25-0,5 GB en FP16; el checkpoint serializado ocupa 370,9 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor realizó la evaluación en una NVIDIA RTX 3090 (24 GB), pero el modelo es sobredimensionado para esa tarjeta.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: al requerir reconstrucción de topología con NeuralOps, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin exportar previamente a un formato estándar de `transformers` (el `pytorch_model.bin` se carga con `strict=False` sobre un BERT-Base recién instanciado). El flujo recomendado es `neuralops.hub.load_surgeried_model` o el script de reconstrucción de la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-ast-pruner-sst2` | 109,5 M | 512 | 51,38 % | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` (fine-tuned SST-2, teacher) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face / `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face / `transformers` |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | ~92 % (referencia pública) | Apache 2.0 | Hugging Face / `transformers` |

La comparativa deja claro que el checkpoint comprimido no compite con alternativas estándar en precisión: cualquier BERT-Base afinado en SST-2 supera los 90 puntos, mientras que este artefacto se queda en 51,38 %. Su interés es metodológico (pipeline de poda) y no de rendimiento.

## Limitaciones y advertencias

- Precisión muy por debajo del estado del arte: 51,38 % frente al 91,63 % del profesor, una caída de 40,25 puntos que lo sitúa cerca del clasificador aleatorio en una tarea binaria.
- Ratio de compresión efectivo nulo: 1.00x y 0,0 % de reducción de parámetros, por lo que no aporta ninguna ventaja de tamaño, memoria ni latencia frente al modelo original.
- El "healing" con LoRA no se aplicó (`LoRA Recovery Applied: False`), de modo que no hay recuperación de precisión documentada.
- Requiere el framework NeuralOps para reconstruir la topología antes de cargar los pesos; no es un checkpoint estándar de `transformers` y no funciona con `from_pretrained` directo.
- El `model-index` marca el resultado como `verified: false`; el 51,38 % es un dato declarado por el autor y no auditado de forma independiente.
- Solo inglés (`uncased`); no apto para otros idiomas sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de predicciones erróneas sistemáticas por la degradación de los pesos.
- Sesgos heredados de BERT-Base `uncased` y del corpus SST-2 (reseñas de películas en inglés, dominio estrecho).
- Licencia MIT permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue en producción.
- Fecha de creación del repositorio (2026-11-10) y actualización (2026-11-11) muy recientes; el ecosistema NeuralOps puede estar en evolución y romper compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-ast-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `ASTPruner`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/ast_pruner.py
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
