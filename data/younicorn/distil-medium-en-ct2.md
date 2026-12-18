# Younicorn/distil-medium.en-CT2

## Resumen

`Younicorn/distil-medium.en-CT2` es una conversión a CTranslate2 del modelo de reconocimiento automático del habla `distil-whisper/distil-medium.en`, una versión destilada de Whisper medium orientada a transcripción en inglés. El repositorio lo publica el usuario Younicorn y contiene dos carpetas de pesos preconvertidos (`float16/` e `int8_float16/`) para su uso directo con la librería CTranslate2, sin necesidad de ejecutar la conversión manualmente.

El modelo resuelve la transcripción de audio a texto en inglés con un coste computacional muy inferior al de Whisper medium original, gracias a la destilación de la arquitectura encoder-decoder de Whisper. Es relevante para desarrolladores que despliegan pipelines de ASR en producción con CTranslate2, ya que ofrece pesos ya cuantizados en int8 con una pérdida de calidad mínima (WER de 7,90 % en float16 frente a 7,92 % en int8_float16 sobre fleurs-en) y un consumo de memoria muy reducido (829 MB en int8 frente a 1.245 MB en float16).

El repositorio ocupa 1,2 GB en total y se distribuye bajo licencia MIT. La model card reporta velocidades de 68,8x y 70,9x tiempo real en una NVIDIA RTX 4070 Ti, lo que lo hace adecuado para transcripción de alta concurrencia en GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder-decoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | float16, int8_float16 (y carga compatible con bfloat16, int8_bfloat16, int8_float32, int8, float32, int16 en la carpeta float16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base es `distil-whisper/distil-medium.en`, una versión destilada de Whisper medium desarrollada por el equipo Distil-Whisper. Mantiene la arquitectura encoder-decoder de Whisper pero con un número reducido de capas del decoder, lo que disminuye la latencia de inferencia a costa de una ligera pérdida de precisión. El entrenamiento se realizó mediante destilación sobre datos de audio en inglés, aunque la model card de esta conversión no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La conversión a CTranslate2 no modifica la arquitectura: transforma los pesos a un formato optimizado para inferencia en CPU y GPU con CTranslate2. La model card indica que la carpeta `float16/` puede cargarse con múltiples tipos de cómputo (`float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32`, `int16` para CPUs Intel), mientras que `int8_float16/` ocupa la mitad del espacio y se carga con los tipos int8. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Dos niveles de precisión preconvertidos: `float16/` (794 MB) e `int8_float16/` (403 MB), con calidad prácticamente idéntica (WER 7,90 % vs 7,92 % en fleurs-en).
- Ejecución en GPU CUDA y en CPU con CTranslate2.
- Velocidad de transcripción de 68,8x a 70,9x tiempo real en una RTX 4070 Ti.
- No se documentan capacidades de traducción, detección de idioma, tool calling, agentes, visión ni audio más allá de la transcripción en inglés.

## Casos de uso

- Transcripción de reuniones y llamadas en inglés: el modelo procesa audio a 70x tiempo real en GPU, lo que permite transcribir horas de reuniones en minutos con un consumo de memoria inferior a 1 GB.
- Subtitulado automático de vídeo en inglés: la conversión int8_float16 permite desplegar el modelo en servidores con GPUs modestas o incluso en CPU para generar subtítulos por lotes.
- Pipelines de atención al cliente con voz: integrado en un sistema de ASR en tiempo real, el modelo convierte las llamadas entrantes en texto para su posterior análisis o enrutamiento.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para construir índices de texto searchable, aprovechando el bajo coste de memoria de la versión int8.
- Generación de actas y resúmenes a partir de audio: el texto transcrito se pasa a un LLM posterior para resumir o extraer acciones, con el ASR como primera etapa del pipeline.
- Evaluación y benchmarking de sistemas de voz: al estar en CTranslate2, se integra fácilmente en pipelines de evaluación reproducibles con métricas WER sobre datasets como fleurs-en.
- Despliegue en dispositivos con recursos limitados: la carpeta `int8_float16/` (403 MB) cabe en GPUs consumer de gama baja y en CPUs con soporte int16, útil para prototipos o entornos edge.

## Benchmarks y rendimiento

La model card proporciona resultados de calidad (WER en fleurs-en) y velocidad medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Ejecuta en | WER fleurs-en (%) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `float16/` | 794 MB | CUDA, CPU | 7,90 | 68,8x tiempo real (GPU) | 1.245 MB |
| `int8_float16/` | 403 MB | CUDA, CPU | 7,92 | 70,9x tiempo real (GPU) | 829 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.245 MB en float16 y 829 MB en int8_float16 (medido con carga ligera; lotes mayores incrementan el consumo).
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida en la model card); cualquier GPU CUDA con al menos 2 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, en GPUs de gama media y baja (por debajo de 2 GB de VRAM en int8).
- Opciones de despliegue: CTranslate2 (librería nativa del repo), con soporte CUDA y CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 68,8x tiempo real (float16) y 70,9x tiempo real (int8_float16) en RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-medium.en-CT2 | no disponible | no disponible | WER 7,90 % (fleurs-en), 68,8x RT | MIT | Hugging Face (CTranslate2) |
| distil-whisper/distil-medium.en | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face (transformers) |
| Whisper medium original | 769 M (aprox.) | 30 s por segmento | no disponible en esta ficha | MIT | OpenAI / Hugging Face |

La ventaja principal de esta conversión frente al modelo base es la disponibilidad de pesos CTranslate2 ya cuantizados y optimizados para inferencia, con métricas de velocidad y memoria documentadas. Frente a Whisper medium original, la versión destilada reduce la latencia a cambio de una ligera pérdida de precisión. No se dispone de datos comparativos de benchmarks adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe ni traduce otros idiomas.
- Es un modelo destilado, por lo que su precisión es inferior a la de Whisper medium original en condiciones difíciles (ruido, acentos, audio de baja calidad).
- Riesgo de alucinación en segmentos de audio silenciosos o con ruido extremo, comportamiento conocido en la familia Whisper.
- La model card no documenta sesgos específicos ni composición del dataset de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones del modelo base `distil-whisper/distil-medium.en`.
- Las mediciones de memoria y velocidad corresponden a una carga ligera; lotes grandes o audio largo incrementan el consumo de VRAM.
- No se documentan mecanismos de detección de idioma ni marcas de tiempo; el uso en producción debe validar estos aspectos según el caso.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/distil-medium.en-CT2
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
- Librería CTranslate2: no se proporciona enlace en la informacion disponible.
