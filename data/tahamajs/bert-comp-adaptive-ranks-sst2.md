# tahamajs/bert-comp-adaptive-ranks-sst2

## Resumen

`tahamajs/bert-comp-adaptive-ranks-sst2` es un checkpoint de clasificación de sentimiento obtenido a partir de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y comprimido con el motor `AdaptiveRanksCompressor` (familia SVD) de la librería open source NeuralOps, desarrollada por taha. El modelo aplica selección dinámica de rango por capa a partir del espectro de valores singulares y, posteriormente, un proceso de "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`) para recuperar parte de la precisión perdida por la compresión.

El checkpoint publicado corresponde al rango k=256, con 67.034.882 parámetros (reducción del 38,77 % respecto al BERT-base original de 109.483.778 parámetros, ratio físico 1,633x) y una precisión declarada de 75,80 % en la partición de validación de GLUE SST-2, frente al 91,63 % del profesor sin comprimir. Es relevante como caso de estudio reproducible de compresión agresiva con recuperación parcial: la brecha de 15,83 puntos porcentuales deja claro que la técnica sirve para investigación sobre eficiencia de modelos más que para producción de análisis de sentimiento.

La ficha describe un experimento de ingeniería de compresión orientado a desarrolladores e investigadores que comparan métodos SVD de rango adaptativo, no un modelo listo para desplegar en tareas sensibles a la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimensión D=768, comprimido mediante SVD de rango adaptativo por capa + LoRA healing |
| Parametros totales | 67.034.882 (checkpoint comprimido, k=256); base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (tokenizador heredado de `bert-base-uncased`) |
| Tipos de cuantizacion | no disponible; el paquete incluye tensores de baja gama (factores de bajo rango y buffers) y adaptadores LoRA fundidos en `pytorch_model.bin`, no cuantización de enteros |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`, state_dict serializado) |
| Libreria de carga | `neuralops` (reconstrucción con `compress_model` antes de cargar el state_dict) |
| Tarea / pipeline | Clasificación de texto binaria (0=negativo, 1=positivo), GLUE SST-2 |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 42 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, D=768, 109.483.778 parámetros) y se comprime con `AdaptiveRanksCompressor`, una implementación SVD de la familia "svd" registrada en `COMPRESSOR_REGISTRY` como `adaptive_ranks`. El compresor elige un rango por capa dinámicamente en función de la energía de los valores singulares, de modo que las capas con espectros más concentrados se truncan más y las que retienen más información conservan rango mayor. El resultado es un modelo físicamente reducido: 67.034.882 parámetros con k=256, un 38,77 % menos y ratio de compresión 1,633x.

Sobre el modelo comprimido se aplica LoRA healing con rango r=8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, que es la heurística documentada cuando la compresión en zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. La evaluación del barrido de rangos (k=256, 128, 64, 32) se realizó de forma física en una NVIDIA GeForce RTX 3090 de 24 GB sobre las 872 muestras del split de validación de GLUE SST-2. No se documentan datos de preentrenamiento ni de afinado específicos; el autor atribuye el checkpoint al resulty de aplicar su pipeline sobre el modelo base ya afinado en SST-2.

El empaquetado incluye `pytorch_model.bin`, `config.json` (con las marcas `compression_method: "adaptive_ranks"` y `compression_rank: 256`), `compression_summary.json` y los ficheros de tokenizador estándar de `bert-base-uncased`. La carga requiere reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model` antes de aplicar el state_dict con `strict=False`, o usar la API `neuralops.hub.load_surgeried_model`.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre frases cortas, formato SST-2.
- Inferencia mediante `BertForSequenceClassification` una vez reconstruida la topología comprimida y cargado el state_dict.
- Capacidad de generación de texto: no disponible (es un encoder BERT con cabeza de clasificación).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, el modelo está declarado solo para inglés.
- Capacidad especial: checkpoint comprimido con métricas de eficiencia (parámetros, ratio, degradación) y telemetría de barrido de rangos en `compression_summary.json`.
- Modo "thinking": no disponible.

## Casos de uso

- Evaluación comparativa de métodos de compresión SVD: sirve como referencia reproducible para medir la caída de precisión de `AdaptiveRanksCompressor` frente a técnicas como truncado SVD uniforme o pruning estructurado, usando el par profesor/estudiante (91,63 % frente a 75,80 %) y el barrido k=256/128/64/32.
- Investigación sobre LoRA healing: permite reproducir el efecto de un adaptador LoRA de rango 8 y 50 pasos tras compresión, y comparar la recuperación en distintos rangos (por ejemplo, k=32 recuperó de 50,00 % a 68,12 %, mientras k=64 empeoró).
- Prototipado de clasificación de reseñas en inglés en entornos con presupuesto de memoria muy ajustado: 67 millones de parámetros y un repositorio de 0,1 GB reducen el espacio en disco y los tiempos de carga frente a BERT-base completo, a cambio de una precisión notablemente menor.
- Docencia y demostraciones de eficiencia de modelos: el flujo de reconstrucción con `compress_model` y carga con `strict=False` ilustra de forma explícita cómo un checkpoint comprimido no es directamente compatible con la API de `transformers`.
- Validación de pipelines de empaquetado: el repositorio incluye `compression_summary.json` y un `config.json` etiquetado, lo que permite probar herramientas de trazabilidad de artefactos comprimidos en un hub de modelos.
- Benchmark de hardware y latencia en GPU de consumo: al ser un modelo pequeño puede ejecutarse en tarjetas de gama media para medir throughput de inferencia de checkpoints comprimidos, como se hizo en la evaluación sobre RTX 3090.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la partición de validación de GLUE SST-2 (872 muestras). El profesor de referencia es `google-bert/bert-base-uncased` afinado en SST-2 con 91,63 % de precisión.

| Modelo / rango | Ratio físico | Parámetros comprimidos (reducción) | Zero-shot | Tras LoRA healing | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| BERT-base SST-2 (profesor) | 1,00x | 109.483.778 | no disponible | 91,63 % | referencia |
| `k=256` (checkpoint publicado) | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 75,80 % | -15,83 pp |
| `k=128` | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 61,47 % | -30,16 pp |
| `k=64` | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 50,92 % | -40,71 pp |
| `k=32` | 3,67x | 29.859.842 (-72,7 %) | 50,00 % | 68,12 % | -23,51 pp |

Observaciones a partir de los datos del autor: la precisión zero-shot cae por debajo del 60 % en todos los rangos; el healing recupera 16,28 pp en k=256, 9,06 pp en k=128 y 18,12 pp en k=32, pero degrada ligeramente en k=64 (de 51,38 % a 50,92 %). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 67 millones de parámetros en float32 el peso ocupa en torno a 268 MB, y en float16 en torno a 134 MB, cifras coherentes con un repositorio de 0,1 GB en disco.
- GPU recomendadas: el autor realizó la evaluación en una NVIDIA GeForce RTX 3090 (24 GB). Cualquier GPU con al menos 1 GB de VRAM puede alojar el modelo holgadamente; no se reqieren tarjetas de centros de datos.
- GPU de consumo: sí cabe en GPU de consumo, desde tarjetas integradas con más de 1 GB de memoria dedicada hasta cualquier modelo reciente de NVIDIA o AMD.
- Opciones de despliegue: `neuralops` (`compress_model` + carga del state_dict, o `neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint BERT comprimido con tensores de bajo rango, la exportación a GGUF no está soportada en la información disponible.
- Latencia y throughput: no disponible. El único dato de tiempo documentado es el presupuesto de 45 segundos para el proceso de healing, no la inferencia.
- Requisito adicional: el tokenizador se carga directamente desde `transformers` (`AutoTokenizer.from_pretrained(repo_id)`), por lo que hace falta tener `transformers`, `torch`, `huggingface_hub` y `neuralops` instalados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GLUE SST-2 Validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-adaptive-ranks-sst2` (k=256) | 67.034.882 | no disponible | 75,80 % (declarado, no verificado) | MIT | Hugging Face, librería `neuralops` |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109.483.778 | no disponible | 91,63 % (declarado por el autor) | Apache 2.0 para el base; verificar licencia del afinado | Hugging Face, `transformers` |
| Otros checkpoints del zoo NeuralOps (k=128, 64, 32) | 45,79 M / 35,17 M / 29,86 M | no disponible | 61,47 % / 50,92 % / 68,12 % | MIT | mismo repositorio del autor |
| Modelos BERT-base comprimidos genéricos con cuantización int8 | no disponible | no disponible | no disponible | variable | no disponible en la información |

No se dispone de datos de benchmarks de terceros ni de comparaciones independientes contra DistilBERT u otras alternativas de menor tamaño.

## Limitaciones y advertencias

- Caída de precisión de 15,83 puntos porcentuales frente al profesor (75,80 % vs 91,63 %); el modelo no es adecuado para producción de análisis de sentimiento sin validación adicional propia.
- Los resultados del model-index están marcados como `verified: false` y provienen del propio autor; la métrica de 75,80 % no está verificada de forma independiente.
- Comportamiento inestable entre rangos: k=32 (68,12 % tras healing) supera a k=64 (50,92 %) pese a comprimir más, lo que sugiere que el pipeline de recuperación no es monótono.
- La precisión zero-shot se sitúa en el entorno del azar (50,00 % en k=32, 59,52 % en k=256); sin aplicar LoRA healing el checkpoint es inutilizable.
- No es directamente cargable con `AutoModel` ni `BertForSequenceClassification.from_pretrained(repo_id)`: exige reconstruir la topología comprimida con `neuralops` y cargar el state_dict con `strict=False`. Un `strict=False` mal usado puede ocultar claves ausentes.
- Modelo solo en inglés; no soporta otros idiomas ni razonamiento, generación, visión o tool calling.
- Longitud máxima de secuencia, datos de sesgo y riesgo de alucinación de sentimiento en dominios fuera de SST-2 (reseñas de películas) no están documentados.
- Licencia MIT en el repositorio del autor; el modelo base `google-bert/bert-base-uncased` tiene condiciones propias de Apache 2.0 que conviene verificar antes de uso comercial.
- Requiere la librería `neuralops`, mantenida por el mismo autor; riesgo de dependencia de proyecto pequeño sin garantía de soporte a largo plazo.
- El repositorio tiene poca tracción (42 descargas, 0 likes) y la API `load_surgeried_model` aparece truncada en la model card, por lo que conviene comprobar la disponibilidad real de esa función en la versión publicada de la librería.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-adaptive-ranks-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/adaptive_ranks.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (config sst2): https://huggingface.co/datasets/nyu-mll/glue
