# Shubhronyu/LFPformer-large-CCFDistc-35k

## Resumen

LFPformer-large-CCFDistc-35k es un modelo de representación para señales de potencial de campo local (LFP, local field potential) desarrollado por el autor Shubhronyu en el contexto de una comparación de arquitecturas presentada en NeurIPS 2026. Se trata de un checkpoint de la familia LFPformer, inicializado a partir de facebook/wav2vec2-large y reentrenado sobre ventanas LFP de grabaciones completas del dataset IBL (International Brain Laboratory). Su objetivo no es la transcripción ni la clasificación directa, sino la extracción de embeddings de 1.024 dimensiones que capturen estructura neurofisiológica útil para tareas posteriores de localización o decodificación.

El modelo emplea una arquitectura transformer estándar de wav2vec2 con 24 capas, anchura oculta de 1.024 y 16 cabezas de atención, sumando aproximadamente 317,4 millones de parámetros en el backbone de preentrenamiento. La innovación metodológica reside en el objetivo de entrenamiento: predicción latente enmascarada (MaskPred) combinada con una pérdida de contraste por distancia basada en coordenadas histológicas/atlas (CCFDistc). Se trata, por tanto, de un comparador supervisado por atlas, no de un objetivo libre de histología.

El checkpoint corresponde a 35.000 pasos de entrenamiento con batch global efectivo de 512, lo que equivale a 17.920.000 presentaciones de ventana (no a grabaciones únicas). Es un checkpoint de comparación con presupuesto fijo, no el punto final de entrenamiento ni una reivindicación de rendimiento óptimo universal. Su relevancia actual radica en que ofrece una alternativa reproducible y de código abierto para representaciones LFP, un dominio tradicionalmente dominado por pipelines ad hoc y modelos específicos de cada laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer wav2vec2 (24 capas, hidden 1.024, 16 cabezas) |
| Parametros totales | 317.380.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 3 s a 1.250 Hz (3.750 muestras); remuestreo interno a 16 kHz |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (torchao, bitsandbytes, dinámica PyTorch), int4 (torchao group 128), nf4, fp4 |
| Idiomas soportados | no aplica (modelo de senal neurofisiologica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, auxiliary.safetensors) |

## Arquitectura y entrenamiento

El backbone es un transformer wav2vec2-large estándar: 24 capas de atención, dimensión oculta de 1.024 y 16 cabezas. El modelo parte de los pesos de facebook/wav2vec2-large y se reentrena sobre ventanas LFP de 3 segundos a 1.250 Hz (3.750 muestras), remuestreadas internamente a 16 kHz sin normalización por ventana. La salida de embeddings se obtiene promediando los estados ocultos finales, dando vectores de 1.024 dimensiones. Los pesos cargan mediante `Wav2Vec2ForPreTraining.from_pretrained(...)` sin código remoto personalizado.

El entrenamiento combina dos objetivos: predicción latente enmascarada (MaskPred) y una pérdida de contraste por distancia basada en coordenadas de atlas histológico (CCFDistc). Esta segunda componente introduce supervisión espacial derivada de coordenadas anatómicas, lo que convierte al modelo en un comparador supervisado por atlas. El checkpoint se entrenó durante 35.000 pasos con batch global efectivo de 512, totalizando 17.920.000 presentaciones de ventana. No se especifica en la información disponible el número total de tokens ni la composición detallada del dataset más allá de las grabaciones IBL. El repositorio incluye `auxiliary.safetensors` con la cabeza auxiliar original y buffers, aunque la cabeza XYZ tenía `xyz_lambda=0` y no constituye un decodificador de localización entrenado.

## Capacidades

- Extracción de embeddings LFP de 1.024 dimensiones a partir de ventanas de 3 s a 1.250 Hz o de grabaciones continuas multicanal (formato `(C, T)`).
- Procesamiento de grabaciones continuas: `run_inference.py` segmenta automáticamente en ventanas de 3 s y devuelve índices de fila y de inicio de ventana.
- Inferencia en fp32, fp16, bf16, int8 e int4 con distintos backends (torchao, bitsandbytes, PyTorch dinámico).
- Ejecución multinúcleo en CPU, multi-GPU y en Apple MPS.
- Benchmark de velocidad integrado (`--benchmark`) para medir latencia en la máquina local.
- Representación de señales neuronales para tareas posteriores de localización o clasificación (requiere un decodificador entrenado aparte).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No es un reconocedor automático de voz: es un modelo de representación LFP.

## Casos de uso

- Extracción de características para decodificación de localización de electrodos: los embeddings de 1.024 dimensiones sirven como entrada a un decodificador Transformer entrenado por separado, que puede predecir coordenadas anatómicas a partir de la señal LFP de cada canal.
- Análisis exploratorio de grabaciones Neuropixels: procesar grabaciones continuas multicanal de 384 canales y obtener una matriz de embeddings por ventana temporal para clustering de estados cerebrales o segmentación de episodios.
- Comparación de objetivos de preentrenamiento en neurociencia: al ser un checkpoint de comparación con presupuesto fijo (35.000 pasos), permite contrastar MaskPred+CCFDistc frente a otros objetivos bajo condiciones controladas de capacidad de decodificador.
- Búsqueda de similitud entre ventanas LFP: los embeddings normalizados permiten recuperar ventanas con patrones de actividad similares dentro de un mismo experimento o entre sesiones.
- Preentrenamiento de modelos downstream con datos limitados: usar el backbone como inicialización congelada o con fine-tuning parcial para tareas de clasificación con pocas etiquetas (por ejemplo, detección de estados de sueño o artefactos).
- Despliegue en entornos con recursos limitados: las variantes int8 e int4 (torchao, bitsandbytes) permiten inferencia en GPU de consumo con degradación de localización medida de 1,2 a 29 µm según la cuantización.
- Procesamiento batch de datasets IBL a gran escala: la inferencia multi-GPU y multinúcleo con `--cpu-workers` facilita procesar cohortes completas de grabaciones de 10 minutos y 384 canales.

## Benchmarks y rendimiento

La información proporcionada incluye una tabla de degradación de localización según precisión de inferencia, medida con un codificador ManipDistc y un decodificador Transformer de localización ajustado (no incluido en el repositorio) sobre una sonda de test IBL completa de 10 minutos y 384 canales, con 8 semillas de decodificador:

| Precision | Dispositivos | Cambio en localizacion vs fp32 |
|---|---|---|
| fp32 (por defecto) | CPU, CUDA, Apple MPS | referencia |
| fp16 | CUDA, Apple MPS | 1,6 µm |
| int8 (torchao weights, computo fp32) | CUDA | 1,2 µm |
| bf16 | CPU, CUDA | 14 µm |
| int8-bnb, int8-ao-dynamic | CUDA; CPU para int8-ao-dynamic | 12–16 µm |
| nf4, fp4 (bitsandbytes) | CUDA | 26–29 µm |
| int4 (torchao, group 128) | CPU, CUDA | 24–26 µm |
| int8-dynamic (PyTorch) | CPU | 110–130 µm |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 para los pesos (317 M de parámetros); en fp16 unos 0,65 GB; en int8 unos 0,35 GB; en int4 unos 0,2 GB. A esto se suma la memoria de activaciones, que depende del tamaño de batch y de la longitud de ventana (3.750 muestras).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para fp32 en batch pequeño; A100, H100, RTX 4090, RTX 3090 y similares para procesamiento multi-GPU o batch grande. Apple MPS soportado en fp32 y fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), especialmente en fp16 o int8.
- Opciones de despliegue: scripts nativos del repositorio (`extract_embeddings.py`, `run_inference.py`, `lfpformer_inference.py`) sobre PyTorch y torchaudio; carga estándar mediante `Wav2Vec2ForPreTraining` de Transformers; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio incluye un benchmark integrado (`--benchmark 384`) para medirlos en la máquina local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFPformer-large-CCFDistc-35k | 317,4 M | 3 s a 1.250 Hz | MaskPred + CCFDistc (supervisado por atlas) | no disponible | Hugging Face |
| LFPformer-large (otros checkpoints de la comparación NeurIPS 2026) | ~317,5 M | 3 s a 1.250 Hz | variantes de objetivo (MaskPred, otros) | no disponible | Hugging Face (repositorios del mismo autor) |
| facebook/wav2vec2-large (modelo base) | ~317 M | audio de voz, 16 kHz | predicción latente enmascarada sobre voz | MIT (según el modelo original) | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de representación LFP con especificaciones verificables; la comparación con alternativas fuera de la familia LFPformer se indica como no disponible.

## Limitaciones y advertencias

- Es un checkpoint de comparación con presupuesto fijo (35.000 pasos), no el punto final de entrenamiento ni una reivindicación de rendimiento óptimo universal.
- El objetivo CCFDistc requiere supervisión por atlas histológico: no es un objetivo libre de histología, lo que limita su aplicabilidad a datasets sin coordenadas anatómicas de referencia.
- El repositorio no incluye decodificador de localización ni de clasificación entrenado; la localización requiere un readout compatible y su normalización de entrenamiento. Los resultados del paper dependen del decodificador, la cohorte y la agregación.
- La cabeza auxiliar XYZ tenía `xyz_lambda=0` y no es un decodificador de localización entrenado.
- El loader de embeddings del benchmark LFPformer existente fija proyecciones de codebook de 256 dimensiones, mientras que estos checkpoints Large usan 768; es necesario usar el helper nativo de Transformers o el backbone de preentrenamiento compatible con carga estricta.
- No se debe aplicar la normalización de forma de onda del procesador de audio por defecto a las señales LFP; hay que preservar las unidades y el preprocesado específico del dataset.
- El modelo está entrenado sobre ventanas LFP de 3 s a 1.250 Hz; no es un reconocedor de voz ni un modelo de lenguaje, y no soporta tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los embeddings pueden no generalizar fuera de la distribución IBL o de las condiciones de preprocesado de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgos derivados de la composición del dataset IBL (especies, regiones cerebrales y protocolos de registro concretos).
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- La cuantización int8-dynamic en CPU degrada la localización entre 110 y 130 µm, muy por encima de fp16 o int8 con torchao; elegir la precisión en función de la tolerancia del downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shubhronyu/LFPformer-large-CCFDistc-35k
- Modelo base: https://huggingface.co/facebook/wav2vec2-large
- Guía de Hugging Face de LFPformer: https://github.com/neuroinfolab/LFPformer/blob/main/docs/huggingface.md
- Repositorio LFPformer en GitHub: https://github.com/neuroinfolab/LFPformer
