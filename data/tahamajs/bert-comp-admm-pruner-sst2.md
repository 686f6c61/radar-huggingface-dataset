# tahamajs/bert-comp-admm-pruner-sst2

## Resumen

`bert-comp-admm-pruner-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` y publicado por el usuario tahamajs dentro del ecosistema NeuralOps, una librería de compresión de modelos. El modelo se ha procesado con el motor `ADMMPruner`, que aplica poda ADMM (Alternating Direction Method of Multipliers) con reconstrucción capa a capa, sparsity semi-estructurada 2:4 y gradientes STE. El checkpoint serializado corresponde al rank `k=32` de una evaluación Pareto multi-rank (256, 128, 64, 32).

El dato más relevante es que, pese a la etiqueta de "modelo comprimido", la reducción física de parámetros es nula: mantiene los 109.483.778 parámetros del BERT-base original (ratio de compresión 1.00x, -0.00% de reducción). La accuracy declarada en la validación de GLUE SST-2 es del 52,52%, frente al 91,63% del modelo profesor, lo que supone una caída de 39,11 puntos. El propio autor indica que no se aplicó recuperación LoRA en este checkpoint (`LoRA Recovery Applied: False`).

Se trata, por tanto, de un artefacto de investigación sobre el proceso de compresión más que de un modelo listo para producción. Su interés es documental: ilustra el comportamiento del pipeline ADMMPruner en un caso concreto, con telemetría completa en `compression_summary.json`. El repositorio ocupa 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta 768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); requiere reconstrucción de topología con NeuralOps |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros, preentrenado por Google y afinado originalmente para clasificación binaria de sentimiento en GLUE SST-2. Sobre ese modelo, NeuralOps aplica el compresor `admm_pruner`, que combina poda ADMM con reconstrucción destilada capa a capa, sparsity semi-estructurada 2:4, gradientes straight-through estimator (STE) y planificación dinámica del parámetro rho.

El pipeline evalúa cuatro ranks (256, 128, 64 y 32) y aplica curación LoRA con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos cuando la compresión zero-shot degrada más de 2,0 puntos con una reducción superior a 1,10x. En este caso, sin embargo, no hubo reducción física de parámetros en ningún rank (todos reportan 1.00x y -0.0%), y el checkpoint empaquetado (k=32) figura con `LoRA Recovery Applied: False`. Los datos de entrenamiento originales corresponden a GLUE SST-2; la model card no detalla el volumen de tokens ni la composición del dataset de curación.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con dos etiquetas de salida.
- Inferencia estándar de `BertForSequenceClassification` una vez reconstruida la topología comprimida con NeuralOps y cargado el state dict con `strict=False`.
- Carga simplificada mediante la API `load_surgeried_model` de NeuralOps Hub.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.
- No se declaran capacidades de generación de texto: es un modelo discriminativo.

## Casos de uso

- Evaluación de pipelines de compresión: sirve como referencia para medir cómo se comporta ADMMPruner sobre BERT-base en SST-2, comparando los ranks 256, 128, 64 y 32 con la telemetría de `compression_summary.json`.
- Reproducción de experimentos académicos: permite replicar la comparativa entre accuracy zero-shot y accuracy tras curación LoRA en un entorno controlado con RTX 3090.
- Docencia sobre poda ADMM: útil para ilustrar el efecto de la sparsity semi-estructurada 2:4 y los gradientes STE en un transformer pequeño.
- Pruebas de integración de la librería NeuralOps: valida el flujo `compress_model` + `load_state_dict` + `load_surgeried_model` en un caso real.
- Análisis de la brecha profesor-alumno: cuantifica la pérdida de accuracy (39,11 puntos) cuando la compresión no reduce parámetros y no se aplica curación.
- Baseline negativo en investigación de compresión: sirve como punto de comparación para demostrar que técnicas alternativas logran ratios reales superiores a 1,00x.

No se recomienda su uso en tareas reales de análisis de sentimiento, dado que una accuracy del 52,52% está próxima al azar en un problema binario.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Rank | Ratio fisico | Parametros (reduccion) | Accuracy zero-shot | Accuracy curada | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0%) | 51,38% | 51,38% | -40,25% |
| 128 | 1,00x | 109.483.778 (-0,0%) | 51,03% | 51,03% | -40,60% |
| 64 | 1,00x | 109.483.778 (-0,0%) | 50,92% | 50,92% | -40,71% |
| 32 (checkpoint) | 1,00x | 109.483.778 (-0,0%) | 52,52% | 52,52% | -39,11% |

Evaluación realizada sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. El modelo profesor alcanza 91,63% de accuracy en el mismo conjunto. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en FP32 para el modelo completo (109M parámetros); en FP16, en torno a 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3090 (la usada en la evaluación del autor), RTX 4090, A100 o H100 para lotes grandes; cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia individual.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1060 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga requiere la librería NeuralOps para reconstruir la topología comprimida antes de aplicar el state dict. No hay artefactos GGUF, por lo que llama.cpp y Ollama no son compatibles de forma directa. vLLM y TGI tampoco soportan el formato sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-admm-pruner-sst2` | 109.483.778 | 512 | 52,52% | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 | 91,63% (declarado por el autor) | Apache 2.0 | Hugging Face, transformers |
| BERT-base afinado estándar en SST-2 | ~110M | 512 | ~92-93% (referencia habitual en la literatura) | Apache 2.0 | Hugging Face |

La comparativa muestra que el checkpoint comprimido no aporta ninguna ventaja en tamaño ni en rendimiento frente al modelo base, y que su accuracy es sustancialmente inferior. Frente a alternativas como DistilBERT (66M parámetros, ~91% en SST-2), el modelo tampoco resulta competitivo en ninguna dimensión.

## Limitaciones y advertencias

- La accuracy declarada (52,52%) está muy próxima al azar en una clasificación binaria y supone una caída de 39,11 puntos frente al profesor; no es apto para uso en producción.
- No hay reducción física de parámetros (ratio 1,00x), por lo que no ofrece ningún ahorro de memoria ni de cómputo.
- El checkpoint requiere la librería NeuralOps y una reconstrucción manual de la topología antes de cargar los pesos; no es compatible con `AutoModel.from_pretrained` estándar.
- Solo soporta inglés; no se ha validado en otros idiomas.
- Riesgo elevado de predicciones erróneas y de comportamiento inconsistente por la degradación del clasificador.
- Sesgos heredados del preentrenamiento de `bert-base-uncased` (sesgos de género, raza y dominio en el corpus original).
- La licencia MIT permite uso comercial, pero el estado del modelo hace inviable ese escenario.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) por el propio autor.
- No se han publicado datos sobre latencia, throughput ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-admm-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de ADMMPruner: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/admm_pruner.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
