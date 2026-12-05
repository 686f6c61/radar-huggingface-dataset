# udgamlabs/shruti-sanskrit

## Resumen

Shruti Sanskrit es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, especializado en sánscrito hablado y en habla mixta sánscrito-inglés. Con aproximadamente 56 millones de parámetros, forma parte de la familia Shruti, que agrupa un modelo pequeño por idioma. Deriva de Shruti Hindi, a su vez construido sobre Cactus Whistle (Apache-2.0) de Cactus Compute, y ha sido reentrenado íntegramente sobre voz en sánscrito e inglés, añadiendo 400 piezas de vocabulario sánscrito.

El modelo resuelve un problema concreto: transcribir sánscrito hablado en un dispositivo sin conexión, sin servidor y sin internet. Se distribuye como un único archivo de 29,7 MB con pesos en 4 bits y activaciones en 8 bits para el motor Cactus, e incluye además un archivo en precisión completa (fp32) no probado por el autor. La salida se produce en escritura devanagari para el sánscrito y en latín minúscula para las palabras en inglés, manteniendo el cambio de código dentro de una misma frase.

Es relevante por su perfil de despliegue: funciona en un teléfono, un portátil o un navegador mediante WebAssembly, con un consumo de memoria de unos 64 MB y una velocidad de transcripción aproximadamente 12 veces superior al tiempo real en un Samsung Galaxy F62 de 2021. El propio autor advierte que no es el modelo de sánscrito más preciso que ha medido y que alrededor de un tercio de las palabras fallan en sus dos pruebas, por lo que su propuesta de valor es la portabilidad offline, no la exactitud máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512) |
| Parametros totales | Aproximadamente 56M (55.722.313) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de 16 kHz de cualquier longitud) |
| Tipos de cuantizacion | 4 bits en pesos y 8 bits en activaciones (archivo .cact); incluye fp32 en safetensors |
| Idiomas soportados | Sánscrito hablado, inglés y sánscrito mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | .cact (motor Cactus, 29,7 MB) y safetensors (fp32, no probado) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de 8 capas en cada bloque y anchura 512, con unos 55,7 millones de parámetros. Se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi: Udgam Labs reentrenó todos los pesos sobre voz en sánscrito e inglés y amplió el vocabulario con 400 piezas específicas de sánscrito. La entrada es audio de 16 kHz de cualquier duración y la salida es texto, con detección automática del idioma y preservación del cambio de código.

Los datos de entrenamiento declarados incluyen los conjuntos ai4bharat/IndicVoices y openslr/librispeech_asr. El autor advierte que la partición de validación de IndicVoices comparte fuente con los datos de entrenamiento (aunque los hablantes y las frases estén separados), lo que favorece artificialmente las métricas sobre ese conjunto. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el propio motor Cactus, con despliegue nativo y en WebAssembly, y un perfil de cuantización mixta (4 bits en pesos, 8 bits en activaciones) que permite ejecución en dispositivo con unos 64 MB de memoria.

## Capacidades

- Transcripción de voz en sánscrito hablado, con salida en escritura devanagari.
- Transcripción de inglés con salida en latín minúscula.
- Manejo de cambio de código sánscrito-inglés dentro de la misma frase, manteniendo cada palabra en su escritura correspondiente.
- Detección automática del idioma de entrada, sin configuración manual.
- Procesamiento de audio de 16 kHz de cualquier longitud.
- Ejecución offline y en dispositivo: motor nativo (Mac, Android) y WebAssembly en navegador.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de clases y materiales didácticos de sánscrito: el modelo convierte audio de 16 kHz de cualquier duración en texto devanagari, adecuado para generar apuntes de cursos de gramática o literatura sánscrita en entornos sin conectividad.
- Aplicaciones móviles de aprendizaje de idiomas: al ocupar 29,7 MB y unos 64 MB de memoria, puede integrarse en apps Android o iOS que transcriban la pronunciación del alumno sin enviar audio a un servidor, preservando la privacidad.
- Herramientas web de transcripción en el navegador: la compilación WebAssembly del motor Cactus permite transcribir clips directamente en una página, como demuestra la demo de Udgam Labs, sin backend.
- Documentación de charlas y conferencias sobre indología: para grabaciones en sánscrito con términos técnicos en inglés, el cambio de código automático evita tener que separar manualmente los segmentos por idioma.
- Investigación lingüística de campo: permite transcribir entrevistas y grabaciones de hablantes de sánscrito en portátiles o dispositivos de bajo consumo durante trabajo de campo sin internet.
- Archivado y etiquetado de material oral: al procesar audio de cualquier longitud, sirve para generar transcripciones preliminares de colecciones de audio que luego un revisor humano corrige, dado el margen de error declarado de aproximadamente un tercio de las palabras.
- Prototipado de asistentes de voz para sánscrito: el motor nativo y su API en Python (`Whistle("shruti-sanskrit.cact")`) permiten integrar la transcripción en pipelines de voz locales antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %, menor es mejor), con los mismos clips y el mismo evaluador para todos los modelos. IndicVoices valid tiene 200 clips y DiarBench 55 turnos. Medido el 3 de noviembre de 2026 (Su-śrotā el 6 de noviembre de 2026).

| Modelo | Tamano de archivo | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, referencia nativa |
|---|---|---|---|---|
| Shruti Sanskrit | 29,7 MB | 30,9 | 32,3 | 38,1 |
| Whisper tiny | 43,5 MB | 617,4 | 522,9 | 528,1 |
| Whisper base | 81,8 MB | 440,6 | 367,7 | 374,7 |
| IndicConformer Sanskrit (int8) | 137,7 MB | 24,4 | 36,6 | 33,4 |
| Su-śrotā (int8 ONNX) | 187,5 MB | 38,7 | 43,8 | 41,8 |
| Whisper small | 264,5 MB | 443,3 | 367,4 | 369,4 |

El autor señala que IndicVoices valid comparte fuente con los datos de entrenamiento y por tanto favorece al modelo, y que DiarBench contiene solo 68 palabras en inglés de 637 de referencia, insuficiente para extraer conclusiones sobre habla mixta. En velocidad, el modelo transcribe aproximadamente 12 veces más rápido que el tiempo real en un Samsung Galaxy F62 de 2021.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el motor Cactus consume unos 64 MB de memoria en el dispositivo con el archivo de 29,7 MB.
- GPU recomendadas: no requiere GPU; se ha medido en CPU de un Mac, un Android (Samsung Galaxy F62) y Chrome en ese mismo teléfono.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles; no necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: motor Cactus nativo (binario `cactus` para cada plataforma, versión 4.1.0), paquete Python `cactus-compute` con la clase `Whistle`, y compilación WebAssembly para navegador.
- Latencia y throughput: aproximadamente 12 veces más rápido que el tiempo real en el Galaxy F62 citado; no se publican cifras de latencia absoluta ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER IndicVoices valid | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Sanskrit | ~56M | No disponible (audio de cualquier longitud) | 30,9 | Apache-2.0 | Hugging Face, motor Cactus, WASM |
| IndicConformer Sanskrit | No disponible | No disponible | 24,4 | No disponible en la informacion | Hugging Face (ONNX int8) |
| Su-śrotā | No disponible | No disponible | 38,7 | No disponible en la informacion | Hugging Face (ONNX int8) |
| Whisper small | 244M | 30 s por ventana | 443,3 | MIT (upstream) | Hugging Face, whisper.cpp |

Frente a IndicConformer Sanskrit, Shruti Sanskrit es menos preciso en IndicVoices valid (30,9 frente a 24,4) pero también en la referencia nativa de DiarBench (38,1 frente a 33,4), mientras que gana en la columna de inglés en inglés (32,3 frente a 36,6). Su ventaja diferencial es el tamano (29,7 MB frente a 137,7 MB) y la ejecución offline en dispositivo. Frente a Su-śrotā, Shruti obtiene mejor WER en IndicVoices valid y en la referencia nativa, con un archivo mucho menor. Los modelos Whisper quedan muy por detrás en sánscrito en estas pruebas.

## Limitaciones y advertencias

- El propio autor declara que no es el modelo de sánscrito más preciso que ha medido y que alrededor de un tercio de las palabras fallan en sus dos pruebas.
- No se han probado canto, verso ni recitación; solo habla cotidiana.
- Ningún lector nativo de sánscrito ha revisado las salidas del modelo.
- La partición IndicVoices valid comparte fuente con los datos de entrenamiento, lo que infla las métricas sobre ese conjunto.
- DiarBench contiene muy pocas palabras en inglés (68 de 637), insuficiente para evaluar con solidez el habla mixta.
- Los resultados pueden diferir entre el motor nativo y el de navegador: el mismo clip produjo "slide" en latín en el motor nativo y "स्लैड्" en devanagari en Chrome.
- El archivo fp32 en safetensors se incluye pero no ha sido probado por el autor.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; debe definirse `CACTUS_TELEMETRY=0` para desactivarlo.
- Riesgo de alucinación y de errores de segmentación de palabras, documentado en los propios ejemplos de la model card (por ejemplo, "कन्दुकः" transcrito como "कण्डुकः" y "पाणिनेरष्टाध्याय्यां" dividido en dos).
- Licencia Apache-2.0, que permite uso comercial; deben conservarse los avisos de copyright y atribución correspondientes.
- Solo cubre sánscrito e inglés; otros idiomas requieren sus propios modelos de la familia Shruti.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-sanskrit
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios del motor Cactus (versión 4.1.0): https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Demo en navegador: https://udgamlabs.com/models/shruti/sanskrit
- Código y ejemplos: https://github.com/udgamlabs/shruti/blob/main/docs/sanskrit.md
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Whisper small: https://huggingface.co/openai/whisper-small
- IndicConformer Sanskrit (ONNX int8): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-sa-onnx
- Su-śrotā (ONNX int8): https://huggingface.co/gnumanth/sushrota-sanskrit-asr-onnx
