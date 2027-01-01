# rjxl/qwen3-tts-0.6b-encoders-litert

## Resumen

`rjxl/qwen3-tts-0.6b-encoders-litert` es un repositorio de conversión comunitaria que empaqueta en formato LiteRT (`.tflite`) los dos codificadores que necesita el modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base para la clonación de voz en dispositivo. En concreto incluye el `speaker_encoder` (ECAPA-TDNN, ~36 MB), que produce un x-vector de 1024 dimensiones a partir de audio de referencia, y el `codec_encoder` (~220 MB), que convierte la onda de audio en códigos discretos de 16 codebooks extraídos del tokenizador `Qwen3-TTS-Tokenizer-12Hz`.

Los codificadores originales pertenecen al equipo Qwen de Alibaba y se distribuyen bajo licencia Apache 2.0; este repositorio es una conversión no oficial de sus pesos, reimplementada en PyTorch y exportada con `litert-torch`. Su relevancia radica en que el paquete `litert-community/Qwen3-TTS-12Hz-0.6B-Base` permitía sintetizar voz en el dispositivo pero solo con una voz predefinida (`demo_speaker`), sin forma de clonar una voz nueva; estos dos grafos cubren precisamente ese hueco y completan la cadena de clonación en local.

Los modelos soportan diez idiomas (inglés, chino, japonés, coreano, español, francés, alemán, italiano, portugués y ruso) y trabajan con voces de referencia en modo x-vector o en modo en contexto (audio más transcripción). Son piezas de infraestructura, no un modelo de generación de texto, y por tanto su utilidad depende de acompañarlos al talker, el MTP drafter y el decodificador del códec de dicha colección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Speaker encoder tipo ECAPA-TDNN (x-vector) y codec encoder de tokenizador de audio neural (16 codebooks); ambos convertidos a graphs LiteRT |
| Parámetros totales | No disponible (no se declara número de parámetros; el repo ocupa 0.3 GB y los ficheros pesan ~36 MB y ~220 MB en fp32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (encoder de audio); buckets de entrada fijos de 3/6/10 s para el speaker encoder y de 4/8 s (96 000/192 000 muestras) para el codec encoder |
| Tipos de cuantización | Sin cuantización: todos los pesos en fp32 |
| Idiomas soportados | en, zh, ja, ko, es, fr, de, it, pt, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT); archivos `speaker_encoder.tflite` y `codec_encoder.tflite` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: vecheria a partir de los pesos originales en safetensors de `Qwen/Qwen3-TTS-12Hz-0.6B-Base` y `Qwen/Qwen3-TTS-Tokenizer-12Hz`. El `speaker_encoder` sigue la arquitectura ECAPA-TDNN del checkpoint Base y devuelve un embedding de 1024 dimensiones por ventana de referencia; su front-end log-mel (24 kHz mono, `n_fft` 1024, ventana Hann periódica, `hop` 256, 128 bandas mel Slaney de 0 a 12 kHz y `log(max(x, 1e-5))`) no está incluido en el grafo y debe calcularse en el host. El `codec_encoder` es la mitad codificadora del `Qwen3-TTS-Tokenizer-12Hz`: procesa la forma de onda a 24 kHz en tramas de 1920 muestras (12,5 Hz) y conserva los 16 primeros codebooks (1 semántico y 15 acústicos), que es lo que consume el talker de 12 Hz.

La conversión se realizó reimplementando ambos módulos en PyTorch (siguiendo `qwen_tts/core/models/modeling_qwen3_tts.py` y el Mimi de `transformers`, sin dependencia de `transformers`) y exportando con `litert-torch`. Dado que `litert-torch` no mantiene el eje temporal dinámico, cada grafo expone una firma por longitud fija de entrada: `frames_281`, `frames_562` y `frames_937` para el speaker encoder (3, 6 y 10 s) y `samples_96000` y `samples_192000` para el codec encoder (4 y 8 s). No se especifican los datos de entrenamiento, tokens vistos, composición del dataset ni si hubo RLHF o DPO; esa información corresponde a las model cards de los modelos originales de Qwen, no a este repositorio.

## Capacidades

- Extracción de x-vector de 1024 dimensiones a partir de audio de referencia para clonación de voz en modo `x_vector_only_mode=True` (solo audio).
- Codificación de audio de referencia y su transcripción en códigos de 16 codebooks para clonación en modo en contexto (`x_vector_only_mode=False`).
- Soporte de diez idiomas: inglés, chino, japonés, coreano, español, francés, alemán, italiano, portugués y ruso.
- Ejecución en dispositivo mediante LiteRT/TFLite, con firmas por bucket de longitud fija.
- Integración con el talker, el MTP drafter y el decodificador del códec de `litert-community/Qwen3-TTS-12Hz-0.6B-Base`.
- Uso desde la aplicación de referencia `litert-super-app`, que localiza los grafos en `~/.litert-lm/models/qwen3-tts-0.6b/` o los importa desde la tarjeta "Clone a voice".

## Casos de uso

- Clonación de voz en aplicaciones móviles o de escritorio sin conexión: el `speaker_encoder` produce el x-vector de la voz del usuario y el talker lo consume igual que la voz `demo_speaker`, de modo que todo el proceso ocurre en el dispositivo sin subir audio a servidores.
- Asistentes de voz personalizados: un usuario graba unos segundos de su propia voz y el sistema la utiliza de forma consistente en todas las respuestas generadas por Qwen3-TTS-12Hz-0.6B-Base en los diez idiomas soportados.
- Locución de contenido corto en aplicaciones de lectura: la cadena completa (encoders, talker, MTP y decodificador) puede leer textos recibidos de aplicaciones de noticias o correo en la voz clonada del usuario, con latencia local.
- Procesado de audio en pipelines de terceros: con `codec_encoder`, se obtienen códigos alineados con la transcripción de referencia, lo que permite a herramientas propias construir el prompt en contexto que espera el talker en lugar de usar el modo solo-audio.
- Integración de TTS en el framework LiteRT: proyectos que ya despliegan modelos de lenguaje LiteRT en Flutter o Dart pueden añadir voz con un flujo similar al de `litert-super-app` usando los ejemplos de Dart (`speaker_encoder.dart`, `codec_encoder.dart`, `qwen3_icl.dart`) como referencia.
- Investigación sobre sistemas de voz en el dispositivo: sirve como punto de partida para comparar la calidad de la clonación en modo x-vector frente al modo en contexto sin depender de servicios en la nube.
- Prototipado educativo: el código de la aplicación y los scripts de exportación (`export_qwen3_speaker_encoder.py` y `export_qwen3_codec_encoder.py`) permiten reproducir la conversión a LiteRT de subredes de un modelo de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de verificación con valores marcados como pendientes (coseno entre la reimplementación en PyTorch y LiteRT, acuerdo de códigos frente al `Qwen3TTSTokenizer` oficial con umbral del 0,98, y métricas de WER o similitud de hablante), pero no se han rellenado, por lo que no hay cifras que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los dos grafos suman aproximadamente 0,3 GB en fp32 (36 MB el speaker encoder y 220 MB el codec encoder), y la memoria total depende del talker, el MTP drafter y el decodificador que se ejecuten junto a ellos.
- GPU recomendadas: al ser grafos LiteRT orientados a dispositivo, no se indica una GPU concreta; la model card está pensada para ejecución en dispositivos de usuario final y no menciona A100, H100 ni GPU de sobremesa.
- Ejecución en GPU de consumo: no disponible; la conversion no indica requisitos ni resultados en tarjetas como RTX 4090.
- Opciones de despliegue: LiteRT/TFLite, con el runtime de Python (`ai_edge_litert.interpreter.Interpreter`) para pruebas y con la aplicación Dart/Flutter `litert-super-app` como host de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque el formato TFLite no es compatible con esos servidores.
- Latencia y throughput: no disponible; no se publican cifras de tiempo por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| `rjxl/qwen3-tts-0.6b-encoders-litert` (este repo) | Encoders LiteRT del Qwen3-TTS-0.6B | Apache 2.0 | Hugging Face, conversión comunitaria | Incluye speaker encoder y codec encoder; depende del talker y del decodificador de litert-community |
| `litert-community/Qwen3-TTS-12Hz-0.6B-Base` | Talker, MTP drafter y decodificador en LiteRT | Apache 2.0 (heredada de Qwen) | Hugging Face | Incluye voz fija `demo_speaker`; sin clonación de voces nuevas |
| `Qwen/Qwen3-TTS-12Hz-0.6B-Base` | Modelo original en safetensors | Apache 2.0 | Hugging Face | Incluye los encoder originales; no es un paquete LiteRT |
| `Qwen/Qwen3-TTS-Tokenizer-12Hz` | Tokenizador de audio original | Apache 2.0 | Hugging Face | El codec encoder de este repo reproduce su mitad codificadora |

## Limitaciones y advertencias

- No es un lanzamiento oficial ni de Qwen ni de Google; la arquitectura, los pesos y el entrenamiento pertenecen al equipo Qwen (Alibaba) y los errores de conversión son responsabilidad del autor del repositorio.
- Los grafos no están cuantizados (fp32), de modo que el tamaño es mayor que el que se obtendría con cuantización int8 o int4; no se publican datos sobre reducción de tamaño o pérdida de calidad al cuantizar.
- Longitudes de entrada fijas por bucket: el speaker encoder solo admite ventanas de 3, 6 o 10 s (las referencias largas se recortan o se reparten en hasta 4 ventanas con promedio en la aplicación) y el codec encoder solo 4 u 8 s, con relleno de ceros a la derecha y sin recortar ni repetir para que los códigos sigan alineados con la transcripción.
- El front-end log-mel del speaker encoder no forma parte del grafo; cualquier desviación en sus parámetros (frecuencia, ventana, `hop`, bandas mel) respecto al contrato descrito degradaba la calidad de la clonación.
- Riesgo de alucinación y errores de síntesis: aunque estos grafos solo calculan embeddings y códigos, alimentan al talker y al decodificador; la calidad final depende de ellos y no se han publicado cifras de inteligibilidad o similitud de hablante en este repositorio.
- Sesgos conocidos: no se describen en la información disponible; los sesgos de idioma, acento o género de la voz dependerán de los datos de entrenamiento originales de Qwen3-TTS.
- Uso sensible: la propia model card advierte de que la clonación de voz puede usarse de forma indebida; debe clonarse únicamente voces propias o con permiso explícito del hablante.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Qwen y la política de uso de LiteRT antes de desplegar un producto.
- La sección de verificación está incompleta (valores marcados como pendientes), de modo que la fidelidad numérica de la conversión no está cuantificada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rjxl/qwen3-tts-0.6b-encoders-litert
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Tokenizador: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Paquete LiteRT complementario: https://huggingface.co/litert-community/Qwen3-TTS-12Hz-0.6B-Base
- LiteRT: https://ai.google.dev/edge/litert
- Aplicación de referencia: https://github.com/rongjiecomputer/litert-super-app/
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Transformers de Hugging Face: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia arXiv mencionada en los tags: arxiv:2601.15621 (no consta enlace completo en la información proporcionada)
