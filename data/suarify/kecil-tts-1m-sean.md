# Suarify/kecil-tts-1m-sean

## Resumen

Kecil TTS 1M v2 es un modelo de síntesis de voz (text-to-speech) enmascarado bajo el identificador `Suarify/kecil-tts-1m-sean`, desarrollado por Suarify. Genera voz masculina sintética para malayo de Malasia (bahasa Melayu) a partir de texto normalizado mediante un frontend fonémico compartido. El modelo deriva de `Suarify/kecil-sean2-malay` y se distribuye como un único fichero ONNX cuantizado en INT8 de 987.473 bytes, un 88,4 % más pequeño que el modelo original de 8 MB (8.488.128 bytes).

La relevancia del modelo es su tamaño extremadamente reducido, que lo hace apto para ejecución en el navegador mediante transformers.js y para despliegues edge con restricciones severas de memoria. La salida es audio mono a 24 kHz. No requiere audio de referencia en inferencia: el timing y el tono se estiman dentro del grafo, con un preset de consonante C incorporado.

El modelo se acompaña de un frontend de texto y un runtime de inferencia compartidos que se descargan por separado, así como de un cargador Python (`kecil_tts`) y un paquete npm (`@suarify/kecil-tts-1m`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional de 58 canales (red neuronal para TTS estilo VITS/flow) |
| Parámetros totales | No disponible (tamaño del fichero ONNX cuantizado: 987.473 bytes = ~1 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS; se recomienda usar frases cortas) |
| Tipos de cuantización | INT8 (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo de Malasia (ms / bahasa Melayu) |
| Licencia | No disponible (el README indica "AS IS", sin garantía; contacto a Suarify para permisos de reutilización) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |
| Frecuencia de salida | 24 kHz mono, float32 |
| Entrada | `input_ids` int64 `[1, tokens]` (IDs de fonemas Kecil); `speed` float32 `[1]` |
| Vector de voz | Voz masculina sintética ("SEAN"), nombre propiedad de Suarify (`sean` = `ʃon`, `suarify` = `suarifaj`) |
| Librería declarada | transformers.js |

## Arquitectura y entrenamiento

El modelo es un decodificador convolucional compacto con 58 canales cuantizado a INT8. El timing y el pitch se estiman dentro del propio grafo, y el preset de consonante C está integrado. La entrada no es texto crudo, sino IDs de fonemas Kecil, que exigen un frontend de normalización de texto y diccionarios de pronunciación compartidos. La secuencia de tokens debe ir flanqueada por un cero en ambos extremos; se recomienda conservar la `r` y la `a` final, usar diptongos con glide y desactivar las marcas de acento.

El README no documenta la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas como RLHF o DPO. Tampoco especifica el número exacto de parámetros. El modelo original de 8 MB corresponde a `Suarify/kecil-sean2-malay` (modelo base). Suarify indica que el voice design (énfasis consonántico) está incorporado a la voz, no expuesto como parámetro.

La evaluación proporcionada por el autor compara los dos tamaños sobre 46 prompts de desarrollo en malayo con el frontend compartido y transcripción mediante ASR-intl Tiny Malaysian STT Transducer.

## Capacidades

- Síntesis de voz (TTS) en malayo de Malasia con voz masculina sintética.
- No requiere audio de referencia en inferencia (zero-shot / sin clonación).
- Control de velocidad mediante el tensor `speed` (recomendado 1.0 con frases cortas).
- Salida de audio mono a 24 kHz en float32.
- Ejecución en navegador vía transformers.js y ONNX.
- Ejecución edge mediante paquete npm o cargador Python (`kecil_tts`).
- Soporte de dos identificadores de voz sobre-escritos: `sean` y `suarify`.
- No soporta tool calling, agentes, razonamiento multi-paso ni multimodalidad (visión/audio de entrada) según la información disponible.
- No es un modelo de generación de texto.

## Casos de uso

- **Interfaz web de lecturas de texto:** usar `@suarify/kecil-tts-1m` en el navegador para leer en voz alta contenido del cliente en malayo sin servidor backend, aprovechando el ONNX de ~1 MB y la API `speak(text, {voice: 'sean'})`.
- **Asistentes de voz para atención al cliente en malasio:** generar respuestas habladas de saludo y confirmación ("Selamat pagi, boleh saya bantu encik hari ini?") con latencia baja y huella de memoria reducida en entornos embebidos.
- **Notificaciones y recordatorios domésticos (IoT):** integrar el paquete npm o el cargador Python en dispositivos con poca memoria para emitir avisos programados en malayo.
- **Guías turísticas o kioscos informativos:** producción de clips de audio a partir de frases cortas orientadas a ubicaciones en Malasia, con voz masculina consistente a 24 kHz.
- **Sistemas de accesibilidad en aplicaciones móviles:** lectura de contenido pregenerado para usuarios con discapacidad visual en aplicaciones de la región malaya, con un footprint mínimo en el cliente.
- **Locuciones de demostración o prototipado de productos:** generar pistas de audio de muestra para prototipos UX en malayo antes de contratar voces profesionales.
- **Pruebas automatizadas de pipelines de audio:** validar frontends de normalización de texto malayo y el formato de salida (WAV 24 kHz mono) en integración continua.

## Benchmarks y rendimiento

El README incluye una evaluación objetiva de inteligibilidad basada en ASR sobre 46 prompts de desarrollo en malayo, transcripción con ASR-intl Tiny Malaysian STT Transducer:

| Modelo | Error medio de carácter | Transcripciones exactas |
|---|---:|---:|
| Modelo 8 MB | 7,48 % | 22 de 46 |
| Modelo 1 MB (este modelo) | 9,86 % | 18 de 46 |

Nota: menor error de carácter indica mayor fidelidad al texto de entrada. Los errores de formateo de números y de reconocimiento del ASR pueden afectar las puntuaciones. Esta evaluación no mide la naturalidad percibida del audio. No hay comparativas frente a otros modelos TTS de terceros en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** no disponible; el fichero ONNX pesa 987.473 bytes (~1 MB) cuantizado en INT8, por lo que el consumo de memoria es de unos pocos MB con el runtime.
- **GPU recomendadas:** no se especifican. El modelo está pensado para ejecución en CPU, navegador y dispositivos edge; el runtime de inferencia (frontend y backend ONNX) se descarga por separado.
- **Cabe en GPU consumer:** sí; el modelo cabe incluso en CPU, móvil o navegador.
- **Opciones de despliegue:** transformers.js (ONNX), cargador Python `kecil_tts`, paquete npm `@suarify/kecil-tts-1m`, demos en GitHub Pages y Hugging Face Spaces; vLLM, llama.cpp, Ollama y TGI no aplican (no es un LLM).
- **Latencia y throughput:** no disponibles; el autor recomienda frases cortas y velocidad 1.0, lo que sugiere que la longitud de la frase afecta al tiempo de inferencia.
- **Almacenamiento:** fichero ONNX de ~1 MB, más el frontend y el runtime compartidos (tamaño no especificado en el README).

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos TTS comparables de terceros. El README sí compara las dos variantes de Kecil TTS (1 MB frente a 8 MB) en la sección de evaluación:

| Modelo | Tamaño | Error medio de carácter | Exactos | Licencia |
|---|---:|---:|---:|---|
| Kecil TTS 1M (este modelo) | ~1 MB (987.473 B) | 9,86 % | 18/46 | No disponible |
| Kecil TTS 8 MB (`kecil-sean2-malay`) | 8.488.128 B | 7,48 % | 22/46 | No disponible |

## Limitaciones y advertencias

- **Ámbito lingüístico:** el modelo está orientado exclusivamente a malayo de Malasia. No hay datos sobre comportamiento en inglés u otros idiomas o variedades.
- **Naturalidad percibida no medida:** las evaluaciones del README son de inteligibilidad por ASR, no de calidad percibida. El autor recomienda escuchar cuidadosamente nombres, importes de dinero y frases en inglés antes del uso.
- **Sesgos:** no documentados en la información disponible. La voz es una voz masculina sintética única.
- **Riesgo de alucinación:** en TTS, el equivalente es omitir, repetir o distorsionar fonemas; el error de carácter del ~10 % en ASR sugiere que puede haber errores de pronunciación puntuales.
- **Formato de entrada rígido:** requiere normalización de texto y diccionarios de pronunciación compartidos, IDs de fonemas Kecil con ceros en los extremos, diptongos con glide, sin marcas de acento y preservando `r` y `a` final. El uso sin el frontend correcto degrada la calidad.
- **Licencia:** no disponible. El README indica "AS IS" sin garantías ni responsabilidad y pide contactar a Suarify para permisos de reutilización. No se especifica un uso comercial permitido; aclarar con el autor antes de producción.
- **Transparencia ética:** el autor pide informar a los oyentes cuando la voz sea sintética.
- **Empaquetado:** el fichero ONNX por sí solo no es suficiente; el frontend de texto y el runtime son descargas separadas, lo que añade dependencias de despliegue.
- **Verificación de integridad:** el README sugiere comprobar el digest SHA-256 en `SHA256SUMS.txt` tras la descarga.
- **Madurez:** el repositorio tiene 66 descargas y 0 likes, lo que indica bajo uso y validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-sean
- Modelo base: https://huggingface.co/Suarify/kecil-sean2-malay
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Repositorio GitHub: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB (GitHub): https://github.com/suarify/kecil-tts-js
- Fichero ONNX: https://huggingface.co/Suarify/kecil-tts-1m-sean/blob/main/onnx/model_quantized.onnx
