# sairaph-official/whisper-tiny-9d0bc31

## Resumen

Whisper-tiny-9d0bc31 es una réplica no modificada del modelo litert-community/whisper-tiny, publicada por el usuario sairaph-official para su uso en la aplicación ASR Server. Se trata de una versión cuantizada a INT8 del checkpoint original openai/whisper-tiny, empaquetada en formato .litertlm para el runtime LiteRT-LM Omni de Google, orientado a inferencia en dispositivo (Android, iOS, macOS, Linux y C++). Los ficheros son byte a byte idénticos al original; solo se añade una nota en el README.

El modelo subyacente es un transformer encoder-decoder de 39 millones de parámetros presentado en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022) y entrenado por OpenAI para reconocimiento automático de voz multilingüe. La versión empaquetada aquí ocupa 41,8 MB en disco (frente a los 151 MB del checkpoint FP32), incluye el tokenizador BPE multilingüe de 51.865 tokens y la configuración del front-end log-mel de 80 bins, y permite transcribir audio de duración arbitraria mediante ventanas deslizantes de 30 segundos sin necesidad de Python ni de conexión de red.

Su relevancia actual radica en que permite integrar ASR multilingüe de forma totalmente local en aplicaciones móviles y sistemas embebidos, con variantes AOT-compiladas para aceleradores NPU de Qualcomm Snapdragon y MediaTek Dimensity, lo que reduce la latencia y elimina la dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) |
| Parametros totales | 39 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (3.000 frames mel a 10 ms de hop); audio arbitrario mediante ventana deslizante |
| Tipos de cuantizacion | INT8 dynamic range (41,8 MB); FP32 de referencia (151 MB); variantes NPU AOT FP32 (119-158 MB) |
| Idiomas soportados | 99 idiomas en el vocabulario; por defecto transcripcion en ingles (`<|en|>`) si no se especifican `decode_start_token_ids` |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (bundle), .tflite (grafo suelto), variantes .tflite AOT para NPU |
| Tamano del repo | 3,0 GB |
| Libreria | litert-lm |
| Modelo base | openai/whisper-tiny (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Whisper Tiny, con 39 millones de parámetros, introducido por OpenAI en el artículo de Radford et al. (2022). El encoder procesa representaciones log-mel de 80 bins calculadas sobre ventanas de 30 segundos a 16 kHz, y el decoder genera tokens de texto autorregresivamente usando un tokenizador BPE multilingüe de 51.865 tokens. El entrenamiento original se realizó con supervisión débil a gran escala sobre un corpus multilingüe de audio y transcripciones, lo que proporciona capacidades de transcripción, puntuación y capitalización sin ajuste específico por tarea.

La versión publicada en este repositorio aplica cuantización de rango dinámico INT8 sobre el checkpoint original, reduciendo el tamaño de 151 MB a 41,8 MB (3,6 veces menor) y acelerando la inferencia en CPU ARM64. El bundle .litertlm integra en un único fichero el grafo .tflite, el tokenizador comprimido y los metadatos `Speech2TextMetadata` (resampler a 16 kHz y configuración del front-end log-mel de 30 segundos), de modo que el host no necesita realizar preprocesado ni detokenización. Adicionalmente, se ofrecen variantes .tflite AOT-compiladas para NPU mediante los compiladores LiteRT NeuroPilot y QNN, dirigidas a SoCs concretos de Qualcomm y MediaTek. No se documenta en la información disponible un proceso de RLHF o DPO adicional sobre esta versión.

## Capacidades

- Transcripción automática de voz (ASR) multilingüe con puntuación y capitalización.
- Soporte de 99 idiomas en el vocabulario del tokenizador; idioma por defecto inglés salvo configuración explícita.
- Procesamiento de audio de duración arbitraria mediante ventanas deslizantes de 30 segundos con solapamiento configurable y alineación de costuras.
- Entrada de audio mono o multicanal a cualquier frecuencia de muestreo (remuestreo automático a 16 kHz mono).
- Salida en streaming de segmentos confirmados y no confirmados.
- Ejecución totalmente en dispositivo, sin Python ni red.
- Aceleración por NPU en SoCs Qualcomm Snapdragon y MediaTek Dimensity seleccionados.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción local en aplicaciones móviles: integración mediante LiteRT-LM Omni (`OmniEngine` / `omni_runner`) en Android e iOS para dictado y notas de voz sin enviar audio a la nube, con un bundle de 41,8 MB que cabe holgadamente en el almacenamiento de la app.
- Subtitulado en tiempo real de reuniones y clases: el modo de streaming con segmentos confirmados y no confirmados permite mostrar subtítulos progresivos con latencia baja en dispositivos de gama media.
- Procesamiento por lotes de archivos de audio en servidores Linux: uso del bundle .litertlm con `omni_runner` para transcribir grabaciones de cualquier duración mediante ventana deslizante y alineación de costuras.
- Integración en aplicaciones de escritorio macOS y C++: el runtime LiteRT-LM Omni permite incorporar ASR sin dependencias de Python, útil en herramientas de productividad que requieren funcionamiento offline.
- Asistentes de voz embebidos en vehículos y dispositivos IoT: las variantes AOT para NPU (por ejemplo, Snapdragon SM8450, SM8550, SM8650 o Dimensity MT6983, MT6985, MT6989) permiten ejecutar la inferencia en el acelerador dedicado con menor consumo energético.
- Transcripción multilingüe de contenido audiovisual: con 99 idiomas en el vocabulario, sirve para generar transcripciones base en inglés, español, francés, alemán, chino, japonés y otros, que luego pueden revisarse o traducirse.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva, funcionando sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle INT8 ocupa 41,8 MB en disco; la huella en memoria durante la inferencia es reducida (del orden de decenas de MB), aunque no se especifica un valor exacto en la información disponible.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está orientado a CPU ARM64 y NPU móvil. El backend recomendado en LiteRT-LM Omni es `--backend=cpu`.
- Cabe en cualquier GPU de consumo: por su tamaño (39 M de parámetros) es viable en cualquier GPU consumer, aunque el soporte documentado se centra en CPU y NPU.
- Opciones de despliegue: LiteRT-LM Omni (`OmniEngine`, `omni_runner`), LiteRT SDK directo con firmas `encode` y `decode`, y variantes .tflite AOT para NPU vía compiladores NeuroPilot y QNN.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny-9d0bc31 (este) | 39 M | ventanas de 30 s | 99 | Apache 2.0 | .litertlm, .tflite |
| openai/whisper-tiny | 39 M | ventanas de 30 s | 99 | Apache 2.0 | PyTorch (safetensors/bin) |
| openai/whisper-base | 74 M | ventanas de 30 s | 99 | Apache 2.0 | PyTorch |
| openai/whisper-small | 244 M | ventanas de 30 s | 99 | Apache 2.0 | PyTorch |

La diferencia principal frente al checkpoint original de OpenAI es el empaquetado para inferencia en dispositivo (INT8, .litertlm, variantes NPU) y la ausencia de dependencia de PyTorch. Frente a whisper-base y whisper-small, este modelo es más pequeño y rápido, pero con menor precisión de transcripción esperada; no se dispone de cifras comparativas de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Es una copia no modificada de litert-community/whisper-tiny; cualquier problema del modelo original se hereda.
- Al ser Whisper Tiny, la precisión de transcripción es inferior a la de variantes mayores (base, small, medium, large), especialmente en audio con ruido, acentos marcados o vocabulario técnico.
- Riesgo de alucinación de texto en segmentos de silencio o audio de baja calidad, comportamiento documentado en la familia Whisper.
- El idioma por defecto es inglés si no se configuran `decode_start_token_ids`; es necesario especificar el idioma para obtener transcripciones correctas en otros idiomas.
- La ventana nativa es de 30 segundos; para audio más largo se requiere ventana deslizante y alineación de costuras, lo que puede introducir errores en las uniones.
- La licencia Apache 2.0 permite uso comercial, pero debe mantenerse la atribución a OpenAI y a litert-community según los términos del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria de esta réplica concreta.
- El tamaño del repo (3,0 GB) incluye todas las variantes; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sairaph-official/whisper-tiny-9d0bc31
- Modelo original empaquetado: https://huggingface.co/litert-community/whisper-tiny/tree/9d0bc311c487b282cd37dc846a0a75624e0bcd74
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-tiny
- Articulo: https://arxiv.org/abs/2212.04356
- LiteRT-LM Omni: https://github.com/google-ai-edge/LiteRT-LM/tree/main/omni
- LiteRT: https://github.com/google-ai-edge/LiteRT
- Ejemplo de ASR con LiteRT SDK: https://github.com/google-ai-edge/LiteRT/tree/main/litert/samples/asr
- App de ejemplo speech_recognition: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/speech_recognition
