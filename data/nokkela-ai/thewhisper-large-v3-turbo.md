# nokkela-ai/thewhisper-large-v3-turbo

## Resumen

nokkela-ai/thewhisper-large-v3-turbo es un fork independiente de TheStageAI/thewhisper-large-v3-turbo, a su vez derivado de openai/whisper-large-v3-turbo. Se trata de un modelo de reconocimiento automatico del habla (ASR) multilingue de tipo encoder-decoder (arquitectura Whisper) con 808,88 millones de parametros, optimizado para inferencia de baja latencia y bajo consumo energetico en tiempo real sobre NVIDIA GPUs, Apple Silicon (Core ML / Neural Engine) y Android (Qualcomm Snapdragon).

El modelo se distribuye en formatos Core ML, ONNX y safetensors, con una licencia CC-BY-4.0 que permite uso comercial con atribucion. Cubre 39 idiomas, incluyendo espanol, y esta orientado a transcripcion en streaming y despliegue on-device, areas donde las implementaciones estandar de Whisper resultan demasiado lentas o pesadas.

Su relevancia actual radica en la combinacion de un modelo base ampliamente validado (Whisper Large V3 Turbo) con una cadena de optimizacion por niveles de compresion ("Elastic Models" de TheStage AI ANNA) que permite ajustar tamano, latencia y calidad segun la plataforma de destino, algo poco habitual en el ecosistema ASR open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper Large V3 Turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por inferencia (limitacion heredada de Whisper) |
| Tipos de cuantizacion | Variantes Elastic Models XL/L/M/S (compresion selectiva por capas); pesos en fp16, Core ML y ONNX |
| Idiomas soportados | 39 (en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, Core ML, ONNX |
| Modelo base | openai/whisper-large-v3-turbo |
| Relacion con el modelo base | quantized |
| Tamano del repositorio | 88,4 GB (incluye multiples variantes y formatos) |
| Libreria | coreml |
| Pipeline | automatic-speech-recognition |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper Large V3 Turbo: un encoder que procesa espectrogramas Mel de audio y un decoder autoregresivo que genera tokens de transcripcion. El Whisper Large V3 Turbo reduce el numero de capas del decoder respecto a Large V3, manteniendo la ventana de 30 segundos por segmento de audio. Los 808,88 millones de parametros provienen de los metadatos del Hub para los pesos completos.

Sobre el modelo original de OpenAI, TheStage AI aplica una cadena de optimizacion denominada ANNA (Automated Neural Networks Accelerator), que genera varias variantes "Elastic": XL (equivalente matematico optimizado por compilador DNN), L (degradacion inferior al 1 % en benchmarks), M (inferior al 1,5 %) y S (inferior al 2 %, la mas rapida). La eleccion de algoritmos de compresion se hace capa a capa. No hay informacion disponible sobre datos de entrenamiento adicionales, volumen de tokens, composicion del dataset ni uso de RLHF/DPO en este fork.

## Capacidades

- Transcripcion automatica de voz multilingue en 39 idiomas, con deteccion o especificacion explicita del idioma (`language="..."`).
- Tareas de transcribe y translate (heredadas de Whisper; el modelo card muestra el parametro `task`).
- Inferencia en streaming y en tiempo real, con requisitos de baja latencia y bajo consumo.
- Ejecucion on-device en Apple Silicon via Core ML / Neural Engine, en Android via Qualcomm Snapdragon y en GPU NVIDIA via CUDA.
- Ajuste de compromiso precision/latencia mediante las variantes Elastic XL/L/M/S.
- API compatible con Hugging Face Transformers (`AutoModelForSpeechSeq2Seq`), con plazo de procesado de audio de 30 segundos por llamada.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- **Transcripcion en tiempo real en aplicaciones moviles**: en iOS o Android el modelo se despliega con Core ML o Qualcomm Snapdragon y procesa audio de microfono en streaming con baja latencia, adecuado para dictado o subtitulado en directo.
- **Subtitulado de video en produccion**: usando vLLM o la API Python de Elastic Models en GPU NVIDIA (L4, RTX 4090 o A100) y la tarea `translate`, se pueden generar subtitulos en ingles a partir de audio en cualquiera de los 39 idiomas soportados.
- **Atencion al cliente con transcripcion de llamadas**: en servidores con batch size de 64 a 256 segun GPU (L4 a H200), se pueden transcribir lotes grandes de llamadas para analisis de calidad, cumplimiento o alimentacion de sistemas QA.
- **Procesado de reuniones con segmentacion**: para audios de mas de 30 segundos, el pipeline divide el audio en ventanas de 30 s (la ventana del modelo) y concatena transcripciones; el modelo L o M puede mantener buena precision con latencia reducida.
- **Busqueda y indexacion de contenido audiovisual**: transcripcion masiva de podcasts o archivos de video en varios idiomas para construir indices de busqueda textual; el soporte de 39 idiomas permite un unico pipeline multilingue.
- **Instalacion en dispositivos de bajo consumo sin nube**: la variante S, con menos del 2 % de degradacion, permite inferencia local en moviles o portatiles Apple Silicon sin envio de datos a la nube, util para entornos con requisitos de privacidad.
- **Integracion en pipelines CI/CD de evaluacion ASR**: la API compatible con Transformers y las variantes de cuantizacion permiten usar el modelo como referencia de regresion para sistemas de voz propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

TheStage AI declara degradaciones relativas a sus propios benchmarks de referencia por variante: menos del 1 % para L, menos del 1,5 % para M y menos del 2 % para S, pero no se incluyen los valores absolutos (WER u otras metricas) ni las comparativas concretas.

## Requisitos de hardware

- **GPU soportadas (Elastic Models)**: A100 (80 GB), H100, H200, L4, L40S, RTX 4090, RTX 5090 y RTX PRO 6000.
- **Tamano de batch maximo**: H200 256; A100, H100 y RTX PRO 6000 128; L4, L40S, RTX 4090 y RTX 5090 64.
- **CPU y sistema**: x86_64 Intel/AMD, Linux con glibc 2.34 o superior, Python 3.10-3.12, CUDA 12.8+.
- **VRAM estimada**: no disponible explicitamente; el modelo base de 808 M de parametros en fp16 ocupa aproximadamente 1,6 GB de pesos, aunque las variantes y formatos (Core ML, ONNX) pueden cambiar el requisito real.
- **Consumer GPU**: el modelo cabe en RTX 4090 y RTX 5090 segun lo listado por el autor; el despliegue en RTX PRO 6000 requiere una version de `thestage-elastic-models` posterior a 0.2.4.post0.
- **Opciones de despliegue**: SDK Python `thestage-elastic-models`, contenedores Docker con API REST, Core ML (Apple SDK) y ONNX (Android SDK con Qualcomm Snapdragon). Se puede usar tambien con Hugging Face Transformers en el checkpoint original con `torch_dtype=torch.float16`.
- **Acceso**: las variantes Elastic Models requieren un token de acceso de TheStage AI (`thestage config set --access-token ...` o la variable `THESTAGE_AUTH_TOKEN`).
- **Latencia y throughput**: no se detallan cifras numericas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| nokkela-ai/thewhisper-large-v3-turbo (este) | 808,88 M | 30 s de audio | 39 | CC-BY-4.0 | safetensors, Core ML, ONNX | Variantes Elastic XL/L/M/S; orientado a on-device y streaming |
| openai/whisper-large-v3-turbo | ~809 M | 30 s de audio | ~99 en la version original | MIT | safetensors | Modelo base original; no optimizado para tiempo real |
| TheStageAI/thewhisper-large-v3-turbo | ~809 M | 30 s de audio | 39 | CC-BY-4.0 | safetensors, Core ML, ONNX | Modelo original del que deriva este fork; acceso con token |
| openai/whisper-large-v3 | ~1.550 M | 30 s de audio | ~99 | MIT | safetensors | Mas grande y lento que Turbo; mayor calidad en algunos idiomas |

La comparativa de rendimiento numerico entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Ventana de 30 segundos**: heredada de Whisper; audios mas largos requieren segmentacion manual (el modelo card menciona la seccion "Long audio").
- **Riesgo de alucinacion**: Whisper es propenso a generar texto inventado en silencios, ruido o audios ambiguos; en produccion conviene aplicar deteccion de voz (VAD) y validacion posterior.
- **Degradacion por compresion**: las variantes M y S reducen calidad hasta un 1,5 % y un 2 % respectivamente; conviene validar WER en el dominio concreto.
- **Licencia CC-BY-4.0**: permite uso comercial pero exige atribucion; revisar los terminos del modelo base original (MIT en OpenAI) en caso de redistribucion.
- **Dependencia de token y stack propietario**: las variantes Elastic Models requieren token de TheStage AI y la instalacion de `thestage-elastic-models`; no todo el repositorio funciona sin ese acceso.
- **Cobertura de idiomas reducida respecto al original**: 39 idiomas frente a los ~99 de Whisper Large V3 original.
- **Compatibilidad GPU especifica**: RTX PRO 6000 puede fallar con `LicensingError` en versiones anteriores de la libreria; verificar con `elastic_models.print_available_models()`.
- **Repositorio muy grande (88,4 GB)**: la descarga incluye multiples variantes y formatos, lo que puede ser costoso en almacenamiento y ancho de banda.
- **Sin benchmarks publicados**: no hay resultados numericos en la ficha para comparar directamente con otras alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/thewhisper-large-v3-turbo
- Modelo base en Hugging Face: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio GitHub TheWhisper: https://github.com/TheStageAI/TheWhisper/tree/main
- Apple SDK: https://github.com/TheStageAI/AppleSDK
- Android SDK: https://github.com/TheStageAI/AndroidSDK
