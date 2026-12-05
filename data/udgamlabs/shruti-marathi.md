# udgamlabs/shruti-marathi

## Resumen

Shruti Marathi es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, especializado en transcribir audio en marathi, inglés y habla mixta marathi-inglés (code-switching). Se distribuye como un archivo de 29,7 MB con pesos cuantizados a 4 bits y activaciones de 8 bits, diseñado para ejecutarse íntegramente en el dispositivo, sin conexión a internet y sin servidor. Es el miembro marathi de la familia Shruti, junto a Shruti Hindi.

El modelo parte de Shruti Hindi (a su vez construido sobre Cactus Whistle, de Cactus Compute, ambos con licencia Apache-2.0). Udgam Labs reentrenó todos los pesos sobre corpus abiertos de habla marathi e inglesa y añadió 400 piezas de vocabulario marathi. La arquitectura es un transformer encoder-decoder de 55,7 millones de parámetros (8 capas de encoder y 8 de decoder, anchura 512), una escala muy reducida que lo sitúa en la categoría de modelos ASR ultraligeros.

Su relevancia actual radica en la combinación de tres factores poco frecuentes en ASR de código abierto: un tamaño inferior a 30 MB, ejecución offline multiplataforma (macOS, Linux, Windows, Android, iOS y WebAssembly) y un rendimiento en marathi que supera a modelos entre 3 y 5 veces más grandes en dominios conversacionales y espontáneos. Según las mediciones del autor, en un Samsung Galaxy F62 de 2021 transcribe 12 veces más rápido que el tiempo real consumiendo 64 MB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas encoder + 8 capas decoder, anchura 512) |
| Parametros totales | 55,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de 16 kHz de cualquier longitud) |
| Tipos de cuantizacion | 4 bits en pesos y 8 bits en activaciones (archivo `.cact`); se incluye un archivo fp32 en safetensors sin probar |
| Idiomas soportados | Marathi (devanagari), inglés y marathi mezclado con inglés; no soporta hindi |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (motor Cactus) y `.safetensors` (fp32) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de 55,7 millones de parámetros con 8 capas en cada bloque y dimensión de modelo de 512. Toma audio de 16 kHz de longitud arbitraria como entrada y produce texto: marathi en escritura devanagari y palabras inglesas en latín en minúsculas, reflejando cómo escriben realmente los hablantes bilingües. La decodificación es automática en cuanto a detección de idioma.

El entrenamiento parte de Shruti Hindi y aplica un reentrenamiento completo de los pesos sobre corpus abiertos de habla marathi e inglesa: ai4bharat/IndicVoices, ai4bharat/Kathbath, SPRINGLab/SPRING_INX_Marathi_R1 y R2, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. Además del reentrenamiento, se amplió el vocabulario con 400 piezas específicas del marathi. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos no están disponibles. La innovación principal no es arquitectónica sino de despliegue: la integración con el motor Cactus, que permite ejecutar el mismo archivo de pesos en CPU de escritorio, móvil y navegador mediante WebAssembly, con un modo de transcripción en streaming palabra a palabra.

## Capacidades

- Transcripción de voz a texto en marathi, inglés y habla mixta marathi-inglés con detección automática de idioma.
- Salida en devanagari para marathi y en latín minúsculas para términos ingleses, sin transliterar el inglés.
- Procesamiento de audio de 16 kHz de cualquier duración.
- Modo de streaming en vivo, palabra a palabra, mediante el flag `--audio-stream` del motor de línea de comandos.
- Ejecución totalmente offline en macOS, Linux, Windows, Android, iOS y WebAssembly.
- Integración en aplicaciones móviles mediante la biblioteca C del motor (`cactus.h`).
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada más allá de la transcripción; es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado y transcripción de reuniones en marathi: el modelo procesa audio de cualquier longitud y alterna marathi e inglés sin configuración, lo que encaja con reuniones técnicas donde los términos en inglés se intercalan con el marathi.
- Dictado por voz en aplicaciones móviles offline: al ocupar 29,7 MB y ejecutarse con 64 MB de memoria, puede empaquetarse dentro de una app Android o iOS y funcionar sin conexión, útil en zonas con conectividad limitada.
- Atención al cliente en centros de llamadas: el modelo obtiene un 42,9 % de WER en SPRING-INX (llamadas telefónicas), el mejor resultado de su categoría de tamaño, lo que permite transcribir conversaciones reales para análisis de calidad o generación de actas.
- Transcripción en el navegador sin backend: la build WebAssembly permite ofrecer dictado o subtitulado en una página web sin enviar audio a ningún servidor, relevante para requisitos de privacidad y cumplimiento.
- Accesibilidad para hablantes de marathi: subtitulado en tiempo real de vídeos, clases o eventos con mezcla de marathi e inglés, ejecutado localmente en el portátil del usuario.
- Procesamiento por lotes de archivos de audio en servidores de bajos recursos: al ser un modelo de 55,7 M de parámetros, puede ejecutarse en CPU sin GPU y procesar grandes volúmenes de grabaciones (entrevistas, encuestas de campo) a un coste computacional mínimo.
- Investigación lingüística sobre code-switching marathi-inglés: el modelo sirve como línea base ligera para estudiar fenómenos de alternancia de código en habla espontánea, con un WER de 32,2 % en Vaani.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor), 200 clips por conjunto, medidos por el autor entre el 30 de octubre y el 2 de noviembre de 2026 con el mismo normalizador y evaluador para todos los modelos.

| Modelo | Tamano | FLEURS (leido) | Kathbath (leido) | DiarBench (conversacion) | IndicVoices | SPRING-INX (llamadas) | Vaani (espontaneo) |
|---|---|---|---|---|---|---|---|
| Shruti Marathi | 29,7 MB | 29,9 | 24,5 | 38,2 | 22,2 | 42,9 | 32,2 |
| Whisper tiny | 44 MB | 273,1 | 278,1 | 373,9 | 321,8 | 375,6 | 338,7 |
| Whisper base | 82 MB | 177,9 | 193,2 | 402,9 | 450,2 | 420,6 | 412,3 |
| Dolphin base (int8) | 103,7 MB | 71,6 | 74,0 | 97,0 | 95,8 | 96,2 | 94,4 |
| marathi-conformer-33m-moe (fp32) | 136,7 MB | 41,0 | 32,2 | 76,7 | 66,0 | 77,3 | 64,0 |
| IndicConformer Marathi (int8) | 137,7 MB | 22,4 | 14,1 | 41,5 | 27,6 | 53,0 | 44,0 |

Shruti Marathi lidera en los cuatro conjuntos conversacionales y espontáneos (DiarBench, IndicVoices, SPRING-INX y Vaani) pese a ser el modelo más pequeño de la comparativa. En habla leída (FLEURS y Kathbath) queda por detrás de IndicConformer Marathi, que es aproximadamente 5 veces más grande.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo consume 64 MB de memoria en el dispositivo según el autor.
- GPU recomendadas: no aplica; la inferencia está pensada para CPU. Puede ejecutarse en cualquier GPU, pero no se han publicado cifras de rendimiento en GPU.
- GPU de consumo: irrelevante para el caso de uso; funciona en CPU de móviles, portátiles y navegadores.
- Despliegue: motor Cactus (binario de línea de comandos, paquete Python `cactus-compute`, biblioteca C para Android/iOS y build WebAssembly). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12 veces más rápido que el tiempo real en un Samsung Galaxy F62 de 2021; no se han publicado cifras de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio en dominios conversacionales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Marathi | 55,7 M | Audio de cualquier longitud | Mejor de la comparativa (22,2-42,9 %) | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Marathi | No disponible (137,7 MB int8) | No disponible | 27,6-53,0 % | No disponible en la informacion proporcionada | Hugging Face (ONNX) |
| marathi-conformer-33m-moe | 33 M (MoE) | No disponible | 64,0-77,3 % | No disponible en la informacion proporcionada | Hugging Face |
| Whisper base | 74 M | 30 s por ventana | 402,9-450,2 % | MIT (no indicado en la ficha) | Hugging Face, OpenAI |

Shruti Marathi es el único de la comparativa con licencia Apache-2.0 confirmada y ejecución nativa en WebAssembly y móvil. IndicConformer Marathi es más preciso en habla leída pero no ofrece cifras de despliegue en dispositivo en la información disponible.

## Limitaciones y advertencias

- No soporta hindi: para ese idioma debe usarse Shruti Hindi, el modelo base de esta variante.
- El rendimiento en habla leída es inferior al de modelos más grandes como IndicConformer Marathi, con diferencias de 7,5 puntos en FLEURS y 10,4 en Kathbath.
- El WER en llamadas telefónicas (42,9 %) y en habla espontánea (32,2 %) sigue siendo alto en términos absolutos; no es adecuado para transcripción de precisión sin revisión humana.
- El paquete Python `cactus-compute` envía contadores de uso anónimos por defecto; debe desactivarse con `CACTUS_TELEMETRY=0` en entornos con requisitos de privacidad. El motor de línea de comandos y la build WebAssembly no realizan llamadas de red.
- El archivo fp32 en safetensors se incluye pero el autor indica que no lo ha probado.
- La model card no documenta sesgos lingüísticos, tasas de alucinación ni comportamiento con acentos regionales del marathi; no hay datos disponibles sobre estos aspectos.
- Los benchmarks son mediciones del propio autor, no evaluaciones independientes; conviene tratarlos con cautela.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan las licencias de los corpus de entrenamiento más allá de ser "abiertos".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-marathi
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Demo en navegador: https://udgamlabs.com/models/shruti?lang=mr
- Código y ejemplos: https://github.com/udgamlabs/shruti
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Dolphin base: https://huggingface.co/DataoceanAI/dolphin-base
- marathi-conformer-33m-moe: https://huggingface.co/rimrafadii/marathi-conformer-33m-moe
- IndicConformer Marathi: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-mr-onnx
