# sakasegawa/cohere-transcribe-2.0-GGUF

## Resumen

cohere-transcribe-2.0-GGUF es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) cohere-transcribe-2.0 de Cohere Labs, publicada por el usuario sakasegawa. El modelo original es un sistema de transcripción de voz con arquitectura FastConformer como codificador (un transformer convolucional optimizado para audio) y un decodificador transformer, con aproximadamente 2.147 millones de parámetros (2,1B). Transcribe voz a texto en 14 idiomas con puntuación y mayúsculas, y ofrece modos de salida "palabra por palabra" o "limpia" (sin muletillas).

La relevancia de esta ficha concreta reside en que los ficheros GGUF aquí publicados no son compatibles con llama.cpp, Ollama ni LM Studio: usan un layout propio del motor speech.cpp (versión 0.13.0 o superior), que ejecuta el modelo en macOS con Metal, en Windows y Linux con Vulkan, y en CPU. Esto permite desplegar un ASR de 2,1B en hardware de consumo y en servidor sin depender del stack de PyTorch/transformers.

El modelo base está bajo licencia Apache 2.0, lo que facilita su uso comercial. Esta conversión conserva esa licencia y añade cuantizaciones desde F16 (4,30 GB) hasta Q4_K (1,22 GB), lo que reduce drásticamente los requisitos de memoria frente al modelo original en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + decodificador transformer |
| Parámetros totales | 2.147.056.519 (2,1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio en trozos de hasta 35 s) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout propio de speech.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base cohere-transcribe-2.0 combina un codificador FastConformer, una variante de Conformer con atenciones y convoluciones profundamente optimizada para secuencias de audio largas, con un decodificador transformer autorregresivo. El pipeline es de reconocimiento automático del habla (ASR): recibe audio y genera texto con puntuación y mayúsculas. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card del modelo original, no incluida en la información proporcionada.

La innovación técnica relevante de esta publicación es el empaquetado: cada fichero GGUF contiene el frontend de audio, el codificador, el decodificador, el vocabulario y las cabezas de alineación en un único archivo. Las matrices de las capas lineales y el embedding de tokens se cuantizan, mientras que el resto de componentes se mantiene en precisión suficiente para reproducir la salida oficial. Según el autor, el resultado con decodificación greedy coincide con el texto que produce la implementación de transformers (`cohere_asr_v2`). El procesamiento de audio largo se realiza cortando en fragmentos de hasta 35 s en puntos de silencio, replicando el comportamiento del procesador oficial.

## Capacidades

- Transcripción de voz a texto en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma cuando no se fuerza uno (modo `auto`); el resultado no indica el idioma detectado.
- Salida con puntuación y mayúsculas.
- Modo de transcripción "palabra por palabra" (verbatim) o "limpia" (`--transcript-mode clean`, sin muletillas).
- Procesamiento de audio largo mediante troceado automático en fragmentos de hasta 35 s en puntos silenciosos.
- Ejecución en CPU, Metal (macOS) y Vulkan (Windows/Linux) a través de speech.cpp.
- Servidor HTTP integrado (`speech serve`) para despliegue como servicio.
- No es un modelo de texto general: no hace generación de texto libre, razonamiento, código ni tool calling.

## Casos de uso

- Transcripción de reuniones y actas: el troceado automático en fragmentos de hasta 35 s en puntos de silencio permite procesar grabaciones de 46 a 70 s (y más largas) sin intervención manual, generando texto con puntuación listo para revisión.
- Subtitulado de vídeo multilingüe: con 14 idiomas y detección automática, se puede transcribir contenido en varios idiomas y pasar el texto a un pipeline de subtítulos, forzando el idioma cuando se conoce para mayor precisión en clips cortos.
- Atención al cliente y análisis de llamadas: el modo limpio elimina muletillas y produce transcripciones legibles para análisis de sentimiento o extracción de entidades en centros de contacto.
- Notas de voz en aplicaciones móviles o de escritorio: la cuantización Q4_K (1,22 GB) permite ejecutar el modelo en CPU o GPU integrada sin depender de la nube, útil para privacidad de datos.
- Investigación lingüística y creación de corpus: la salida verbatim palabra por palabra facilita el análisis fonético y léxico de grabaciones en los 14 idiomas soportados.
- Despliegue en servidor autoalojado: `speech serve` expone una API HTTP para integrar la transcripción en sistemas internos sin enviar audio a terceros.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión menciona una verificación de precisión contra la implementación de transformers (`cohere_asr_v2`) sobre clips de FLEURS del repositorio del modelo: seis peticiones (una en japonés forzado, una en japonés automático, una en inglés sin muletillas y tres grabaciones de 46 a 70 s troceadas). Según el autor, la CPU en F32 sobre Apple M5 reproduce los ids y el texto oficiales en las seis peticiones; la CPU en F16, Metal en F32, F16 y Q8_0, y Vulkan sobre una RTX 2080 reproducen el texto oficial. También se menciona el conjunto asr-ja-bench v1.1 (18.318 enunciados japoneses, 23,4 horas, cinco conjuntos de test públicos), pero no se aportan cifras de error en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB con Q4_K, 1,6 GB con Q5_K, 1,9 GB con Q6_K, 2,4 GB con Q8_0 y 4,5 GB con F16 (tamaño del fichero más overhead de ejecución).
- GPU recomendadas: RTX 2080 verificada por el autor con Vulkan; cualquier GPU con soporte Vulkan o Metal debería funcionar. Para mayor throughput, GPU de gama media-alta (RTX 3060 en adelante) son suficientes dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs con 4 GB o más de VRAM; Q4_K y Q5_K caben incluso en iGPU y en CPU.
- Opciones de despliegue: exclusivamente speech.cpp 0.13.0 o superior (CLI `speech asr`, servidor `speech serve`). No es compatible con llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato/despliegue | Licencia |
|---|---|---|---|---|
| cohere-transcribe-2.0-GGUF (esta ficha) | 2,1B | 14 | GGUF solo para speech.cpp | Apache 2.0 |
| CohereLabs/cohere-transcribe-2.0 (original) | 2,1B | 14 | safetensors, transformers | Apache 2.0 |
| Whisper large-v3 | no disponible en la información | no disponible en la información | múltiples (incluye GGUF vía llama.cpp/whisper.cpp) | no disponible en la información |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de precisión frente a alternativas.

## Limitaciones y advertencias

- Los ficheros GGUF usan un layout propio de speech.cpp: no funcionan en llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF estándar.
- Requiere speech.cpp 0.13.0 o superior; versiones anteriores no cargarán los ficheros.
- El troceado de audio largo se hace en fragmentos de hasta 35 s en puntos de silencio; audios con ruido continuo o sin pausas pueden trocearse de forma subóptima.
- La detección automática de idioma no indica qué idioma se ha detectado en la salida.
- Según la model card del modelo base, forzar el idioma es más preciso en clips de menos de 4 s.
- Las cabezas de alineación se conservan pero speech.cpp aún no marca tiempos por palabra, por lo que no hay timestamps a nivel de palabra en esta versión.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible; como todo sistema ASR, puede producir transcripciones erróneas en audio con ruido, acentos marcados o solapamiento de hablantes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de los datasets de audio empleados.
- El autor de la conversión no es Cohere Labs; para producción conviene validar la salida frente a la implementación oficial en el dominio concreto de uso.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/sakasegawa/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación del modelo en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/cohere-transcribe.md
- Documentación de la CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
