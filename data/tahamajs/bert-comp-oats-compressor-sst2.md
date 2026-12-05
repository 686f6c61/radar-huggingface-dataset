# tahamajs/bert-comp-oats-compressor-sst2

## Resumen

`bert-comp-oats-compressor-sst2` es un checkpoint de BERT-Base comprimido físicamente mediante la técnica OATS (Outlier-aware low-rank + structured sparse matrix decomposition) e incluido en el zoo de modelos del proyecto NeuralOps, desarrollado por el autor `tahamajs`. Parte de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 y aplica una descomposición de bajo rango con rango seleccionado `k=256`, reduciendo el número de parámetros de 109,5 M a 67,0 M (−38,8 %, ratio de compresión 1,63x).

El modelo resuelve un problema práctico: mantener la precisión de un transformer BERT de referencia (91,63 % de accuracy en SST-2) mientras se reduce el coste de almacenamiento y cómputo. En este caso el checkpoint comprimido incluso supera ligeramente al profesor, con 92,09 % de accuracy en el split de validación de SST-2, según los datos declarados por el autor.

Es relevante para quienes investigan compresión de modelos, despliegue eficiente de clasificadores y técnicas de recuperación (LoRA healing) tras compresión agresiva. La arquitectura subyacente es un transformer encoder estándar (12 capas, dimensión oculta 768, 109,5 M de parámetros en su versión original), especializado en clasificación binaria de sentimiento en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), con descomposición de bajo rango y sparse estructurado (OATS) |
| Parámetros totales | 67.016.450 (comprimido); 109.483.778 en el modelo base original |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (BERT-Base estándar: 512 tokens) |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en `pytorch_model.bin`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado con factores de bajo rango y buffers) |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base uncased (12 capas, 768 dimensiones ocultas, 109,5 M de parámetros) y se comprime con el motor `OATSCompressor` del proyecto NeuralOps, que combina descomposición de bajo rango con sparse estructurado y protección de capas críticas. La compresión se aplica a rango `k=256`, lo que produce un checkpoint de 67,0 M de parámetros (−38,8 %) con ratio físico de 1,63x. Según la model card, en este rango no fue necesaria la recuperación LoRA (`LoRA Recovery Applied: False`). El compresor incluye validación del error de reconstrucción de Frobenius relativo (con `max_error` configurable, por defecto 0,85) y fallback seguro a los pesos originales.

El afinamiento original sobre GLUE SST-2 se realizó sobre el modelo base de Google; los detalles del dataset de entrenamiento (número de tokens, composición, uso de RLHF/DPO) no están disponibles en la información proporcionada. La evaluación multi-rango documentada en la model card se hizo físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). Para rangos más agresivos (`k=64` y `k=32`) se aplicó LoRA healing con `r=8`, 50 pasos, `lr=2e-4` y presupuesto de 45 segundos, cuando la caída zero-shot superaba el 2,0 % con reducción superior a 1,10x.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos tipo SST-2.
- Inferencia de texto corto a moderado mediante el tokenizador `bert-base-uncased`.
- Ejecución en CPU y GPU con pesos comprimidos, reduciendo huella de memoria frente al modelo original.
- Compatible con el pipeline `text-classification` de Hugging Face Transformers tras reconstruir la topología comprimida.
- Soporte de reconstrucción programática mediante `compress_model` de NeuralOps y carga del state dict con `strict=False`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés (modelo uncased entrenado originalmente en inglés).

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o comentarios: el modelo está afinado específicamente en SST-2 y ofrece 92,09 % de accuracy en validación, adecuado para análisis de opinión a escala.
- Moderación de contenido ligera: al ser un checkpoint de 67 M de parámetros, puede desplegarse en servidores modestos para filtrar tono negativo en flujos de comentarios.
- Enrutamiento de tickets de soporte: clasificar la polaridad del mensaje entrante para priorizar casos negativos antes de pasarlos a un agente humano.
- Investigación en compresión de modelos: sirve como referencia reproducible para comparar técnicas de bajo rango y sparse estructurado frente al BERT-Base original.
- Despliegue en dispositivos con memoria limitada: la reducción del 38,8 % de parámetros permite inferencia en GPUs de gama baja o incluso CPU para lotes pequeños.
- Pipeline de análisis de encuestas abiertas: procesar respuestas de texto libre y agregar sentimiento por segmento con latencia baja gracias al tamaño reducido.
- Baseline en experimentos de LoRA healing: la model card documenta rangos `k=64` y `k=32` con recuperación LoRA, útil para estudiar el equilibrio entre compresión y precisión.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo / configuración | Ratio compresión | Parámetros | Accuracy SST-2 (validación) | Parity vs profesor |
|---|---:|---:|---:|---:|
| BERT-Base profesor (referencia) | 1,00x | 109.483.778 | 91,63 % | — |
| `k=256` (checkpoint publicado) | 1,63x | 67.016.450 | 92,09 % | +0,46 % |
| `k=128` | 2,39x | 45.782.786 | 89,68 % | −1,95 % |
| `k=64` (con LoRA healing) | 3,11x | 35.165.954 | 86,81 % | −4,82 % |
| `k=32` (con LoRA healing) | 3,20x | 34.256.642 | 82,00 % | −9,63 % |

Evaluación realizada sobre 872 muestras del split de validación de GLUE SST-2 en una RTX 3090. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el checkpoint comprimido (67 M de parámetros); el modelo original requiere aproximadamente 0,44 GB en FP32 y 0,22 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de gama baja (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch + Transformers con reconstrucción vía NeuralOps (`compress_model` + `load_state_dict`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-oats-compressor-sst2` | 67,0 M (comprimido) | No disponible | 92,09 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63 % (declarado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con DistilBERT es la más directa por tamaño (≈67 M en ambos), aunque la accuracy exacta de DistilBERT en SST-2 no se ha verificado en esta ficha. El checkpoint de NeuralOps iguala en tamaño a DistilBERT pero mantiene la arquitectura BERT completa con pesos comprimidos, lo que puede interesar a quien quiera preservar la topología original.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación binaria de sentimiento en inglés; no es un modelo generativo ni sirve para tareas fuera de SST-2 sin reentrenamiento.
- La accuracy de 92,09 % está declarada por el autor y marcada como `verified: false` en el model-index; conviene reproducirla antes de usarla en producción.
- Requiere el paquete NeuralOps y un paso de reconstrucción de topología antes de cargar los pesos; no es un checkpoint directamente cargable con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- Sesgos heredados de BERT-Base uncased (entrenado con texto web en inglés) y del dataset SST-2 (reseñas de películas), lo que puede degradar el rendimiento en dominios distintos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de distribución.
- La licencia MIT permite uso comercial, pero el modelo base de Google es Apache 2.0; conviene revisar la compatibilidad de ambas licencias en el contexto de uso.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ) ni integración con servidores de inferencia estándar, lo que limita su despliegue inmediato en stacks como vLLM u Ollama.
- El repositorio tiene muy pocas descargas (122) y ningún "like", lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-oats-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/oats_compressor.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
