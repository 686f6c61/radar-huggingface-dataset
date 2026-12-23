# tahamajs/bert-comp-admm-compressor-sst2

## Resumen

`bert-comp-admm-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` y ajustado sobre GLUE SST-2. Lo publica el autor tahamajs dentro del proyecto NeuralOps, una librería de compresión de modelos que incluye un "compressor zoo" con distintas técnicas de poda y cuantización. En concreto, este checkpoint se genera con el motor `admm_compressor` (ADMMCompressor), que combina poda estructurada conjunta con cuantización uniforme mediante optimización ADMM.

El modelo tiene 109.483.778 parámetros (idéntico al BERT-base original: 12 capas, dimensión oculta 768) y, pese a estar etiquetado como "comprimido", el ratio de compresión físico declarado es 1,00x, es decir, 0,0 % de reducción de parámetros. El rango de poda seleccionado es k=32, pero la evaluación multi-rango del propio autor (k=256, 128, 64 y 32) arroja los mismos 109.483.778 parámetros en todos los casos, lo que sugiere que la poda no llegó a aplicarse efectivamente en este checkpoint.

Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline de compresión (poda ADMM + posible curación con LoRA) y de su evaluación Pareto sobre un benchmark estándar, más que como un modelo listo para producción. La precisión declarada en la validación de SST-2 es 83,26 %, frente al 91,63 % de la línea base del profesor, una caída de 8,37 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (12 capas, dimensión oculta 768), con cabeza de clasificación de secuencias de 2 etiquetas |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | Cuantización uniforme integrada en el motor `admm_compressor`; no se detallan bits ni esquemas concretos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-base estándar: transformer encoder de 12 capas con atención multi-cabeza bidireccional, dimensión oculta 768 y 109.483.778 parámetros, inicializado desde `google-bert/bert-base-uncased`. Sobre esa base se añade una cabeza de clasificación de secuencias con dos clases (negativo/positivo) para la tarea SST-2 de GLUE.

El entrenamiento declarado por el autor consiste en un ajuste fino sobre GLUE SST-2 seguido de un proceso de compresión con `ADMMCompressor`, que según la model card es un motor de poda estructurada conjunta y cuantización uniforme basado en ADMM (Alternating Direction Method of Multipliers). El pipeline de NeuralOps contempla además una fase de "curación" con LoRA (r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos) que se activa cuando la compresión zero-shot degrada la precisión más de 2 puntos con una reducción superior a 1,10x. En este checkpoint concreto, la model card indica "LoRA Recovery Applied: False" y un ratio de compresión de 1,00x, por lo que ni la poda ni la curación parecen haber tenido efecto medible. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (en una tarea de clasificación de sentimiento no sería lo habitual).

## Capacidades

- Clasificación de sentimiento binaria en inglés (negativo/positivo) sobre textos cortos, orientada a la tarea SST-2 de GLUE.
- Generación de logits por secuencia para integrarse en pipelines de `transformers` (`BertForSequenceClassification`).
- No dispone de capacidades generativas: no es un modelo de lenguaje causal ni produce texto libre.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No incluye modo de razonamiento explícito, visión, audio ni otras modalidades.

## Casos de uso

- Análisis de opiniones en redes sociales o reseñas de producto en inglés: el modelo clasifica frases cortas en positivas o negativas con una precisión declarada del 83,26 % en SST-2, suficiente para tareas de monitorización de sentimiento a gran escala donde no se requiere precisión de nivel estado del arte.
- Filtrado previo en pipelines de atención al cliente: se puede usar como primer clasificador para enrutar tickets o mensajes según su polaridad antes de pasarlos a un modelo mayor o a un agente humano.
- Etiquetado automático de datasets de sentimiento: al ser un checkpoint ligero (aproximadamente 452 MB de pesos), resulta práctico para preanotar grandes volúmenes de texto en inglés antes de una revisión manual.
- Investigación en compresión de modelos: el repositorio incluye `compression_summary.json` con telemetría de los rangos k=256, 128, 64 y 32, lo que lo convierte en un punto de partida reproducible para comparar técnicas de poda ADMM frente a otras alternativas del compressor zoo de NeuralOps.
- Evaluación de pipelines de "curación" con LoRA: sirve como caso de estudio de cuándo la curación LoRA se activa o no según el umbral de degradación definido por NeuralOps.
- Docencia y prototipado con `transformers`: el código de ejemplo de la model card permite reconstruir el modelo comprimido y ejecutar inferencia en CPU o GPU en pocas líneas, útil para demostrar conceptos de poda y cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Clasificación de sentimiento | GLUE SST-2 | validation | Accuracy | 83,26 % |

Comparación interna declarada por el autor:

| Referencia | Accuracy SST-2 | Diferencia frente al profesor |
|---|---|---|
| Profesor (`bert-base-uncased` ajustado) | 91,63 % | — |
| Checkpoint comprimido (k=32, zero-shot) | 83,26 % | -8,37 puntos |
| Checkpoint comprimido (k=32, curado con LoRA) | 83,26 % | -8,37 puntos |

La evaluación multi-rango (k=256, 128, 64, 32) reporta idénticos 83,26 % de precisión y 109.483.778 parámetros en todos los casos, sobre 872 muestras de la validación de SST-2, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 450 MB de pesos más activaciones; en FP16 o BF16, alrededor de 220-250 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor reporta evaluaciones en una RTX 3090 de 24 GB, pero el modelo funciona igualmente en GTX 1660, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el flujo oficial requiere la librería `neuralops` para reconstruir la topología comprimida antes de cargar el state dict; también se puede usar `transformers` con `BertForSequenceClassification` si se carga el checkpoint con `strict=False`. No se distribuye en GGUF, por lo que llama.cpp u Ollama no son aplicables directamente sin conversión previa. vLLM y TGI no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-admm-compressor-sst2` | 109,5 M | No disponible (base: 512) | 83,26 % (declarado) | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor del autor) | 109,5 M | 512 | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa muestra que este checkpoint no ofrece ventaja en tamaño frente al BERT-base original (ratio de compresión 1,00x) y sí una caída de precisión de 8,37 puntos respecto a su profesor, por lo que su interés es metodológico y no de rendimiento.

## Limitaciones y advertencias

- El checkpoint declara un ratio de compresión de 1,00x y 0,0 % de reducción de parámetros: la poda ADMM no parece haber producido ahorro físico, lo que contradice parcialmente la etiqueta de "modelo comprimido".
- La precisión en SST-2 (83,26 %) es 8,37 puntos inferior a la línea base del profesor (91,63 %), una degradación notable para una tarea de clasificación binaria.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El modelo solo procesa inglés y está especializado en clasificación de sentimiento binaria; no debe usarse para otras tareas sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos con sarcasmo, negaciones complejas o dominios alejados de SST-2.
- La carga requiere la librería `neuralops` para reconstruir la topología comprimida; sin ella, el state dict puede no cargarse correctamente con `strict=True`.
- No se distribuyen pesos en safetensors ni GGUF, lo que complica su integración en stacks de inferencia optimizados.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y del proyecto NeuralOps.
- No hay información sobre sesgos demográficos ni sobre la composición del dataset de ajuste más allá de GLUE SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-admm-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor ADMM: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/admm_compressor.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
