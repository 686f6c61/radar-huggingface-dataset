# udgamlabs/shruti-tamil

## Resumen

Shruti Tamil es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, especializado en tamil y en habla mezclada tamil-inglés (code-switching). Con 55,9 millones de parámetros y un fichero de pesos de 29,7 MB en cuantización de 4 bits, está diseñado para inferencia totalmente offline en dispositivos de consumo, desde teléfonos Android hasta navegadores web mediante WebAssembly. Forma parte de la familia Shruti, junto a las variantes de hindi y maratí, y se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi, con todos los pesos reentrenados sobre corpus abiertos de tamil e inglés.

El modelo resuelve un problema concreto: la transcripción de conversaciones reales en tamil que intercalan palabras en inglés, un fenómeno habitual en contextos laborales y cotidianos de Tamil Nadu. A diferencia de aproximaciones que transliteran el inglés a escritura tamil, Shruti Tamil mantiene las palabras inglesas en alfabeto latino, reflejando cómo escriben realmente los hablantes. Su arquitectura es un encoder-decoder de 8 capas por bloque con anchura 512, con un vocabulario ampliado en 700 piezas específicas de tamil.

Su relevancia actual radica en la combinación de tamaño reducido, precisión competitiva en su clase de tamaño y despliegue sin servidor. Según las mediciones del autor, en un Samsung Galaxy F62 de 2021 transcribe 10,8 veces más rápido que tiempo real consumiendo 64 MB de memoria, lo que lo sitúa como una opción viable para aplicaciones de accesibilidad, notas de voz y asistentes locales sin conexión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas encoder + 8 capas decoder, anchura 512) |
| Parámetros totales | 55,9 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de cualquier longitud según la model card) |
| Tipos de cuantización | 4 bits pesos / 8 bits activaciones (formato Cactus); fp32 incluido sin probar |
| Idiomas soportados | Tamil (ta), inglés (en), tamil mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (29,7 MB, 4-bit/8-bit) y `.safetensors` (fp32) |

## Arquitectura y entrenamiento

Shruti Tamil es un transformer encoder-decoder de 55,9 M de parámetros con 8 capas en el encoder y 8 en el decoder, anchura 512. Deriva de Cactus Whistle (Apache-2.0) a través de Shruti Hindi: Udgam Labs reentrenó todos los pesos sobre corpus abiertos de habla tamil e inglesa y añadió 700 piezas de vocabulario específicas de tamil. Los datos de entrenamiento provienen de IndicVoices (AI4Bharat), Kathbath (AI4Bharat), SPRING_INX_Tamil_R1 y R2 (SPRINGLab), Vaani-transcription-part (ARTPARK-IISc) y LibriSpeech ASR (OpenSLR). La model card no detalla el número total de tokens ni la composición exacta del dataset, ni menciona fases de RLHF o DPO.

La innovación principal no reside en la arquitectura sino en el pipeline de despliegue: el motor Cactus (Apache-2.0) ejecuta el modelo en macOS, Linux, Windows, Android, iOS y WebAssembly con cuantización de 4 bits en pesos y 8 bits en activaciones. El modelo acepta audio de 16 kHz de cualquier duración y detecta automáticamente si el habla es tamil o inglesa, produciendo tamil en escritura tamil e inglés en latín minúscula. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en tamil, con salida en escritura tamil.
- Reconocimiento de habla en inglés, con salida en alfabeto latino.
- Manejo de code-switching tamil-inglés: mantiene las palabras inglesas en latín en lugar de transliterarlas.
- Detección automática del idioma del audio sin configuración previa.
- Procesamiento de audio de cualquier longitud a 16 kHz.
- Inferencia offline en dispositivo: macOS, Linux, Windows, Android, iOS y WebAssembly.
- Ejecución en navegador web sin servidor ni conexión a internet.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Notas de voz en aplicaciones móviles: el modelo transcribe grabaciones de reuniones o conversaciones en tamil con palabras en inglés intercaladas, ejecutándose en el propio teléfono con 64 MB de memoria y sin enviar audio a ningún servidor, lo que preserva la privacidad.
- Subtitulado local de vídeo y pódcast: al procesar audio de cualquier longitud y transcribir 10,8 veces más rápido que tiempo real en un Galaxy F62, permite generar subtítulos en tamil para contenido grabado sin infraestructura de servidor.
- Asistentes de voz embebidos: integrado mediante el motor Cactus en Android o iOS, puede convertir comandos de voz en tamil en texto para su procesamiento posterior por un sistema de intenciones, funcionando sin conectividad.
- Aplicaciones web de transcripción en el navegador: la compilación WebAssembly del motor Cactus permite ofrecer un servicio de transcripción tamil-inglés dentro de una página web sin backend, útil para herramientas de accesibilidad o formularios por voz.
- Documentación clínica o legal en contextos bilingües: profesionales que dictan en tamil con terminología inglesa pueden transcribir sus notas en local, manteniendo la terminología técnica en latín tal como la escriben.
- Investigación lingüística sobre code-switching: el modelo sirve como referencia para estudiar cómo los hablantes mezclan tamil e inglés, ya que su salida refleja la convención de escritura real y permite comparar con otros sistemas.
- Digitalización de archivos de audio comunitarios: organizaciones que conservan entrevistas o testimonios en tamil pueden transcribirlos en equipos de consumo sin depender de servicios en la nube.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor), 200 clips por conjunto, mismos clips y scorer para todos los modelos; Shruti Tamil medido en su motor on-device sobre un Mac, el 2 de noviembre de 2026.

| Modelo | Tamaño | FLEURS (lectura) | Kathbath test-unknown (lectura) | DiarBench (conversación, held out) |
|---|---|---|---|---|
| Shruti Tamil | 29,7 MB | 38,5 | 33,2 | 52,5 |
| Whisper tiny | 43,5 MB | 226,7 | 239,6 | 244,8 |
| Whisper base | 81,8 MB | 124,5 | 108,8 | 152,5 |
| Dolphin base (int8) | 103,7 MB | 71,9 | 65,0 | 92,4 |
| Thedal v11 (INT4/ConvINT8, licencia no comercial) | 102,6 MB | 42,2 | 38,1 | 70,1 |
| IndicConformer Tamil (int8) | 137,7 MB | 27,8 | 25,0 | 58,7 |
| deepdml whisper-tiny-ta (fp32) | 151,1 MB | 47,9 | 45,6 | 90,3 |
| deepdml whisper-base-ta (fp32) | 290,4 MB | 38,7 | 39,1 | 81,1 |

Datos adicionales reportados por el autor: Shruti Tamil escribe el 51,5% de las palabras inglesas de DiarBench en alfabeto latino, frente al 8% o menos de todos los demás modelos comparados. Con referencias que escriben el inglés en escritura tamil, IndicConformer Tamil obtiene 51,4 frente a 62,2 de Shruti Tamil, y SraVaani-1.0 (908,8 MB) obtiene 44,0.

## Requisitos de hardware

- VRAM/memoria estimada: 64 MB de memoria en dispositivo durante la inferencia con el fichero de 29,7 MB en 4 bits.
- GPU recomendadas: no requiere GPU; el motor Cactus está pensado para CPU en macOS, Linux, Windows, Android, iOS y WebAssembly.
- Cabe en cualquier GPU de consumo y en dispositivos móviles; no se documentan requisitos de GPU dedicada.
- Opciones de despliegue: motor Cactus (`pip install cactus-compute`), binario `cactus` para línea de comandos, build WebAssembly para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,8 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021. No se publican cifras de latencia absoluta ni throughput en otros dispositivos.
- El paquete `cactus-compute` envía contadores de uso anónimos por defecto; se desactivan con `CACTUS_TELEMETRY=0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Licencia | WER DiarBench | Contexto |
|---|---|---|---|---|---|---|
| Shruti Tamil | 55,9 M | 29,7 MB | ta, en, code-switching | Apache-2.0 | 52,5 | Audio de cualquier longitud |
| Whisper base | 74 M (aprox.) | 81,8 MB | Multilingüe | MIT | 152,5 | 30 s por ventana |
| IndicConformer Tamil (int8) | No disponible | 137,7 MB | ta | No disponible | 58,7 | No disponible |
| deepdml whisper-base-ta (fp32) | 74 M (aprox.) | 290,4 MB | ta, en | No disponible | 81,1 | 30 s por ventana |

Shruti Tamil destaca por su tamaño reducido y su manejo del code-switching con salida en alfabeto latino para el inglés. IndicConformer Tamil obtiene mejor WER en lectura (FLEURS y Kathbath) pero peor en conversación con referencias en latín, y ocupa casi cinco veces más espacio. Whisper base y sus fine-tunes para tamil quedan muy por detrás en todas las métricas pese a ser mayores.

## Limitaciones y advertencias

- El WER en conversación (DiarBench) es del 52,5%, lo que implica que aproximadamente la mitad de las palabras se transcriben mal en habla espontánea con mezcla de idiomas.
- La model card documenta errores reales: palabras inglesas como "meter" pueden aparecer en escritura tamil, y números como நூத்தம்பது (150) pueden confundirse con மூத்தம்பது.
- El rendimiento cae notablemente en habla conversacional frente a habla leída (38,5 en FLEURS frente a 52,5 en DiarBench).
- Solo cubre tamil e inglés; para hindi o maratí existen modelos separados de la misma familia.
- El fichero fp32 en safetensors se incluye pero el autor indica que no lo ha probado.
- No se han documentado sesgos específicos, pero al entrenarse sobre corpus abiertos de AI4Bharat, SPRINGLab, ARTPARK-IISc y LibriSpeech puede heredar los sesgos de esos datasets en cuanto a acento, género o registro.
- Riesgo de alucinación: en ASR, el equivalente son inserciones de texto no presente en el audio; la model card señala que Whisper añade palabras hasta superar el 100% de WER, pero no cuantifica este fenómeno en Shruti Tamil.
- La licencia Apache-2.0 permite uso comercial, pero el paquete `cactus-compute` envía telemetría anónima por defecto, lo que conviene desactivar en entornos de producción.
- El modelo depende del motor Cactus; no se documenta compatibilidad con otros runtimes de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-tamil
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Demo en navegador: https://udgamlabs.com/models/shruti?lang=ta
- Código y ejemplos: https://github.com/udgamlabs/shruti
- Binarios de Cactus: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Dolphin base: https://huggingface.co/DataoceanAI/dolphin-base
- Thedal v11: https://huggingface.co/Badri0510/Thedal-AED-Tamil-Tanglish-English-INT4-ConvINT8-ONNX
- IndicConformer Tamil: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ta-onnx
- deepdml whisper-tiny-ta: https://huggingface.co/deepdml/whisper-tiny-ta-mix-norm
- deepdml whisper-base-ta: https://huggingface.co/deepdml/whisper-base-ta-mix-norm
