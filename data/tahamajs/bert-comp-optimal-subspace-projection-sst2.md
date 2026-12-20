# tahamajs/bert-comp-optimal-subspace-projection-sst2

## Resumen

`bert-comp-optimal-subspace-projection-sst2` es un checkpoint comprimido y "curado" mediante LoRA de `google-bert/bert-base-uncased`, ajustado a la tarea de clasificacion de sentimiento de GLUE SST-2. Lo publica el autor `tahamajs` dentro del proyecto NeuralOps, una libreria de compresion de modelos que agrupa tecnicas de reduccion de parametros (SVD, proyeccion en subespacios optimal, cuantizacion y reparacion con LoRA) bajo el nombre de "Compressor Zoo".

El modelo aplica el compresor `optimal_subspace_projection` (SVD aleatorizado con conciencia de activaciones) con rango `k=256`, reduciendo el modelo base de 109,5 M de parametros a 67,0 M (-38,8 %, ratio fisico 1,63x). Tras la compresion se aplica un proceso de "LoRA healing" con r=8 y 50 pasos para recuperar parte de la precision perdida. El resultado es un clasificador binario de sentimiento en ingles con 72,59 % de accuracy en la validacion de SST-2, frente al 91,63 % del profesor original (-19,04 puntos).

Su relevancia es fundamentalmente metodologica: no es un modelo pensado para produccion, sino un artefacto diagnostico de frontera de Pareto que documenta el compromiso entre ratio de compresion y precision en cuatro rangos (256, 128, 64 y 32). El repositorio ocupa 0,1 GB e incluye pesos en `pytorch_model.bin`, configuracion, resumen de compresion y los activos del tokenizador de BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimension oculta 768), comprimido mediante proyeccion en subespacios optimal (SVD aleatorizado con conciencia de activaciones) |
| Parametros totales | 67.016.450 (modelo base original: 109.483.778; reduccion del 38,79 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base `bert-base-uncased` soporta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); requiere reconstruir la topologia comprimida con NeuralOps antes de cargar |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimension 768, y le aplica el compresor `OptimalSubspaceProjectionCompressor` de la familia `svd` de NeuralOps. La compresion se realiza a rango `k=256`, lo que reduce el numero de parametros a 67.016.450 y produce un ratio fisico de compresion de 1,634x. El autor evalua fisicamente cuatro rangos (256, 128, 64 y 32) en una NVIDIA GeForce RTX 3090 de 24 GB sobre el split de validacion de GLUE SST-2 (872 muestras).

Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido: adaptadores de rango r=8, 50 pasos de entrenamiento, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En el rango publicado (k=256), la precision zero-shot es del 50,92 % y sube al 72,59 % tras el healing, todavia 19,04 puntos por debajo del profesor (91,63 %). El checkpoint serializado incluye los factores de bajo rango y los adaptadores LoRA ya integrados en el state dict.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre texto corto, orientada a la tarea GLUE SST-2.
- Inferencia secuencial estandar de BERT mediante `BertForSequenceClassification` tras reconstruir la topologia comprimida.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas ni capacidades multimodales.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificacion multi-paso.
- Capacidad multilingue limitada al ingles, heredada del vocabulario `bert-base-uncased`.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluacion de tecnicas de compresion: el modelo sirve como referencia reproducible para medir la perdida de precision de `optimal_subspace_projection` a distintos rangos (k=256, 128, 64, 32) sobre una tarea estandar como SST-2.
- Investigacion sobre LoRA healing: permite estudiar cuanto recupera un adaptador LoRA de rango 8 entrenado durante 50 pasos tras una compresion SVD agresiva, con datos de telemetria en `compression_summary.json`.
- Analisis de fronteras de Pareto: util para construir curvas de compromiso entre ratio de compresion y accuracy y comparar compresores del "Compressor Zoo" de NeuralOps bajo las mismas condiciones.
- Docencia y divulgacion sobre compresion de modelos: ejemplo didactico de reduccion fisica de parametros en un transformer encoder con impacto cuantificado en la tarea downstream.
- Clasificacion de sentimiento de baja exigencia en prototipos: con 72,59 % de accuracy en SST-2, puede usarse en demos internas o pipelines exploratorios donde el coste computacional importe mas que la precision.
- Validacion de pipelines de reconstruccion: el flujo de `compress_model` + `load_state_dict(strict=False)` sirve para probar la compatibilidad de la libreria NeuralOps con checkpoints comprimidos antes de desplegar variantes mas precisas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validacion (872 muestras):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (publicado) | 1,63x | 67.016.450 (-38,8 %) | 50,92 % | 72,59 % (LoRA) | -19,04 pp |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 50,23 % | 72,25 % (LoRA) | -19,38 pp |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,20 % | 71,22 % (LoRA) | -20,41 pp |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 67,66 % (LoRA) | -23,97 pp |

El profesor `bert-base-uncased` ajustado a SST-2 alcanza 91,63 % de accuracy segun el autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (67 M de parametros en fp32 ocupan aproximadamente 268 MB); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo la compresion en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de gama baja.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: requiere la libreria NeuralOps para reconstruir la topologia comprimida antes de cargar los pesos; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-optimal-subspace-projection-sst2` (k=256) | 67,0 M | No disponible (base: 512 tokens) | 72,59 % (validacion, autor) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor ajustado a SST-2) | 109,5 M | 512 tokens | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face, transformers |
| Variantes comprimidas del mismo zoo (k=128, 64, 32) | 45,8 M / 35,2 M / 29,9 M | No disponible | 72,25 % / 71,22 % / 67,66 % | MIT | Solo telemetria en `compression_summary.json`; no empaquetadas |

No se dispone de comparativas con otros modelos de clasificacion de sentimiento comprimidos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad severa: 72,59 % frente al 91,63 % del profesor (-19,04 puntos), etiquetada por el autor como "Status: Degraded". No es apta para produccion sin reentrenamiento adicional.
- Riesgo de alucinacion y errores de clasificacion elevado: la precision zero-shot antes del healing es del 50,92 %, practicamente aleatoria para una tarea binaria.
- La evaluacion se realizo sobre solo 872 muestras del split de validacion de SST-2, sin test oficial ni validacion cruzada.
- Los resultados no estan verificados (`verified: false` en el model-index) y proceden unicamente del autor.
- Limitacion de idioma: solo ingles; el vocabulario `bert-base-uncased` no cubre adecuadamente otros idiomas.
- Dependencia de la libreria NeuralOps: la carga requiere reconstruir la topologia comprimida con `compress_model` antes de aplicar `load_state_dict(strict=False)`, lo que complica la integracion con ecosistemas estandar como transformers, vLLM o llama.cpp.
- Restricciones de licencia: MIT, permite uso comercial, pero el estado degradado del modelo desaconseja su uso en produccion.
- El checkpoint publicado solo corresponde al rango k=256; los rangos 128, 64 y 32 solo aparecen como telemetria, no como pesos descargables.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-optimal-subspace-projection-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/optimal_subspace_projection.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
