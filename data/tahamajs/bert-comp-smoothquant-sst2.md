# tahamajs/bert-comp-smoothquant-sst2

## Resumen

bert-comp-smoothquant-sst2 es un checkpoint de clasificación de sentimiento derivado de google-bert/bert-base-uncased, afinado sobre GLUE SST-2 y procesado con el compresor SmoothQuant del ecosistema NeuralOps. Lo publica el usuario tahamajs dentro de su proyecto NeuralOps Model Zoo, una iniciativa de código abierto orientada a evaluar técnicas de compresión (cuantización, low-rank, pruning) sobre modelos transformer estándar y medir la degradación resultante en tareas downstream.

El modelo mantiene la arquitectura BERT-base intacta: 12 capas, dimensión oculta 768 y 109.483.778 parámetros. La particularidad es que, pese a estar etiquetado como "smoothquant", el checkpoint serializado en el repositorio se corresponde con el rank k=32 y presenta un ratio de compresión de 1,00x, es decir, sin reducción física de parámetros. La cuantización W8A8 que define a SmoothQuant no se traduce aquí en un ahorro de peso declarado, algo que conviene tener presente al interpretar las cifras de la model card.

Su relevancia es fundamentalmente metodológica: sirve como referencia (baseline) cuantizada de BERT-base en SST-2 para comparar con otras variantes del zoo NeuralOps (pruning, low-rank, etc.) y como ejemplo reproducible de un pipeline de compresión con "healing" LoRA condicional. La precisión declarada en validación es del 91,74 %, ligeramente por encima del 91,63 % del profesor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, hidden 768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estandar de bert-base-uncased) |
| Tipos de cuantizacion | SmoothQuant W8A8 (segun model card); pesos serializados en `pytorch_model.bin` |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), tokenizer BERT estandar (`vocab.txt`, `tokenizer.json`) |

## Arquitectura y entrenamiento

La base es BERT-base-uncased, un transformer encoder bidireccional de 12 capas y 768 dimensiones ocultas, preentrenado por Google con objetivos MLM y NSP. Sobre esa base, el autor ha realizado un fine-tuning de clasificación binaria (sentimiento positivo/negativo) sobre GLUE SST-2, y posteriormente ha aplicado el `SmoothQuantCompressor` de NeuralOps, que implementa cuantización W8A8 con soporte para `compressed-tensors`.

El pipeline de NeuralOps documentado en la model card evalúa cuatro ranks (k=256, 128, 64, 32) sobre el split de validación de SST-2 (872 muestras) en una RTX 3090. La regla de "healing" LoRA (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) solo se activa si la compresión zero-shot degrada más de 2,0 puntos y reduce parámetros más de 1,10x. En este caso no se cumple ninguna de las dos condiciones: la compresión física es 1,00x y la precisión zero-shot ya es 91,74 %, por lo que el flag `LoRA Recovery Applied` figura como `False`. El checkpoint empaquetado corresponde al rank k=32.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, especializada en el dominio de SST-2 (reseñas de cine).
- Codificación contextual bidireccional de hasta 512 tokens, útil como extractor de características para tareas de NLP en inglés.
- Inferencia determinista de baja latencia: una sola pasada forward, sin generación autoregresiva.
- Compatible con el Hub API de NeuralOps (`load_surgeried_model`) para carga en una línea.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo "thinking", visión, audio ni capacidades multimodales.
- Multilingüismo limitado al inglés; el vocabulario uncased de BERT no cubre bien otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o cine en inglés: el modelo está afinado específicamente en SST-2 y ofrece un 91,74 % de accuracy en validación, suficiente para triaje automático de opiniones a gran escala.
- Baseline de referencia en experimentos de compresión: al estar empaquetado con el pipeline NeuralOps, sirve para comparar el impacto de otras técnicas (pruning, low-rank, GPTQ) sobre el mismo profesor y dataset.
- Filtrado previo en pipelines de moderación de contenido: clasificar rápidamente tono positivo/negativo en comentarios en inglés antes de pasarlos a un modelo mayor o a revisión humana.
- Extracción de embeddings para clustering de opiniones: usar las representaciones del encoder (capa [CLS] o pooling) como features en un modelo downstream de análisis de mercado.
- Docencia y reproducción de investigación: ejemplo mínimo y reproducible de cuantización SmoothQuant con `compressed-tensors` sobre un transformer pequeño, útil en cursos de eficiencia de modelos.
- Servicio de inferencia de bajo coste: al ser un modelo de 109 M de parámetros, cabe en CPU y en GPUs de gama baja, adecuado para endpoints con alto volumen y presupuesto ajustado.
- Pruebas de integración del ecosistema NeuralOps: validar que la carga vía `load_surgeried_model` y la reconstrucción con `compress_model` funcionan en un entorno de CI.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 91,74 % |
| GLUE SST-2 (teacher baseline) | Accuracy | 91,63 % |
| Delta frente al profesor | Accuracy | +0,11 % |

Evaluación multi-rank declarada (todos los ranks dan el mismo resultado, ratio 1,00x):

| Rank (k) | Ratio fisico | Parametros comprimidos | Zero-shot Acc | Healed Acc |
|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % |
| 32 (empaquetado) | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en FP32 (109 M de parámetros, ~437 MB de pesos) y menos de 0,5 GB en FP16 o int8.
- GPU recomendadas: cualquier GPU moderna sirve; RTX 3090 fue la usada por el autor para la evaluación. También funciona en T4, RTX 3060, RTX 4090 y GPUs integradas.
- Cabe holgadamente en GPU de consumo e incluso en CPU: el repo ocupa 0,3 GB.
- Opciones de despliegue: PyTorch + Transformers con reconstrucción vía NeuralOps, o exportación a ONNX Runtime / TorchScript para servir. No se documenta soporte nativo de vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 12 capas y 512 tokens máximos, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-comp-smoothquant-sst2 | 109,5 M | 512 | 91,74 % (declarado) | MIT | Hugging Face |
| google-bert/bert-base-uncased | 109,5 M | 512 | ~92-93 % tras fine-tuning (referencia habitual) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |
| textattack/bert-base-uncased-SST-2 | 109,5 M | 512 | ~92 % (referencia habitual) | Apache 2.0 | Hugging Face |

Las cifras de los modelos comparativos son referencias habituales de la comunidad y no se han verificado en esta ficha; se incluyen solo como orientación. La ventaja diferencial de este checkpoint no es la precisión sino su integración con el pipeline NeuralOps y su rol como baseline reproducible de compresión.

## Limitaciones y advertencias

- El ratio de compresión declarado es 1,00x: el checkpoint no reduce parámetros respecto al profesor, por lo que el beneficio de eficiencia es nulo pese a la etiqueta "smoothquant". Conviene verificar el tamaño real de los pesos antes de asumir ganancias de memoria.
- La cuantización W8A8 de SmoothQuant no se refleja de forma evidente en el formato de pesos empaquetado (`pytorch_model.bin`); puede requerir reconstrucción con el pipeline NeuralOps para aprovecharse.
- Entrenado exclusivamente en inglés y en el dominio de reseñas de cine (SST-2); el rendimiento fuera de ese dominio puede degradarse notablemente.
- Riesgo de alucinación bajo en clasificación, pero el modelo puede asignar sentimiento con alta confianza a entradas ambiguas, sarcásticas o fuera de distribución.
- Sesgos heredados de BERT-base-uncased y del corpus SST-2 (reseñas de cine en inglés, predominantemente de una época concreta).
- Licencia MIT para el checkpoint, pero el modelo base google-bert/bert-base-uncased está bajo Apache 2.0; conviene revisar ambas al uso comercial.
- La model card declara `verified: false` en el resultado de accuracy; no hay validación independiente del 91,74 %.
- El resultado idéntico en los cuatro ranks evaluados sugiere que la compresión no está actuando de forma efectiva o que la métrica no discrimina; tratar las cifras multi-rank con cautela.
- Dependencia del ecosistema NeuralOps (`neuralops`, `compressed-tensors`) para la carga canónica; sin él, la integración con Transformers estándar puede requerir trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-smoothquant-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor SmoothQuant: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/smoothquant.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
