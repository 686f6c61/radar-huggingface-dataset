# thadoos/whisper-small-ugandan-english-nonstandard-ONNX

## Resumen

`thadoos/whisper-small-ugandan-english-nonstandard-ONNX` es una conversión no oficial a formato ONNX del modelo `cdli/whisper-small_finetuned_ugandan_english_nonstandard_speech_v1.0`, desarrollado por el Centre for Digital Language Inclusion (CDLI) de la University College London. Se trata de un Whisper small ajustado para reconocimiento automático del habla (ASR) sobre inglés ugandés con habla no estándar, es decir, variantes dialectales y producciones atípicas que los modelos Whisper genéricos suelen transcribir con mayor tasa de error.

La conversión está pensada para ejecutarse en navegador o en Node.js mediante Transformers.js, lo que permite desplegar ASR sin servidor GPU y con modelos de pocos cientos de megabytes. El repositorio ocupa 0,8 GB e incluye variantes en fp32 y cuantizadas a 8 y 4 bits del encoder y del decoder, de modo que el desarrollador puede intercambiar precisión por tamaño y latencia.

Su relevancia radica en dos factores: cubre una variedad lingüística poco representada en los corpus de entrenamiento habituales de Whisper y lo hace en un formato directamente consumible por aplicaciones web, algo poco frecuente en modelos de ASR ajustados a acentos o habla no estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | no disponible en la informacion proporcionada; el modelo base es Whisper small (etiqueta `whisper-small`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32, 8-bit y 4-bit (ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `encoder_model_quantized.onnx`, `decoder_model_merged_q4.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Whisper small, arquitectura encoder-decoder basada en transformers con atención completa, ajustada por el CDLI sobre el dataset `cdli/ugandan_english_nonstandard_speech_v1.0`. El ajuste se realizó sobre la revisión `db625b3bc5a547b91e64bc4cbea9e4ffcf0b4da7` del modelo original; esta conversión no añade entrenamiento posterior, solo transforma los pesos a ONNX.

La conversión cuantiza el encoder a 8 bits y el decoder a 4 u 8 bits, según la variante elegida. La model card advierte explícitamente de que la cuantización puede alterar algunas transcripciones respecto al modelo original en fp32. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card remite a la página del modelo original para esos detalles y para los resultados de evaluación, que se midieron sobre el modelo original y no sobre esta conversión.

## Capacidades

- Reconocimiento automático del habla en inglés, con ajuste específico a inglés ugandés y habla no estándar.
- Transcripción de audio en mono a 16 kHz, con la opción de fijar `language: "en"` y `task: "transcribe"` en la pipeline.
- Ejecución en navegador y en Node.js mediante Transformers.js, sin necesidad de infraestructura GPU dedicada.
- Selección de precisión por componente (encoder fp32 con decoder q4, por ejemplo) para equilibrar calidad y tamaño.
- No se documentan en la información disponible capacidades de traducción, diarización, timestamps por palabra, tool calling ni modo de razonamiento.

## Casos de uso

- Subtitulado web en tiempo real: la pipeline de Transformers.js permite transcribir audio capturado con `MediaRecorder` en el navegador y mostrar subtítulos sin enviar el audio a un servidor.
- Aplicaciones de accesibilidad en cliente: transcripción de voz a texto para usuarios con habla no estándar o acento ugandés en dispositivos de gama media, aprovechando las variantes cuantizadas a 4 y 8 bits.
- Procesamiento por lotes en Node.js: conversión de grabaciones de entrevistas o llamadas a texto en un backend ligero, sin GPU, usando el encoder en fp32 y el decoder en q4 para reducir memoria.
- Investigación lingüística de campo: transcripción de corpus de habla ugandesa no estándar en entornos con recursos limitados, donde no es viable desplegar un modelo grande.
- Prototipado de asistentes de voz para mercados de África Oriental: integración rápida en demos web para validar la calidad de transcripción antes de invertir en infraestructura.
- Educación y formación: herramientas de dictado o transcripción de clases en navegador para entornos con conectividad o hardware limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de evaluación del modelo original deben consultarse en la página de `cdli/whisper-small_finetuned_ugandan_english_nonstandard_speech_v1.0` y que no se han medido sobre esta conversión.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,8 GB; una variante cuantizada (encoder 8-bit y decoder 4-bit) cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) es sobrada para Whisper small.
- Cabe en GPU consumer y en CPU de portátil; también en navegador mediante WebGPU o WASM con Transformers.js.
- Opciones de despliegue: Transformers.js (navegador y Node.js). No se documentan en la información disponible despliegues con vLLM, llama.cpp, Ollama o TGI, al tratarse de un modelo ONNX de ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thadoos/whisper-small-ugandan-english-nonstandard-ONNX | Whisper small (no detallado) | no disponible | no disponible | cc-by-sa-4.0 | ONNX, Transformers.js |
| cdli/whisper-small_finetuned_ugandan_english_nonstandard_speech_v1.0 | Whisper small (no detallado) | no disponible | resultados en su model card | cc-by-sa-4.0 | modelo original en PyTorch |
| openai/whisper-small | Whisper small | no disponible | benchmarks publicados por OpenAI | MIT | PyTorch, ONNX comunitario |
| openai/whisper-large-v3 | Whisper large | no disponible | benchmarks publicados por OpenAI | MIT | PyTorch, ONNX comunitario |

La comparativa detallada con métricas de WER no está disponible en la información proporcionada; la diferencia principal frente a Whisper small genérico es el ajuste al habla ugandesa no estándar, y frente al modelo original, el formato ONNX y la cuantización.

## Limitaciones y advertencias

- Conversión no oficial: el CDLI no ha producido ni revisado estos archivos; los resultados publicados corresponden al modelo original.
- La cuantización a 4 y 8 bits puede modificar transcripciones respecto al modelo fp32.
- Solo soporta inglés; no se documenta comportamiento en otros idiomas.
- Riesgo de alucinación y de transcripciones erróneas en audio con ruido, solapamiento de voces o acentos fuera del dominio de ajuste.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir obras derivadas bajo la misma licencia, lo que puede condicionar el uso comercial propietario.
- No se documentan sesgos específicos, pero al derivar de Whisper small hereda los sesgos del modelo base.
- No se dispone de datos de latencia, throughput ni límites de duración de audio en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/thadoos/whisper-small-ugandan-english-nonstandard-ONNX
- Modelo base: https://huggingface.co/cdli/whisper-small_finetuned_ugandan_english_nonstandard_speech_v1.0
- Dataset: https://huggingface.co/datasets/cdli/ugandan_english_nonstandard_speech_v1.0
- Transformers.js: https://github.com/huggingface/transformers.js
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Organización CDLI: https://huggingface.co/cdli
