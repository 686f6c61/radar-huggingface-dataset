# tahamajs/bert-comp-faq-quantizer-sst2

## Resumen

bert-comp-faq-quantizer-sst2 es un checkpoint de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 (análisis de sentimiento binario) y posteriormente comprimido mediante la técnica `faq_quantizer` (FAQQuantizer, Feature-Activation-Aware Quantization) de la librería NeuralOps, desarrollada por el autor tahamajs. El modelo forma parte del "NeuralOps Compressed & LoRA-Healed Model Zoo", un conjunto de experimentos de compresión de modelos que documenta el impacto de distintas técnicas sobre el rendimiento downstream.

El modelo mantiene la arquitectura BERT-base original (12 capas, dimensión oculta 768, 109.483.778 parámetros), pero el checkpoint comprimido declara 112.137.986 parámetros, lo que supone una ratio de compresión física de 0,976x (una reducción del 2,42%). El checkpoint serializado está pensado para cargarse reconstruyendo previamente la topología comprimida con la API de NeuralOps.

Es relevante como caso de estudio reproducible de compresión de modelos: el autor publica telemetría completa de evaluación en cuatro rangos (k=256, 128, 64 y 32), con y sin "LoRA healing", sobre el split de validación de SST-2 (872 muestras). El resultado es una pérdida de precisión de 15,60 puntos frente al profesor original (91,63% frente a 76,03%), lo que lo convierte en un ejemplo útil para evaluar los compromisos de la compresión agresiva en tareas de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), con compresión FAQQuantizer |
| Parametros totales | 112.137.986 (checkpoint comprimido); 109.483.778 en el modelo base original |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (BERT-base estándar usa 512 tokens, pero no se explicita en la model card) |
| Tipos de cuantizacion | Cuantización channel-wise con escalado basado en estadísticas de activación (FAQQuantizer); no se detallan formatos (int8, int4, etc.) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base: un transformer encoder de 12 capas con dimensión oculta 768, preentrenado por Google sobre corpus en inglés y afinado aquí para clasificación de sentimiento binario (2 etiquetas) sobre GLUE SST-2. Sobre ese modelo se aplica la compresión `faq_quantizer`, que recoge estadísticas de activación para escalar los pasos de cuantización por canal, minimizando la distorsión de reconstrucción ponderada por activación.

La model card documenta un pipeline de evaluación en cuatro rangos (k=256, 128, 64, 32) sobre una NVIDIA GeForce RTX 3090 (24 GB) y el split de validación de SST-2 (872 muestras). Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. En este checkpoint concreto, el healing no se aplicó (`LoRA Recovery Applied: False`) y los cuatro rangos producen idéntico resultado, lo que sugiere que la compresión efectiva es mínima (0,976x) y no varía con k. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) en inglés sobre textos tipo SST-2.
- Inferencia estándar de `BertForSequenceClassification` una vez reconstruida la topología comprimida con NeuralOps.
- Carga mediante la API universal `neuralops.hub.load_surgeried_model` o mediante `compress_model` + `load_state_dict`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés (tokenizador `bert-base-uncased`).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto en inglés: el modelo puede etiquetar reseñas como positivas o negativas en pipelines de procesamiento por lotes, aunque con una precisión del 76,03% conviene reservarlo para tareas de baja criticidad o como baseline.
- Filtrado de comentarios en foros y redes: usar el clasificador para priorizar Moderación humana en función del sentimiento detectado, aceptando el ruido del 24% de error.
- Baseline de investigación en compresión de modelos: sirve para reproducir los experimentos de NeuralOps y comparar el impacto de FAQQuantizer frente a otras técnicas sobre SST-2.
- Docencia y demostraciones de cuantización: el checkpoint permite mostrar en un portátil con GPU consumer cómo se reconstruye un modelo comprimido y se evalúa su degradación.
- Evaluación de pipelines de "LoRA healing": útil para medir cuándo el healing aporta mejoras y cuándo no (en este caso, no se aplicó).
- Prototipado rápido de APIs de clasificación: al pesar unos 214 MB, se puede desplegar en entornos con recursos limitados para pruebas de concepto internas.
- Análisis de tendencias en encuestas abiertas: agregar el sentimiento de respuestas de texto libre en inglés para generar métricas aproximadas de satisfacción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint comprimido) | 76,03% |
| Teacher Baseline SST-2 Accuracy | 91,63% |
| Parity Delta vs Teacher | -15,60% |
| Zero-Shot Accuracy (k=256, 128, 64, 32) | 76,03% en todos los rangos |
| Healed Accuracy (k=256, 128, 64, 32) | 76,03% en todos los rangos |
| Compression Ratio | 0,976x (-2,42% de parámetros) |
| Muestras de evaluación | 872 (split de validación SST-2) |
| Hardware de evaluación | NVIDIA GeForce RTX 3090 (24 GB) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (unos 450 MB de pesos más activaciones); el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en una RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de 4 GB o menos.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, etc.), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al requerir la reconstrucción de la topología con NeuralOps, no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa; el flujo documentado es `compress_model` + `load_state_dict` en PyTorch, o `neuralops.hub.load_surgeried_model`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-faq-quantizer-sst2 (este) | 112.137.986 (comprimido) | No disponible | 76,03% | MIT | Hugging Face, requiere NeuralOps |
| google-bert/bert-base-uncased (profesor) | 109.483.778 | 512 tokens | 91,63% (según el autor) | Apache 2.0 | Hugging Face, transformers estándar |
| DistilBERT-base-uncased | 66.000.000 aprox. | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face, transformers estándar |
| RoBERTa-base | 125.000.000 aprox. | 512 tokens | No disponible en esta ficha | MIT | Hugging Face, transformers estándar |

La comparativa con DistilBERT y RoBERTa se ofrece como referencia de categoría; no se dispone de sus resultados SST-2 en la información proporcionada, por lo que no se comparan numéricamente.

## Limitaciones y advertencias

- Pérdida de precisión severa: 15,60 puntos por debajo del profesor (76,03% frente a 91,63%), lo que limita su uso en producción real.
- La compresión declarada es mínima (0,976x, -2,42% de parámetros) y no varía entre rangos k, lo que sugiere que el checkpoint no aprovecha el potencial de la técnica o que la métrica de compresión es engañosa.
- El "LoRA healing" no se aplicó en este checkpoint (`LoRA Recovery Applied: False`), pese a que la degradación supera ampliamente el umbral del 2,0% que activaría el healing según la propia metodología.
- Requiere la librería NeuralOps y una reconstrucción manual de la topología antes de cargar los pesos; no es plug-and-play con transformers.
- Solo inglés; no apto para otros idiomas sin reentrenamiento.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto a SST-2.
- Sesgos heredados de BERT-base y del corpus SST-2 (reseñas de películas), que pueden no generalizar a otros dominios.
- Licencia MIT permite uso comercial, pero la precisión limitada desaconseja su uso en producción sin validación adicional.
- El repositorio tiene 99 descargas y 0 likes, sin validación independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-faq-quantizer-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de FAQQuantizer: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/faq_quantizer.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
