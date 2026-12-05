# tahamajs/bert-comp-kronecker-compressor-sst2

## Resumen

`bert-comp-kronecker-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido físicamente mediante descomposición tensorial de Kronecker y posteriormente "curado" con LoRA, publicado por el usuario tahamajs dentro del ecosistema NeuralOps. El modelo parte de un BERT-Base afinado en GLUE SST-2 (clasificación de sentimiento binaria en inglés) y aplica el motor `kronecker_compressor` de la librería NeuralOps en el rango Pareto seleccionado `k=128`, logrando una reducción de parámetros del 55,76 % (de 109,48 M a 48,44 M) y un ratio de compresión físico de 2,26x.

El interés de esta ficha no reside en su calidad como clasificador —el rendimiento es muy inferior al del profesor original—, sino en su valor como artefacto de investigación sobre compresión de modelos: documenta una evaluación multi-rango (k=256, 128, 64, 32), telemetría de compresión en `compression_summary.json` y una receta de reconstrucción reproducible con la API de NeuralOps. Es, en la práctica, un banco de pruebas de técnicas de descomposición tensorial aplicadas a transformers, no un modelo listo para producción.

La relevancia actual es metodológica: el autor publica tanto el checkpoint comprimido como las métricas de fidelidad frente al profesor (91,63 % de accuracy en SST-2), lo que permite evaluar el coste real de la compresión agresiva. El resultado del checkpoint serializado es un 49,08 % de accuracy en validación, es decir, una degradación de 42,55 puntos respecto al profesor, lo que sitúa al modelo cerca del azar en una tarea binaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimensión oculta D=768 |
| Parámetros totales | 48.436.994 (comprimido); profesor original: 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de BERT-Base, típicamente 512 tokens) |
| Tipos de cuantización | No se documentan cuantizaciones; el artefacto es un state dict PyTorch con factores de bajo rango y adaptadores LoRA integrados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch), más `config.json`, `compression_summary.json` y assets de tokenizer BERT-base-uncased |
| Ratio de compresión | 2,26x (rango k=128) |
| Reducción de parámetros | -55,76 % |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Librería | `neuralops` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-Base estándar (12 capas de encoder transformer, D=768, vocabulario `bert-base-uncased`) afinado previamente en GLUE SST-2 como profesor. Sobre ese profesor, NeuralOps aplica una descomposición de Kronecker sobre los tensores de peso, sustituyéndolos por factores de menor rango controlados por el parámetro `k`. En el rango `k=128` el modelo resultante conserva 48,44 M de parámetros, un 55,76 % menos que el original.

El proceso de "curación" (healing) se activa cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x: en ese caso se aplica un LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. Los adaptadores LoRA quedan integrados en el state dict serializado. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se documentan detalles sobre el dataset de entrenamiento del profesor más allá de GLUE SST-2, ni sobre el uso de RLHF/DPO (no aplicable a un clasificador de este tipo).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) en inglés sobre textos tipo SST-2.
- Inferencia con la topología comprimida reconstruida mediante `compress_model` de NeuralOps y carga del state dict con `strict=False`.
- Carga simplificada vía `load_surgeried_model` del Hub de NeuralOps (modelo y tokenizer en una línea).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Multilingüe: no; únicamente inglés.
- Capacidad de generación de texto: no; es un modelo de clasificación con cabeza de 2 etiquetas.

## Casos de uso

- Investigación en compresión de modelos: sirve como referencia reproducible para medir el impacto de la descomposición de Kronecker en la fidelidad downstream, comparando los rangos k=256, 128, 64 y 32 documentados en `compression_summary.json`.
- Docencia y divulgación: ejemplo práctico de pipeline de compresión + LoRA healing sobre un transformer pequeño, con receta de reconstrucción incluida en la model card.
- Baseline de experimentos de destilación o pruning: el checkpoint comprimido y su métrica de paridad frente al profesor (91,63 %) permiten comparar técnicas alternativas de reducción de parámetros.
- Pruebas de integración de la librería NeuralOps: validación de la API `compress_model` y `load_surgeried_model` en un caso real con artefactos serializados.
- Benchmarking de infraestructura de inferencia: al ocupar ~92,5 MB de pesos, es útil para medir latencia y throughput de frameworks en GPUs de gama baja o entornos CPU.
- Prototipado de clasificadores de sentimiento con restricciones de memoria extrema: solo si se acepta la baja accuracy (~49 %), por ejemplo en demos internas o tests de humo de pipelines de NLP.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Modelo / variante | Ratio físico | Params comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-Base SST-2 | 1,00x | 109.483.778 | — | 91,63 % | 0,00 |
| k=256 | 1,57x | 69.670.658 (-36,4 %) | 59,40 % | 50,92 % (LoRA) | -40,71 |
| k=128 (checkpoint publicado) | 2,26x | 48.436.994 (-55,8 %) | 52,52 % | 49,08 % (LoRA) | -42,55 |
| k=64 | 2,90x | 37.820.162 (-65,5 %) | 51,38 % | 49,08 % (LoRA) | -42,55 |
| k=32 | — | — | FAIL_CRASH | — | — |

Métrica oficial del model-index: GLUE SST-2 validation accuracy = 49,08 % (no verificada). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 48,44 M de parámetros (~190 MB de pesos) más activaciones; el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090), así como GPUs de datacenter (A100, H100) si se integra en pipelines más grandes; el autor evaluó en una RTX 3090 (24 GB).
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la reconstrucción requiere la librería NeuralOps (`compress_model` + carga del state dict); no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, dado que el checkpoint no es un modelo transformers estándar hasta reconstruir la topología.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/bert-comp-kronecker-compressor-sst2` | 48,44 M (comprimido) | No disponible | 49,08 % | MIT | Hugging Face (neuralops) |
| `google-bert/bert-base-uncased` (profesor afinado SST-2) | 109,48 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación directa con DistilBERT no puede cerrarse con datos de esta ficha, pero el orden de magnitud de parámetros es similar; la diferencia clave es que el checkpoint de NeuralOps prioriza la reducción física de pesos sobre la fidelidad, mientras que las alternativas estándar mantienen accuracy cercana al profesor.

## Limitaciones y advertencias

- Accuracy de 49,08 % en SST-2, prácticamente equivalente al azar en una tarea binaria; no es apto para uso en producción como clasificador de sentimiento.
- El "healing" con LoRA empeora el resultado zero-shot en el rango publicado (de 52,52 % a 49,08 %), lo que sugiere que la receta de curación no está bien calibrada para este checkpoint.
- El rango k=32 falla con `FAIL_CRASH`; no hay checkpoint válido en ese extremo del Pareto.
- Solo inglés; sin soporte multilingüe.
- No es un modelo de generación ni soporta tool calling, agentes o razonamiento multi-paso.
- La carga requiere reconstruir la topología con NeuralOps antes de aplicar el state dict (`strict=False`), lo que añade dependencia de una librería no estándar y riesgo de desajustes silenciosos de pesos.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones sin significado fiable por la degradación de accuracy.
- Licencia MIT permite uso comercial, pero la calidad del modelo desaconseja cualquier despliegue real.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-kronecker-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/kronecker_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
