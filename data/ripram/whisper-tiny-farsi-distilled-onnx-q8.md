# ripram/whisper-tiny-farsi-distilled-onnx-q8

## Resumen

El modelo `ripram/whisper-tiny-farsi-distilled-onnx-q8` es una adaptación del modelo de reconocimiento automático del habla (ASR) Whisper de OpenAI, concretamente la variante tiny, destilada específicamente para el idioma persa (farsi) y exportada a formato ONNX con cuantización de 8 bits. Lo desarrolla el usuario ripram y está pensado para su ejecución en navegador y dispositivos móviles mediante la librería transformers.js, lo que lo convierte en una opción orientada al despliegue ligero en el cliente.

La propuesta del modelo es clara: tomar la arquitectura encoder-decoder de Whisper tiny (aproximadamente 39 millones de parámetros) y aplicar destilación de conocimiento desde un modelo mayor, en este caso whisper-large-v3-turbo, para especializarlo en transcripción de audio en persa. El resultado se cuantiza a 8 bits y se empaqueta en ONNX, lo que reduce considerablemente el peso y facilita la inferencia en entornos con recursos limitados.

Es relevante ahora porque cubre un nicho concreto: ASR en persa con despliegue en el navegador sin necesidad de infraestructura de servidor. Sin embargo, la información pública disponible es muy escasa: no hay métricas de rendimiento, no se especifica la licencia y el repositorio no tiene descargas ni interacciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), destilado y exportado a ONNX |
| Parametros totales | Aproximadamente 39 millones (heredados de whisper-tiny; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper tiny trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | 8 bits (q8) en formato ONNX |
| Idiomas soportados | Persa (fa) |
| Licencia | No disponible |
| Formato de pesos | ONNX (cuantizado q8) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper tiny de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático del habla que procesa audio en ventanas de 30 segundos y genera transcripciones token a token. Sobre esta base se ha aplicado un proceso de destilación de conocimiento desde `openai/whisper-large-v3-turbo`, un modelo mucho mayor, hacia la variante tiny, con el objetivo de transferir capacidades de transcripción en persa a un modelo de menor tamaño. Posteriormente, el modelo resultante se ha convertido a ONNX y se ha cuantizado a 8 bits para reducir su huella y permitir inferencia en navegador y móvil mediante transformers.js.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus en persa, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. La model card no detalla hiperparámetros, número de épocas ni metodología de destilación más allá de la mención genérica al proceso.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa: transcripción de audio a texto en farsi.
- Ejecución en navegador y dispositivos móviles gracias al formato ONNX cuantizado a 8 bits y a la integración con transformers.js.
- Inferencia ligera en el cliente, sin necesidad de servidor dedicado.
- No se documentan capacidades de traducción, diarización de hablantes, detección de idioma, tool calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al persa según los metadatos del modelo.

## Casos de uso

- Transcripción de audio en persa directamente en el navegador: el modelo puede integrarse en una aplicación web mediante transformers.js para convertir voz a texto sin enviar el audio a un servidor, lo que reduce latencia y mejora la privacidad.
- Subtitulado automático de vídeos en persa: adecuado para generar subtítulos en herramientas de edición o plataformas de vídeo que necesiten procesamiento local en el cliente.
- Asistentes de voz para aplicaciones móviles en persa: al ser un modelo tiny cuantizado, puede ejecutarse en dispositivos con recursos limitados para dictado o comandos de voz.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones o contenido audiovisual en persa en entornos web.
- Procesamiento de notas de voz en aplicaciones de mensajería: conversión local de mensajes de audio a texto en persa sin depender de servicios en la nube.
- Prototipado rápido de pipelines ASR en persa: útil para investigadores que necesiten un modelo ligero y desplegable en navegador para experimentar antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al tratarse de un modelo tiny cuantizado a 8 bits en ONNX, el peso ronda unas pocas decenas de megabytes (el repositorio indica 0.0 GB, lo que sugiere un tamaño muy reducido).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU y en navegador mediante WebAssembly o WebGPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores de escritorio.
- Opciones de despliegue: transformers.js en navegador, ONNX Runtime en servidor o dispositivo, y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ripram/whisper-tiny-farsi-distilled-onnx-q8 | ~39 M (tiny) | No disponible (ventanas de 30 s) | Persa | No disponible | ONNX q8 |
| openai/whisper-tiny | ~39 M | Ventanas de 30 s | Multilingüe | MIT (según el modelo original de OpenAI) | Safetensors, ONNX |
| openai/whisper-large-v3-turbo | ~809 M | Ventanas de 30 s | Multilingüe | MIT (según el modelo original de OpenAI) | Safetensors |

La comparativa se basa en los modelos de referencia citados en la model card. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No se especifica la licencia del modelo, lo que impide confirmar si su uso comercial está permitido. Es imprescindible verificar este punto antes de usarlo en producción.
- Al derivar de whisper-tiny, la precisión en transcripción será inferior a la de modelos mayores; la destilación puede mitigar parcialmente esta limitación, pero no hay métricas que lo confirmen.
- El modelo está especializado únicamente en persa; no se documenta su comportamiento en otros idiomas.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario técnico, habitual en modelos ASR de tamaño reducido.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre la calidad del corpus en persa utilizado.
- El repositorio no registra descargas ni validación por parte de la comunidad, por lo que su robustez en producción no está contrastada.
- La cuantización a 8 bits puede introducir una ligera pérdida de precisión respecto al modelo en precisión completa.

## Enlaces

- Hugging Face: https://huggingface.co/ripram/whisper-tiny-farsi-distilled-onnx-q8
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Modelo de destilación: https://huggingface.co/openai/whisper-large-v3-turbo
