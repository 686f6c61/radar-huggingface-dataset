# strangelab/KittenTTS-2-Nano-French-ONNX

## Resumen

KittenTTS-2-Nano-French-ONNX es una cuantización en ONNX del modelo de síntesis de voz KittenML/kitten-tts-2-nano, adaptada al francés y publicada por el usuario strangelab. El modelo conserva las tres voces francesas del original (Juliette, Gabriel y Nicolas) e incorpora una modificación en el grafo que limita a 250 ms la pausa predicha antes del primer fonema, reduciendo la latencia percibida al inicio de cada frase sin eliminar las hesitaciones que el usuario escriba explícitamente en el texto.

Está pensado para inferencia en CPU y escenarios offline, como la generación de audiolibros o la lectura de textos en francés. Se distribuye en dos variantes cuantizadas: int8 (17,37 MB de grafo) e int4 (8,83 MB), lo que permite ejecutarlo en entornos con recursos muy limitados. La librería de referencia es ONNX Runtime, gestionada a través del paquete Python kittenml (versión 0.9.9 probada por el autor).

La relevancia actual reside en su tamaño reducido, su licencia Apache 2.0 y su enfoque en un caso de uso concreto: TTS francés de baja latencia en CPU sin dependencia de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) exportada a ONNX; arquitectura interna del modelo base no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto) |
| Tipos de cuantización | int8 e int4 |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos int8 e int4; fichero de voces francés de 1,57 MB adicional) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base KittenML/kitten-tts-2-nano, un sistema de text-to-speech de tamaño reducido. La información disponible no detalla la arquitectura interna del modelo original (tipo de red, capas, mecanismo de generación acústica) ni los datos de entrenamiento empleados (número de tokens, horas de audio, composición del corpus o si hubo ajuste fino con RLHF/DPO).

La innovación destacable de esta variante es la modificación del grafo de inferencia para limitar la pausa inicial predicha a 250 ms. Según las mediciones del autor, esto reduce la mediana de inicio predicho de 900 ms a 250 ms en int8 (de 912,5 ms a 250 ms en int4) y los frames activos antes del habla de 346 a 44 en int8 (de 340 a 43 en int4). El modelo se exporta a ONNX y se ejecuta con ONNX Runtime, con dependencias adicionales como phonemizer, espeakng-loader, soundfile, numpy y num2words. La salida son ficheros WAV mono a 24 kHz.

## Capacidades

- Síntesis de voz en francés a partir de texto, con salida en WAV mono a 24 kHz.
- Tres voces disponibles: Juliette, Gabriel y Nicolas.
- Control de la pausa inicial predicha (limitada a 250 ms) sin eliminar hesitaciones escritas por el usuario.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Funcionamiento offline una vez descargados los ficheros del modelo y las voces.
- Integración con el paquete Python kittenml (versión 0.9.9) y con el worker de ebook2audiobook (v26.12.16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Generación de audiolibros en francés: el modelo puede convertir capítulos completos de texto a audio en CPU, con ficheros de grafo de 8,83 MB (int4) o 17,37 MB (int8), lo que facilita el procesamiento por lotes en servidores sin GPU. El autor lo probó integrado en el worker de ebook2audiobook.
- Lectura de textos en aplicaciones offline: al ejecutarse con ONNX Runtime y no requerir conexión, es adecuado para aplicaciones de escritorio o móviles que lean contenido en francés sin enviar datos a la nube.
- Asistentes de voz locales con baja latencia inicial: la limitación de la pausa inicial a 250 ms reduce el tiempo hasta el primer fonema, lo que mejora la percepción de respuesta en interfaces conversacionales.
- Síntesis para sistemas embebidos o dispositivos con poca memoria: la variante int4 (8,83 MB) permite desplegar TTS francés en entornos con restricciones de almacenamiento y RAM.
- Accesibilidad: lectura en voz alta de documentos, noticias o correos en francés para usuarios con discapacidad visual, con tres voces para personalizar la experiencia.
- Prototipado de pipelines TTS en investigación: el modelo sirve como referencia ligera para comparar técnicas de cuantización o de recorte de pausas iniciales en entornos controlados.

## Benchmarks y rendimiento

Los datos declarados por el autor provienen de un conjunto de prueba con seis frases cortas en francés y las tres voces (18 grabaciones por grafo), ejecutado en CPU. La comparación es entre el grafo original y el mismo grafo con la pausa inicial limitada a 250 ms. El reconocimiento de la primera palabra se realizó con Whisper Small, sin valoración humana.

| Métrica | int8 original | int8 limitado | int4 original | int4 limitado |
|---|---:|---:|---:|---:|
| Tamaño del grafo (bytes) | 17.365.131 | 17.365.131 | 8.833.255 | 8.833.255 |
| Mediana de inicio predicho (ms) | 900 | 250 | 912,5 | 250 |
| Frames activos antes del habla (18 grabaciones) | 346 | 44 | 340 | 43 |
| Primera palabra coincidente (de 18) | 9 | 10 | 9 | 11 |

El autor indica que estos resultados no establecen mejor pronunciación ni calidad general de voz, y que se espera variación entre ejecuciones. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; no se menciona soporte GPU en la información proporcionada.
- Cabe en cualquier CPU consumer: el autor lo probó en un Apple M4 con Python 3.12; el tamaño del grafo (8,83 MB en int4, 17,37 MB en int8) más el fichero de voces (1,57 MB) es mínimo.
- Opciones de despliegue: ONNX Runtime mediante el paquete Python kittenml (0.9.9), con dependencias onnxruntime, soundfile, numpy, huggingface_hub, phonemizer, espeakng-loader y num2words; también integrado en el worker de ebook2audiobook (v26.12.16).
- Latencia y throughput estimados: la mediana de inicio predicho es de 250 ms tras la modificación; no se proporcionan datos de throughput ni de latencia total por frase.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KittenTTS-2-Nano-French-ONNX (este) | No disponible | No aplica (TTS) | Mediana de inicio 250 ms; 10-11/18 primeras palabras correctas | Apache 2.0 | Hugging Face, ONNX |
| KittenML/kitten-tts-2-nano (base) | No disponible | No aplica (TTS) | Mediana de inicio 900-912,5 ms según cuantización | No disponible en la información | Hugging Face |
| KittenML/kitten-tts-2-pico | No disponible | No aplica (TTS) | No disponible | No disponible en la información | Hugging Face |

La información disponible solo menciona Pico como alternativa pequeña con voces francesas, sin datos comparativos de rendimiento. No se dispone de comparativas con otros sistemas TTS.

## Limitaciones y advertencias

- El modelo solo soporta francés; no se ha entrenado ni validado para otros idiomas.
- La limitación de la pausa inicial a 250 ms no elimina las hesitaciones escritas por el usuario (por ejemplo, "Euh, je ne sais pas encore."); la duración real del silencio puede variar.
- Los benchmarks del autor son reducidos (18 grabaciones por grafo), sin valoración humana, y el reconocimiento con Whisper Small puede omitir hesitaciones o confundir números; no permiten concluir mejoras de pronunciación o calidad de voz.
- Riesgo de alucinación no aplica en el sentido de texto generativo, pero el reconocimiento automático de la primera palabra mostró solo 9-11 coincidencias de 18, lo que indica posibles errores de pronunciación o de transcripción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base KittenML/kitten-tts-2-nano debe verificarse por separado si se redistribuye.
- La integración con ebook2audiobook requiere una copia separada de la carpeta Nano instalada con el fichero int8 francés reemplazado, ya que el preset integrado descarga el original.
- No se dispone de información sobre sesgos de voz, latencia en otros hardware ni comportamiento con textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/KittenTTS-2-Nano-French-ONNX
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-nano
- Alternativa Pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Paquete kittenml 0.9.9: https://pypi.org/project/kittenml/0.9.9/
- Worker de ebook2audiobook: https://github.com/DrewThomasson/ebook2audiobook/blob/616129c3b498436f91ea3fc571fec777f1a10843/lib/classes/tts_engines/workers/kitten_tts_worker.py
- Whisper Small (faster-whisper): https://huggingface.co/Systran/faster-whisper-small/tree/536b0662742c02347bc0e980a01041f333bce120
