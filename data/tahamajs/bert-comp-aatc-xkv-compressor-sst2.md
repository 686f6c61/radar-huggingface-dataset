# tahamajs/bert-comp-aatc-xkv-compressor-sst2

## Resumen
`bert-comp-aatc-xkv-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el operador `AATC_XKVCompressor` (Attention-Aware Cross-Layer KV Cache Compression) de la librería NeuralOps, desarrollada por `tahamajs`. El modelo resultante se publica como caso de demostración del "Compressor Zoo" de NeuralOps, con rango de compresión seleccionado `k=32`.

El checkpoint reduce el número de parámetros de 109.483.778 a 102.129.227 (−6,72 %, ratio de compresión físico 1,072x) y alcanza un 84,40 % de accuracy en la partición de validación de GLUE SST-2 (872 muestras), frente al 91,63 % del modelo profesor sin comprimir, lo que supone una degradación de 7,23 puntos porcentuales. No se aplicó recuperación LoRA en el checkpoint serializado (`LoRA Recovery Applied: False`).

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible para evaluar técnicas de compresión de caché KV y de pesos en BERT, con telemetría completa (`compression_summary.json`) y un flujo de reconstrucción explícito mediante `compress_model` + carga de `state_dict`. El repositorio ocupa 0,2 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional, 12 capas, dimensión oculta 768) con compresión AATC_XKV |
| Parametros totales | 102.129.227 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se serializa en `pytorch_model.bin` (fp32/fp16 según el estado guardado, no especificado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); requiere reconstrucción de topología con NeuralOps |
| Rango de compresión (`k`) | 32 (showcase), evaluado también en 256, 128 y 64 |
| Ratio de compresión físico | 1,072x (−6,72 % de parámetros) |
| Librería | `neuralops` |
| Modelo base | `google-bert/bert-base-uncased` |
| Tarea | `text-classification` (2 clases: 0=negativo, 1=positivo) |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultación, preentrenado con enmascaramiento de tokens y predicción de siguiente oración, y afinado para clasificación binaria de sentimiento en GLUE SST-2. Sobre ese checkpoint se aplica el operador `AATC_XKVCompressor`, que implementa compresión de caché KV con conciencia de atención y compresión entre capas (cross-layer), reduciendo el número de parámetros en un 6,72 % con un ratio físico de 1,072x.

El proceso de evaluación descrito en la model card incluye una fase de "LoRA healing" condicional: cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos y el ratio de reducción supera 1,10x, NeuralOps aplica LoRA con `r=8`, 50 pasos, `lr=2e-4` y presupuesto de 45 segundos. En este checkpoint el ratio (1,072x) no supera el umbral de 1,10x, por lo que no se activó el healing (`LoRA Recovery Applied: False`) y la accuracy zero-shot coincide con la final (84,40 %). La evaluación multi-rango (k=256, 128, 64, 32) se realizó físicamente en una NVIDIA GeForce RTX 3090 de 24 GB sobre las 872 muestras de validación de SST-2.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2, ni detalles de RLHF/DPO (no aplicables a un clasificador BERT).

## Capacidades
- Clasificación binaria de sentimiento en inglés (SST-2): salida de logits para dos clases (negativo/positivo).
- Codificación contextual bidireccional de secuencias en inglés mediante BERT-base.
- Inferencia sobre secuencias de hasta la longitud máxima soportada por el tokenizador `bert-base-uncased` (no especificada en la ficha, típicamente 512 tokens).
- Integración con el ecosistema Hugging Face `transformers` tras reconstruir la topología comprimida con NeuralOps.
- Carga directa mediante la API `neuralops.hub.load_surgeried_model`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking"; es un clasificador de texto.
- Capacidad multilingüe limitada al inglés (modelo `uncased`).

## Casos de uso
- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas en inglés en positivo/negativo con un 84,40 % de accuracy en SST-2, adecuado para pipelines de moderación o agregación de opiniones donde no se requiera la precisión del modelo profesor (91,63 %).
- Monitorización de redes sociales: clasificación por lotes de menciones o tuits en inglés para detectar quejas o feedback positivo, aprovechando el bajo coste de inferencia de un BERT-base comprimido (102 M de parámetros).
- Filtrado previo en pipelines de atención al cliente: etiquetado automático de tickets o correos en inglés como "satisfecho" o "insatisfecho" antes de enrutarlos a agentes humanos.
- Benchmark de técnicas de compresión: caso de referencia para comparar el impacto de AATC_XKV frente a otras técnicas de compresión de KV cache o de pesos en tareas de clasificación.
- Investigación en eficiencia de modelos: evaluación de la relación entre ratio de compresión (k=256/128/64/32) y degradación de accuracy, con telemetría reproducible en `compression_summary.json`.
- Clasificación de sentimiento en entornos con recursos limitados: al reducir parámetros y tamaño de checkpoint (0,2 GB), puede desplegarse en CPU o GPU de gama baja para tareas de clasificación en tiempo casi real.
- Etiquetado débil para generación de datasets: uso del clasificador para preetiquetar grandes volúmenes de texto en inglés antes de un refinamiento manual.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| `bert-comp-aatc-xkv-compressor-sst2` (k=32) | GLUE SST-2 (validation, 872 muestras) | Accuracy | 84,40 % |
| `bert-comp-aatc-xkv-compressor-sst2` (k=256, 128, 64) | GLUE SST-2 (validation) | Accuracy | 84,40 % |
| Modelo profesor (`bert-base-uncased` afinado SST-2) | GLUE SST-2 (validation) | Accuracy | 91,63 % |

Diferencia respecto al profesor: −7,23 puntos porcentuales. Los resultados son declarados por el autor en el `model-index` de la model card y no están verificados (`verified: false`). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 102 M de parámetros en fp32 el modelo ocupa aproximadamente 0,4 GB en memoria, y en fp16 alrededor de 0,2 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe holgadamente en GPUs de 4-8 GB (RTX 3060, RTX 4060, T4, etc.).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libres; también es viable en CPU.
- Opciones de despliegue: carga mediante `transformers` + `neuralops` (flujo principal documentado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` con topología comprimida personalizada dificulta su uso directo en esos servidores sin reconstrucción previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor menciona un presupuesto de 45 segundos para el paso de LoRA healing, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-aatc-xkv-compressor-sst2` | 102,1 M (comprimido) | No disponible | 84,40 % | MIT | Hugging Face (`tahamajs`) |
| `google-bert/bert-base-uncased` (profesor afinado SST-2) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face (`google-bert`) |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (`distilbert`) |
| `roberta-base` afinado SST-2 | 125 M | 512 tokens | No disponible en la información proporcionada | MIT | Hugging Face (`FacebookAI`) |

La comparativa se limita a parámetros, contexto y licencia porque no se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada. El modelo comprimido ofrece menor huella de parámetros que el profesor, pero con una pérdida de 7,23 puntos de accuracy; `distilbert-base-uncased-finetuned-sst-2-english` es una alternativa más pequeña (66 M) y ampliamente desplegada, aunque su accuracy no está confirmada en esta ficha.

## Limitaciones y advertencias
- Degradación notable de accuracy: 84,40 % frente al 91,63 % del profesor (−7,23 puntos), lo que puede ser inaceptable en aplicaciones sensibles a la precisión.
- Solo inglés: el modelo está entrenado y evaluado en inglés (`bert-base-uncased`); no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinación no aplica como tal, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto a SST-2 (reseñas de películas).
- Requiere reconstrucción de topología con NeuralOps antes de cargar los pesos; no es un checkpoint estándar de `transformers` y no funciona con `AutoModelForSequenceClassification.from_pretrained` directamente.
- Dependencia de la librería `neuralops` y de su API (`compress_model`, `load_surgeried_model`), lo que añade una dependencia externa y posibles problemas de compatibilidad con versiones futuras.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y del repositorio NeuralOps.
- Resultados declarados por el autor y no verificados (`verified: false`); la evaluación se hizo sobre 872 muestras de validación, sin informe de intervalos de confianza.
- No se documentan sesgos específicos del checkpoint; hereda los sesgos del modelo base y del dataset SST-2.
- El checkpoint no incluye recuperación LoRA (`LoRA Recovery Applied: False`), por lo que no se ha mitigado la pérdida de accuracy mediante ajuste posterior.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/bert-comp-aatc-xkv-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/aatc_xkv_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
