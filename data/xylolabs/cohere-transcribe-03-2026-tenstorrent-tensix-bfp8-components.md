# Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components

## Resumen

Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components es una redistribucion comunitaria del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-03-2026, preparada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent. El repositorio no contiene un modelo ejecutable de extremo a extremo, sino los pesos por operador (componentes) del reconocedor, empaquetados en un formato especifico para el runtime de Xylolabs.

El modelo base resuelve transcripcion de voz a texto en coreano e ingles. Esta variante aplica cuantizacion BFP8 a 494 operandos (con los valores BFP8 almacenados en BF16), mantiene 1.258 operandos en BF16 nativo y 135 operandos estaticos en FP32, lo que reduce el peso total del repositorio a 4,2 GB. La arquitectura del reconocedor consta de un frontend, 48 capas de encoder, 8 capas de decoder y una cabeza de salida.

Su relevancia radica en que permite evaluar y desplegar un ASR de Cohere Labs sobre hardware de Tenstorrent (Blackhole y Wormhole) sin depender de GPUs, mediante el cargador y el runner publicados por el autor. Es un proyecto independiente, sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento automatico del habla (frontend, 48 capas de encoder, 8 capas de decoder y cabeza de salida) |
| Parametros totales | No disponible (el repo ocupa 4,2 GB en componentes cuantizados) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (494 operandos, valores exactos en BF16), BF16 nativo (1.258 operandos), FP32 estatico (135 operandos) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (componentes por operador) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automatico del habla con estructura encoder-decoder: un frontend de procesamiento de audio, un encoder profundo de 48 capas, un decoder de 8 capas y una cabeza de prediccion. Esta redistribucion no altera la arquitectura, pero descompone los pesos en operandos individuales para que un adaptador de integracion pueda reproducir exactamente el layout y la preparacion de cada operando, incluidos el escalado de query plegado y la normalizacion por lotes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo original dentro del repositorio analizado. El autor indica que la preparacion se realizo con el cargador y el pipeline de Xylolabs (repositorio tensix-bfp-gptq y tensix-runner), y que el archivo NOTICE identifica la instantanea de origen y los detalles de la preparacion.

## Capacidades

- Transcripcion de audio a texto en coreano e ingles.
- Inferencia sobre NPU Tenstorrent Tensix (Blackhole y Wormhole) mediante componentes por operador.
- Carga de componentes individuales (por ejemplo, `encoder_00`) con PyTorch y safetensors para inspeccion o integracion.
- Flujo de trabajo asistido por agentes: el autor proporciona un prompt de arranque para que un agente de codigo descargue los pesos y ejecute la carga.
- No se documentan capacidades de traduccion, diarizacion, timestamps, tool calling ni modo thinking.
- No se documenta soporte multilingue mas alla de coreano e ingles.

## Casos de uso

- Transcripcion de reuniones en ingles y coreano sobre servidores con NPU Tenstorrent: el modelo se integra mediante el runner de Xylolabs y evita el uso de GPU en el servidor de inferencia.
- Procesamiento por lotes de llamadas o grabaciones en centros de datos con aceleradores Tensix: se descargan los componentes BFP8 y se ejecutan con el pipeline Tensorrent, reduciendo el consumo de memoria frente a BF16.
- Evaluacion comparativa de hardware: permite medir el rendimiento real de un ASR encoder-decoder de 48+8 capas sobre Blackhole o Wormhole frente a despliegues en GPU.
- Integracion en pipelines de subtitulado en coreano e ingles: el modelo transcribe audio y el resultado se envia a un sistema de postprocesado de texto.
- Investigacion en cuantizacion BFP8: el repositorio separa operandos BFP8, BF16 y FP32 estaticos, lo que facilita estudiar el impacto de cada precision en la calidad de transcripcion.
- Desarrollo de adaptadores personalizados: el cargador de componentes (`load_components.py`) expone cada tensor con su forma y dtype, util para construir integraciones propias que preserven el layout exigido.
- Prototipado en entornos sin GPU: al ejecutarse sobre NPU Tensix, el modelo sirve para prototipos de ASR en laboratorios con ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio de componentes ocupa 4,23 GB; la memoria necesaria en la NPU depende del runtime y no se documenta.
- GPU recomendadas: no aplica directamente, ya que los pesos estan preparados para NPU Tenstorrent Tensix (Blackhole y Wormhole). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: runtime de Xylolabs (XylolabsInc/tensix-runner) y carga manual de componentes con PyTorch y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components | No disponible (repo 4,2 GB) | No disponible | ko, en | Apache 2.0 | NPU Tensix (Blackhole, Wormhole) |
| CohereLabs/cohere-transcribe-03-2026 | No disponible | No disponible | No disponible | Apache 2.0 | GPU/generico |
| Whisper (familia) | No disponible en esta ficha | No disponible | Multilingue | MIT (segun version) | GPU/CPU |

La comparativa con modelos de la misma categoria (ASR) queda limitada porque no se dispone de especificaciones numericas del modelo base ni de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un adaptador de integracion que respete el layout y la preparacion de cada operando (incluido el escalado de query plegado y la normalizacion por lotes).
- Solo cubre coreano e ingles; no hay soporte documentado para otros idiomas.
- No se han publicado benchmarks, por lo que no se puede verificar la calidad de transcripcion tras la cuantizacion BFP8 frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documenta el tamano del modelo base ni la longitud de contexto, lo que dificulta estimar requisitos de memoria y latencia en produccion.
- El repo tiene pocas descargas (53) y un solo like, lo que indica una validacion comunitaria limitada.
- Riesgo de alucinacion en transcripcion: no se documenta ningun mecanismo de confianza o deteccion de errores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/cohere-transcribe-03-2026-tenstorrent-tensix/
- Runner de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP8/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
