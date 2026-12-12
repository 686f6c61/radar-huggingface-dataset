# Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components

## Resumen

Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components es una redistribucion de los pesos del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-03-2026, preparados por Xylolabs para su ejecucion sobre NPUs Tenstorrent Tensix. No se trata de un modelo nuevo ni de un fine-tune: es un paquete de componentes de operadores (operand weights) reempaquetados en formatos BFP8, BF16 y FP32 para que un adaptador de integracion pueda cargarlos en hardware Tensix.

El modelo base es un reconocedor de voz de Cohere Labs que, segun la estructura de componentes del repositorio, emplea una arquitectura encoder-decoder con 48 capas de encoder y 8 capas de decoder, mas un frontend y una cabeza de salida. El paquete incluye 494 operandos BFP8 (cuyos valores exactos se almacenan en BF16), 1.258 operandos BF16 nativos y 135 operandos estaticos en FP32, sumando 4,23 GB.

Su relevancia es de nicho pero concreta: permite llevar un ASR de Cohere a aceleradores Tenstorrent sin reentrenar ni recuantizar manualmente, siempre que se implemente un adaptador que respete el layout y la preparacion de cada operando, incluyendo el escalado de query plegado y la normalizacion por lotes. La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (48 capas de encoder, 8 de decoder, frontend y cabeza) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (494 operandos, valores exactos en BF16), BF16 (1.258 operandos), FP32 (135 operandos estaticos) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (componentes en `components-bfp8/`) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base; solo describe la preparacion de los pesos para Tensix. La estructura de componentes revela una arquitectura encoder-decoder con 48 capas en el encoder y 8 en el decoder, un frontend de procesamiento de audio y una cabeza de salida. Los operandos se distribuyen en tres formatos: BFP8 (con los valores exactos retenidos en BF16), BF16 nativo y FP32 para operandos estaticos.

La innovacion tecnica del paquete es el reempaquetado en bloques de coma flotante de 8 bits (BFP8) orientado a las NPUs Tensix de Tenstorrent. El cargador `load_components.py` permite transmitir componentes individuales (por ejemplo, `encoder_00`) mediante `iter_component`, lo que facilita la carga por streaming capa a capa. El autor advierte que cualquier adaptador de integracion debe preservar el layout y la preparacion de cada operando, incluidos el escalado de query plegado y la normalizacion por lotes.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en coreano e ingles.
- Procesamiento de audio mediante un frontend dedicado incluido en el paquete de componentes.
- Ejecucion en NPUs Tenstorrent Tensix mediante operandos preformateados en BFP8/BF16/FP32.
- Carga por streaming de componentes individuales del encoder y del decoder.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones en coreano e ingles: el modelo ASR puede convertir audio de reuniones multilingues en texto, y el paquete Tensix permite desplegarlo en servidores con NPUs Tenstorrent para reducir el consumo energetico frente a GPU.
- Subtitulado automatico de contenido audiovisual: integrado en un pipeline de video, el modelo genera transcripciones que se sincronizan con la pista de audio; la licencia Apache 2.0 facilita su uso en productos comerciales.
- Atencion al cliente con transcripcion de llamadas: el ASR convierte las llamadas en texto para su analisis posterior, ejecutandose sobre aceleradores Tensix en entornos de borde o centros de datos con esa infraestructura.
- Generacion de actas y notas de voz: aplicaciones de productividad que transcriben notas de voz en coreano o ingles y las convierten en texto estructurado.
- Investigacion en ASR sobre hardware alternativo: el paquete sirve como referencia para estudiar el rendimiento de un encoder-decoder de Cohere en NPUs Tensix y compararlo con despliegues en GPU.
- Pipelines de accesibilidad: transcripcion en tiempo real para subtitulado de eventos o clases, con la ventaja de poder ejecutarse en hardware Tensix de bajo consumo.
- Evaluacion de cuantizacion BFP8: investigadores pueden usar los componentes para medir la perdida de precision de BFP8 frente a BF16 en tareas de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (el paquete esta preparado especificamente para esta familia).
- VRAM estimada: no aplica directamente; el paquete ocupa 4,23 GB en disco. La memoria on-chip necesaria depende del adaptador y del particionado por componentes.
- GPUs recomendadas: no disponible; el paquete no esta pensado para GPU, aunque los tensores son safetensors cargables con PyTorch.
- Cabe en GPU consumer: no disponible; el modelo base requeriria evaluacion aparte, pero este paquete esta orientado a Tensix.
- Opciones de despliegue: cargador propio `load_components.py` (streaming por componente), PyTorch y safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Cohere-Transcribe-03-2026 (Tensix BFP8, este paquete) | no disponible | no disponible | ko, en | Apache 2.0 | Tenstorrent Tensix |
| CohereLabs/cohere-transcribe-03-2026 (base) | no disponible | no disponible | no disponible | Apache 2.0 | GPU/CPU generico |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | multilingue | MIT | GPU/CPU |
| Whisper large-v3-turbo | 809 M | 30 s de audio | multilingue | MIT | GPU/CPU |

La comparativa con Whisper es orientativa: no se dispone de datos de rendimiento del modelo Cohere en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: requiere un adaptador de integracion que respete el layout y la preparacion de cada operando (escalado de query plegado y normalizacion por lotes incluidos).
- Solo cubre coreano e ingles; no se documentan otros idiomas.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto; deben evaluarse sobre el modelo base.
- La cuantizacion BFP8 puede introducir perdida de precision frente a BF16; no se publican metricas de degradacion.
- El modelo esta orientado exclusivamente a NPUs Tenstorrent Tensix; no es portable directamente a GPU sin trabajo adicional.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar las condiciones del modelo base y del aviso `NOTICE`.
- Repositorio con 0 descargas y 1 like: ecosistema muy incipiente, sin validacion comunitaria documentada.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix-BFP8-Components
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Repositorio de codigo del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Cargador de componentes: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix/blob/main/components-bfp8/load_components.py
- Licencia: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tenstorrent-Tensix/blob/main/LICENSE
