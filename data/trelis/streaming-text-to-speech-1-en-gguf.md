# Trelis/streaming-text-to-speech-1-en-GGUF

## Resumen

Trelis Streaming Text-to-Speech 1 EN GGUF es la version cuantizada en formato GGUF del modelo de sintesis de voz Trelis/streaming-text-to-speech-1-en, desarrollado por Trelis sobre la arquitectura Qwen3-TTS. El modelo convierte texto en ingles en audio mono de 24 kHz de forma incremental: el texto se envia a medida que llega y el sistema empieza a emitir muestras de audio antes de completar la frase, lo que reduce la latencia percibida en aplicaciones conversacionales.

El checkpoint contiene 914.643.008 parametros en total (etiquetado como 0.6B por la convencion del runtime) e incluye los 478 tensores del modelo original: embeddings de texto, predictor de codigos y encoder de hablante. Se distribuye con cuantizaciones Q8_0, Q4_K_M y F16, junto con un tokenizador de audio obligatorio en F16, y requiere un runtime especifico de Qwen3-TTS (qwen3-tts.cpp con un parche de streaming de Trelis); no funciona con un cliente de chat generico de llama.cpp.

Su relevancia practica radica en que ofrece clonacion de voz a partir de una referencia WAV, streaming real texto-a-audio y licencia Apache 2.0, con una verificacion publicada de inteligibilidad mediante Whisper en ingles (12 WAV, limite del 15% de WER por clip).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de sintesis de voz con tokenizador de audio de 12 Hz, predictor de codigos y encoder de hablante) |
| Parametros totales | 914.643.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (cola de texto de hasta 256 tokens en el CLI de referencia) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, F16 (mas tokenizador F16 obligatorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Frecuencia de muestreo de salida | 24 kHz mono PCM float32 nativo (WAV o stdout) |
| Tamano del repo | 3.9 GB |
| Modelo base | Trelis/streaming-text-to-speech-1-en |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS, un sistema de texto a voz que representa el audio mediante un tokenizador de codigo de 12 Hz (Qwen3-TTS-Tokenizer-12Hz) y genera secuencias de codigos de audio a partir de texto. El checkpoint incluye todas las componentes necesarias para la sintesis: embeddings de texto, matrices del transformer, predictor de codigos, encoder de hablante y cabezas de salida. La conversion a GGUF se realizo con las rutinas de cuantizacion GGML del runtime fijado: Q8_0 cuantiza embeddings de texto y matrices del transformer; Q4_K_M usa Q4_K para esas matrices y Q6_K en proyecciones de valor de atencion y down-projection del feed-forward; en ambos casos el encoder de hablante, embeddings del codec, proyecciones fuera de los bloques transformer y cabezas de salida se mantienen en F16, con tensores unidimensionales en F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacada es el modo de streaming: el parche `--trelis-stream` anade acondicionamiento de hablante solo por audio y procesamiento incremental de texto en pasos logicos de 80 ms, con un lookahead de tres pasos desde el primer token. El texto se introduce linea a linea (cada linea corresponde a un paso de 80 ms, con espacio inicial por palabra y linea vacia para pausas) y el audio se emite por stdout mientras se sigue enviando texto. El modelo no admite transcripciones de referencia, barge-in ni sesiones multiturno persistentes en el ejemplo publicado.

## Capacidades

- Sintesis de voz en ingles a 24 kHz mono a partir de texto.
- Streaming incremental: genera audio antes de completar la frase, con pasos logicos de 80 ms y lookahead de tres pasos.
- Clonacion de voz mediante referencia WAV de hablante (acondicionamiento solo por audio en el modo `--trelis-stream`).
- Tres voces de referencia incluidas: Aoife (irlandes), Oliver (britanico) y Maya (americana).
- Control de temperatura de muestreo (el ejemplo usa temperatura 0) y limite de frames de audio generados via `--max-tokens`.
- Cola de texto de hasta 256 tokens en el CLI de referencia.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multiturno: es un modelo exclusivamente de texto a voz.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede leer respuestas generadas por un LLM en tiempo real, emitiendo audio antes de que la frase completa este lista, lo que reduce la latencia percibida en conversaciones de voz interactivas. La cola de texto de 256 tokens permite alimentar respuestas largas por fragmentos.
- Asistentes de voz en tiempo real: integrado en un pipeline de ASR + LLM + TTS, el streaming de 80 ms por paso y el lookahead de tres pasos permiten empezar a reproducir la respuesta mientras el LLM sigue generando texto.
- Locucion de contenido dinamico: generacion de avisos, noticias o resumenes en ingles con voces clonadas (irlandesa, britanica o americana) para podcasts, boletines o notificaciones personalizadas.
- Accesibilidad: lectura en voz alta de documentos o interfaces para usuarios con discapacidad visual, con la posibilidad de elegir una voz de referencia concreta y controlar la temperatura para mayor consistencia.
- Prototipado de interfaces conversacionales: el CLI basado en CPU (qwen3-tts.cpp con el parche de Trelis) permite probar el flujo completo texto-a-audio en Linux sin GPU, util para validar la experiencia de usuario antes de desplegar en produccion.
- Generacion de audio para videojuegos o aplicaciones interactivas: sintetizacion bajo demanda de lineas de dialogo en ingles con voces clonadas, siempre que se disponga de permiso para reproducir las voces de referencia.
- Verificacion de inteligibilidad en pipelines de QA: el ejemplo incluye un script Python (`check_input.py`) que retiene el final de la frase hasta recibir audio, util para pruebas automatizadas de streaming y de calidad de sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion publicada es cualitativa y de inteligibilidad: se probaron las tres precisiones en CPU Linux con tres ejemplos de frase completa y un ejemplo incremental por precision; las tres devolvieron audio antes de recibir el resto de la entrada. Dos comprobaciones con Whisper en ingles superaron el limite del 15% de word error rate por clip en los 12 WAV generados con el CLI parcheado, con diferencias limitadas a "7" frente a "seven". No se midieron similitud de voz, retencion de acento ni rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano de los ficheros orienta sobre el consumo: Q4_K_M 659 MB, Q8_0 1.06 GB, F16 1.84 GB, mas tokenizador F16 de 341 MB (el repo completo ocupa 3.9 GB).
- GPU recomendadas: no disponible; el ejemplo publicado se ejecuta en CPU Linux.
- Cabe en GPU de consumo: si, por el tamano de los ficheros (inferior a 2 GB por modelo mas tokenizador), aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: qwen3-tts.cpp con el parche `--trelis-stream` de Trelis (runtime obligatorio); no es compatible con clientes de chat genericos de llama.cpp. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que las ejecuciones en CPU fueron mas lentas que el tiempo real y que la velocidad real depende del hardware. La duracion de frame (80 ms) y el lookahead describen la planificacion del modelo, no el rendimiento medido.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada sobre modelos de TTS comparables (parametros, contexto, rendimiento, licencia y disponibilidad de alternativas como otros modelos Qwen3-TTS o sistemas TTS open source). El unico punto de comparacion documentado es el propio modelo base sin cuantizar (Trelis/streaming-text-to-speech-1-en) y las tres precisiones GGUF entre si (Q8_0 recomendada como punto de partida, Q4_K_M como descarga mas pequena, F16 como media precision).

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Requiere un runtime especifico (qwen3-tts.cpp con el parche de Trelis); un cliente de chat generico de llama.cpp no puede sintetizar voz con estos ficheros.
- Los nombres de fichero deben mantenerse intactos: el cargador parcheado busca Q8_0 primero, luego Q4_K_M y luego F16.
- El modo streaming probado no cubre transcripciones de referencia, barge-in ni sesiones multiturno persistentes.
- Las ejecuciones en CPU publicadas fueron mas lentas que el tiempo real; no hay datos de rendimiento en GPU.
- La verificacion publicada es limitada (12 WAV, Whisper en ingles, limite del 15% de WER) y no mide similitud de voz, retencion de acento ni rendimiento en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre sesgos del modelo; en TTS, los riesgos tipicos incluyen pronunciacion incorrecta de cifras o terminos (el ejemplo recomienda formas habladas como "seven dollars") y artefactos en textos atipicos.
- Clonacion de voz: solo deben usarse voces con permiso de reproduccion y debe divulgarse a los oyentes que el habla es sintetica.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y las restricciones sobre las voces de referencia.
- El modelo no ofrece tool calling, agentes ni razonamiento; su unica funcion es texto a voz.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Trelis/streaming-text-to-speech-1-en-GGUF
- Modelo base: https://huggingface.co/Trelis/streaming-text-to-speech-1-en
- Checkpoint v1.9 en el repositorio base: https://huggingface.co/Trelis/streaming-text-to-speech-1-en/tree/d896c53277a6cdca8d5e429cf6ee1699470a4f25
- Runtime qwen3-tts.cpp (commit fijado): https://github.com/predict-woo/qwen3-tts.cpp/tree/134251fbf573036f4aebb0a2283a4fbfe7c31633
- Tokenizador Qwen3-TTS-Tokenizer-12Hz: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz/tree/7dd38ad4e9bad454aae9cd937d0cd577604fe229
- API alojada de TTS en streaming en ingles: https://trelis.com/api/streaming-english-tts/
- Ejemplo de audio Q8_0: examples/maya-stream.wav (en el repositorio)
- Parche de streaming: tools/trelis-stream.patch (en el repositorio)
- Script de conversion: tools/build_gguf.py (en el repositorio)
- Registro de verificacion: examples/verification.json (en el repositorio)
