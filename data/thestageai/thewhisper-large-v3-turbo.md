# TheStageAI/thewhisper-large-v3-turbo

## Resumen

TheWhisper-large-v3-turbo es una variante optimizada y cuantizada de openai/whisper-large-v3-turbo, desarrollada por TheStage AI mediante su framework ANNA (Automated Neural Networks Accelerator). El modelo parte de la arquitectura transformer encoder-decoder de Whisper Large V3 Turbo (809 millones de parametros) y se redistribuye en cuatro variantes de compresion (XL, L, M y S) que permiten ajustar el equilibrio entre latencia, tamano y calidad, con degradaciones declaradas de menos del 1 % (L), 1,5 % (M) y 2 % (S) sobre los benchmarks correspondientes.

El objetivo es llevar ASR multilingue de alta calidad a inferencia en tiempo real y bajo consumo en plataformas muy diversas: GPUs NVIDIA (A100, H100, H200, L4, L40s, RTX 4090, RTX 5090, RTX PRO 6000), Apple Silicon mediante CoreML y Neural Engine, y Android sobre Qualcomm Snapdragon. El repositorio incluye pesos en safetensors, ONNX y CoreML, ademas de SDKs especificos para Apple y Android.

Es relevante ahora porque combina un modelo base ampliamente validado (Whisper Large V3 Turbo, licencia CC-BY-4.0) con un pipeline de compilacion y cuantizacion que reduce el coste de despliegue en produccion, incluyendo soporte de streaming con chunks configurables (10-15 s) y procesamiento por lotes. El repo ocupa 316,7 GB, lo que refleja la multiplicidad de formatos y variantes incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large V3 Turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por defecto en Whisper; chunks de streaming de 10-15 s) |
| Tipos de cuantizacion | Variantes XL (equivalente matematico), L (<1 % degradacion), M (<1,5 %), S (<2 %); pesos en safetensors, ONNX y CoreML |
| Idiomas soportados | 27 idiomas: en, ar, bg, bn, cs, da, de, el, es, et, fi, fr, hi, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, uk, vi |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX, CoreML |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Large V3 Turbo: un transformer encoder-decoder con atencion estandar y un encoder de audio que procesa espectrogramas mel de 30 segundos. Whisper Large V3 Turbo reduce el numero de capas del decoder respecto a Large V3, lo que explica su menor coste de inferencia manteniendo la calidad del encoder. TheStage AI no reentrena el modelo desde cero, sino que aplica un pipeline de compilacion y compresion por capas mediante ANNA, enrutando distintos algoritmos de cuantizacion a distintas partes de la red para generar las variantes XL, L, M y S.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset (heredados del modelo base de OpenAI). Tampoco se especifica si hubo etapas adicionales de RLHF o DPO; al tratarse de un modelo ASR, el ajuste fino se orienta a la transcripcion y no a preferencias humanas. La innovacion tecnica destacable es el propio pipeline ANNA, que permite controlar tamano, latencia y calidad con un unico parametro (`mode='S'`, `'M'`, `'L'` o `'XL'`) y produce artefactos listos para CoreML, ONNX y CUDA.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 27 idiomas.
- Transcripcion por lotes con `batch_size` configurable (ejemplo de la model card: 32).
- Streaming en tiempo real mediante `StreamingPipeline` con chunks de 10-15 s.
- Inferencia en GPU NVIDIA (CUDA 12.8+), Apple Silicon (CoreML / Neural Engine) y Android (Qualcomm Snapdragon).
- Integracion con la interfaz de HuggingFace Transformers a traves de `elastic_models.transformers.AutoModelForSpeechSeq2Seq`.
- Despliegue como contenedores Docker con endpoints REST.
- SDKs nativos: TheWhisper SpeechKit para NVIDIA y Apple, AppleSDK y AndroidSDK.
- No se documentan capacidades de vision, audio generation ni tool calling; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y videollamadas en tiempo real: el modo streaming con chunks de 10-15 s y `use_cache=True` permite generar subtitulos con baja latencia en GPUs NVIDIA o Apple Silicon.
- Subtitulado en directo para plataformas de video: la variante S ofrece la menor latencia con degradacion inferior al 2 %, adecuada cuando prima la velocidad sobre la fidelidad absoluta.
- Asistentes de voz en movil: los artefactos CoreML y Android/Qualcomm permiten ejecutar ASR on-device en iOS y Android sin enviar audio a la nube, reduciendo coste y mejorando privacidad.
- Procesamiento por lotes de archivos de audio en pipelines de datos: el `ASRPipeline` de NVIDIA con `batch_size=32` permite transcribir grandes volumenes de grabaciones en servidores con A100/H100.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en aplicaciones de escritorio y moviles, aprovechando el soporte multilingue de 27 idiomas.
- Analitica de contact center: transcripcion de llamadas en distintos idiomas para extraccion de insights, con la variante L como equilibrio entre calidad casi sin perdida y velocidad.
- Investigacion en ASR: comparacion de las cuatro variantes (XL, L, M, S) sobre el mismo modelo base para estudiar el impacto de la cuantizacion por capas en la calidad de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (WER, MMLU, etc.) en la informacion disponible. La model card solo declara degradaciones relativas maximas por variante: L < 1 %, M < 1,5 %, S < 2 %. No se especifican los conjuntos de evaluacion concretos ni los valores absolutos de WER.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 809 M de parametros, la inferencia en fp16 requiere aproximadamente 1,6 GB de pesos mas overhead de activaciones, y las variantes comprimidas reducen aun mas el consumo.
- GPUs recomendadas segun la model card: A100, H100, H200, L4, L40s, RTX 4090, RTX 5090, RTX PRO 6000.
- Consumer GPU: si, cabe en RTX 4090 y RTX 5090; tambien en Apple Silicon (CoreML / Neural Engine) y Qualcomm Snapdragon en Android.
- Software: Python 3.10-3.12, CPU Intel/AMD x86_64, CUDA 12.8+.
- Opciones de despliegue: `elastic_models` (interfaz compatible con Transformers), `thestage_speechkit` (NVIDIA y Apple), contenedores Docker con REST API, CoreML en Apple, ONNX para despliegues genericos.
- Latencia y throughput: no disponibles cifras concretas en la informacion proporcionada; la model card menciona optimizacion para tiempo real y bajo consumo sin cuantificar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| TheStageAI/thewhisper-large-v3-turbo | 808,9 M | 30 s (chunks 10-15 s en streaming) | 27 | cc-by-4.0 | safetensors, ONNX, CoreML |
| openai/whisper-large-v3-turbo | 809 M (aprox.) | 30 s | ~99 | MIT (modelo base de OpenAI) | safetensors, bin |
| openai/whisper-large-v3 | 1.550 M (aprox.) | 30 s | ~99 | MIT | safetensors, bin |
| openai/whisper-small | 244 M (aprox.) | 30 s | ~99 | MIT | safetensors, bin |

Nota: los datos de parametros e idiomas de los modelos de OpenAI son aproximados y no se han verificado en la informacion proporcionada; se incluyen como referencia de categoria. La ventaja diferencial de TheWhisper es el soporte nativo de CoreML, ONNX, CUDA y Qualcomm con variantes de compresion controlada.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- La lista de idiomas del repositorio (27) es menor que la del Whisper original de OpenAI; algunos idiomas pueden no estar cubiertos.
- Las degradaciones declaradas (hasta 2 % en la variante S) son relativas y no se especifica el benchmark ni el WER absoluto, por lo que la calidad real en produccion debe validarse con datos propios.
- Requiere token de acceso de TheStage AI (`thestage config set --access-token`) para usar el SDK `elastic_models` y el repositorio privado de paquetes, lo que introduce dependencia de un proveedor externo.
- El repo ocupa 316,7 GB, lo que implica un coste de almacenamiento considerable si se descargan todos los formatos y variantes.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos del modelo base de OpenAI (MIT) y las condiciones de uso de TheStage AI.
- Riesgo de alucinacion en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento del modelo base.
- No se documentan sesgos especificos, pero al heredar el modelo base de OpenAI pueden persistir sesgos de rendimiento entre idiomas y variedades dialectales.
- La ventana de audio es de 30 s por defecto; para audio mas largo es necesario usar chunks o el pipeline de streaming.

## Enlaces

- Hugging Face: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- GitHub TheWhisper: https://github.com/TheStageAI/TheWhisper/tree/main
- Apple SDK: https://github.com/TheStageAI/AppleSDK
- Android SDK: https://github.com/TheStageAI/AndroidSDK
