# Sathasivam16/whisper-tamil-small-ONNX

## Resumen

Whisper Tamil small ONNX es una conversión al formato ONNX del modelo `vasista22/whisper-tamil-small`, desarrollado originalmente por el Speech Lab del IIT Madras con financiación de la misión Bhashini (MeitY, India). El modelo original es un ajuste fino de Whisper small de OpenAI especializado en reconocimiento automático de voz (ASR) en tamil. Esta versión, publicada por el usuario Sathasivam16, no modifica los pesos: solo cambia el formato de los ficheros para permitir la inferencia offline en el navegador mediante Transformers.js.

La relevancia de esta conversión reside en su empaquetado: los dos componentes del modelo (encoder y decoder) se distribuyen cuantizados dinámicamente a 8 bits, con un peso total de aproximadamente 293 MB, lo que hace viable ejecutar ASR en tamil directamente en un navegador de móvil sin conexión. Está pensada para la aplicación ASHA Kural, un caso de uso de accesibilidad y servicios sanitarios en zonas con conectividad limitada.

Arquitectónicamente hereda el diseño transformer encoder-decoder de Whisper small, con aproximadamente 244 millones de parámetros en su forma original. El repositorio tiene 0,3 GB y está etiquetado como `transformers.js` y `onnx`, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), exportado a ONNX |
| Parametros totales | no disponible (el modelo base Whisper small tiene ~244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Cuantizacion dinamica 8-bit (QInt8, MatMul + Gather, simetrica) |
| Idiomas soportados | Tamil (ta) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX cuantizado (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Whisper small sobre datos de voz en tamil, realizado por el Speech Lab del IIT Madras en el marco de la misión Bhashini. Whisper small es un transformer encoder-decoder con atención completa, entrenado originalmente por OpenAI con supervisión débil sobre audio y texto multilingüe. El ajuste fino adapta el vocabulario y el comportamiento al tamil.

Esta conversión concreta se realizó con `optimum-cli export onnx --task automatic-speech-recognition-with-past`, seguida de una cuantización dinámica de 8 bits mediante `onnxruntime.quantize_dynamic` (QInt8, operadores MatMul y Gather, simétrica, con subgrafos activados). El fichero `generation_config.json` se tomó de `onnx-community/whisper-small` porque comparte vocabulario, lo que permite invocar la generación con `language: "tamil"`. No se aportan datos sobre el volumen ni la composición del corpus de entrenamiento original.

## Capacidades

- Reconocimiento automático de voz (transcripción) en tamil.
- Ejecución offline en navegador mediante Transformers.js y ONNX Runtime Web.
- Inferencia con ventanas de audio de 30 segundos (heredado de Whisper small).
- No traduce: solo transcribe; según el autor, escribe palabras inglesas con letras tamil.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No soporta visión ni audio más allá de la transcripción.
- Monolingüe: únicamente tamil.

## Casos de uso

- Aplicaciones de salud comunitaria offline: integrado en la app ASHA Kural para que trabajadores sanitarios en zonas rurales transcriban consultas en tamil sin conexión, aprovechando el tamaño reducido (~293 MB) y la ejecución en navegador.
- Formularios por voz en navegador: transcripción de dictado en tamil en aplicaciones web progresivas, sin backend, gracias a la integración directa con Transformers.js.
- Accesibilidad para hablantes de tamil: subtitulado en tiempo casi real de notas de voz o grabaciones cortas en dispositivos de gama media.
- Digitalización de entrevistas y encuestas de campo: conversión de audio de 30 s por segmento a texto para su posterior análisis, ejecutándose en el propio dispositivo.
- Prototipado rápido de ASR en tamil: uso como referencia ligera en demos web o cuadernos sin necesidad de infraestructura de GPU.
- Educación y preservación lingüística: transcripción de material oral en tamil para corpus docentes o archivos, con despliegue en navegador para facilitar el acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal (inferencia en CPU/navegador); el modelo cuantizado ocupa ~293 MB en memoria.
- GPU recomendadas: no se especifican; al ser ONNX cuantizado, puede ejecutarse en CPU. Para lotes grandes, una GPU consumer como RTX 3060 o superior sería suficiente, aunque no hay datos publicados.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño reducido de los pesos cuantizados.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime (Web, CPU o GPU), y potencialmente servidores ONNX Runtime en backend.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto audio |
|---|---|---|---|---|---|
| Sathasivam16/whisper-tamil-small-ONNX | ~244 M (base) | Tamil | ONNX q8 | Apache-2.0 | 30 s |
| vasista22/whisper-tamil-small | ~244 M | Tamil | safetensors/PyTorch | Apache-2.0 | 30 s |
| openai/whisper-small | ~244 M | Multilingue (incl. tamil) | PyTorch/ONNX | Apache-2.0 | 30 s |

La diferencia principal frente al modelo original es el formato (ONNX cuantizado frente a PyTorch) y el objetivo de despliegue (navegador frente a servidor). Frente a Whisper small de OpenAI, esta versión está especializada en tamil y es monolingüe, mientras que el original cubre muchos idiomas con menor precisión específica en tamil.

## Limitaciones y advertencias

- Monolingüe: solo transcribe tamil; no traduce ni reconoce otros idiomas de forma fiable.
- Según el autor, escribe palabras inglesas con letras tamil, lo que puede introducir errores en audio con code-switching.
- La cuantización dinámica a 8 bits puede degradar ligeramente la precisión respecto al modelo original en PyTorch.
- Ventana de audio limitada a 30 segundos por segmento, heredada de Whisper.
- Riesgo de alucinación en pasajes de audio ruidoso o silencioso, comportamiento típico de los modelos Whisper.
- Sesgos potenciales derivados del corpus de ajuste fino original, no documentados en esta ficha.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No hay benchmarks publicados que permitan estimar la calidad real de esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sathasivam16/whisper-tamil-small-ONNX
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-small
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Configuración de generación de referencia: https://huggingface.co/onnx-community/whisper-small
