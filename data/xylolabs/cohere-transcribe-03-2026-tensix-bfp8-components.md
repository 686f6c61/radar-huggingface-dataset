# Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components

## Resumen

Cohere-Transcribe-03-2026-Tensix-BFP8-Components es una redistribucion de los pesos del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-03-2026, preparada por Xylolabs para su ejecucion en NPUs Tenstorrent Tensix. No se trata de un modelo nuevo ni de un fine-tuning funcional, sino de un paquete de componentes de operadores (frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de salida) reempaquetados en formatos BFP8, BF16 y FP32 para su carga en hardware Tensix.

El modelo base es un sistema de transcripcion de voz desarrollado por Cohere Labs, con soporte declarado para coreano e ingles. La contribucion de Xylolabs consiste en la conversion de los pesos a un formato de bloque de coma flotante (BFP8) que aprovecha las unidades de computo de las NPUs de Tenstorrent, junto con un cargador en Python que permite transmitir componentes individuales del encoder sin cargar el modelo completo en memoria.

La relevancia de esta publicacion es acotada: interesa a quien vaya a desplegar el modelo de Cohere en aceleradores Tenstorrent, no a quien busque un checkpoint listo para usar con PyTorch convencional o llama.cpp. El repositorio ocupa 4,2 GB y no incluye pesos en safetensors estandar listos para inferencia directa; requiere un adaptador de integracion que respete la disposicion y preparacion de cada operando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento automatico del habla (48 capas de encoder, 8 capas de decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (494 operandos, valores exactos almacenados en BF16), BF16 nativo (1.258 operandos), FP32 estatico (135 operandos) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con operandos BFP8/BF16/FP32 empaquetados por componente |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base CohereLabs/cohere-transcribe-03-2026, un sistema encoder-decoder para transcripcion de voz. El repositorio de Xylolabs desglosa el modelo en componentes cargables de forma independiente: un frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de salida. Cada componente se almacena como un conjunto de operandos con su formato numerico especifico.

La innovacion tecnica de esta redistribucion es el uso de BFP8 (bloque de coma flotante de 8 bits) con valores exactos retenidos en BF16, lo que permite mapear los pesos a las unidades de matriz de las NPUs Tensix. El cargador `load_components.py` implementa una carga en streaming por componente, de modo que se puede procesar una sola capa del encoder sin materializar el modelo entero. La model card advierte que cualquier adaptador de integracion debe preservar la disposicion de cada operando y su preparacion, incluido el escalado de query plegado y la normalizacion por lotes. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Transcripcion automatica del habla (ASR) en coreano e ingles.
- Procesamiento por componentes: permite cargar y ejecutar capas individuales del encoder en streaming.
- Operandos preacondicionados para NPUs Tenstorrent Tensix con formatos BFP8, BF16 y FP32.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; el pipeline declarado es exclusivamente `automatic-speech-recognition`.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Despliegue de transcripcion en hardware Tenstorrent: el paquete permite ejecutar el modelo de Cohere en NPUs Tensix sin conversion manual de pesos, usando el cargador de componentes incluido.
- Transcripcion de audio en coreano e ingles en entornos con aceleradores Tenstorrent: adecuado para pipelines de subtitulado o actas de reunion donde el hardware disponible sea una NPU en lugar de GPU.
- Investigacion sobre cuantizacion BFP8: los operandos permiten estudiar el impacto del formato de bloque de 8 bits en la calidad de transcripcion frente al modelo original en BF16.
- Carga selectiva de capas para experimentacion: el streaming por componente facilita analizar el comportamiento de capas concretas del encoder sin cargar los 4,2 GB completos.
- Integracion en sistemas embebidos o de borde con aceleradores Tensix: el formato compacto y la carga por componentes reducen el pico de memoria durante la inicializacion.
- Base para adaptadores de inferencia personalizados: sirve como referencia para quien necesite mapear los operandos del modelo de Cohere a un runtime propio sobre Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Tenstorrent Tensix: hardware objetivo declarado del paquete.
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,2 GB en disco, pero el consumo en memoria depende del adaptador de integracion.
- GPU recomendadas: no aplica de forma nativa; el paquete esta preparado para Tensix, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: cargador propio `load_components.py` con PyTorch y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components | no disponible | no disponible | ko, en | Apache 2.0 | safetensors BFP8/BF16/FP32 para Tensix |
| CohereLabs/cohere-transcribe-03-2026 (modelo base) | no disponible | no disponible | ko, en | Apache 2.0 | pesos originales, uso general |
| Whisper large-v3 (referencia de categoria) | 1.550 M | 30 s de audio | multilingue | MIT | safetensors, GGUF, amplio soporte |

La comparativa con Whisper se incluye solo como referencia de categoria ASR; no se dispone de datos de rendimiento del modelo de Cohere que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autónomo: son componentes de operadores que requieren un adaptador de integracion para funcionar; no se puede cargar directamente con `from_pretrained` convencional.
- Solo soporta coreano e ingles segun la model card; no se declaran otros idiomas.
- El adaptador debe preservar la disposicion exacta de cada operando, incluido el escalado de query plegado y la normalizacion por lotes; un mapeo incorrecto degrada o invalida la inferencia.
- Riesgo de alucinacion en transcripcion: no se documentan tasas de error ni evaluaciones de robustez frente a audio ruidoso.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe citar el release original de Cohere Transcribe y respetar el NOTICE del repositorio.
- El paquete esta atado al hardware Tensix; no es portable a GPU o CPU sin reconversion de pesos.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio de codigo del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia del modelo: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix/blob/main/LICENSE
- Cargador de componentes: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix/blob/main/components-bfp8/load_components.py
