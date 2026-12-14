# TheStageAI/thewhisper-large-v3-turbo

## Resumen

TheWhisper-Large-V3-Turbo es una variante optimizada y cuantizada de Whisper Large V3 Turbo de OpenAI, distribuida por TheStage AI dentro de su familia de modelos "Elastic". El modelo base es un transformer encoder-decoder para reconocimiento automatico del habla (ASR) con aproximadamente 809 millones de parametros, disenado originalmente por OpenAI para transcripcion multilingue. TheStage AI aplica su compilador DNN y tecnicas de compresion selectiva por capas para producir una serie de variantes (XL, L, M, S) que intercambian calidad por latencia y tamano, manteniendo la interfaz de Hugging Face Transformers.

La propuesta de valor es el despliegue en tiempo real y con bajo consumo en multiples plataformas: GPUs NVIDIA (CUDA), Apple Silicon (CoreML y Neural Engine) y Android con Qualcomm Snapdragon. El repositorio incluye pesos en safetensors, ONNX y CoreML, lo que permite inferencia on-device en iOS, macOS y Android, ademas de servidores Linux con CUDA 12.8 o superior. Es relevante ahora porque cubre el hueco entre un modelo ASR de alta calidad y los requisitos practicos de latencia y consumo en dispositivos de borde.

El modelo conserva el soporte multilingue de Whisper Large V3 Turbo (alrededor de 99 idiomas en el modelo original; la model card lista 27 idiomas explicitamente) y una ventana de audio de 30 segundos por segmento, con gestion de audio largo mediante un pipeline VAD (deteccion de actividad de voz con Silero) que trocea y empaqueta la senal en ventanas de 30 segundos decodificadas por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), compilado y optimizado por TheStage AI ANNA |
| Parametros totales | 808.878.080 (aprox. 809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana; audio largo via pipeline VAD con segmentacion |
| Tipos de cuantizacion | Variantes Elastic XL, L, M y S (compresion selectiva por capas); pesos en safetensors, ONNX y CoreML |
| Idiomas soportados | 27 listados en la model card: en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX, CoreML |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con atencion estandar (no lineal ni SSM) especializado en ASR. Whisper Large V3 Turbo reduce el numero de capas del decoder respecto a Large V3 para bajar latencia manteniendo calidad. TheStage AI no reentrena desde cero: aplica su acelerador ANNA (Automated Neural Networks Accelerator), que enruta distintos algoritmos de compresion a distintas capas para generar las variantes Elastic. La variante XL es matematicamente equivalente a la red original pero compilada; L mantiene una degradacion menor del 1 % en los benchmarks correspondientes; M admite hasta un 1,5 % de degradacion y S hasta un 2 %, a cambio de menor latencia.

No se detalla en la informacion disponible el volumen de tokens de audio ni la composicion exacta del dataset de ajuste fino, ni si hubo RLHF o DPO (no aplica de forma habitual en ASR). La innovacion tecnica destacable es la compilacion multiplataforma (CUDA, CoreML, ONNX) con control granular de tamano, latencia y calidad mediante un "slider", ademas del pipeline TheStageASRPipelineVAD que integra Silero VAD, empaquetado en ventanas de 30 segundos, decodificacion por lotes y calculo de features log-Mel en GPU.

## Capacidades

- Transcripcion de voz a texto (ASR) en 27 idiomas listados, con deteccion de idioma mediante el parametro `language`.
- Tarea de traduccion al ingles (`task="translate"`) y transcripcion (`task="transcribe"`), herencia de Whisper.
- Procesamiento de audio de cualquier duracion mediante el pipeline VAD con segmentacion en ventanas de 30 segundos y decodificacion por lotes.
- Inferencia en tiempo real y baja latencia en GPU NVIDIA, Apple Silicon (CoreML/Neural Engine) y Qualcomm Snapdragon (Android).
- Despliegue on-device en iOS, macOS y Android.
- Ejecucion con Hugging Face Transformers estandar usando el checkpoint ajustado, sin necesidad de motores propietarios ni token (segun la model card).
- Servido como contenedor Docker con endpoints REST API.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripcion en tiempo real de reuniones y videollamadas: el modelo procesa ventanas de 30 segundos con baja latencia y el pipeline VAD segmenta por pausas, permitiendo subtitulado en vivo en multiples idiomas.
- Subtitulado automatico en apps moviles: los pesos CoreML y ONNX permiten ejecutar en iPhone, iPad y Android con Snapdragon sin enviar audio a la nube, reduciendo coste y mejorando privacidad.
- Asistentes de voz on-device: integracion en apps de iOS y Android para dictado y comandos por voz con consumo energetico bajo, gracias a las variantes S y M.
- Actas y notas de reunion en servidores Linux: despliegue con Docker y REST API sobre GPUs L4 o L40S para procesar lotes de grabaciones con el pipeline VAD.
- Accesibilidad: generacion de subtitulos para contenido audiovisual en 27 idiomas, con traduccion al ingles para audiencias internacionales.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes en GPUs A100/H100 con batch size de hasta 256 en H200 para procesar volumenes altos.
- Investigacion en ASR multilingue: uso del checkpoint ajustado con Transformers para experimentos y evaluacion en idiomas de bajos recursos dentro de la lista soportada.

## Benchmarks y rendimiento

La model card menciona degradaciones maximas por variante (L: menos del 1 %; M: menos del 1,5 %; S: menos del 2 %) sobre "los benchmarks correspondientes", pero no se proporcionan tablas con resultados numericos concretos (WER por dataset, MMLU, etc.) en la informacion disponible.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 809 M de parametros, en fp16 el modelo ronda 1,6 GB de pesos, por lo que cabe holgadamente en GPUs consumer.
- GPUs soportadas segun la model card: A100 (80 GB), H100, H200, L4, L40S, RTX 4090, RTX 5090, RTX PRO 6000 (esta ultima requiere `thestage-elastic-models` posterior a 0.2.4.post0).
- Batch size maximo: H200 hasta 256; A100, H100 y RTX PRO 6000 hasta 128; L4, L40S, RTX 4090 y RTX 5090 hasta 64.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090 con batch de hasta 64; tambien en Apple Silicon via CoreML y en dispositivos Android con Qualcomm Snapdragon.
- Sistema: Linux con glibc 2.34 o superior, Python 3.10-3.12, CPU x86_64 Intel/AMD, CUDA 12.8+.
- Opciones de despliegue: ElasticModels Python SDK (interfaz compatible con Transformers), contenedor Docker con REST API, Hugging Face Transformers con el checkpoint ajustado, CoreML en Apple y ONNX en Android.
- Latencia y throughput: no se proporcionan cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| TheWhisper-Large-V3-Turbo (este) | ~809 M | 30 s por ventana + VAD | 27 listados | cc-by-4.0 | safetensors, ONNX, CoreML |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por ventana | ~99 | MIT (modelo original) | safetensors, etc. |
| openai/whisper-large-v3 | ~1550 M | 30 s por ventana | ~99 | MIT | safetensors, etc. |
| distil-whisper (variantes) | variable (menor) | 30 s por ventana | limitado (principalmente en) | MIT | safetensors, etc. |

La ventaja frente a Whisper Large V3 Turbo original es el despliegue multiplataforma optimizado (CoreML, ONNX, CUDA) y las variantes de latencia controlada; la desventaja es una lista de idiomas mas reducida en la model card y una licencia cc-by-4.0 en lugar de MIT. Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La model card lista 27 idiomas, frente a los aproximadamente 99 del Whisper original; el rendimiento en idiomas no listados no esta garantizado.
- Ventana de 30 segundos por segmento: audio mas largo requiere el pipeline VAD, que puede introducir errores en cortes o en solapamiento de habla.
- Riesgo de alucinacion en ASR: Whisper puede generar texto plausible en silencios o audio ruidoso; conviene validar en produccion.
- Sesgos heredados del modelo base y de los datos de entrenamiento originales de OpenAI, no documentados en detalle aqui.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones de los motores ElasticModels y del token de acceso de TheStage AI, que no son de codigo abierto.
- El uso de ElasticModels requiere token de acceso y el paquete `thestage-elastic-models` desde un indice privado; la version 0.2.4.post0 tiene un problema conocido con RTX PRO 6000.
- El repositorio ocupa 316,7 GB por incluir multiples formatos y variantes; la descarga selectiva es recomendable.
- No se documentan cifras de WER ni latencia por plataforma, lo que dificulta una evaluacion previa rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio GitHub TheWhisper: https://github.com/TheStageAI/TheWhisper/tree/main
- Apple SDK: https://github.com/TheStageAI/AppleSDK
- Android SDK: https://github.com/TheStageAI/AndroidSDK
