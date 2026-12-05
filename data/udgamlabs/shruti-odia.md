# udgamlabs/shruti-odia

## Resumen

Shruti Odia es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado específicamente para transcribir audio en odia y en conversaciones que mezclan odia con inglés (code-switching), funcionando de forma totalmente offline en dispositivos de consumo. Con aproximadamente 56 millones de parámetros y un fichero de pesos de solo 29,7 MB en formato cuantizado de 4 bits, el modelo está pensado para ejecutarse en teléfonos móviles, portátiles y navegadores web mediante WebAssembly, sin necesidad de servidor ni conexión a internet.

El modelo pertenece a la familia Shruti de Udgam Labs, que cubre también hindi, marathi, tamil, bengalí, telugu y guyaratí. Shruti Odia se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi, con un reentrenamiento completo de los pesos sobre corpus abiertos de habla odia e inglesa y la adición de 700 piezas de vocabulario específicas del odia. Su propuesta de valor principal es el rendimiento en conversación real con mezcla de inglés, donde supera a modelos hasta 31 veces más grandes en la métrica de error de palabra cuando las referencias escriben los términos ingleses en alfabeto latino.

La relevancia actual del modelo radica en su combinación de tamaño extremadamente reducido, licencia permisiva Apache-2.0 y capacidad de despliegue en el dispositivo, lo que lo hace adecuado para aplicaciones de accesibilidad, transcripción en campo y asistentes de voz en regiones con conectividad limitada, donde el odia es lengua oficial y cuenta con más de 30 millones de hablantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512) |
| Parámetros totales | 55.875.913 (aproximadamente 56M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de cualquier longitud; ventana interna no especificada) |
| Tipos de cuantización | Pesos de 4 bits con activaciones de 8 bits en el motor Cactus; fichero fp32 completo incluido (no probado) |
| Idiomas soportados | Odia (or), inglés (en) y odia mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (motor Cactus, 29,7 MB) y `.safetensors` (fp32) |

## Arquitectura y entrenamiento

Shruti Odia es un transformer encoder-decoder compacto con 8 capas en cada bloque y una anchura de 512 dimensiones, sumando unos 55,9 millones de parámetros. La entrada es audio a 16 kHz de cualquier duración y la salida es texto: el odia se transcribe en escritura odia y las palabras inglesas se mantienen en minúsculas latinas, reflejando cómo escriben realmente los hablantes bilingües. El modelo se inicializa desde Shruti Hindi, que a su vez deriva de Cactus Whistle (Apache-2.0), y se reentrena por completo sobre corpus de habla odia e inglesa, con la incorporación de 700 piezas de vocabulario odia al tokenizador.

Los datos de entrenamiento provienen de conjuntos abiertos: ai4bharat/IndicVoices, ai4bharat/Kathbath, SPRINGLab/SPRING_INX_Odia_R1, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el número exacto de tokens de audio ni la composición porcentual del dataset, ni especifica si se aplicaron técnicas de RLHF o DPO; se trata de un modelo ASR supervisado, por lo que el ajuste fino se realiza sobre pares audio-transcripción. La innovación técnica destacable es la integración con el motor Cactus, que permite inferencia nativa y en WebAssembly con cuantización de 4 bits en pesos y 8 bits en activaciones, logrando un fichero de 29,7 MB que cabe en memoria móvil y transcribe 10,3 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021 usando 64 MB de memoria.

## Capacidades

- Transcripción de voz a texto en odia, con salida en escritura odia.
- Reconocimiento de palabras y frases en inglés dentro de audio odia, manteniéndolas en alfabeto latino (code-switching odia-inglés).
- Detección automática del idioma de la entrada (odia o inglés) sin configuración manual.
- Procesamiento de audio de cualquier longitud a 16 kHz.
- Ejecución totalmente offline en el dispositivo, sin servidor ni conexión a internet.
- Despliegue nativo en Mac, Android y en navegador web mediante WebAssembly.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo ASR puro.
- No dispone de modo thinking, visión ni audio generativo; solo transcribe audio a texto.

## Casos de uso

- Transcripción de reuniones y conversaciones bilingües odia-inglés: el modelo maneja code-switching de forma nativa y mantiene los términos ingleses en alfabeto latino, lo que facilita la lectura a hablantes que alternan ambos idiomas en contextos laborales y académicos.
- Asistentes de voz en aplicaciones móviles sin conectividad: con solo 29,7 MB y 64 MB de memoria en un Galaxy F62, puede integrarse en apps Android para dictado y comandos de voz en zonas rurales con cobertura limitada.
- Subtitulado y transcripción en navegador: la build WebAssembly del motor Cactus permite transcribir audio directamente en una página web sin enviar datos a servidores externos, útil para herramientas de accesibilidad y privacidad.
- Documentación clínica y administrativa en odia: profesionales que dictan notas en odia con terminología inglesa pueden transcribir en el dispositivo, reduciendo la dependencia de infraestructura cloud y cumpliendo requisitos de privacidad.
- Educación y aprendizaje de idiomas: estudiantes que practican odia o inglés pueden obtener transcripciones inmediatas de su pronunciación, con la ventaja de que el modelo refleja la mezcla real de ambos idiomas en la escritura.
- Periodismo y trabajo de campo: reporteros que graban entrevistas en odia con préstamos ingleses pueden transcribir in situ desde un portátil o teléfono, sin conexión y con un fichero de modelo que cabe en cualquier dispositivo.
- Atención al cliente en kioscos o terminales locales: integración en puntos de atención presencial para transcribir consultas habladas en odia e inglés y derivarlas a un sistema de gestión, todo sin salida a internet.

## Benchmarks y rendimiento

Resultados de tasa de error de palabra (WER, %, menor es mejor), medidos el 2 de noviembre de 2026 con los mismos clips y evaluador para todos los modelos; Shruti Odia evaluado en su motor on-device sobre un Mac. FLEURS y Kathbath tienen 200 clips cada uno; DiarBench, 196 turnos.

| Modelo | Tamaño de fichero | FLEURS (lectura) | Kathbath test-unknown (lectura) | DiarBench, inglés en inglés (conversación, held out) | DiarBench, referencia nativa |
|---|---|---|---|---|---|
| Shruti Odia | 29,7 MB | 39,5 | 32,5 | 36,2 | 49,2 |
| Dolphin base (int8) | 103,7 MB | 68,1 | 52,7 | 97,5 | 99,4 |
| IndicConformer Odia (int8) | 137,7 MB | 25,9 | 21,1 | 49,9 | 40,7 |
| Dolphin small (int8) | 249,7 MB | 71,1 | 40,4 | 99,9 | 99,9 |
| SraVaani-1.0 | 908,8 MB | 22,1 | 21,4 | 43,4 | 34,9 |

DiarBench es conversación real con mezcla de inglés: 196 turnos de 37 conversaciones, 5.859 palabras de referencia, 1.459 de ellas en inglés. La columna "inglés en inglés" evalúa contra referencias que escriben las palabras inglesas en alfabeto latino, como hace Shruti Odia. En lectura de odia (FLEURS y Kathbath) y en DiarBench con referencia nativa, IndicConformer Odia y SraVaani-1.0 obtienen mejor WER que Shruti Odia. Whisper no incluye odia en su lista de idiomas, por lo que no aparece en la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 64 MB de memoria en el dispositivo con el motor Cactus y pesos de 4 bits, según la medición en un Samsung Galaxy F62.
- Fichero de modelo: 29,7 MB en formato `.cact`; el fichero fp32 en safetensors ocupa más y no ha sido probado por el autor.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de teléfonos Android, Mac y navegadores. No se especifican requisitos para A100, H100 o RTX 4090 porque el modelo está orientado a dispositivo.
- Cabe en cualquier GPU de consumo y en la mayoría de dispositivos móviles; no se necesita aceleración dedicada.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute`, binario `cactus` para línea de comandos y build `wasm/` para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 10,3 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021 con 64 MB de memoria; no se publican cifras de latencia absoluta ni throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER DiarBench (inglés en inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Odia | ~56M | no disponible | 36,2 | Apache-2.0 | Hugging Face, motor Cactus, WebAssembly |
| IndicConformer Odia | ~5x Shruti (no disponible exacto) | no disponible | 49,9 | no disponible en la información | ONNX en Hugging Face |
| SraVaani-1.0 | ~31x Shruti (no disponible exacto) | no disponible | 43,4 | no disponible en la información | Hugging Face (ARTPARK-IISc) |
| Dolphin base | no disponible | no disponible | 97,5 | no disponible en la información | Hugging Face (DataoceanAI) |

Shruti Odia es el más pequeño de la comparativa (29,7 MB frente a 103,7 MB, 137,7 MB, 249,7 MB y 908,8 MB) y el mejor en DiarBench con inglés en alfabeto latino, el escenario de code-switching real. En lectura de odia pura, IndicConformer Odia y SraVaani-1.0 son más precisos. La licencia Apache-2.0 de Shruti Odia es la única confirmada como permisiva en esta tabla; para el resto no se dispone de ese dato en la información proporcionada.

## Limitaciones y advertencias

- En lectura de odia (FLEURS 39,5 y Kathbath 32,5) es menos preciso que IndicConformer Odia (25,9 y 21,1) y que SraVaani-1.0 (22,1 y 21,4); no es la mejor opción para transcripción de texto leído o formal.
- En DiarBench con referencia nativa (49,2) también queda por detrás de IndicConformer Odia (40,7) y SraVaani-1.0 (34,9), es decir, cuando la referencia escribe los términos ingleses en escritura odia.
- La model card documenta errores reales en producción: "Cyclone" transcrito como ସାଇଟ୍ରୋନର y "ମହମବତୀ" (velas) como ମହମ୍ମଦୀ; el riesgo de alucinación y de sustituciones léxicas en términos poco frecuentes es relevante.
- Solo cubre odia e inglés; no soporta hindi, marathi, tamil, bengalí, telugu ni guyaratí, que requieren los otros miembros de la familia Shruti.
- El fichero fp32 en safetensors se incluye pero el autor indica que no lo ha probado; no hay garantías de comportamiento en ese formato.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; es necesario definir `CACTUS_TELEMETRY=0` para desactivarlo, lo que puede ser un requisito en entornos con políticas de privacidad estrictas.
- No se detallan sesgos demográficos, acentos o variedades dialectales del odia cubiertas; la evaluación se limita a FLEURS, Kathbath y DiarBench, por lo que el rendimiento en otros dominios o acentos no está caracterizado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Cactus Whistle y Shruti Hindi también son Apache-2.0; conviene verificar las condiciones de los datasets de entrenamiento (IndicVoices, Kathbath, SPRING, Vaani, LibriSpeech) para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-odia
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en navegador: https://udgamlabs.com/models/shruti/odia
- Código y ejemplos (documentación de odia): https://github.com/udgamlabs/shruti/blob/main/docs/odia.md
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Shruti Tamil: https://huggingface.co/udgamlabs/shruti-tamil
- Shruti Bengali: https://huggingface.co/udgamlabs/shruti-bengali
- Shruti Telugu: https://huggingface.co/udgamlabs/shruti-telugu
- Shruti Gujarati: https://huggingface.co/udgamlabs/shruti-gujarati
- Cactus Whistle (modelo base original): https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios del motor Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Dolphin base (comparativa): https://huggingface.co/DataoceanAI/dolphin-base
- Dolphin small (comparativa): https://huggingface.co/DataoceanAI/dolphin-small
- IndicConformer Odia ONNX (comparativa): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-or-onnx
- SraVaani-1.0 (comparativa): https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
