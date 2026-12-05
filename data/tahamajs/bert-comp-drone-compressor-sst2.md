# tahamajs/bert-comp-drone-compressor-sst2

## Resumen

`bert-comp-drone-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el autor tahamajs dentro del ecosistema NeuralOps (Compressor Zoo). El modelo aplica una compresión de bajo rango mediante el motor `DRONECompressor` (SVD data-aware con ponderación identidad) a rango k=256, reduciendo el número de parámetros de 109,48 M a 100,06 M, un 8,61 % menos, con una ratio de compresión física de 1,094x.

La relevancia del artefacto no está en el rendimiento bruto —pierde 0,69 puntos de accuracy frente al profesor original (91,63 % a 90,94 %)— sino en que demuestra una metodología reproducible de compresión física real de pesos, no solo de pruning disperso. La model card incluye además una evaluación Pareto multi-rango (k=256, 128, 64 y 32) con y sin "LoRA healing", lo que convierte al repositorio en un banco de pruebas para estudiar el compromiso entre ratio de compresión y degradación downstream en BERT.

El modelo es un transformer encoder clásico de 12 capas y dimensión oculta 768, con licencia MIT y pesos en formato PyTorch (`pytorch_model.bin`). Está pensado para inferencia de clasificación binaria de sentimiento en inglés y requiere la librería NeuralOps para reconstruir la topología comprimida antes de cargar el state dict.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, D=768 |
| Parámetros totales | 100.058.882 (comprimido); base original 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de bert-base-uncased, típicamente 512 tokens) |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en precisión completa, `pytorch_model.bin`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción con NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 109.483.778 parámetros y dimensión oculta 768, preentrenado por Google y afinado sobre GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica `DRONECompressor`, un método de compresión de bajo rango basado en SVD data-aware con ponderación identidad (equivalente a un SVD estándar independiente de datos) que descompone las matrices de pesos en factores de rango k=256. La compresión es física: el checkpoint serializado contiene los factores de bajo rango ya plegados, no una máscara de pruning.

La model card documenta una evaluación Pareto sobre cuatro rangos. Para k=256 no se aplicó LoRA healing (`LoRA Recovery Applied: False`) porque la caída zero-shot fue de solo 0,69 puntos. Para k=128, 64 y 32, donde la caída zero-shot superaba el 2 % con ratio > 1,10x, se aplicó un healing LoRA con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. Los resultados muestran que el healing recupera entre 6 y 22 puntos de accuracy en los rangos agresivos, aunque ninguno alcanza la paridad con el profesor. La evaluación se realizó sobre la split de validación de GLUE SST-2 con 872 muestras en una RTX 3090 de 24 GB.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) en inglés, con dos etiquetas de salida.
- Generación de logits por secuencia para integración en pipelines de `transformers` (`BertForSequenceClassification`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- No soporta agentes, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés, heredada del vocabulario `bert-base-uncased`.
- Reconstrucción programática mediante la API de NeuralOps (`compress_model` + carga de state dict con `strict=False`).

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés con un 90,94 % de accuracy en SST-2, adecuado para moderación o agregación de opiniones a escala.
- Filtrado de comentarios en foros y redes: al ser un encoder de 100 M de parámetros, permite procesar lotes grandes en CPU o GPU modesta con latencia baja, integrándose en pipelines de moderación.
- Etiquetado de datasets de sentimiento: útil como anotador automático para preetiquetar corpus en inglés antes de revisión humana, con la ventaja de un checkpoint un 8,6 % más pequeño que el BERT-base original.
- Investigación en compresión de modelos: el repositorio sirve como referencia reproducible para comparar `DRONECompressor` frente a otras técnicas de bajo rango, con telemetría completa en `compression_summary.json`.
- Benchmark de "LoRA healing": los resultados multi-rango permiten estudiar cuánto recupera el healing LoRA tras compresión agresiva, útil para diseñar políticas de compresión en producción.
- Clasificación en dispositivos con memoria limitada: el checkpoint comprimido reduce el footprint de pesos a 191,0 MB, lo que facilita su despliegue en entornos con restricciones de VRAM o RAM.
- Baseline en experimentos de destilación o pruning: al estar empaquetado con métricas y configuración de compresión, sirve como punto de partida controlado en estudios comparativos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente, `verified: false`):

| Rank (k) | Ratio físico | Params comprimidos (reducción) | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (empaquetado) | 1,09x | 100.058.882 (-8,6 %) | 90,94 % | 90,94 % | -0,69 % |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 80,50 % | 86,47 % (LoRA) | -5,16 % |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 66,17 % | 80,28 % (LoRA) | -11,35 % |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 56,88 % | 79,13 % (LoRA) | -12,50 % |

El benchmark oficial del model-index reporta accuracy de 90,94 % en GLUE SST-2 validation (split de validación, 872 muestras). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un encoder de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 100 M de parámetros (191,0 MB de pesos), más overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobredimensionado para esa GPU.
- Cabe en GPU consumer: sí, en cualquier RTX (2060 en adelante), GTX 1080 o superior, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: requiere la librería NeuralOps para reconstruir la topología comprimida antes de cargar el state dict; después puede servirse con `transformers` estándar, o exportarse a ONNX/TorchScript para producción. No se menciona soporte nativo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `bert-comp-drone-compressor-sst2` (k=256) | 100,06 M | No disponible | 90,94 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con el profesor: el checkpoint comprimido sacrifica 0,69 puntos de accuracy a cambio de un 8,6 % menos de parámetros y una reducción de tamaño de pesos a 191,0 MB. Frente a DistilBERT, el modelo comprimido es más grande pero conserva la arquitectura BERT-base completa, lo que puede importar en pipelines que esperan esa topología.

## Limitaciones y advertencias

- La accuracy de 90,94 % está declarada por el autor y marcada como no verificada (`verified: false`) en el model-index.
- El modelo solo clasifica sentimiento binario en inglés; no es un modelo generativo ni sirve para otras tareas sin reafinamiento.
- La carga requiere la librería NeuralOps y una reconstrucción explícita de la topología comprimida; no funciona con un `from_pretrained` estándar de `transformers`.
- La compresión a k=256 no aplicó LoRA healing, por lo que la degradación de 0,69 puntos es inherente al checkpoint empaquetado.
- Los rangos más agresivos (k=128, 64, 32) muestran degradaciones de entre 5 y 12,5 puntos incluso con healing, lo que indica que la compresión agresiva no es viable para producción sin reafinamiento adicional.
- Riesgo de sesgos heredados de `bert-base-uncased` y del corpus SST-2 (reseñas de películas), que puede no generalizar a otros dominios o registros.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcasmo o dominios fuera de distribución.
- Licencia MIT permite uso comercial, pero el modelo base subyacente (`bert-base-uncased`) está bajo Apache 2.0; conviene revisar ambas.
- El repositorio tiene 115 descargas y 0 likes en el momento de la consulta, lo que sugiere validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-drone-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de DRONECompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/drone_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
