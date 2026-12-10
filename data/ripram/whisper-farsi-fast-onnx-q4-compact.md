# ripram/whisper-farsi-fast-onnx-q4-compact

## Resumen

`ripram/whisper-farsi-fast-onnx-q4-compact` es una exportación ONNX cuantizada en Q4 del modelo `openai/whisper-large-v3-turbo` de OpenAI, configurada específicamente para reconocimiento automático de voz en farsi (`fa`). El autor, ripram, distribuye el modelo a través de la librería transformers.js, lo que permite ejecutarlo directamente en el navegador o en Node.js sin necesidad de infraestructura de servidor dedicada. El repositorio ocupa 0,7 GB, un tamaño muy reducido en comparación con los pesos originales de Whisper large-v3-turbo, gracias a la cuantización agresiva con bloques de 128.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3-turbo, que en su versión original cuenta con aproximadamente 809 millones de parámetros (de ahí el sufijo "turbo", que reduce el número de capas del decoder respecto a large-v3). La cuantización Q4 con block_size=128 reduce la precisión de los pesos a 4 bits por bloque, lo que permite un despliegue en entornos con recursos limitados manteniendo, en teoría, una calidad aceptable para transcripción en farsi.

La relevancia de este modelo radica en su orientación a inferencia ligera en el cliente: al estar en formato ONNX y ser compatible con transformers.js, puede integrarse en aplicaciones web para transcripción de audio en farsi sin depender de APIs externas. No obstante, la información pública disponible es mínima (model card de dos líneas, sin benchmarks ni detalles de entrenamiento), por lo que muchas especificaciones deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | Aproximadamente 809 M (heredados del modelo base, no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | Q4 con block_size=128 (ONNX) |
| Idiomas soportados | Farsi (`fa`) |
| Licencia | No disponible |
| Formato de pesos | ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del checkpoint `openai/whisper-large-v3-turbo`, que emplea la arquitectura estándar de Whisper: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto. La variante "turbo" reduce el número de capas del decoder (de 32 a 4 en la versión turbo de OpenAI), lo que disminuye la latencia de decodificación a costa de una ligera pérdida de precisión respecto a large-v3. El modelo original fue entrenado por OpenAI con 680.000 horas de audio etiquetado y 117.000 horas adicionales de audio multilingüe, aunque la model card de esta exportación no detalla si hubo fine-tuning adicional sobre datos en farsi.

La innovación principal de esta ficha es la cuantización Q4 con block_size=128, que agrupa los pesos en bloques de 128 elementos y aplica una escala de cuantización por bloque, reduciendo el error de redondeo en comparación con una cuantización por tensor. El resultado es un archivo ONNX de 0,7 GB que puede ejecutarse en navegador mediante transformers.js. No se dispone de información sobre el dataset de calibración utilizado para la cuantización ni sobre si se realizó un ajuste fino específico para farsi más allá de la configuración del tokenizador y los tokens de idioma.

## Capacidades

- Reconocimiento automático de voz (ASR) en farsi: transcripción de audio a texto en persa.
- Ejecución en navegador y Node.js mediante transformers.js y ONNX Runtime Web.
- Inferencia ligera: el tamaño de 0,7 GB permite su carga en entornos con memoria limitada.
- Procesamiento de ventanas de audio de hasta 30 segundos (limitación heredada de Whisper).
- Soporte de decodificación con tokens de idioma forzados a `fa`.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingüe más allá del farsi (el modelo base es multilingüe, pero esta exportación está configurada para `fa`).
- No se ha documentado modo thinking, visión ni audio más allá del ASR estándar.

## Casos de uso

- Transcripción de reuniones en farsi en aplicaciones web: el modelo puede cargarse en el navegador mediante transformers.js y transcribir audio grabado por el usuario sin enviar datos a un servidor, lo que es adecuado por privacidad y por el tamaño reducido del archivo ONNX.
- Subtitulado automático de vídeos en persa: integrado en un pipeline de edición o publicación, el modelo puede generar subtítulos para contenido audiovisual en farsi, procesando segmentos de 30 segundos de forma secuencial.
- Asistentes de voz en aplicaciones móviles o PWA: al ejecutarse en el cliente, permite dictado por voz en farsi en aplicaciones progresivas sin depender de conectividad constante ni de APIs de terceros.
- Herramientas de accesibilidad para hablantes de farsi: transcripción en tiempo casi real de conversaciones presenciales en dispositivos con recursos moderados, gracias a la cuantización Q4.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones en farsi para su posterior análisis de sentimiento o extracción de temas, ejecutándose en servidores ligeros o en el edge.
- Investigación lingüística y corpus de habla: generación de transcripciones para estudios fonéticos o sociolingüísticos del persa, con la ventaja de que el modelo puede ejecutarse localmente sin costes de API.
- Prototipado rápido de aplicaciones de voz: desarrolladores que necesitan un ASR en farsi para validar una idea pueden desplegarlo en minutos con transformers.js, sin configurar infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en Q4 y pesar 0,7 GB, puede ejecutarse con menos de 2 GB de memoria en CPU o GPU integrada; en GPU dedicada, el consumo es mínimo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para mayor velocidad, cualquier GPU con soporte ONNX Runtime (por ejemplo, NVIDIA GTX 1050 o superior) es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en GPUs integradas.
- Opciones de despliegue: transformers.js (navegador y Node.js), ONNX Runtime (Web, CPU, CUDA), y potencialmente llama.cpp no aplica (no es un modelo GGUF). vLLM y TGI no soportan directamente este formato ONNX cuantizado.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La cuantización Q4 y el decoder reducido de la variante turbo sugieren una latencia baja, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| ripram/whisper-farsi-fast-onnx-q4-compact | ~809 M (Q4) | 30 s de audio | Farsi | No disponible | ONNX | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | 30 s de audio | Multilingüe | MIT (según OpenAI) | Safetensors, PyTorch | Hugging Face, API OpenAI |
| openai/whisper-small | ~244 M | 30 s de audio | Multilingüe | MIT | Safetensors, PyTorch | Hugging Face |
| openai/whisper-base | ~74 M | 30 s de audio | Multilingüe | MIT | Safetensors, PyTorch | Hugging Face |

La comparativa se limita a la familia Whisper, ya que no se dispone de información sobre otras exportaciones ONNX Q4 específicas para farsi en la información proporcionada. La licencia del modelo base (MIT según OpenAI) no se confirma en la model card de esta exportación, lo que introduce incertidumbre sobre las condiciones de uso comercial.

## Limitaciones y advertencias

- La model card no especifica la licencia, lo que impide confirmar si el uso comercial está permitido. Aunque el modelo base de OpenAI tiene licencia MIT, la exportación podría estar sujeta a condiciones adicionales no documentadas.
- No se han publicado benchmarks ni evaluaciones de calidad (WER) para farsi, por lo que se desconoce la precisión real de la cuantización Q4 en este idioma.
- La cuantización agresiva Q4 con block_size=128 puede degradar la precisión en comparación con el modelo original en fp16, especialmente en audio con ruido o acentos no estándar.
- El modelo está configurado únicamente para farsi (`fa`); no se garantiza un rendimiento adecuado en otros idiomas, aunque el modelo base sea multilingüe.
- Whisper procesa ventanas de 30 segundos; audios más largos requieren segmentación manual, lo que puede introducir errores en las fronteras entre segmentos.
- Riesgo de alucinación: como todos los modelos de Whisper, puede generar texto plausible pero incorrecto en segmentos de silencio o ruido, especialmente en la variante turbo con decoder reducido.
- No se ha documentado el dataset de calibración para la cuantización, lo que impide evaluar posibles sesgos introducidos por el proceso.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; se recomienda precaución en producción.
- La fecha de creación (2026-12-10) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos o una ficha generada de forma automatizada.

## Enlaces

- [Hugging Face: ripram/whisper-farsi-fast-onnx-q4-compact](https://huggingface.co/ripram/whisper-farsi-fast-onnx-q4-compact)
- [Modelo base: openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- [Repositorio de transformers.js](https://github.com/huggingface/transformers.js)
- [Documentación de ONNX Runtime](https://onnxruntime.ai/)
