# tahamajs/bert-comp-frandi-compressor-sst2

## Resumen

bert-comp-frandi-compressor-sst2 es un checkpoint comprimido y "curado" con LoRA del modelo google-bert/bert-base-uncased, afinado sobre GLUE SST-2 (clasificación de sentimiento binario en inglés). Lo publica el autor tahamajs bajo el paraguas de la librería NeuralOps, un framework propio de compresión de modelos que incluye un catálogo de operadores ("compressor zoo"). El modelo no introduce una arquitectura nueva: aplica el operador frandi_compressor sobre un BERT-Base ya entrenado, reduciendo el número de parámetros de 109.483.778 a 45.782.786 (una reducción del 58,18 %, ratio de compresión físico de 2,391x) en el rango de compresión k=128.

El problema que aborda es el de la compresión agresiva de modelos con recuperación de precisión: la compresión en frío (zero-shot) degrada la exactitud de SST-2 del 91,63 % del profesor al 52,41 %, y el autor aplica un "healing" con LoRA de rango r=8 (50 pasos, lr=2e-4, presupuesto de 45 segundos) para recuperar hasta el 75,11 % en el split de validación. Es relevante ahora como ejemplo reproducible de un pipeline de compresión + recuperación con telemetría publicada para varios rangos (k=256, 128, 64 y 32), útil para quien evalúe técnicas de poda/low-rank en modelos transformer pequeños.

El modelo es de propósito muy específico: clasificación de sentimiento en inglés, sin capacidades generativas ni de razonamiento. Su interés es metodológico (compresión física con factores de bajo rango, buffers de cuantización y adaptadores LoRA embebidos) más que de rendimiento absoluto, ya que queda 16,52 puntos por debajo del BERT-Base original en la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta D=768), con topología comprimida por frandi_compressor y adaptadores LoRA de healing embebidos |
| Parametros totales | 45.782.786 (checkpoint comprimido, k=128); modelo base original: 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-Base admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible (la model card menciona "quantization buffers" empaquetados, sin especificar formatos) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (state dict serializado de PyTorch); assets de tokenizer en vocab.txt, tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

La arquitectura de partida es BERT-Base uncased: un transformer encoder de 12 capas con D=768 y 109.483.778 parámetros, preentrenado por Google y afinado para clasificación de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese modelo, NeuralOps aplica el operador frandi_compressor, que factoriza pesos en componentes de bajo rango (el checkpoint serializado incluye los factores de bajo rango, buffers de cuantización y los adaptadores LoRA de healing "horneados" en el state dict). El resultado físico es un modelo de 45.782.786 parámetros, es decir, un 58,18 % menos y una ratio de compresión de 2,391x.

El proceso de recuperación se describe con detalle: cuando la compresión zero-shot degrada la exactitud más de 2,0 puntos con una reducción superior a 1,10x, se aplica un healing LoRA dirigido de rango r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se detalla la composición del dataset de entrenamiento más allá de GLUE SST-2, ni si hubo RLHF/DPO (no aplica a una tarea de clasificación), ni el número de tokens de preentrenamiento del modelo base.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) en inglés sobre textos cortos, estilo SST-2.
- Clasificación de secuencias genérica con 2 etiquetas (BertForSequenceClassification con num_labels=2), reutilizable para otras tareas de clasificación binaria si se reajusta.
- Inferencia en modo evaluación estándar de PyTorch (model.eval()), sin generación de texto.
- Carga mediante la API universal de NeuralOps (load_surgeried_model) o mediante reconstrucción manual de la topología con compress_model y carga del state dict.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto o comentarios: el modelo recibe una frase corta en inglés y devuelve una etiqueta binaria; es adecuado por su tamaño reducido (87,4 MB de pesos) y su latencia baja en CPU o GPU modesta.
- Filtrado de opiniones en pipelines de moderación: se puede usar como primer clasificador de polaridad para enrutar comentarios negativos a revisión humana, con la advertencia de su exactitud del 75,11 %.
- Etiquetado de datasets a gran escala: al ocupar menos de 46 M de parámetros, permite procesar lotes grandes en una sola GPU consumer, útil para preetiquetar corpus de sentimiento antes de una revisión manual.
- Docencia y experimentación en compresión de modelos: sirve como caso reproducible de compresión low-rank con healing LoRA, con telemetría publicada para cuatro rangos (k=256, 128, 64, 32) y scripts de reconstrucción en la model card.
- Benchmark de referencia para frameworks de compresión: permite comparar el operador frandi_compressor de NeuralOps frente a otras técnicas (poda, cuantización, destilación) sobre una tarea estándar como SST-2.
- Despliegue en entornos con memoria limitada: al reducir los pesos a 87,4 MB, cabe en dispositivos edge o contenedores pequeños donde un BERT-Base completo resultaría más costoso, siempre que la pérdida de precisión sea aceptable.
- Análisis de sentimiento en tiempo real dentro de aplicaciones web: la inferencia de un clasificador BERT comprimido es rápida en CPU, lo que permite integrarlo en servicios con requisitos de latencia estrictos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en una RTX 3090:

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Exactitud zero-shot | Exactitud con healing | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 66,51 % (LoRA) | -25,12 % |
| 128 (checkpoint publicado) | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 75,11 % (LoRA) | -16,52 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 72,59 % (LoRA) | -19,04 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,11 % | 70,76 % (LoRA) | -20,87 % |

El profesor (bert-base-uncased afinado en SST-2) alcanza 91,63 % de exactitud según el autor. El checkpoint publicado (k=128) logra 75,11 % de exactitud en validación, con una diferencia de -16,52 puntos respecto al profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 45,8 M de parámetros en fp32 el modelo ocupa aproximadamente 183 MB de pesos, y en fp16 unos 92 MB. El repositorio declara 87,4 MB de pesos empaquetados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la model card solo documenta carga vía PyTorch + transformers + neuralops (load_surgeried_model o reconstrucción manual con compress_model). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no son aplicables de forma estándar.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica un presupuesto de 45 segundos para el healing LoRA, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-frandi-compressor-sst2 (k=128) | 45,8 M | no disponible | 75,11 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor SST-2, según el autor) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased (referencia de compresión por destilación) | 66 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| TinyBERT (referencia de compresión) | ~14,5 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparación con DistilBERT y TinyBERT es cualitativa: la información proporcionada no incluye sus resultados en SST-2, por lo que no se pueden contrastar numéricamente con el checkpoint de NeuralOps. El dato relevante es que este modelo comprimido queda 16,52 puntos por debajo del BERT-Base original en la misma tarea, un coste de precisión considerable para un ratio de compresión de solo 2,39x.

## Limitaciones y advertencias

- Pérdida de exactitud significativa: 75,11 % frente al 91,63 % del profesor, una diferencia de -16,52 puntos que lo sitúa cerca del rendimiento de un clasificador trivial en SST-2 (la clase mayoritaria ronda el 50-51 %).
- El healing LoRA no recupera de forma monótona: el rango k=256 obtiene 66,51 %, peor que k=128 (75,11 %), lo que sugiere inestabilidad en el proceso de recuperación y dificulta elegir el rango óptimo.
- Resultados no verificados: la model card marca la métrica como "verified: false"; no hay evaluación independiente.
- Solo inglés: no soporta otros idiomas.
- Es un clasificador binario de sentimiento, no un modelo generativo: no sirve para tareas de generación, razonamiento, código ni agentes.
- Riesgo de alucinación no aplica en sentido estricto, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o de dominio distinto a SST-2.
- Sesgos: no se documentan análisis de sesgo; al derivar de bert-base-uncased, hereda los sesgos del corpus original (textos web en inglés) y los del dataset SST-2 (reseñas de películas).
- Licencia MIT: permite uso comercial, pero el modelo base google-bert/bert-base-uncased está bajo Apache 2.0, por lo que conviene revisar ambas licencias en producción.
- Dependencia de la librería NeuralOps para cargar el checkpoint: la reconstrucción requiere compress_model y la topología comprimida; no es un checkpoint estándar de transformers cargable directamente con from_pretrained.
- El formato de pesos es pytorch_model.bin (no safetensors), lo que implica riesgos de seguridad al cargar pickles de terceros; conviene auditar el archivo antes de usarlo.
- No hay información sobre el contexto máximo efectivo tras la compresión ni sobre el comportamiento fuera de la longitud de SST-2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-frandi-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Código de compresión: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
