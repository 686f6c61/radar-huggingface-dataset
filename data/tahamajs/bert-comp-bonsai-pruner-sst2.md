# tahamajs/bert-comp-bonsai-pruner-sst2

## Resumen

`bert-comp-bonsai-pruner-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con el motor de compresión `bonsai_pruner` (familia `bonsai_factory`) de la librería NeuralOps, desarrollada por tahamajs. El objetivo declarado del proyecto es servir como banco de pruebas reproducible de técnicas de compresión física de modelos (poda progresiva, factores de bajo rango, curación LoRA) sobre arquitecturas transformer encoder estándar.

El modelo mantiene la arquitectura BERT-base original: 12 capas, dimensión oculta 768 y 109.483.778 parámetros. A pesar de la nomenclatura de "compresión", el checkpoint serializado en el rango de exhibición `k=32` no reduce parámetros (ratio físico 1.00x, reducción del 0,0 %), por lo que en la práctica es un BERT-base afinado en SST-2 con metadatos de compresión y telemetría asociada.

Su relevancia es metodológica más que de rendimiento: documenta una evaluación Pareto multi-rango (k=256, 128, 64, 32) sobre la partición de validación de SST-2 (872 muestras), con una línea base de profesor del 91,63 % de accuracy y un resultado final del 86,81 %. Es útil para quienes investigan pipelines de compresión y quieren comparar el comportamiento del motor NeuralOps frente a alternativas como poda estructurada o destilación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas, dimensión oculta 768) |
| Parámetros totales | 109.483.778 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT-base, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizador en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

La base es `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas con 109.483.778 parámetros y dimensión oculta 768. Sobre esa base se realizó un afinado supervisado para clasificación binaria de sentimiento (2 etiquetas) en GLUE SST-2, seguido de la aplicación del compresor `bonsai_pruner` en el rango `k=32`, que según la model card no aplica curación LoRA (`LoRA Recovery Applied: False`) y no reduce el número de parámetros.

La metodología NeuralOps documenta una evaluación multi-rango (k=256, 128, 64, 32) sobre la partición de validación de SST-2 con 872 muestras, ejecutada en una NVIDIA GeForce RTX 3090 (24 GB). La política de curación LoRA descrita consiste en aplicar adaptadores de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x; en este checkpoint concreto esa condición no se activó. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2 ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, con dos etiquetas de salida.
- Generación de logits y probabilidades por clase mediante `BertForSequenceClassification`.
- Inferencia por lotes con tokenizador `bert-base-uncased` estándar.
- Integración con el ecosistema NeuralOps mediante `load_surgeried_model` para carga en una línea.
- Reconstrucción del grafo comprimido con `compress_model` y carga del state dict con `strict=False`.
- Telemetría de compresión legible por máquina en `compression_summary.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos cortos en inglés con un accuracy del 86,81 % en SST-2, suficiente para agregar métricas de satisfacción en catálogos de e-commerce.
- Moderación de comentarios: se puede usar como filtro de polaridad para priorizar revisiones humanas de contenido negativo en foros o redes, dado su bajo coste de inferencia frente a LLM generativos.
- Monitorización de reputación de marca: procesar menciones en inglés y agregar la proporción de sentimiento positivo/negativo por periodo y fuente.
- Investigación en compresión de modelos: sirve como referencia reproducible del motor `bonsai_pruner` en el rango k=32 para comparar con poda estructurada, destilación o cuantización en la misma tarea.
- Docencia y experimentación: ejemplo mínimo de pipeline NeuralOps con reconstrucción de topología comprimida y carga de pesos con `strict=False`, útil en cursos de eficiencia de modelos.
- Evaluación de pipelines de clasificación: al ser un BERT-base estándar con licencia MIT, se puede integrar en tests de regresión de sistemas de NLP que necesiten un clasificador de sentimiento de referencia.
- Baseline para ablaciones: comparar el efecto de la curación LoRA y de distintos rangos k sobre la accuracy de SST-2 en un entorno controlado (RTX 3090, 872 muestras).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo / configuración | Dataset | Métrica | Valor |
|---|---|---|---|
| Profesor (BERT-base SST-2) | GLUE SST-2, validation | Accuracy | 91,63 % |
| `bonsai_pruner` k=256 | GLUE SST-2, validation | Accuracy | 86,81 % |
| `bonsai_pruner` k=128 | GLUE SST-2, validation | Accuracy | 86,81 % |
| `bonsai_pruner` k=64 | GLUE SST-2, validation | Accuracy | 86,81 % |
| `bonsai_pruner` k=32 (checkpoint publicado) | GLUE SST-2, validation | Accuracy | 86,81 % |

El delta de paridad frente al profesor es de -4,82 puntos en todos los rangos evaluados. El ratio de compresión físico es 1,00x en todos los casos, con reducción de parámetros del 0,0 %. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,44 GB de pesos (370,9 MB) más activaciones; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: NVIDIA RTX 3090 (usada por el autor para la evaluación), RTX 4090, A100 o H100 para despliegues por lotes de alto throughput; cualquier GPU con soporte CUDA es suficiente.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch nativo con `transformers`, `neuralops.hub.load_surgeried_model`, y servidores de inferencia estándar compatibles con BERT (por ejemplo TorchServe o FastAPI con `transformers`). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación del autor se ejecutó en una RTX 3090 con un presupuesto de curación LoRA de 45 segundos, pero no se publican cifras de latencia por muestra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-bonsai-pruner-sst2` | 109.483.778 | no disponible | 86,81 % (declarado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 tokens (arquitectura) | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109.483.778 | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoría (clasificadores BERT para SST-2). No se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que solo se comparan parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El checkpoint no reduce parámetros (ratio 1,00x), por lo que no aporta ventajas de eficiencia frente al BERT-base original; su interés es metodológico.
- La accuracy declarada (86,81 %) es inferior a la del profesor (91,63 %) en 4,82 puntos; el autor no documenta la causa de esta brecha.
- Los resultados del model-index están marcados como no verificados (`verified: false`); deben tratarse como datos del autor.
- Modelo entrenado y evaluado únicamente en inglés; no soporta otros idiomas.
- Es un clasificador de sentimiento binario, no un modelo generativo: no puede usarse para resumen, traducción, código ni diálogo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en dominios distintos de SST-2 (por ejemplo, sarcasmo, opiniones domain-specific o textos largos).
- Sesgos heredados de `bert-base-uncased` y de la composición de SST-2 (reseñas de películas), que pueden no generalizar a otros dominios.
- La licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0; conviene revisar ambas licencias antes de desplegar en producción.
- La carga requiere la librería NeuralOps y reconstruir la topología con `compress_model` antes de aplicar el state dict; no es un checkpoint estándar cargable solo con `transformers`.
- No se documentan límites de longitud de contexto específicos ni comportamiento con secuencias superiores a las soportadas por BERT-base.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-bonsai-pruner-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/bonsai_pruner.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
