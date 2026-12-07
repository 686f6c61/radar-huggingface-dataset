# ooookao/haas-ja-v1.0-coreml

## Resumen

Haas-ja-v1.0 Core ML es una conversion a Core ML del modelo de reconocimiento automatico del habla (ASR) Haas-ja-v1.0, desarrollado originalmente por Third Intelligence y convertido por el usuario ooookao. El modelo realiza transcripcion de audio en japones de forma totalmente local sobre Apple Silicon, sin necesidad de conexion a red ni de infraestructura de servidor. La conversion preserva los pesos originales sin reentrenamiento adicional.

La arquitectura combina un encoder FastConformer, una red de prediccion basada en Kimi Delta Attention (KDA) y una red conjunta TDT (Token-and-Duration Transducer). El bundle incluye el encoder compilado en dos variantes de precision (INT8 con computo FP16 y FP16 nativo), el predictor y la red conjunta en FP32, el tokenizer SentencePiece BPE de 3.072 tokens con byte fallback y todos los assets de preprocesado necesarios para inferencia local.

Es relevante para desarrolladores que necesitan ASR japones embebido en aplicaciones macOS nativas, con requisitos de privacidad estrictos o sin acceso a APIs en la nube. El modelo acepta fragmentos de audio de entre 0,64 y 30,72 segundos por llamada y requiere macOS 14 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer, red de prediccion KDA, red conjunta TDT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; audio de 0,64 a 30,72 segundos por llamada (1.500 o 3.072 frames mel) |
| Tipos de cuantizacion | Encoder INT8 (pesos simetricos per-channel, computo FP16) o FP16; predictor y red conjunta en FP32 |
| Idiomas soportados | Japones |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlmodelc compilado y .mlpackage editable) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint original de Third Intelligence (revision `660728d39019e5e065046154beca44ac9a66a540`), exportado desde BF16 a traves de un encoder NeMo en float32 hasta un ML Program FP16. La red de prediccion y el grafo conjunto KDA se mantienen en float32. La conversion se realizo con coremltools 9.0, PyTorch 2.9.1 y NeMo 2.7.3. No se realizo entrenamiento adicional durante la conversion: se reutilizan los pesos del checkpoint original.

La arquitectura sigue el esquema TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones (0 a 4 frames), lo que permite decodificacion no autorregresiva mas eficiente que un transducer clasico. El encoder FastConformer procesa espectrogramas mel de 128 bandas y devuelve representaciones de 1.024 dimensiones por frame. La red de prediccion KDA mantiene estados de memoria (`memory: [2, 1, 5, 64, 64]`) y convolucion (`conv: [2, 3, 1, 320, 3]`) que se inicializan a cero por utterance y solo se actualizan tras emisiones no blank. La decodificacion del ejemplo es greedy.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio mono a 16 kHz en formato float32 PCM.
- Procesamiento de fragmentos de audio de entre 0,64 y 30,72 segundos por llamada de inferencia.
- Decodificacion TDT greedy con prediccion conjunta de tokens y duraciones.
- Tokenizer SentencePiece BPE de 3.072 tokens con byte fallback, lo que permite representar caracteres fuera del vocabulario.
- Inferencia completamente local en Apple Silicon, sin dependencia de red.
- Integracion directa en aplicaciones macOS mediante Core ML.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente ASR.
- No soporta vision, audio generativo ni otras modalidades mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en japones en aplicaciones macOS nativas: el modelo procesa utterances de hasta 30,72 segundos, por lo que se segmenta el audio de la reunion en fragmentos y se transcriben localmente sin enviar datos a la nube.
- Subtitulado automatico de contenido audiovisual japones: integrado en un pipeline de edicion en Final Cut Pro o herramientas propias, el modelo genera transcripciones sincronizadas por fragmento con latencia local baja.
- Dictado por voz en aplicaciones de productividad: el bundle Core ML se embebe en una app de macOS y transcribe en tiempo real fragmentos cortos (desde 0,64 segundos), manteniendo la privacidad del usuario.
- Asistentes de voz offline para dispositivos Apple: al ejecutarse en el Neural Engine o GPU integrada, permite comandos de voz en japones sin conexion, util en entornos con conectividad limitada.
- Analisis de llamadas de atencion al cliente: transcripcion batch de grabaciones japonesas segmentadas, con los resultados almacenados localmente para cumplimiento normativo.
- Investigacion en lingüistica computacional: corpus de audio japones transcritos de forma reproducible y determinista con un modelo de pesos fijos y licencia Apache 2.0.
- Accesibilidad: conversion de voz a texto en japones para personas con discapacidad auditiva en entornos macOS, sin coste por API ni dependencia de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware: Apple Silicon obligatorio (el bundle esta compilado para Core ML y el ejemplo de Python requiere macOS con Apple Silicon).
- Sistema operativo: macOS 14 o superior.
- VRAM/unified memory: el repositorio completo ocupa 2,4 GB; la descarga recomendada INT8 (encoder INT8, predictor FP32 y assets) es sustancialmente menor. No se especifica el consumo exacto en memoria durante inferencia.
- GPU recomendadas: GPU integrada de Apple Silicon (M1, M2, M3, M4 y posteriores); el modelo puede ejecutarse en CPU o Neural Engine segun la configuracion de Core ML.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: Core ML nativo, ejemplo en Python con `infer.py`, integracion directa en apps macOS. No soporta vLLM, llama.cpp, Ollama ni TGI (no son aplicables a Core ML).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto de audio | Licencia | Despliegue |
|---|---|---|---|---|---|
| Haas-ja-v1.0 Core ML | FastConformer + KDA + TDT | Japones | 0,64–30,72 s por llamada | Apache 2.0 | Core ML (Apple Silicon) |
| Whisper large-v3 | Transformer encoder-decoder | Multilingue (incluye japones) | 30 s por ventana | MIT | PyTorch, whisper.cpp, Core ML, etc. |
| ReazonSpeech k2 | Zipformer/Conformer | Japones | Variable | Apache 2.0 | k2/icefall, ONNX |

Whisper large-v3 es la alternativa mas extendida para ASR japones, con soporte multilingue y ecosistema amplio, pero mayor tamano y menor optimizacion para Apple Silicon. ReazonSpeech k2 esta especializado en japones y comparte licencia permisiva, aunque su despliegue en macOS requiere conversion adicional. Haas-ja-v1.0 Core ML se distingue por estar ya empaquetado para Core ML con cuantizacion INT8 y un contrato de tensores documentado.

## Limitaciones y advertencias

- Solo soporta japones; no es multilingue.
- Requiere macOS 14 o superior y Apple Silicon; no es portable a Linux, Windows ni GPU NVIDIA.
- El audio debe ser mono a 16 kHz float32 PCM; grabaciones con otras frecuencias o canales requieren preprocesado.
- Cada llamada procesa como maximo 30,72 segundos (3.072 frames mel); grabaciones mas largas deben segmentarse en utterances.
- La decodificacion del ejemplo es greedy, lo que puede reducir precision frente a beam search.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se han publicado tasas de error (WER) en la informacion disponible.
- No se han publicado evaluaciones de sesgos; al ser un modelo entrenado por terceros, se desconoce la composicion del dataset original.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe conservar los avisos de LICENSE y NOTICE.
- La conversion no ha sido validada con benchmarks publicos; el rendimiento real puede diferir del checkpoint original en NeMo.
- El estado KDA y de convolucion debe reiniciarse a cero por utterance; reutilizarlos entre utterances produce resultados incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooookao/haas-ja-v1.0-coreml
- Modelo base original: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Documentacion de Core ML: https://developer.apple.com/documentation/coreml
- coremltools: https://github.com/apple/coremltools
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
