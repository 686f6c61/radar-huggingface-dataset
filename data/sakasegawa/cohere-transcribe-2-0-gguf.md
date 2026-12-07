# sakasegawa/cohere-transcribe-2.0-GGUF

## Resumen

cohere-transcribe-2.0-GGUF es una conversión al formato GGUF del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs. La conversión la firma el usuario sakasegawa y está pensada exclusivamente para ejecutarse con speech.cpp 0.13.0 o superior, un runtime propio que no es compatible con llama.cpp, LM Studio ni Ollama.

El modelo base combina un encoder FastConformer de aproximadamente 2.100 millones de parámetros con un decoder Transformer, y transcribe audio en 14 idiomas con puntuación, mayúsculas y control sobre el modo de transcripción (palabra por palabra o sin muletillas). Es relevante porque permite ejecutar un ASR multilingüe de gama media en hardware de consumo mediante cuantización GGUF, con soporte de Metal en macOS, Vulkan en Windows y Linux, y ejecución en CPU.

El repositorio incluye cinco cuantizaciones (F16, Q8_0, Q6_K, Q5_K y Q4_K) más ficheros JSON de metadatos. La licencia es Apache 2.0, heredada del modelo original, lo que facilita su uso comercial. El pipeline declarado es automatic-speech-recognition y el modelo no genera texto libre: su tarea es la transcripción de voz a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder Transformer (ASR) |
| Parametros totales | 2.147.056.519 (~2,15 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio en fragmentos de hasta 35 s) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout propio de speech.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de arquitectura encoder-decoder: un encoder FastConformer de aproximadamente 2.100 millones de parámetros que procesa la señal acústica y un decoder Transformer que genera la secuencia de tokens de texto. El frontend de audio, el encoder, el decoder, el vocabulario y las cabezas de alineamiento se empaquetan en un único fichero GGUF. Las cabezas de alineamiento, que en la implementación oficial sirven para temporizar palabras, se conservan en el fichero pero speech.cpp todavía no las utiliza.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó con el script `reference/cohere-transcribe/convert.py` de speech.cpp, fijando transformers en el commit `1c5aa9c04e8123fb20d57a86d55d9c2d01d5ff49` con PyTorch 2. El autor verifica cada etapa contra la implementación de referencia `cohere_asr_v2` de transformers sobre clips de FLEURS, comprobando que la CPU en F32 reproduce los ids y el texto oficiales en las seis peticiones de prueba.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma cuando no se fuerza uno concreto (modo `auto`).
- Salida con puntuación y mayúsculas.
- Modo de transcripción configurable: palabra por palabra o modo limpio sin muletillas (`--transcript-mode clean`).
- Procesamiento de audio largo: los ficheros de más de 30 s se cortan en fragmentos de hasta 35 s en puntos de silencio, replicando el procesador oficial.
- Ejecución en macOS con Metal, en Windows y Linux con Vulkan, y en CPU sola.
- Servidor HTTP integrado mediante `speech serve` con interfaz web (`--open`).
- No soporta tool calling, agentes, visión ni audio generativo: es un modelo puramente ASR.

## Casos de uso

- Subtitulado automático de vídeo multilingüe: el modelo transcribe audio en cualquiera de sus 14 idiomas con puntuación y mayúsculas, lo que permite generar ficheros de subtítulos listos para revisión sin postprocesado lingüístico intensivo.
- Actas de reuniones: con `speech serve` se puede desplegar un endpoint HTTP que reciba grabaciones de 46 a 70 s o más (el modelo las trocea automáticamente en puntos de silencio) y devuelva la transcripción, adecuado para herramientas internas de documentación.
- Transcripción en el dispositivo: las cuantizaciones Q4_K (1,22 GB) y Q5_K (1,49 GB) permiten ejecutar el modelo en portátiles con CPU o GPU integrada, útil para aplicaciones de dictado que no pueden enviar audio a la nube.
- Análisis de grabaciones de atención al cliente: el modo limpio sin muletillas facilita el procesamiento posterior (búsqueda, clasificación, extracción de entidades) al eliminar ruido conversacional del texto.
- Investigación lingüística y corpus: la detección automática de idioma y el soporte de 14 lenguas permiten construir corpus transcritos de forma homogénea con un único modelo.
- Integración en pipelines de accesibilidad: transcripción en tiempo casi real de audio para personas con discapacidad auditiva, ejecutada localmente con Metal o Vulkan para evitar latencia de red.
- Prototipado rápido en macOS: la verificación del autor sobre Apple M5 con Metal en F32, F16 y Q8_0 confirma paridad de texto con la implementación oficial, lo que permite usar el modelo como referencia local durante el desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. El autor solo documenta pruebas de paridad funcional contra la implementación oficial `cohere_asr_v2` de transformers sobre clips de FLEURS:

| Prueba | Entorno | Resultado |
|---|---|---|
| Clip japonés con idioma forzado | CPU F32 (Apple M5) | Ids y texto oficiales |
| Clip japonés en modo auto | CPU F32 (Apple M5) | Ids y texto oficiales |
| Clip inglés sin muletillas | CPU F32 (Apple M5) | Ids y texto oficiales |
| Tres grabaciones de 46 a 70 s troceadas | CPU F32 (Apple M5) | Ids y texto oficiales |
| Mismas seis peticiones | CPU F16, Metal F32/F16/Q8_0, Vulkan RTX 2080 | Texto oficial |

No se dispone de cifras de latencia, throughput ni tasa de error por palabra en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada según el fichero: F16 4,30 GB; Q8_0 2,29 GB; Q6_K 1,78 GB; Q5_K 1,49 GB; Q4_K 1,22 GB.
- Cabe en GPU de consumo: cualquier GPU con al menos 2-3 GB de memoria libre puede ejecutar las cuantizaciones Q4_K o Q5_K; la F16 requiere unos 4,5 GB.
- Aceleración verificada: Metal en macOS (probado en Apple M5) y Vulkan en Windows y Linux (probado en RTX 2080).
- Ejecución en CPU pura soportada; el autor confirma paridad de salida en CPU F32 y F16.
- Despliegue exclusivamente mediante speech.cpp 0.13.0 o superior: `speech asr` para línea de comandos y `speech serve` para servidor HTTP. No es compatible con llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / runtime | Licencia |
|---|---|---|---|---|
| cohere-transcribe-2.0-GGUF (esta ficha) | ~2,15 B | 14 | GGUF propio de speech.cpp | Apache 2.0 |
| CohereLabs/cohere-transcribe-2.0 (original) | ~2,15 B | 14 | Transformers (PyTorch) | Apache 2.0 |
| Whisper large-v3 | ~1,55 B | ~99 | Transformers, whisper.cpp, GGUF | MIT |
| Whisper small | ~244 M | ~99 | Transformers, whisper.cpp, GGUF | MIT |

La comparación con Whisper se ofrece como referencia de categoría (ASR multilingüe open source); no se dispone de datos de benchmarks que permitan comparar la precisión relativa de ambos modelos en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo funcionan en speech.cpp 0.13.0 o superior; otras herramientas que leen GGUF no pueden cargarlos.
- Sin temporización de palabras: las cabezas de alineamiento están en el fichero pero speech.cpp aún no las usa, por lo que no se pueden generar timestamps por palabra.
- El modo automático de idioma no indica qué lengua detectó en la salida; para clips cortos (menos de 4 s) el modelo original recomienda forzar el idioma para mayor precisión.
- Audio de más de 30 s se trocea en fragmentos de hasta 35 s en puntos de silencio; transcripciones muy largas dependen de la calidad de esos cortes.
- Riesgo de alucinación inherente a los modelos ASR: posibles repeticiones o texto inventado en segmentos con ruido o silencio prolongado (no cuantificado en la información disponible).
- Sesgos por idioma y acento no documentados; el rendimiento puede variar entre las 14 lenguas soportadas.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia incluido en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- speech.cpp (repositorio): https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación del modelo en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/cohere-transcribe.md
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
