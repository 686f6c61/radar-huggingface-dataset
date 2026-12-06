# tahamajs/bert-comp-a3-compressor-sst2

## Resumen

`bert-comp-a3-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el usuario tahamajs dentro del ecosistema NeuralOps (Compressed & LoRA-Healed Model Zoo). El modelo aplica `A3Compressor`, un compresor de rango bajo basado en SVD factorizado con ponderación por activaciones (E[x²]), búsqueda de rango STRS y recalibración de LayerNorm, seleccionando el rango `k=256` como punto Pareto del zoo.

El resultado es un transformer BERT-base de 12 capas y dimensión oculta 768 reducido de 109.483.778 a 102.405.890 parámetros, es decir, un 6,46 % menos de parámetros y una ratio de compresión física de 1,069x. Mantiene una accuracy del 91,17 % en la validación de SST-2 frente al 91,63 % del profesor original, con un delta de paridad de -0,46 puntos.

Su relevancia es metodológica más que de rendimiento bruto: sirve como referencia reproducible de cómo comprimir un encoder BERT sin degradación significativa en una tarea downstream concreta, y como ejemplo de empaquetado de artefactos de compresión (factores de rango bajo, telemetría y configuración etiquetada) listos para cargarse con la librería NeuralOps. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta 768), comprimido con A3Compressor (SVD factorizado de rango bajo, ponderación E[x²], búsqueda de rango STRS, recalibración de LayerNorm) |
| Parametros totales | 102.405.890 (modelo comprimido); 109.483.778 en el modelo base original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo derivado de bert-base-uncased, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float, sin cuantización declarada) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y activos del tokenizador de bert-base-uncased |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, originalmente preentrenado por Google. Sobre ese modelo se aplicó un proceso de compresión en dos fases. Primero, `A3Compressor` factoriza las matrices de peso mediante SVD ponderado por el segundo momento de las activaciones (E[x²]), con búsqueda de rango STRS y recalibración posterior de LayerNorm. Después, si la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "healing" con LoRA de rango r=8 durante 50 pasos a lr=2e-4 con un presupuesto de 45 segundos.

En el rango empaquetado (`k=256`) el healing LoRA no fue necesario: la accuracy zero-shot ya era del 91,17 %, idéntica a la final. El checkpoint serializado incorpora los factores de rango bajo y los buffers correspondientes directamente en el state dictionary, y el `config.json` va etiquetado con `compression_method: "a3_compressor"` y `compression_rank: 256`. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de GLUE SST-2. No se detalla en la información disponible el volumen de datos de entrenamiento del afinado original ni si hubo RLHF o DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) sobre texto de una sola frase o párrafo corto, entrenada en GLUE SST-2.
- Extracción de representaciones contextuales de BERT-base subyacente, reutilizable para otras tareas de clasificación si se reajusta la cabeza.
- Inferencia en CPU y GPU con PyTorch estándar a través de `transformers` más la reconstrucción de topología de NeuralOps.
- Carga directa desde Hugging Face Hub mediante la API universal `load_surgeried_model` de NeuralOps.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés (tokenizador uncased de bert-base).

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa con una accuracy del 91,17 % en SST-2, suficiente para agregación de opiniones a escala en paneles de analítica.
- Moderación de comentarios en foros: filtrar automáticamente mensajes con tono negativo para revisión humana, aprovechando la baja latencia de un encoder de 102 M de parámetros.
- Enrutamiento de tickets de soporte: usar la predicción de sentimiento como señal auxiliar para priorizar tickets enfadados hacia agentes senior, integrándolo en un pipeline de clasificación existente.
- Investigación en compresión de modelos: servir como baseline reproducible del compresor A3 a rango k=256 para comparar contra otras técnicas de poda, cuantización o destilación sobre BERT-base.
- Evaluación de pipelines NeuralOps en CI: validar que la reconstrucción del modelo comprimido y la carga del state dictionary producen la accuracy declarada, como test de regresión del propio framework.
- Docencia y demostraciones de model compression: ejemplo autocontenido (0,2 GB) para ilustrar SVD factorizado con ponderación por activaciones y recalibración de LayerNorm en un caso real con métricas de paridad frente al profesor.
- Prototipado de clasificadores SST-2 sin reentrenar: punto de partida para experimentos que necesiten un clasificador de sentimiento ya ajustado y con licencia MIT permisiva.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| GLUE SST-2 (validation, 872 muestras) | Accuracy | 91,17 % |
| GLUE SST-2, profesor bert-base-uncased | Accuracy | 91,63 % |
| Delta de paridad frente al profesor | Puntos porcentuales | -0,46 |

Evaluación multi-rango del zoo NeuralOps (misma split de validación, RTX 3090):

| Rango k | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras healing | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 (empaquetado) | 1,07x | 102.405.890 (-6,5 %) | 91,17 % | 91,17 % | -0,46 % |
| 128 | 1,08x | 101.177.090 (-7,6 %) | 90,14 % | 90,14 % | -1,49 % |
| 64 | 1,06x | 103.289.090 (-5,7 %) | 90,71 % | 90,71 % | -0,92 % |
| 32 | 1,05x | 104.439.554 (-4,6 %) | 91,17 % | 91,17 % | -0,46 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,5 GB en fp32 (102 M de parámetros) más overhead de activaciones; holgado en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta moderna sirve (RTX 3060, RTX 4090, A100, H100). El autor evaluó en una RTX 3090 de 24 GB, muy por encima de lo necesario.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650 o superiores, y en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch más `transformers` con reconstrucción de topología NeuralOps (flujo documentado); exportación a TorchScript u ONNX no documentada en la información disponible; vLLM, llama.cpp, Ollama y TGI no están soportados de forma nativa para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera un throughput alto en GPU y decenas de milisegundos por lote pequeño en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-a3-compressor-sst2 (k=256) | 102,4 M | no disponible | 91,17 % | MIT | Hugging Face, requiere NeuralOps para reconstruir topología |
| google-bert/bert-base-uncased (profesor) | 109,5 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, transformers estándar |
| DistilBERT-base-uncased | 66 M | 512 tokens | no disponible en la información | Apache 2.0 | Hugging Face, transformers estándar |
| RoBERTa-base | 125 M | 512 tokens | no disponible en la información | MIT | Hugging Face, transformers estándar |

La comparación directa con DistilBERT o RoBERTa requeriría datos de SST-2 que no se aportan en la información disponible; la única referencia numérica fiable es el profesor BERT-base, del que el modelo comprimido queda a 0,46 puntos con un 6,5 % menos de parámetros.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni un asistente conversacional.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de errores de clasificación en textos irónicos, sarcásticos, con negaciones complejas o dominios distintos de reseñas (el entrenamiento se limita a SST-2).
- El modelo comprimido no se carga con `from_pretrained` estándar: requiere reconstruir la topología con `compress_model` de NeuralOps antes de aplicar `load_state_dict(..., strict=False)`, lo que añade una dependencia de la librería y de su versión.
- La compresión es modesta (1,069x, 6,5 % de reducción); el ahorro de memoria y cómputo frente al profesor es marginal y no justifica por sí solo el cambio en producción.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.
- La licencia MIT del repositorio no exime de comprobar la licencia del modelo base (bert-base-uncased, Apache 2.0) ni las condiciones de uso de los datos de GLUE SST-2.
- El tokenizador es el uncased estándar de BERT; textos con mayúsculas relevantes o idiomas distintos del inglés degradarán la precisión.
- No hay información publicada sobre sesgos demográficos o de dominio del checkpoint comprimido; conviene auditar antes de usarlo en decisiones que afecten a personas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-comp-a3-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor A3: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/a3_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
