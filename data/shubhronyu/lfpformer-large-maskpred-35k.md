# Shubhronyu/LFPformer-large-MaskPred-35k

## Resumen

LFPformer-large-MaskPred-35k es un modelo de representación auto-supervisada para señales de potencial de campo local (LFP, local field potential) cerebral, desarrollado por Shubhronyu en el contexto de una comparación de decodificadores de capacidad emparejada presentada en NeurIPS 2026. El modelo parte de la arquitectura wav2vec2-large de Facebook y se reentrena sobre ventanas LFP de grabaciones completas del dataset IBL (International Brain Laboratory), con el objetivo de aprender representaciones latentes útiles para neurociencia sin depender de un objetivo auxiliar espacial.

El checkpoint corresponde al paso 35.000 de entrenamiento, con 24 capas Transformer, anchura oculta de 1.024 y 16 cabezas de atención, sumando unos 317,5 millones de parámetros en el backbone. Se trata de un checkpoint de comparación con presupuesto fijo, no de un punto final de entrenamiento ni de una afirmación de rendimiento óptimo universal, según indica el propio autor.

Su relevancia radica en que ofrece un encoder LFP reutilizable que produce embeddings de 1.024 dimensiones a partir de ventanas de 3 segundos a 1.250 Hz, con scripts de inferencia que soportan precisión reducida, cuantización, multi-hilo y multi-GPU. No incluye decodificador de localización ni clasificación entrenado, por lo que su uso en producción requiere un readout compatible entrenado por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer wav2vec2-large (24 capas, hidden 1.024, 16 cabezas) |
| Parametros totales | 317.380.864 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 3 s a 1.250 Hz (3.750 muestras por ventana) |
| Tipos de cuantizacion | fp32, fp16, bf16, int8 (torchao, bitsandbytes), int4 (torchao grupo 128), nf4, fp4 |
| Idiomas soportados | no aplica (modelo de senales neuronales, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, auxiliary.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec2-large, un Transformer con 24 capas, anchura oculta de 1.024 y 16 cabezas de atención, inicializado desde facebook/wav2vec2-large y adaptado al dominio LFP. El preentrenamiento sigue el esquema de predicción de latentes enmascaradas (MaskPred) sin objetivo auxiliar espacial, es decir, sin la cabeza de predicción de posición XYZ que en otros checkpoints LFPformer actúa como tarea auxiliar. En este checkpoint, la cabeza XYZ tenía `xyz_lambda=0` y no constituye un decodificador de localización entrenado.

El entrenamiento se realizó sobre ventanas LFP de grabaciones completas del dataset IBL, con un lote global efectivo de 512 y un total de 35.000 pasos, lo que equivale a 17.920.000 presentaciones de ventana (no a ese número de grabaciones únicas). El checkpoint se enmarca en una comparación de capacidad de decodificador emparejada y representa un presupuesto fijo de cómputo, no el punto final del entrenamiento. Los pesos se cargan mediante `Wav2Vec2ForPreTraining.from_pretrained(...)` sin código remoto personalizado.

## Capacidades

- Extracción de embeddings LFP de 1.024 dimensiones a partir de ventanas de 3 segundos a 1.250 Hz, promediando los estados ocultos finales.
- Procesamiento de grabaciones continuas: acepta arrays `(C, T)` (una fila por canal) y los segmenta en ventanas de 3 s.
- Re-muestreo interno a 16 kHz sin normalización por ventana, preservando las unidades de la señal y el preprocesado específico del dataset.
- Inferencia en fp32, fp16, bf16, int8 e int4, con soporte para CUDA, Apple MPS y CPU multi-núcleo.
- Ejecución multi-GPU con una copia del encoder por GPU.
- Benchmark de velocidad integrado (`--benchmark`).
- Reconstrucción del diccionario de tensores original del wrapper mediante `restore_lfpformer_checkpoint.py`.
- No incluye decodificador de localización, clasificación ni decodificación de región; no es un modelo de reconocimiento de voz automático.

## Casos de uso

- Investigación en neurociencia de sistemas: extraer representaciones latentes de grabaciones LFP del dataset IBL para estudiar la estructura de la actividad neuronal sin entrenar un encoder desde cero.
- Aprendizaje de representaciones auto-supervisado: usar los embeddings como features de entrada para modelos downstream de decodificación de comportamiento o estado cerebral, entrenando un readout específico sobre las representaciones congeladas.
- Comparación de arquitecturas en neurociencia computacional: el checkpoint sirve como referencia de capacidad emparejada en experimentos que comparan decodificadores y objetivos de preentrenamiento, dado su presupuesto fijo de 35.000 pasos.
- Análisis de grabaciones multicanal continuas: procesar arrays `(C, T)` de sondas Neuropixels y obtener embeddings por ventana con índices de fila y de inicio de ventana para alinear con metadatos de canal y sonda.
- Despliegue en infraestructura limitada: usar cuantización int8 o int4 (torchao, bitsandbytes) para ejecutar la extracción de embeddings en CPU multi-núcleo o en GPUs de consumo con pérdida de precisión medida de decenas de micrómetros en localización downstream.
- Reproducibilidad de experimentos: reconstruir el wrapper original con `restore_lfpformer_checkpoint.py` para ejecutar código de investigación que espera el diccionario de tensores exacto del autor.
- Preprocesado por lotes en pipelines de análisis: integrar `lfpformer_inference.py` en flujos automatizados que segmentan, codifican y almacenan embeddings junto con `probe_ids` y `channel_ids` para análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de degradación de precisión en localización downstream (medida con el encoder ManipDistc y un decodificador Transformer de localización ajustado, no incluido, sobre una sonda IBL de prueba de 10 minutos y 384 canales, con 8 semillas de decodificador):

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

Estos datos miden la degradación de un sistema completo de localización con un decodificador externo, no el rendimiento del encoder por sí solo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,3 GB en safetensors; en fp32 el modelo de 317 M de parámetros requiere aproximadamente 1,3 GB de pesos más activaciones, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 para extracción por lotes a mayor throughput. Soporta Apple MPS y CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU con cuantización int8 o int4.
- Opciones de despliegue: scripts nativos del repo (`extract_embeddings.py`, `run_inference.py`, `lfpformer_inference.py`) sobre PyTorch y torchaudio; cuantización con torchao y bitsandbytes; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el script incluye un modo `--benchmark` para medir el rendimiento en la máquina del usuario, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFPformer-large-MaskPred-35k | 317,4 M | ventanas de 3 s a 1.250 Hz | LFP (neurociencia) | no disponible | Hugging Face |
| facebook/wav2vec2-large | ~317 M | audio de voz | voz | no disponible en la informacion | Hugging Face |
| LFPformer (backbone de preentrenamiento compatible) | no disponible | ventanas LFP | LFP (neurociencia) | no disponible | Hugging Face / GitHub |

La comparación con wav2vec2-large es relevante porque LFPformer-large se inicializa desde él y comparte arquitectura, pero difiere en dominio, preprocesado y objetivo de entrenamiento. No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No incluye decodificador de localización, clasificación ni decodificación de región entrenado; los resultados del paper dependen del decodificador, la cohorte, la agregación y el postprocesado, y los pesos del encoder por sí solos no reproducen una métrica de sistema completo.
- El checkpoint es un punto de comparación con presupuesto fijo de 35.000 pasos, no el endpoint final de entrenamiento ni una afirmación de mejor rendimiento universal.
- No es un modelo de reconocimiento de voz; no debe aplicarse el procesador de audio por defecto ni su normalización de forma de onda a las señales LFP.
- Requiere preservar las unidades de la señal y el preprocesado específico del dataset de entrenamiento; desviaciones pueden degradar los embeddings.
- El cargador de embeddings del benchmark LFPformer existente fija proyecciones de codebook de 256 dimensiones, mientras que estos checkpoints Large usan 768; es necesario usar el helper nativo de Transformers o el backbone de preentrenamiento compatible con carga estricta.
- La licencia no está disponible, por lo que el uso comercial queda sin clarificar.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no opera sobre texto ni lenguaje natural.
- La cuantización int8-dynamic en CPU introduce una degradación de localización de 110–130 µm, muy superior a otras opciones; conviene validar la precisión en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Shubhronyu/LFPformer-large-MaskPred-35k
- Repositorio LFPformer en GitHub: https://github.com/neuroinfolab/LFPformer
- Guía de Hugging Face de LFPformer: https://github.com/neuroinfolab/LFPformer/blob/main/docs/huggingface.md
- Modelo base: https://huggingface.co/facebook/wav2vec2-large
