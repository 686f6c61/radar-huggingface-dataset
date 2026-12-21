# Tinghong-Ye66/Movens-Live

## Resumen

Movens-Live es un modelo de investigacion para interaccion humanoide en modo full-duplex, es decir, capaz de generar simultaneamente habla y movimiento corporal completo mientras recibe audio y video en tiempo real. Lo desarrolla el usuario Tinghong-Ye66 y se publica como un fine-tuning de Qwen/Qwen2.5-Omni-3B, orientado a robotica y generacion de movimiento.

El modelo resuelve el problema de coordinar percepcion audiovisual continua con la emision concurrente de voz, gestos y eventos de comportamiento en un humanoide. Para ello, el runtime liberado procesa cada 0,4 segundos los ultimos 0,6 segundos de audio a 16 kHz, muestrea video opcional a 5 fps y produce movimiento G1 a 50 Hz junto con habla y eventos de comportamiento.

Es relevante porque combina un backbone multimodal de 3B (Qwen2.5-Omni) con un cabezal de generacion de movimiento y un esquema de inferencia full-duplex, un area con pocos modelos abiertos. El checkpoint publicado corresponde a 3.925 pasos de fine-tuning de movimiento y actualiza el checkpoint evaluado en el paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tuning de Qwen2.5-Omni-3B (backbone multimodal audio/video/texto) con cabezal de generacion de movimiento |
| Parametros totales | 1.128.931.010 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el loader lee los parametros directamente) |
| Idiomas soportados | No disponibles |
| Licencia | Qwen Research License (etiqueta `other`, `qwen-research`); codigo bajo Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Omni-3B |
| Libreria de inferencia | movens-live |
| Tamano del repositorio | 4,5 GB |
| Frecuencia de inferencia | Bucle cada 0,4 s; audio de entrada 16 kHz (ventana 0,6 s); video opcional a 5 fps; movimiento G1 a 50 Hz |

## Arquitectura y entrenamiento

Movens-Live parte de Qwen2.5-Omni-3B, un modelo multimodal que procesa audio, video y texto, y le anade un modulo de generacion de movimiento corporal para el robot humanoide G1. El modelo no es un MoE ni un SSM: es un transformer multimodal con un cabezal adicional de movimiento. El checkpoint publicado incluye la configuracion del modelo y las estadisticas de normalizacion necesarias para el runtime.

El entrenamiento consistio en 3.925 pasos de fine-tuning de movimiento sobre el backbone, segun el manifiesto `checkpoint.json`. El modelo se libera junto con el dataset Movens-Duplex y el benchmark Movens-Duplex-Bench, ademas de una guia de evaluacion. La innovacion tecnica principal es el esquema full-duplex: cada 0,4 segundos el runtime lee los ultimos 0,6 segundos de audio, muestrea video opcional a 5 fps y emite simultaneamente movimiento a 50 Hz, habla y eventos de comportamiento. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de movimiento corporal completo para el humanoide G1 a 50 Hz.
- Generacion de habla concurrente con el movimiento (full-duplex).
- Procesamiento de audio en streaming: ventana de 0,6 s a 16 kHz leida cada 0,4 s.
- Procesamiento de video opcional a 5 fps como entrada multimodal.
- Emision de eventos de comportamiento junto con habla y movimiento.
- Interaccion multimodal audio-video-texto heredada del backbone Qwen2.5-Omni-3B.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la informacion publicada.

## Casos de uso

- Recepcion y atencion en robot humanoide: el modelo puede mantener una conversacion por voz mientras genera gestos y movimiento corporal coordinados, gracias al bucle full-duplex de 0,4 s que permite responder sin cortar la escucha.
- Demostraciones de interaccion social en ferias o museos: el robot recibe audio y video del entorno y produce habla y movimiento reactivo, adecuado para entornos controlados de baja latencia.
- Investigacion en generacion de movimiento condicionada por voz: el modelo sirve como linea base reproducible con el dataset Movens-Duplex y el benchmark Movens-Duplex-Bench para comparar metodos de motion generation.
- Teleoperacion asistida o avatares roboticos: el pipeline de inferencia offline descrito en el repositorio permite renderizar y evaluar secuencias de movimiento G1 a partir de audio grabado.
- Prototipado de agentes encarnados: al partir de Qwen2.5-Omni-3B, se pueden reutilizar sus capacidades multimodales para tareas de percepcion audio-visual combinadas con movimiento.
- Evaluacion de sistemas full-duplex: el benchmark asociado permite medir latencia, concurrencia de habla y movimiento y calidad de los eventos de comportamiento en condiciones reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el paper reporta resultados para un checkpoint anterior y que el checkpoint publicado es el evaluado tras los experimentos originales, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1.128.931.010 parametros, en precision completa (fp32) rondaria los 4,5 GB de pesos; en bf16/fp16 unos 2,3 GB; en cuantizacion de 8 bits unos 1,1 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponible. El modelo base Qwen2.5-Omni-3B es de tamano medio y cabe en GPU consumer de gama alta, pero el pipeline de movimiento y el procesamiento de audio/video en streaming anaden carga no cuantificada.
- Cabe en GPU consumer: probablemente si en tarjetas con 8-12 GB o mas, aunque no hay confirmacion oficial.
- Opciones de despliegue: la unica via documentada es el runtime de Movens-Live (repositorio en GitHub) junto con Qwen2.5-Omni-3B, descargando ambos con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el bucle de inferencia se ejecuta cada 0,4 s con ventana de audio de 0,6 s, video a 5 fps y movimiento a 50 Hz; no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Movens-Live | 1.128.931.010 | No disponible | Audio, video, texto, movimiento G1 | Qwen Research License | Hugging Face + repo GitHub |
| Qwen2.5-Omni-3B (base) | ~3B (segun nombre) | No disponible | Audio, video, texto | Qwen Research License | Hugging Face |
| Alternativas de generacion de movimiento humanoide | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: restringe el uso comercial; el codigo del runtime es Apache-2.0 pero los pesos derivados heredan la licencia de investigacion de Qwen.
- Modelo de investigacion con 31 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion externa.
- No se documentan idiomas soportados; el comportamiento multilingue depende del backbone Qwen2.5-Omni-3B y no esta verificado para este fine-tuning.
- No hay resultados de benchmarks publicados para el checkpoint liberado, por lo que el rendimiento real no es verificable a partir de la informacion disponible.
- El modelo esta acoplado al robot G1 y a un runtime especifico (libreria movens-live); no es un modelo de proposito general desplegable con stacks estandar.
- Riesgo de alucinacion y sesgos: no disponible, aunque al tratarse de un modelo generativo de habla y movimiento en tiempo real conviene validar las salidas antes de uso fisico.
- El checkpoint corresponde a 3.925 pasos de fine-tuning de movimiento; el paper reporta resultados de un checkpoint anterior, lo que dificulta comparar cifras publicadas con el modelo liberado.
- No se documentan cuantizaciones oficiales ni requisitos de hardware, lo que complica planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tinghong-Ye66/Movens-Live
- Repositorio de codigo e inferencia: https://github.com/yediong/Movens-Live
- Dataset Movens-Duplex: https://huggingface.co/datasets/Tinghong-Ye66/Movens-Duplex
- Benchmark Movens-Duplex-Bench: https://huggingface.co/datasets/Tinghong-Ye66/Movens-Duplex-Bench
- Guia de evaluacion: https://huggingface.co/datasets/Tinghong-Ye66/Movens-Duplex-Bench/blob/main/EVALUATION.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
