# tahamajs/bert-comp-direct-svd-sst2

## Resumen

`bert-comp-direct-svd-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y posteriormente comprimido mediante la técnica `direct_svd` (factorización SVD truncada de capas) del toolkit NeuralOps, desarrollado por el autor tahamajs. El objetivo del modelo no es ofrecer un clasificador de sentimiento de producción, sino servir como artefacto de demostración del pipeline de compresión y "curación" LoRA de NeuralOps: se reduce el número de parámetros un 72,7 % (de 109,5 M a 29,9 M) y se aplica un adaptador LoRA de rango 8 para intentar recuperar la precisión perdida.

La relevancia del modelo es, por tanto, metodológica: documenta el compromiso entre ratio de compresión y precisión en cuatro rangos SVD (k=256, 128, 64 y 32) evaluados sobre las 872 muestras de validación de SST-2. El resultado es contundente: la precisión cae del 91,63 % del profesor original a valores en torno al 50 %, es decir, prácticamente el azar en una tarea binaria. El checkpoint empaquetado corresponde a k=32 con un 50,92 % de precisión.

Se trata de un modelo BERT-base estándar (transformer encoder, 12 capas, dimensión oculta 768), solo en inglés, con licencia MIT y pesos en formato PyTorch (`pytorch_model.bin`), que requieren reconstruir la topología comprimida con la librería NeuralOps antes de cargar el state dict.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), capas Linear sustituidas por factores SVD de bajo rango |
| Parametros totales | 29.859.842 (checkpoint comprimido, k=32); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; solo pesos PyTorch) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstruccion de topologia con NeuralOps |
| Rango SVD (k) | 32 |
| Ratio de compresion | 3,667x (-72,73 % de parametros) |
| LoRA healing | si, r=8, 50 pasos, lr=2e-4 |
| Tamano del repo | 0,1 GB |
| Libreria | neuralops |

## Arquitectura y entrenamiento

La arquitectura de partida es BERT-base uncased: 12 capas de transformer encoder con 768 dimensiones ocultas, 12 cabezas de atención y 109.483.778 parámetros, preentrenado por Google y afinado sobre GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint, NeuralOps aplica `DirectSVDCompressor`, que reemplaza las capas lineales por una factorización SVD truncada de rango k, reduciendo físicamente el número de parámetros. Para k=32 el modelo resultante tiene 29.859.842 parámetros (3,667x de compresión).

El pipeline de "curación" aplica LoRA de rango 8 (50 pasos, learning rate 2e-4, presupuesto de 45 segundos) cuando la compresión zero-shot degrada la precisión más de 2 puntos con una reducción superior a 1,10x. No se documentan detalles sobre datos de entrenamiento adicionales, número de tokens de preentrenamiento ni uso de RLHF/DPO; se trata de un fine-tuning estándar supervisado sobre SST-2. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre texto de hasta 512 tokens.
- Generación de logits de dos clases vía `BertForSequenceClassification`; no genera texto libre.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Multilingüe: no; únicamente inglés (vocabulario `bert-base-uncased`).
- No dispone de modo "thinking", visión ni audio.
- Capacidad de reconstrucción: el checkpoint está pensado para cargarse reconstruyendo la topología SVD con NeuralOps y `strict=False`.

## Casos de uso

- Investigación sobre compresión de modelos: sirve como referencia reproducible del compromiso precisión/compresión en BERT-base con SVD truncado, comparando k=256, 128, 64 y 32 sobre el mismo split de validación.
- Docencia y divulgación: ejemplo práctico de factorización SVD de capas lineales y de "curación" LoRA posterior, útil en cursos de eficiencia de modelos.
- Validación de pipelines de despliegue: permite probar integraciones con NeuralOps (`load_surgeried_model`, `compress_model`) y verificar la carga de state dicts comprimidos.
- Benchmark de infraestructura: al ocupar solo 57,1 MB de pesos, es útil para medir latencia y throughput de clasificación en GPUs de gama baja o CPU.
- Pruebas de regresión de tooling: sirve para comprobar que una versión de NeuralOps reconstruye correctamente la topología y reproduce el 50,92 % declarado.
- Prototipado de clasificadores de sentimiento de bajo coste en entornos controlados donde la precisión no sea crítica (por ejemplo, smoke tests de pipelines de NLP).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en RTX 3090.

| Rango (k) | Ratio fisico | Parametros (reduccion) | Precision zero-shot | Precision con LoRA | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 57,00 % | 50,92 % | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 53,67 % | 50,69 % | -40,94 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 50,92 % | 50,92 % | -40,71 % |
| 32 (checkpoint publicado) | 3,67x | 29.859.842 (-72,7 %) | 52,06 % | 50,92 % | -40,71 % |

El profesor original (`bert-base-uncased` afinado en SST-2) alcanza 91,63 %. El checkpoint publicado (k=32 con LoRA) obtiene 50,92 %, prácticamente equivalente al azar en una tarea binaria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (29,9 M de parámetros, ~120 MB de pesos); el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor evaluó en RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs de 4-8 GB.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no hay soporte directo en vLLM, llama.cpp, Ollama o TGI; requiere la librería NeuralOps para reconstruir la topología y cargar el state dict con PyTorch/Transformers.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (29,9 M de parámetros) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-direct-svd-sst2` (k=32) | 29,9 M | 512 | 50,92 % | MIT | Hugging Face (requiere NeuralOps) |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` (referencia de compresion estandar) | 66 M | 512 | ~ no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación relevante es contra el profesor: el checkpoint comprimido pierde más de 40 puntos de precisión, por lo que no es competitivo como clasificador. Frente a DistilBERT (compresión por destilación, ~66 M de parámetros), el enfoque SVD de NeuralOps obtiene un modelo más pequeño pero con una degradación mucho mayor; no se dispone de cifras de DistilBERT afinado en SST-2 en la información proporcionada para una comparación numérica directa.

## Limitaciones y advertencias

- Precisión prácticamente aleatoria (50,92 % en una tarea binaria): no debe usarse como clasificador de sentimiento real.
- El checkpoint requiere reconstruir la topología con NeuralOps (`compress_model` con `direct_svd` y rango 32) antes de cargar los pesos; no es cargable directamente con `from_pretrained` estándar.
- Solo inglés; sin soporte multilingüe.
- Ventana de contexto limitada a 512 tokens.
- Riesgo de alucinación no aplica (no genera texto), pero la calibración de probabilidades es dudosa tras la compresión.
- Sesgos heredados de `bert-base-uncased` y de los datos de SST-2 (reseñas de películas); no se documenta ninguna mitigación.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia MIT permite uso comercial, pero el uso comercial del modelo tal cual no tiene sentido práctico por su precisión.
- No hay variantes cuantizadas (GGUF, GPTQ, AWQ) publicadas; el despliegue en entornos sin PyTorch/NeuralOps no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-direct-svd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion `direct_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/direct_svd.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
