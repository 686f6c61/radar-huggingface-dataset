# udgamlabs/shruti-tamil

## Resumen

Shruti Tamil es un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder con 55,9 millones de parámetros, desarrollado por Udgam Labs y publicado bajo licencia Apache-2.0. Convierte audio de 16 kHz en texto para tamil, inglés y tamil con inglés mezclado (code-switching), manteniendo las palabras inglesas en alfabeto latino y el tamil en escritura tamil, tal y como las personas escriben realmente.

El modelo es un fine-tuning de Shruti Hindi (también de Udgam Labs), construido a su vez sobre Cactus Whistle de Cactus Compute. Udgam Labs reentrenó todos los pesos con datos de voz abiertos en tamil e inglés y añadió 700 piezas de vocabulario tamil. Su principal reclamo es la eficiencia: el archivo cuantizado `shruti-tamil.cact` ocupa 29,7 MB (pesos de 4 bits, activaciones de 8 bits) y se ejecuta con el motor Cactus en macOS, Linux, Windows, Android, iOS y WebAssembly, sin servidor ni conexión a internet.

Es relevante ahora porque demuestra que un modelo por debajo de 100 MB puede ser competitivo en tamil con alternativas mucho mayores, y porque el soporte de code-switching tamil-inglés con preservación de script latino resuelve un caso de uso real (transcripción de conversaciones cotidianas en la India) que los modelos multilingües genéricos abordan mal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512) |
| Parametros totales | 55,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de 16 kHz de cualquier longitud) |
| Tipos de cuantizacion | 4 bits en pesos y 8 bits en activaciones (`.cact`); también se incluye fp32 (`.safetensors`, no probado) |
| Idiomas soportados | Tamil, inglés y tamil mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (motor Cactus), `.safetensors` (fp32) |

## Arquitectura y entrenamiento

Shruti Tamil es un transformer encoder-decoder de 55,9 millones de parámetros, con 8 capas en el encoder y 8 en el decoder y dimensión de modelo de 512. Hereda la arquitectura de Cactus Whistle a través de Shruti Hindi, ambos bajo licencia Apache-2.0. La innovación principal no está en la arquitectura sino en el proceso de adaptación: Udgam Labs reentrenó todos los pesos sobre datos de voz abiertos en tamil e inglés y amplió el vocabulario con 700 piezas específicas de tamil.

Los datos de entrenamiento proceden de conjuntos públicos abiertos: IndicVoices y Kathbath (AI4Bharat), SPRING_INX_Tamil_R1 y R2 (SPRINGLab), Vaani-transcription-part (ARTPARK-IISc) y LibriSpeech (OpenSLR). No se detalla en la información disponible el número total de horas ni si hubo etapas de RLHF o DPO (en un modelo ASR no son habituales). El modelo se distribuye con cuantización de 4 bits en pesos y 8 bits en activaciones para el motor Cactus, lo que reduce el artefacto a 29,7 MB.

## Capacidades

- Transcripción de voz a texto en tamil, con salida en escritura tamil.
- Reconocimiento de palabras inglesas insertadas en discurso tamil, manteniéndolas en alfabeto latino en minúsculas.
- Detección automática del idioma del audio (tamil o inglés).
- Entrada de audio de 16 kHz de cualquier duración.
- Ejecución totalmente offline y on-device en macOS, Linux, Windows, Android, iOS y WebAssembly mediante el motor Cactus.
- Inferencia en memoria muy reducida: 64 MB en un Samsung Galaxy F62 de 2021, con transcripción 10,8 veces más rápida que tiempo real.
- No dispone de tool calling, capacidades de agente, visión ni audio de salida; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de conversaciones cotidianas con code-switching: el modelo escribe el tamil en escritura tamil y las palabras inglesas en latino, lo que lo hace adecuado para chats de voz, notas de voz y transcripciones de reuniones informales en contextos bilingües tamil-inglés.
- Aplicaciones móviles offline en zonas con conectividad limitada: al caber en 29,7 MB y ejecutarse con 64 MB de memoria, puede integrarse en apps Android o iOS sin depender de servidores ni de internet.
- Subtitulado y transcripción en el navegador: el build WebAssembly del motor Cactus permite transcribir audio directamente en una página web, útil para formularios de voz, accesibilidad o herramientas de productividad sin backend.
- Atención al cliente y centros de llamadas en tamil: la transcripción de audio de cualquier longitud y la preservación de términos ingleses (por ejemplo, "catering order" o "meter") reducen la corrección posterior en conversaciones reales de clientes.
- Sistemas de dictado y entrada de voz para dispositivos de bajo coste: el rendimiento de 10,8x tiempo real en un Galaxy F62 indica que puede alimentar interfaces de dictado en tiempo real en hardware modesto.
- Procesamiento de archivos de audio grabados en campo: al ejecutarse en Linux, Windows y macOS con una CLI (`./cactus --model shruti-tamil.cact --audio clip.wav`), puede integrarse en pipelines de transcripción por lotes de entrevistas, estudios o encuestas.
- Prototipado e investigación en ASR de bajo recurso: al ser Apache-2.0 y estar construido sobre Cactus Whistle, sirve como punto de partida para fine-tunings en otras lenguas indias o para estudiar code-switching.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor), 200 clips por conjunto, mismas muestras y mismo scorer para todos los modelos; Shruti Tamil medido en su motor on-device sobre un Mac el 2 de noviembre de 2026. El tamaño es el del archivo publicado.

| Modelo | Tamano | FLEURS (lectura) | Kathbath test-unknown (lectura) | DiarBench (conversación, held out) |
|---|---|---|---|---|
| Shruti Tamil | 29,7 MB | 38,5 | 33,2 | 52,5 |
| Whisper tiny | 43,5 MB | 226,7 | 239,6 | 244,8 |
| Whisper base | 81,8 MB | 124,5 | 108,8 | 152,5 |
| Dolphin base (int8) | 103,7 MB | 71,9 | 65,0 | 92,4 |
| Thedal v11 (licencia no comercial) | 102,6 MB | 42,2 | 38,1 | 70,1 |
| IndicConformer Tamil (int8) | 137,7 MB | 27,8 | 25,0 | 58,7 |
| deepdml whisper-tiny-ta (fp32) | 151,1 MB | 47,9 | 45,6 | 90,3 |
| deepdml whisper-base-ta (fp32) | 290,4 MB | 38,7 | 39,1 | 81,1 |

Datos adicionales aportados por el autor: en DiarBench, Shruti Tamil escribe el 51,5 % de las palabras inglesas en alfabeto latino, frente a un 8 % o menos del resto de modelos comparados. Cuando las referencias escriben las palabras inglesas en escritura tamil, IndicConformer Tamil pasa por delante (51,4 frente a 62,2) y también SraVaani-1.0 (908,8 MB; 44,0). FLEURS y Kathbath son tamil leído; DiarBench es conversación real con mezcla de inglés.

## Requisitos de hardware

- VRAM estimada: 64 MB de memoria en el dispositivo según el autor (Samsung Galaxy F62, 2021); el archivo cuantizado `.cact` ocupa 29,7 MB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y ejecución on-device, no para GPU de datacenter.
- Cabe en cualquier GPU de consumo e incluso en móviles de gama media; no requiere GPU dedicada.
- Opciones de despliegue: motor Cactus (paquete `cactus-compute` en Python, binario `cactus` para macOS/Linux/Windows, build WebAssembly para navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,8 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | WER FLEURS | WER DiarBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti Tamil | 55,9 M / 29,7 MB | Audio de cualquier longitud | 38,5 | 52,5 | Apache-2.0 | Hugging Face, motor Cactus |
| Whisper base | ~74 M / 81,8 MB | 30 s por ventana | 124,5 | 152,5 | MIT | Hugging Face, amplio ecosistema |
| IndicConformer Tamil | no disponible / 137,7 MB | No disponible | 27,8 | 58,7 | No disponible en la información | ONNX en Hugging Face |
| Thedal v11 | no disponible / 102,6 MB | No disponible | 42,2 | 70,1 | No comercial | ONNX en Hugging Face |

Shruti Tamil es el modelo más pequeño de la comparativa y el mejor en DiarBench con referencias en script latino para el inglés; IndicConformer Tamil gana en tamil leído (FLEURS y Kathbath) pero pierde en conversación con code-switching cuando se exige preservar el alfabeto latino.

## Limitaciones y advertencias

- Solo cubre tamil, inglés y tamil-inglés; para hindi o marathi hay que usar Shruti Hindi o Shruti Marathi.
- El autor documenta errores reales: palabras inglesas transcritas en escritura tamil (por ejemplo, "meter" como "மீட்டர்") y números mal reconocidos (150 como "மூத்தம்பது").
- En DiarBench, solo el 51,5 % de las palabras inglesas se escriben en latino, así que la mitad de los términos ingleses pueden aparecer en escritura tamil.
- El archivo fp32 `.safetensors` incluido no ha sido probado por el autor.
- La librería `cactus-compute` envía recuentos anónimos de uso por defecto; hay que definir `CACTUS_TELEMETRY=0` para desactivarlo.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo ASR, el riesgo principal es la inserción o sustitución de palabras, especialmente en audio ruidoso o con acento marcado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (IndicVoices, Kathbath, Vaani, LibriSpeech) si se redistribuye el modelo derivado.
- No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI; el despliegue depende del motor Cactus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-tamil
- Shruti Hindi (modelo base): https://huggingface.co/udgamlabs/Shruti
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Releases del binario Cactus: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en navegador: https://udgamlabs.com/models/shruti?lang=ta
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Código y ejemplos: https://github.com/udgamlabs/shruti
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Dolphin base: https://huggingface.co/DataoceanAI/dolphin-base
- Thedal v11: https://huggingface.co/Badri0510/Thedal-AED-Tamil-Tanglish-English-INT4-ConvINT8-ONNX
- IndicConformer Tamil: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ta-onnx
- deepdml whisper-tiny-ta: https://huggingface.co/deepdml/whisper-tiny-ta-mix-norm
- deepdml whisper-base-ta: https://huggingface.co/deepdml/whisper-base-ta-mix-norm
