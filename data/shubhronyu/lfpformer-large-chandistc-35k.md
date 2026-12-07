# Shubhronyu/LFPformer-large-ChanDistc-35k

## Resumen

LFPformer-large-ChanDistc-35k es un modelo de representación auto-supervisado para señales de potencial de campo local (LFP, local field potential) cerebral, desarrollado por Shubhronyu en el contexto de un estudio comparativo de decodificadores presentado en NeurIPS 2026. Se inicializa a partir de facebook/wav2vec2-large y se entrena sobre ventanas de LFP de registros completos del International Brain Laboratory (IBL). El modelo no es un reconocedor de voz: es un extractor de embeddings de 1.024 dimensiones pensado para neurociencia de sistemas.

La arquitectura es un transformer wav2vec2 estándar de 24 capas, anchura oculta de 1.024 y 16 cabezas de atención, con aproximadamente 317,5 millones de parámetros en el backbone (incluyendo los componentes de preentrenamiento). El checkpoint corresponde al paso 35.000 de un presupuesto fijo de entrenamiento, con un lote global efectivo de 512, lo que equivale a 17.920.000 presentaciones de ventana (no a ese número de registros únicos).

Su relevancia radica en que ofrece una alternativa reproducible y de código abierto para extraer representaciones latentes de LFP multicanal, con scripts de inferencia que cubren CPU multinúcleo, GPU, precisión reducida y cuantización int8/int4, además de conservar la procedencia y las sumas de verificación del checkpoint. Es un modelo de investigación, no un producto final: no incluye decodificador de localización ni de región entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer wav2vec2 (24 capas, hidden 1.024, 16 cabezas) |
| Parametros totales | 317.380.864 (~317,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 3 s a 1.250 Hz (3.750 muestras); remuestreo interno a 16 kHz |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (torchao, bitsandbytes, PyTorch dynamic), int4 (torchao grupo 128), nf4, fp4 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada de señales LFP) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, auxiliary.safetensors), config.json, YAML y JSON de procedencia |
| Modelo base | facebook/wav2vec2-large |
| Dimension de embedding | 1.024 |
| Pasos de entrenamiento | 35.000 (lote global efectivo 512; 17.920.000 presentaciones de ventana) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de facebook/wav2vec2-large: un transformer de 24 capas con anchura 1.024 y 16 cabezas de atención, adaptado a señales LFP en lugar de audio. La entrada son ventanas de 3 segundos a 1.250 Hz (3.750 muestras), que el helper remuestrea a 16 kHz sin normalización por ventana; los embeddings finales se obtienen promediando los estados ocultos finales, dando vectores de 1.024 dimensiones. Los pesos cargan mediante `Wav2Vec2ForPreTraining.from_pretrained`, sin código remoto personalizado.

El preentrenamiento combina dos objetivos: predicción latente enmascarada (MaskPred) y un contraste de distancia de geometría entre canales dentro de la sonda (ChanDistc). Se entrenó sobre ventanas de LFP de registros completos del IBL con un presupuesto fijo de 35.000 pasos y lote global efectivo de 512. El checkpoint es un punto de comparación de capacidad de decodificador igualada, no el punto final de entrenamiento ni una reivindicación de mejor rendimiento universal. El repositorio conserva `auxiliary.safetensors` con la cabeza auxiliar original (con `xyz_lambda=0`, es decir, no entrenada para localización) y `training_config.yaml` con la configuración de origen.

## Capacidades

- Extracción de embeddings de LFP: genera representaciones de 1.024 dimensiones a partir de ventanas de 3 s o de grabaciones continuas multicanal.
- Procesamiento de grabaciones continuas: `run_inference.py` acepta arrays `(C, T)` (una fila por canal) y los segmenta en ventanas de 3 s, devolviendo `emb`, `row_index` y `window_start`.
- Inferencia en precisión reducida y cuantizada: fp16, bf16, int8 (torchao, bitsandbytes, PyTorch dynamic), int4 (torchao grupo 128), nf4 y fp4.
- Ejecución multinúcleo en CPU y multi-GPU: reparto de hilos (`--threads`, `--cpu-workers`) y una copia del encoder por GPU (`--gpus all|N|0,2`).
- Benchmark de velocidad integrado (`--benchmark 384 --precision fp16`).
- Reconstrucción exacta del diccionario de tensores original del wrapper (`restore_lfpformer_checkpoint.py`).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un encoder de representaciones.

## Casos de uso

- Análisis de neuropoblaciones en registros IBL: extraer embeddings de 1.024 dimensiones por ventana de 3 s para estudiar la estructura latente de la actividad LFP a lo largo de una sesión, aprovechando que el modelo se entrenó sobre ese mismo corpus.
- Construcción de pipelines de decodificación descendente: usar los embeddings como entrada a un decodificador de localización o de región entrenado aparte (no incluido), con la ventaja de que el encoder ya captura geometría entre canales.
- Búsqueda de similitud entre segmentos de señal: comparar ventanas de distintos momentos o sujetos mediante distancia coseno en el espacio de embeddings para detectar estados cerebrales recurrentes.
- Extracción a gran escala en clúster de CPU: con `--threads` y `--cpu-workers` se puede procesar un dataset completo de registros sin GPU, usando fp32 como referencia de precisión.
- Despliegue en GPU de consumo con cuantización: fp16 o int8 (torchao) en una GPU NVIDIA o Apple MPS reduce el coste de memoria con una degradación de localización de 1,2–1,6 µm según la tabla del autor.
- Reproducibilidad de experimentos: `provenance.json`, `SHA256SUMS` y `lfp_preprocessing.json` permiten verificar la identidad del checkpoint y replicar el preprocesamiento en estudios comparativos.
- Prototipado de interfaces cerebro-máquina en investigación: usar los embeddings como características de entrada a clasificadores ligeros para tareas de decodificación conductual, sin reentrenar el backbone.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de texto. La única tabla de rendimiento disponible es la degradación de localización según precisión, medida con el encoder ManipDistc y un decodificador Transformer ajustado (no incluido) sobre una sonda IBL completa de 10 minutos y 384 canales, con 8 semillas de decodificador:

| Precision | Dispositivos | Cambio en localizacion final vs fp32 |
|---|---|---|
| fp32 (por defecto) | CPU, CUDA, Apple MPS | referencia |
| fp16 | CUDA, Apple MPS | 1,6 µm |
| int8 (torchao, computo fp32) | CUDA | 1,2 µm |
| bf16 | CPU, CUDA | 14 µm |
| int8-bnb, int8-ao-dynamic | CUDA; CPU para int8-ao-dynamic | 12–16 µm |
| nf4, fp4 (bitsandbytes) | CUDA | 26–29 µm |
| int4 (torchao, grupo 128) | CPU, CUDA | 24–26 µm |
| int8-dynamic (PyTorch) | CPU | 110–130 µm |

No se han publicado resultados de benchmarks en la informacion disponible más allá de esta tabla.

## Requisitos de hardware

- VRAM estimada: ~1,3 GB en fp32 para los pesos (317,5 M de parámetros); ~0,65 GB en fp16; ~0,32 GB en int8; ~0,16 GB en int4. El consumo real de inferencia es mayor por activaciones y ventanas por lote.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para fp16/int8/int4; Apple Silicon con MPS para fp16. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: sí cabe en GPUs de consumo por tamaño de pesos; el autor no detalla modelos mínimos.
- Despliegue: scripts propios del repositorio (`extract_embeddings.py`, `run_inference.py`, `lfpformer_inference.py`) sobre PyTorch y torchaudio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: el autor incluye un benchmark (`--benchmark 384 --precision fp16`) para medir en cada máquina, pero no publica cifras absolutas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFPformer-large-ChanDistc-35k | 317,5 M | ventanas de 3 s a 1.250 Hz | embeddings de LFP | no disponible | Hugging Face |
| facebook/wav2vec2-large (base) | ~317 M | audio, 16 kHz | representaciones de voz | no disponible en la informacion | Hugging Face |
| LFPformer-large (variantes del mismo estudio, p. ej. ManipDistc) | ~317 M | ventanas de 3 s | embeddings de LFP | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada; el autor las presenta como puntos de un estudio de capacidad de decodificador igualada.

## Limitaciones y advertencias

- No es un reconocedor de voz ni un modelo de lenguaje: no genera texto, no hace tool calling y no procesa audio convencional.
- No incluye decodificador de localización ni de región entrenado; `auxiliary.safetensors` contiene una cabeza XYZ con `xyz_lambda=0`, no utilizable para localización.
- El cargador de embeddings del benchmark LFPformer existente fija proyecciones de codebook de 256 dimensiones; estos checkpoints usan 768, por lo que hay que usar el helper nativo o el backbone de preentrenamiento con carga estricta.
- No aplicar la normalización de forma de onda del procesador de audio por defecto a las señales LFP.
- Es un checkpoint de presupuesto fijo (35.000 pasos), no el punto final de entrenamiento ni una garantía de mejor rendimiento universal.
- Los resultados del paper dependen del decodificador, la cohorte, la agregación y el posprocesamiento; los pesos del encoder por sí solos no reproducen una conclusión completa.
- Licencia no declarada: verificar términos antes de cualquier uso comercial.
- Riesgo de sesgo por el corpus IBL (condiciones experimentales y de registro específicas) y por el preprocesamiento de origen; la generalización a otros laboratorios o especies no está documentada.
- La cuantización int8-dynamic en CPU degrada la localización 110–130 µm, muy por encima de fp16 o int8 con torchao.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shubhronyu/LFPformer-large-ChanDistc-35k
- Modelo base: https://huggingface.co/facebook/wav2vec2-large
- Guía de Hugging Face del proyecto LFPformer: https://github.com/neuroinfolab/LFPformer/blob/main/docs/huggingface.md
- Repositorio LFPformer: https://github.com/neuroinfolab/LFPformer
