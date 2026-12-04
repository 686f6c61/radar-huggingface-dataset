# Slimene97/whisper-base-ar-quran-web

## Resumen

whisper-base-ar-quran-web es una conversión al formato ONNX con cuantización de 8 bits del modelo tarteel-ai/whisper-base-ar-quran, desarrollado originalmente por Tarteel AI para el reconocimiento automático de habla (ASR) en árabe coránico. Esta variante, publicada por el usuario Slimene97, está pensada específicamente para ejecutarse en el navegador mediante la librería transformers.js, lo que permite la transcripción local de audio sin necesidad de servidores ni conexión a internet.

El modelo se basa en la arquitectura Whisper de OpenAI en su variante base, un transformer encoder-decoder entrenado originalmente para transcripción y traducción multilingüe, que Tarteel AI ajustó finamente sobre recitaciones del Corán en árabe. La conversión incluye cuantización dinámica de 8 bits en los ficheros del encoder y del decoder, reduciendo el tamaño del repositorio a aproximadamente 0,1 GB, lo que lo hace viable para su descarga y ejecución en entornos web.

Su relevancia actual radica en que democratiza el acceso a un modelo especializado en recitación coránica dentro del ecosistema JavaScript, permitiendo integrar transcripción árabe de alta precisión en aplicaciones web progresivas, extensiones de navegador o herramientas educativas sin depender de infraestructura de GPU en servidor. La licencia Apache-2.0 facilita su uso comercial y su integración en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | no disponible (modelo base Whisper base: ~74 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | 8 bits dinámica (ONNX quantized) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper base de OpenAI, un transformer encoder-decoder con atención completa diseñado para tareas de reconocimiento automático de habla y traducción. El encoder procesa espectrogramas mel de audio de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La variante original de Tarteel AI fue ajustada finamente sobre un corpus de recitaciones coránicas en árabe, especializando el modelo en la fonética, el vocabulario y las particularidades de la recitación del Corán (tajwid).

Esta versión web aplica cuantización dinámica de 8 bits a los pesos del encoder y del decoder en formato ONNX, lo que reduce el tamaño y acelera la inferencia en CPU y WebAssembly. El fichero generation_config.json se ha configurado tomando la configuración estándar multilingüe de openai/whisper-base, forzando el idioma árabe y la tarea de transcripción, de modo que el modelo puede invocarse con language: "arabic". No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de habla en árabe, especializado en recitación coránica.
- Transcripción de audio a texto con soporte para la configuración de idioma forzada a árabe.
- Ejecución en navegador mediante transformers.js y ONNX Runtime Web, sin backend.
- Inferencia local en el cliente, lo que preserva la privacidad del audio del usuario.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado modo de razonamiento extendido (thinking mode), visión ni audio más allá de la propia entrada de audio del ASR.
- Capacidad multilingüe limitada al árabe en esta configuración específica.

## Casos de uso

- Aplicaciones web de aprendizaje del Corán: el modelo puede transcribir la recitación del usuario directamente en el navegador y compararla con el texto esperado, permitiendo correcciones en tiempo real sin enviar audio a un servidor.
- Herramientas de memorización (hifz): integrado en una PWA, permite al estudiante recitar y recibir retroalimentación sobre la precisión de su transcripción, aprovechando la ejecución local para sesiones offline.
- Extensiones de navegador para estudio religioso: al ejecutarse con transformers.js, puede incorporarse en una extensión que transcriba recitaciones reproducidas en pestañas del navegador.
- Transcripción de archivos de audio coránico en lote desde el cliente: utilidades web que procesan grabaciones almacenadas localmente sin subirlas a la nube, útil por motivos de privacidad.
- Accesibilidad para personas con discapacidad auditiva en contenidos coránicos: generación de subtítulos automáticos en árabe para vídeos o audios de recitación dentro de una página web.
- Investigación lingüística y fonética del árabe coránico: recopilación de transcripciones anotadas de recitaciones para estudios de pronunciación y tajwid, ejecutando el modelo en entornos de escritorio con Node.js o en el navegador.
- Aplicaciones móviles híbridas (Cordova, Capacitor): al ser un modelo ONNX ligero, puede empaquetarse en apps que necesiten transcripción árabe offline sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el navegador; al ejecutarse en CPU mediante WebAssembly, el consumo de memoria es moderado (el repositorio completo ocupa ~0,1 GB, y la cuantización de 8 bits reduce la huella en memoria).
- GPU recomendadas: no se requiere GPU; el modelo está pensado para CPU en el navegador. En servidor podría ejecutarse en cualquier GPU con soporte ONNX Runtime, incluidas A100, H100 o RTX 4090, aunque no es su objetivo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: transformers.js en el navegador (principal), ONNX Runtime Web, ONNX Runtime en Node.js, y potencialmente servidores compatibles con ONNX.
- Latencia y throughput estimados: no disponible; dependerá del dispositivo del cliente y del motor de ejecución WebAssembly o WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Slimene97/whisper-base-ar-quran-web | ~74 M (base) | Ventanas de 30 s de audio | Árabe | Apache-2.0 | ONNX 8-bit | Hugging Face |
| tarteel-ai/whisper-base-ar-quran | ~74 M (base) | Ventanas de 30 s de audio | Árabe | Apache-2.0 | Safetensors / PyTorch | Hugging Face |
| openai/whisper-base | ~74 M | Ventanas de 30 s de audio | Multilingüe | MIT | PyTorch / ONNX | Hugging Face, OpenAI |
| openai/whisper-small | ~244 M | Ventanas de 30 s de audio | Multilingüe | MIT | PyTorch / ONNX | Hugging Face, OpenAI |

La comparativa se basa en características públicas de los modelos; no se dispone de datos de rendimiento comparativo específicos para esta variante cuantizada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en árabe coránico; su rendimiento en árabe coloquial o en otros dialectos puede degradarse notablemente.
- La cuantización de 8 bits puede introducir una ligera pérdida de precisión respecto al modelo original en formato completo.
- Riesgo de alucinación en pasajes de audio con ruido, recitación poco clara o fragmentos musicales; el modelo puede generar texto plausible pero incorrecto.
- La ventana de audio está limitada a 30 segundos por inferencia, lo que requiere segmentación para grabaciones largas.
- No se han documentado sesgos específicos, pero al entrenarse sobre recitación coránica puede presentar un sesgo hacia el vocabulario y las estructuras de ese dominio.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original de Tarteel AI y de OpenAI Whisper.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación comunitaria extensa.
- El modelo se publicó con fecha de creación en 2026, lo que puede indicar una fecha anómala o un artefacto de la plataforma; conviene verificar la vigencia del repositorio.

## Enlaces

- [Hugging Face: Slimene97/whisper-base-ar-quran-web](https://huggingface.co/Slimene97/whisper-base-ar-quran-web)
- [Modelo base: tarteel-ai/whisper-base-ar-quran](https://huggingface.co/tarteel-ai/whisper-base-ar-quran)
- [Documentación de transformers.js](https://huggingface.co/docs/transformers.js)
- [openai/whisper-base](https://huggingface.co/openai/whisper-base)
