# pandanlabs/tinydam

## Resumen

tinydam es una implementación desde cero, escrita en el lenguaje Blood, del modelo de reconocimiento automático del habla TinyASR de Telegram. Su propósito no es entrenar un modelo nuevo, sino ofrecer un motor de inferencia local para macOS con Apple Silicon que ejecuta los pesos de TinyASR a través de Metal (GPU) o en CPU, produciendo la misma transcripción que el programa de referencia en Rust.

El interés práctico está en tres ejes: velocidad (en un MacBook Pro M1 Pro de 16 GB transcribe dos horas de audio en 40,9 s usando la GPU y 46,1 s en CPU, entre 1,3 y 2,5 veces más rápido que TinyASR en Rust en CPU con int8 y diez hilos), cobertura de árabe con once dialectos además de inglés, español, italiano y portugués, y capacidades de diarización de hablantes (hasta 12) mediante el modelo CAM++ de 3D-Speaker. También publica un build en WebAssembly que ejecuta la transcripción en el navegador.

El repositorio no contiene los pesos de ASR: aloja el binario de macOS (1,4 MB), el modelo de hablante CAM++ convertido al formato campp16 (14 MB) y un manifiesto de checksums. Los pesos `ar.tzf`, `en-es-it-pt.tzf` y `silero_vad.onnx` deben descargarse de la página de TinyASR. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia sobre los modelos ASR de TinyASR (base: TelegramMessenger/TinyASR); la arquitectura interna de la red no se detalla en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (procesa audio en segmentos; no se especifica ventana) |
| Tipos de cuantizacion | f32 y int8 (mencionadas para las comparativas de velocidad e hilos) |
| Idiomas soportados | ar (fusha + 11 dialectos: EG, Levantine, Gulf, IQ, MA, DZ, TN, LY, SD, YE, MR), en, es, it, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario `.tzf` (TinyASR) para ASR; `.campp16` (16 bits) para el modelo de hablante CAM++; `silero_vad.onnx` para deteccion de actividad de voz; build WASM para navegador |

Especificaciones adicionales de la distribucion:

| Elemento | Valor |
|---|---|
| Version del programa | 0.1.0 |
| Plataforma | macOS 15+ sobre Apple Silicon (M1 o superior), ARM64 |
| Tamano del binario | 1,4 MB |
| Modelo de hablante | CAM++ (3D-Speaker) convertido a campp16, 14 MB, SHA-256 `1c53a8ab6da4fee1957db075f8e8d07339b064c12fe870a934af5e3a71ad391f` |
| Formato de audio de entrada | WAV mono 16 kHz PCM 16 bits |
| Lenguaje de implementacion | Blood; puente Metal para GPU; tambien build en WebAssembly |
| Repositorio en Hugging Face | Tamano reportado 0.0 GB; descargas y likes: 0 (en el momento de la ficha) |

## Arquitectura y entrenamiento

tinydam no es un modelo entrenado de nuevo, sino un motor de ejecucion. Toma los modelos acusticos y de voz de TinyASR (archivos `.tzf`) y los ejecuta con un backend Metal que usa la GPU de los chips Apple Silicon, o con un backend de CPU. Ademas integra el detector de actividad de voz Silero (`silero_vad.onnx`) y un bloque de diarizacion basado en CAM++ de 3D-Speaker, convertido por los autores a un formato de 16 bits propio (`.campp16`).

No se documentan en la model card datos de entrenamiento del modelo subyacente (numero de tokens, composicion del corpus, uso de RLHF o DPO), ni innovaciones de atencion del modelo base; la informacion de entrenamiento corresponde a TinyASR. La innovacion atribuible a este proyecto es de implementacion: reescritura del runtime en Blood, soporte de GPU Metal con precision f32, y un build WebAssembly que permite ejecutar la transcripcion dentro del navegador sin instalacion. El proyecto se declara inspirado en ports previos de TinyASR a Blood.

## Capacidades

- Reconocimiento automático del habla en arabe estandar moderno y once dialectos: egipcio (`ar-EG`), levantino (`ar-Levantine`), del Golfo (`ar-Gulf`), iraqui (`ar-IQ`), marroqui (`ar-MA`), argelino (`ar-DZ`), tunecino (`ar-TN`), libio (`ar-LY`), sudanes (`ar-SD`), yemeni (`ar-YE`) y mauritano (`ar-MR`).
- Reconocimiento en ingles, espanol, italiano y portugues mediante el modelo `en-es-it-pt.tzf`.
- Diarizacion de hablantes con etiquetas por intervencion, hasta 12 hablantes, usando CAM++.
- Deteccion de actividad de voz (VAD) con Silero para segmentar audio.
- Generacion de subtitulos en SRT y VTT, texto plano y marcas temporales a nivel de palabra.
- Transcripcion en directo desde el microfono, con modo de resultados parciales (`--partials`).
- Ejecucion local sin subir audio a internet, sin clave de API ni suscripcion.
- Ejecucion en navegador mediante WebAssembly (Space de demostracion).
- Aceleracion por GPU via Metal en Apple Silicon; fallback a CPU.

## Casos de uso

- Subtitulado de video y audio en produccion: el programa genera SRT y VTT directamente a partir de WAV monocanal de 16 kHz; con `--lang` se selecciona fusha o cualquiera de los once dialectos, lo que cubre contenido araboparlante que los modelos ASR genericos suelen transcribir con alta tasa de error.
- Generacion de actas de reuniones con separacion de interlocutores: combinando el ASR con `--speakers auto` y el modelo CAM++, se obtiene una transcripcion con etiquetas de hablante (hasta 12) sin salir del equipo, adecuado para entornos con requisitos de privacidad.
- Procesado en lote de archivos y entrevistas: en M1 Pro con 16 GB se transcriben 122 minutos en 40,9 s (GPU), unos 3 minutos de audio por segundo de proceso, lo que hace viable procesar archivos grandes en local en pocos segundos.
- Investigacion linguistica sobre variantes del arabe: la cobertura explicita de dialectos (magrebi, sudanes, yemeni, mauritano, etc.) permite construir corpora etiquetados por variante dialectal a partir de grabaciones de campo.
- Transcripcion en directo para accesibilidad: el modo `live` con resultados parciales sirve para subtitulado de charlas o clases en tiempo real desde el microfono del portatil.
- Despliegue en el navegador para demostraciones o formularios de voz: el build WebAssembly permite transcribir en una pagina web sin instalar nada, con el dato de audio procesandose en el cliente.
- Integracion en aplicaciones de terceros en macOS: la documentacion del repositorio de GitHub cubre el uso desde apps, lo que facilita embeber la transcripcion en herramientas nativas de Apple Silicon.

## Benchmarks y rendimiento

No hay resultados de MMLU, HumanEval, GSM8K ni metricas de WER/CER publicados en la informacion disponible. Solo se documentan mediciones de velocidad propias:

| Prueba | Hardware | Resultado |
|---|---|---|
| Transcripcion de un archivo de 122 minutos en GPU (Metal) | MacBook Pro M1 Pro, 16 GB | 40,9 s, incluyendo carga de modelo |
| Transcripcion del mismo archivo en CPU | MacBook Pro M1 Pro, 16 GB | 46,1 s, incluyendo carga de modelo |
| Comparativa en CPU int8, 10 hilos frente a TinyASR en Rust | CPU Apple Silicon | 1,3 a 2,5 veces mas rapido |
| Comparativa en GPU a f32 frente a TinyASR en Rust | Apple Silicon | 5,7 a 7,7 veces mas rapido |

No se informa de WER para cada dialecto, ni de latencia por segmento, ni de throughput en tiempo real (factor RTF).

## Requisitos de hardware

- Sistema: macOS 15 o superior sobre Apple Silicon (M1 o posterior), arquitectura ARM64.
- VRAM/VRAM unificada: los modelos de reconocimiento de TinyASR son ligeros; el paquete publicado en el repositorio no incluye los pesos y no se da una cifra oficial de memoria. Con 16 GB unificados (M1 Pro) se ejecuta con carga de modelo incluida.
- GPU recomendadas: GPU integrada de Apple Silicon (M1, M2, M3, M4) mediante Metal; no se soporta CUDA.
- CPU: se puede ejecutar en CPU; los autores reportan rendimiento competitivo con int8 y 10 hilos. Cabe en cualquier Mac Apple Silicon; en hardware x86 no aplica esta distribucion.
- Despliegue: binario nativo macOS ARM64, paquete descargable de releases en GitHub, y build WebAssembly para navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este runtime).
- Latencia/throughput: 122 minutos en 40,9 s (GPU) y 46,1 s (CPU) en M1 Pro de 16 GB, con carga de modelo incluida.

## Comparativa con modelos similares

| Modelo / runtime | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinydam 0.1.0 | No disponible (depende de los `.tzf` de TinyASR) | No disponible | 1,3 a 2,5x vs Rust en CPU (int8, 10 hilos); 5,7 a 7,7x en GPU f32 | Apache-2.0 | Binario macOS ARM64 en HF; WASM en Space; pesos ASR en TinyASR |
| TinyASR (Rust) de Telegram | Mismos pesos | Mismos | Referencia base | Segun TinyASR (no disponible en esta informacion) | Peso ASR `ar.tzf`, `en-es-it-pt.tzf`, `silero_vad.onnx` en TelegramMessenger/TinyASR |
| Otros modelos ASR open source (Whisper, etc.) | No disponible en esta informacion | No disponible | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion |

Las cifras de la primera y segunda fila provienen exclusivamente de la model card; no se dispone de datos comparativos con otros modelos de reconocimiento de habla en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en macOS 15+ sobre Apple Silicon: no hay binario para Linux, Windows ni x86; la ruta de despliegue en servidor convencional no esta cubierta.
- El repositorio no contiene los pesos de ASR: hay que descargar `ar.tzf`, `en-es-it-pt.tzf` y `silero_vad.onnx` de TinyASR por separado. El tamano del repo reportado es 0.0 GB, coherente con esta situacion.
- La entrada debe ser WAV mono de 16 kHz y 16 bits; cualquier otro formato requiere conversion previa con ffmpeg.
- No se publican tasas de error (WER/CER) por idioma ni por dialecto; el rendimiento en dialectos minoritarios (sirve la documentacion para mauritano, yemeni o sudanes) no esta cuantificado.
- La diarizacion depende de un modelo externo (CAM++) convertido; se limita a un maximo de 12 hablantes indicado en la documentacion y no se reportan metricas de DER.
- Es un proyecto nuevo: version 0.1.0, 0 descargas y 0 likes en Hugging Face en el momento de la ficha, con historial y comunidad reducidos.
- Sin datos publicados sobre sesgos por variedad linguistica, calidad en audio ruidoso, ni riesgo de alucinacion (por ejemplo, nunque transcripciones inventadas en silencios); no se puede evaluar sin pruebas propias.
- La licencia Apache-2.0 es permisiva para uso comercial, pero los pesos de TinyASR y los modelos de terceros (CAM++ / 3D-Speaker, Silero VAD) pueden tener condiciones propias; conviene revisarlas antes de producir.
- Depende de Blood y de Metal para el maximo rendimiento; sin GPU se usa CPU con cuantizacion int8.

## Enlaces

- Hugging Face del proyecto: https://huggingface.co/pandanlabs/tinydam
- Demo en navegador: https://huggingface.co/spaces/pandanlabs/tinydam
- Repositorio en GitHub: https://github.com/thecloudranger/tinydam
- Releases: https://github.com/thecloudranger/tinydam/releases/latest
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Lenguaje Blood: https://blood-lang.org
