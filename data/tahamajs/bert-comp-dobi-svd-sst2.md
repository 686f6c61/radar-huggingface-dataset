# tahamajs/bert-comp-dobi-svd-sst2

## Resumen

`bert-comp-dobi-svd-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el autor tahamajs dentro del ecosistema NeuralOps. El modelo aplica una compresión SVD de bajo rango mediante el motor `dobi_svd` (familia `dobi_factory`), reduciendo el número de parámetros de 109,48 M a 35,17 M, lo que supone una ratio de compresión física de 3,11x y una reducción del 67,9 %. Sobre el checkpoint comprimido se aplica un "healing" con LoRA de rango 8 para recuperar parte de la precisión perdida.

El modelo es relevante como ejemplo práctico de compresión agresiva de transformers con recuperación posterior mediante adaptadores de bajo rango: la evaluación multi-rango (k=256, 128, 64 y 32) sobre la partición de validación de SST-2 (872 muestras) documenta el compromiso entre ratio de compresión y precisión. El checkpoint empaquetado corresponde al rango k=64.

La precisión final declarada es del 64,22 % en SST-2, frente al 91,63 % del modelo profesor original, lo que sitúa la pérdida de paridad en -27,41 puntos. Es, por tanto, un artefacto de investigación sobre compresión de modelos más que un clasificador listo para producción. La arquitectura subyacente es BERT-base (transformer encoder de 12 capas, dimensión oculta 768), con licencia MIT y pesos en formato PyTorch (`pytorch_model.bin`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), comprimido mediante SVD de bajo rango (`dobi_svd`) |
| Parámetros totales | 35.170.562 (checkpoint empaquetado, k=64); modelo base original: 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base-uncased admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantización | No disponible (la compresión es por descomposición SVD, no por cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109.483.778 parámetros) ya afinado sobre GLUE SST-2. Sobre esa base se aplica el compresor `dobi_svd` del registro `COMPRESSOR_REGISTRY` de NeuralOps, implementado en `neuralops/compression/svd/dobi_svd.py`. La compresión sustituye matrices por factores de bajo rango con rango k seleccionado según un criterio de Pareto; el checkpoint publicado usa k=64 y alcanza 35.170.562 parámetros (-67,88 %, ratio 3,113x).

Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "healing" con LoRA de rango r=8 durante 50 pasos con learning rate 2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de SST-2 (872 muestras). No se detalla en la información disponible la composición del dataset de entrenamiento más allá de GLUE SST-2, ni si hubo RLHF o DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación de sentimiento binaria (0 = negativo, 1 = positivo) sobre texto en inglés, heredada del ajuste en GLUE SST-2.
- Inferencia estándar de `BertForSequenceClassification` tras reconstruir la topología comprimida y cargar el state dict.
- Carga directa mediante la API `load_surgeried_model` de NeuralOps Hub.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés (tokenizer `bert-base-uncased`).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación en compresión de modelos: sirve como referencia reproducible para comparar el motor `dobi_svd` con otras técnicas de compresión (pruning, cuantización, destilación) sobre una tarea estándar como SST-2.
- Análisis del compromiso precisión-compresión: el `compression_summary.json` permite estudiar la curva de Pareto entre rangos k=256, 128, 64 y 32 sin reentrenar.
- Prototipado de pipelines de clasificación de bajo coste: con 35 M de parámetros y 67,2 MB de pesos, puede desplegarse en entornos con memoria muy limitada para pruebas de concepto, asumiendo la pérdida de precisión.
- Docencia y demostraciones: ejemplo didáctico de SVD aplicado a transformers y de recuperación mediante LoRA de rango bajo.
- Baseline para técnicas de "healing": punto de partida para experimentar con distintos rangos LoRA, pasos o presupuestos de recuperación.
- Validación de la librería NeuralOps: caso de prueba de la API `compress_model` y `load_surgeried_model` en un flujo completo de compresión, serialización y carga.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Modelo / configuración | Ratio físico | Parámetros | SST-2 validación (zero-shot) | SST-2 validación (con LoRA) | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (BERT-base SST-2) | 1,00x | 109.483.778 | — | 91,63 % | — |
| k=256 | 2,39x | 45.792.002 | 52,41 % | 50,92 % | -40,71 % |
| k=128 | 2,39x | 45.792.002 | 52,41 % | 50,92 % | -40,71 % |
| k=64 (publicado) | 3,11x | 35.170.562 | 51,38 % | 64,22 % | -27,41 % |
| k=32 | 3,67x | 29.859.842 | 49,77 % | 65,83 % | -25,80 % |

Evaluación realizada sobre 872 muestras de la partición de validación de GLUE SST-2 en una RTX 3090. Nótese que los resultados con LoRA en k=256 y k=128 son inferiores a los zero-shot, lo que sugiere inestabilidad en el proceso de healing para esos rangos. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 35,17 M de parámetros en FP32 el modelo ocupa aproximadamente 140 MB de pesos, más activaciones y buffers. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; la evaluación del autor se hizo en una RTX 3090, pero no es necesaria para inferencia.
- Cabe en GPU consumer: sí, en cualquier modelo moderno (GTX 1060 en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo con `transformers` + `neuralops` para reconstruir la topología comprimida; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo estas herramientas no son aplicables directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/bert-comp-dobi-svd-sst2` (k=64) | 35,17 M | No disponible | 64,22 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,48 M | 512 tokens | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| BERT-base comprimido por otras técnicas (pruning/cuantización) | Variable | 512 tokens | No disponible | Variable | Variable |

La comparativa con alternativas de compresión equivalentes no está disponible en la información proporcionada; el propio autor solo reporta los cuatro rangos de su motor `dobi_svd`.

## Limitaciones y advertencias

- Pérdida de precisión severa: 64,22 % frente al 91,63 % del profesor (-27,41 puntos), muy por debajo de lo aceptable en producción.
- Los resultados están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- El healing con LoRA empeora el resultado en k=256 y k=128 respecto al zero-shot, lo que indica un proceso de recuperación inestable.
- Solo inglés y solo clasificación binaria de sentimiento; no es un modelo de propósito general.
- Riesgo de sesgos heredados de `bert-base-uncased` y de la composición de SST-2 (reseñas de cine), no evaluado en la model card.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas sistemáticas por la degradación de pesos.
- La licencia MIT permite uso comercial, pero la precisión del checkpoint desaconseja su uso en producción sin una reevaluación exhaustiva.
- Requiere la librería NeuralOps para reconstruir la topología comprimida antes de cargar el state dict; no es un checkpoint estándar de `transformers`.
- No se documentan límites de contexto específicos del checkpoint comprimido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-dobi-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `dobi_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dobi_svd.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
