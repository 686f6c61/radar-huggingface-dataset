# Younicorn/distil-medium.en-CT2

## Resumen

distil-medium.en-CT2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla distil-whisper/distil-medium.en, publicada por el usuario Younicorn. Se trata de un modelo de transcripción de audio a texto en inglés, destilado a partir de Whisper medium de OpenAI, empaquetado en dos carpetas con precisiones distintas (float16 e int8_float16) para su uso con la librería CTranslate2, orientada a inferencia eficiente en CPU y GPU.

El modelo resuelve el problema de desplegar transcripción de voz con baja latencia y huella de memoria reducida: la variante int8_float16 ocupa 403 MB y la float16 794 MB, con velocidades de entre 68 y 71 veces tiempo real en una RTX 4070 Ti. Es relevante para desarrolladores que necesitan integrar ASR en pipelines de producción sin depender de frameworks pesados, ya que CTranslate2 permite elegir el tipo de cómputo en tiempo de carga.

La información disponible es escasa: no se publican detalles sobre el proceso de destilación, datasets de entrenamiento ni benchmarks más allá de la tasa de error de palabra (WER) en fleurs-en reportada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la ficha) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | ingles (modelo .en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo base es distil-whisper/distil-medium.en, una versión destilada de Whisper medium de OpenAI para transcripción en inglés. La destilación reduce el número de capas del decoder respecto al modelo original, manteniendo el encoder, lo que disminuye el coste computacional y el tamaño de los pesos. La conversión a CTranslate2 reorganiza los pesos para inferencia optimizada con kernels CUDA y CPU.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card solo indica que se almacenan dos modelos y que el tipo de cómputo se elige en el momento de la carga.

## Capacidades

- Transcripción de audio a texto en inglés (ASR).
- Dos precisiones empaquetadas: float16 (794 MB) e int8_float16 (403 MB), con selección de tipo de cómputo en carga.
- Ejecución en GPU CUDA y en CPU.
- Velocidad medida de 68,8x tiempo real (float16) y 70,9x tiempo real (int8_float16) en una RTX 4070 Ti.
- No se documentan capacidades de traducción, diarización, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo procesa audio en inglés a más de 68 veces tiempo real, lo que permite transcribir horas de grabación en minutos con una GPU consumer.
- Subtitulado automático de vídeo: la variante int8_float16 (403 MB) cabe en entornos con poca memoria y mantiene un WER de 7,92 % en fleurs-en, adecuado para generar subtítulos en inglés.
- Pipelines de atención al cliente: integración en servidores CTranslate2 para transcribir llamadas grabadas y alimentar sistemas de análisis de calidad.
- Despliegue en CPU para entornos sin GPU: los tipos int8 e int16 (Intel) permiten ejecutar la transcripción en servidores CPU con huella de memoria reducida (829 MB en el caso int8_float16).
- Procesamiento por lotes de archivos de audio: la velocidad de 70x tiempo real facilita el reprocesamiento masivo de archivos en tareas de archivado o indexación.
- Integración en aplicaciones de voz en tiempo real: la baja latencia y el tamaño reducido permiten incrustar el modelo en servicios de transcripción en directo en inglés.

## Benchmarks y rendimiento

Datos reportados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB, con CTranslate2 y CUDA):

| Carpeta | Tamano | Calidad (WER fleurs-en, %) | Velocidad | Memoria |
|---|---|---|---|---|
| float16/ | 794 MB | 7,90 | 68,8x tiempo real (GPU) | 1.245 MB |
| int8_float16/ | 403 MB | 7,92 | 70,9x tiempo real (GPU) | 829 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada: 1.245 MB para float16 y 829 MB para int8_float16 en carga ligera (un batch mayor incrementa el consumo).
- GPU recomendadas: RTX 4070 Ti (medida de referencia); cualquier GPU CUDA con al menos 2 GB de VRAM debería ser suficiente para carga ligera.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: CTranslate2 (librería nativa), con soporte CUDA y CPU; tipos int16 para CPUs Intel.
- Latencia y throughput: 68,8x y 70,9x tiempo real en GPU según la model card; no se reportan cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distil-medium.en-CT2 (este) | no disponible | no disponible | WER 7,90-7,92 % en fleurs-en; 68-71x tiempo real | MIT | Hugging Face (CTranslate2) |
| distil-whisper/distil-medium.en | no disponible | no disponible | no disponible en la ficha | MIT | Hugging Face (transformers) |
| Whisper medium (OpenAI) | no disponible | no disponible | no disponible en la ficha | MIT | Hugging Face / OpenAI |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (modelo .en); no transcribe ni traduce otros idiomas.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido.
- El WER de referencia (7,90-7,92 %) corresponde a fleurs-en; el rendimiento en audio con ruido, acentos marcados o dominios técnicos puede degradarse.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base distil-whisper/distil-medium.en.
- La información sobre arquitectura, parámetros y entrenamiento es muy limitada; no hay garantías documentadas sobre robustez en producción.
- El repositorio tiene muy pocas descargas (24) y ningún like, lo que indica una validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distil-medium.en-CT2
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
