# Shubhronyu/LFPformer-large-ManipDistc-35k

## Resumen

LFPformer-large-ManipDistc-35k es un modelo de representación auto-supervisada para potenciales de campo local (LFP, *local field potential*) cerebrales, desarrollado por el autor Shubhronyu en el contexto del trabajo LFPformer presentado en NeurIPS 2026. Se trata de un checkpoint de 35.000 pasos del tamaño *large* dentro de una comparación de capacidad de decodificador emparejada. Parte de los pesos de `facebook/wav2vec2-large` y se entrena sobre ventanas de LFP de grabaciones completas del conjunto IBL (International Brain Laboratory). El modelo no es un reconocedor de voz ni un decodificador de localización: es un extractor de embeddings de 1.024 dimensiones a partir de ventanas de 3 segundos a 1.250 Hz.

La arquitectura es la de wav2vec2-large estándar: 24 capas Transformer, anchura oculta de 1.024 y 16 cabezas de atención, con unos 317,5 millones de parámetros en el backbone, incluyendo los componentes de preentrenamiento. La innovación respecto a wav2vec2 es el objetivo de entrenamiento combinado: predicción latente enmascarada (*MaskPred*) más contraste por distancia de micromanipulador (*ManipDistc*), usando coordenadas registradas del manipulador como señal de contraste.

El modelo es relevante porque aplica con éxito el paradigma de representación auto-supervisada del audio (wav2vec2) a señales neurofisiológicas, un dominio con escasez de etiquetas. El checkpoint es de presupuesto fijo (17.920.000 presentaciones de ventana con batch global efectivo de 512), no el endpoint de entrenamiento más reciente ni una afirmación de rendimiento óptimo universal. Su utilidad práctica depende de un decodificador de lectura posterior que no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer wav2vec2-large (24 capas, hidden 1024, 16 cabezas) |
| Parametros totales | 317.380.864 (backbone con componentes de preentrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 3 s a 1.250 Hz (3.750 muestras por ventana) |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (torchao, bitsandbytes), int4 (torchao grupo 128), nf4, fp4 |
| Idiomas soportados | no aplica (modelo de senal neurofisiologica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, auxiliary.safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-large: un extractor convolucional de características seguido de 24 bloques Transformer con anchura oculta de 1.024 y 16 cabezas de atención, más los componentes de preentrenamiento propios de `Wav2Vec2ForPreTraining` (proyección cuantizada con codebook de 768 dimensiones y cabeza auxiliar). Los pesos se cargan mediante `Wav2Vec2ForPreTraining.from_pretrained(...)` sin código remoto personalizado.

El entrenamiento combina dos objetivos: predicción latente enmascarada (*MaskPred*, el objetivo clásico de wav2vec2 adaptado a LFP) y contraste por distancia de manipulador (*ManipDistc*), que usa las coordenadas registradas del micromanipulador como señal para construir pares positivos y negativos. Se inicializa desde `facebook/wav2vec2-large` y se entrena sobre ventanas de LFP del conjunto IBL. Con batch global efectivo de 512 y 35.000 pasos, el checkpoint representa 17.920.000 presentaciones de ventana, no grabaciones únicas. El modelo auxiliar XYZ tenía `xyz_lambda=0`, por lo que no es un decodificador de localización entrenado. El repositorio indica que el cargador de embeddings del benchmark LFPformer original fija proyecciones de codebook de 256 dimensiones, mientras que estos checkpoints *large* usan 768, por lo que debe usarse el helper nativo de Transformers o el backbone de preentrenamiento compatible con carga estricta.

## Capacidades

- Extracción de embeddings de 1.024 dimensiones a partir de ventanas de LFP de 3 s a 1.250 Hz.
- Procesamiento de grabaciones continuas: acepta arrays `(C, T)` (una fila por canal) y los segmenta en ventanas de 3 s.
- Representación auto-supervisada aprendida sin etiquetas de localización ni de región.
- Inferencia en fp32, fp16, bf16 e int8/int4 cuantizado, con soporte de CPU multinúcleo, Apple MPS y multi-GPU.
- Reconstrucción del diccionario de tensores original del wrapper mediante `restore_lfpformer_checkpoint.py`.
- No incluye decodificador de localización ni de clasificación de región; no es un modelo de lenguaje, visión, audio ni tool calling.

## Casos de uso

- Extracción de características para decodificación de posición de electrodo: los embeddings de 1.024 dimensiones sirven como entrada a un decodificador Transformer de localización entrenado aparte, que es el flujo evaluado en el paper (error de localización medido en micrómetros sobre una sonda IBL de 384 canales).
- Análisis exploratorio de grabaciones neurofisiológicas: procesar grabaciones continuas de varios canales y obtener un embedding por ventana de 3 s para agrupar estados cerebrales o comparar condiciones experimentales.
- Preentrenamiento transferible en neurociencia: usar el backbone como inicialización para tareas downstream con pocas etiquetas (detección de eventos, clasificación de regiones), aprovechando la representación auto-supervisada.
- Búsqueda y recuperación de segmentos similares: indexar los embeddings de ventanas y recuperar segmentos de LFP con patrones temporales parecidos mediante similitud vectorial.
- Investigación en representación auto-supervisada de señales biológicas: servir de línea base reproducible (presupuesto fijo de 35.000 pasos, batch 512) para comparar objetivos de entrenamiento como MaskPred frente a ManipDistc.
- Despliegue en entornos con recursos limitados: la cuantización int8 en CUDA (con torchao, cómputo fp32) mantiene una desviación de solo 1,2 µm en localización frente a fp32, lo que permite ejecutar el extractor en GPUs de consumo o en CPU multinúcleo.
- Validación de integridad de pipelines: los ficheros `provenance.json`, `lfp_preprocessing.json` y `SHA256SUMS` permiten verificar la identidad del checkpoint y el preprocesamiento antes de integrarlo en un flujo de investigación.

## Benchmarks y rendimiento

La model card incluye una tabla de degradación de localización según precisión de inferencia, medida con el codificador ManipDistc y un decodificador Transformer de localización ajustado (no incluido) sobre una sonda IBL de prueba de 10 minutos y 384 canales, con 8 semillas de decodificador:

| Precision | Dispositivos | Cambio en localizacion final vs fp32 |
|---|---|---|
| fp32 (por defecto) | CPU, CUDA, Apple MPS | referencia |
| fp16 | CUDA, Apple MPS | 1,6 µm |
| int8 (torchao weights, computo fp32) | CUDA | 1,2 µm |
| bf16 | CPU, CUDA | 14 µm |
| int8-bnb, int8-ao-dynamic | CUDA; CPU para int8-ao-dynamic | 12–16 µm |
| nf4, fp4 (bitsandbytes) | CUDA | 26–29 µm |
| int4 (torchao, grupo 128) | CPU, CUDA | 24–26 µm |
| int8-dynamic (PyTorch) | CPU | 110–130 µm |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 (tamaño del repo); en fp16 unos 0,65 GB; en int8 unos 0,35 GB; en int4 unos 0,2 GB, sin contar activaciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para fp16/int8 (A100, H100, RTX 4090, RTX 3090, etc.); Apple MPS para fp16; CPU para fp32 o int8-ao-dynamic.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM en fp32 y en la mayoría de iGPUs en cuantización int8.
- Opciones de despliegue: scripts incluidos `extract_embeddings.py`, `run_inference.py` y `lfpformer_inference.py`; carga estándar con `Wav2Vec2ForPreTraining.from_pretrained`; soporte de torchao y bitsandbytes para cuantización; multi-GPU con `--gpus all|N|0,2` y CPU multinúcleo con `--threads` y `--cpu-workers`.
- Latencia y throughput: no disponibles de forma absoluta; el script incluye `--benchmark 384 --precision fp16` para medir en la máquina del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFPformer-large-ManipDistc-35k | 317,4 M | ventanas de 3 s (3.750 muestras) | LFP cerebral | no disponible | Hugging Face |
| facebook/wav2vec2-large | ~317 M | ventanas de audio (hasta ~30 s en practica) | audio/voz | MIT/Apache-2.0 (segun variante) | Hugging Face |
| LFPformer (otros checkpoints del proyecto) | no disponible | no disponible | LFP cerebral | no disponible | Hugging Face / GitHub neuroinfolab |

La comparación directa con wav2vec2-large es la más pertinente porque LFPformer-large se inicializa desde él y comparte arquitectura; la diferencia está en el dominio y en los objetivos de entrenamiento (MaskPred + ManipDistc frente al objetivo original de wav2vec2). No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de audio: no debe usarse para ASR ni para generación de texto.
- No incluye decodificador de localización ni de clasificación de región; los resultados del paper dependen del decodificador, la cohorte, la agregación y el postprocesado, que no se distribuyen.
- El checkpoint es de presupuesto fijo (35.000 pasos, 17.920.000 presentaciones de ventana) y no representa el endpoint de entrenamiento más reciente ni un rendimiento óptimo universal.
- El cargador de embeddings del benchmark LFPformer original fija proyecciones de codebook de 256 dimensiones; estos checkpoints usan 768, por lo que se debe usar el helper nativo o la carga estricta del backbone de preentrenamiento.
- No se debe aplicar la normalización de forma de onda del procesador de audio por defecto a las señales LFP; hay que preservar las unidades y el preprocesado específico del dataset de entrenamiento.
- La cabeza auxiliar XYZ tenía `xyz_lambda=0` y no es un decodificador de localización entrenado.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Riesgo de generalización limitado a la distribución de datos IBL y a las condiciones de preprocesado del entrenamiento.
- Los sesgos conocidos no están documentados en la información disponible.
- La cuantización int8-dynamic en CPU degrada la localización entre 110 y 130 µm, muy por encima de fp16 o int8 con torchao en CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shubhronyu/LFPformer-large-ManipDistc-35k
- Repositorio del proyecto LFPformer: https://github.com/neuroinfolab/LFPformer
- Guía de Hugging Face del proyecto: https://github.com/neuroinfolab/LFPformer/blob/main/docs/huggingface.md
- Modelo base: https://huggingface.co/facebook/wav2vec2-large
