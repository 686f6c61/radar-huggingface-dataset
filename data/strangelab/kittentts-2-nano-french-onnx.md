# strangelab/KittenTTS-2-Nano-French-ONNX

## Resumen

KittenTTS 2 Nano French ONNX es una adaptacion cuantizada a ONNX del modelo de sintesis de voz KittenML/kitten-tts-2-nano, publicada por el usuario strangelab. Se trata de un modelo text-to-speech en frances, derivado del Nano original de KittenML, con el que comparte arquitectura y pesos de partida, pero modificado para limitar la pausa inicial predicha a 250 ms antes de la sintesis. El problema que aborda es concreto: el modelo original puede generar un sonido de apertura largo (del tipo "euh") antes de la primera palabra.

La publicacion ofrece dos grafos: uno en int8 (17,37 MB) y otro en int4 (8,83 MB), disenados para inferencia en CPU y uso offline, con aplicaciones como audiolibros o entornos sin GPU. Incluye tres voces francesas (Juliette, Gabriel y Nicolas) y salida en WAV mono a 24 kHz. Es relevante porque demuestra una intervencion quirurgica sobre un TTS pequeno para mejorar la latencia percibida al inicio del habla, con mediciones reproducibles y codigo de evaluacion publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal (base KittenTTS 2 Nano, exportado a ONNX); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (17.365.131 bytes) e int4 (8.833.255 bytes) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (kitten_tts_2_nano_fr.onnx y kitten_tts_2_nano_fr_int4.onnx); fichero de voces francesas de 1,57 MB adicional |

## Arquitectura y entrenamiento

El modelo es una cuantizacion y adaptacion del base KittenML/kitten-tts-2-nano, con relacion `quantized` respecto al original. No se dispone de informacion sobre la arquitectura interna del Nano original ni sobre los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Lo que si esta documentado es la modificacion aplicada: se impuso un limite de diez frames (250 ms) a la pausa inicial predicha, segun la propuesta de la issue 196 del repositorio KittenTTS, aplicada a ambos grafos franceses (int8 e int4). La alineacion y las duraciones devueltas se ajustan a ese limite. No se eliminan palabras del texto de entrada: una hesitation escrita explicitamente ("Euh, je ne sais pas encore.") sigue siendo sintetizada.

La inferencia se ejecuta con onnxruntime sobre CPU; el autor verifico el flujo con KittenML 0.9.9 en un Apple M4 con Python 3.12, y probo el grafo int8 dentro del worker de ebook2audiobook (v26.12.16). El pipeline completo requiere phonemizer, espeakng-loader, num2words, soundfile y numpy.

## Capacidades

- Sintesis de voz en frances a partir de texto, con salida WAV mono a 24 kHz.
- Tres voces seleccionables: Juliette, Gabriel y Nicolas.
- Limitacion de la pausa inicial predicha a 250 ms, reduciendo el sonido de apertura no deseado.
- Ejecucion en CPU y modo offline, sin dependencia de GPU.
- Dos variantes de peso: int8 (mayor fidelidad, 17,37 MB) e int4 (menor huella, 8,83 MB).
- Integracion con la libreria KittenML (v0.9.9) y con el worker de ebook2audiobook.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente text-to-speech.

## Casos de uso

- Audiolibros offline en frances: el modelo puede generar narracion por capitulos en CPU, con el grafo int8 para mayor calidad o int4 para reducir el espacio en disco; la pausa inicial acotada evita silencios o sonidos extranos al comienzo de cada parrafo.
- Lectura de notificaciones y avisos en aplicaciones de escritorio: al caber en 8,83-17,37 MB y ejecutarse en CPU, se puede empaquetar en un cliente ligero sin GPU ni conexion a red.
- Asistentes de voz locales para personas con discapacidad visual: sintesis de frases cortas con tres voces distintas para personalizar la experiencia, con latencia de arranque controlada por el limite de 250 ms.
- Generacion de contenido educativo en frances: produccion de clips de audio para cursos o ejercicios de idiomas, con la posibilidad de elegir voz por locutor.
- Integracion en pipelines de ebook2audiobook: el grafo int8 ya se probo en el worker de KittenTTS de ese proyecto, por lo que encaja en flujos de conversion de libros electronicos a audio.
- Prototipado de interfaces conversacionales en frances: al ser un modelo pequeno y Apache 2.0, sirve para validar prompts y voces antes de escalar a un TTS mayor.
- Sistemas embebidos o de bajo consumo: el grafo int4 de 8,83 MB permite desplegar TTS en dispositivos con poca memoria y sin acelerador.

## Benchmarks y rendimiento

Los datos proceden del model-index declarado por el autor (no verificados). La evaluacion usa seis frases cortas en frances y las tres voces, con 18 grabaciones por grafo, en CPU. Se compara el grafo original con el modificado (limite de 250 ms). Las metricas de "primeras palabras" se obtuvieron con Whisper Small, ignorando mayusculas y puntuacion; no hay valoraciones humanas.

| Metrica | int8 original | int8 limitado | int4 original | int4 limitado |
|---|---:|---:|---:|---:|
| Tamano del grafo (bytes) | 17.365.131 | 17.365.131 | 8.833.255 | 8.833.255 |
| Mediana de inicio predicho (ms) | 900 | 250 | 912,5 | 250 |
| Frames activos antes del habla (18 grabaciones) | 346 | 44 | 340 | 43 |
| Primeras palabras coincidentes (de 18) | 9 | 10 | 9 | 11 |

Los frames activos se contaron como frames de 25 ms con RMS superior a -45 dBFS dentro de la apertura predicha, excluyendo los ultimos 50 ms. El autor advierte que esta prueba no establece mejor pronunciacion ni calidad de voz general, y que puede haber variacion entre ejecuciones. Como referencia, el modelo Pico de KittenML, con cuatro voces francesas, dio siete frames activos en 24 grabaciones con las mismas frases.

## Requisitos de hardware

- Inferencia en CPU; no se requiere GPU. El autor probo en un Apple M4 con Python 3.12.
- Huella en disco: 17,37 MB (int8) u 8,83 MB (int4) para el grafo, mas 1,57 MB del fichero de voces francesas.
- VRAM estimada: no aplica en el modo documentado (CPU con onnxruntime); no hay datos de consumo en GPU.
- Cabe en cualquier equipo consumer, incluidos dispositivos de baja memoria, gracias al tamano int4.
- Despliegue: onnxruntime con KittenML 0.9.9 (instalacion `--no-deps` mas dependencias ONNX), o el worker de ebook2audiobook v26.12.16. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles; solo se reporta la mediana de inicio predicho (250 ms tras el limite) y el recuento de frames activos.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Voces | Licencia | Notas |
|---|---|---|---|---|---|
| KittenTTS 2 Nano French ONNX (este) | 17,37 MB (int8) / 8,83 MB (int4) | fr | 3 (Juliette, Gabriel, Nicolas) | Apache 2.0 | Pausa inicial limitada a 250 ms; 44/43 frames activos |
| KittenML/kitten-tts-2-nano (original) | no disponible | no disponible | no disponible | Apache 2.0 (segun base) | Sin limite de apertura; 346/340 frames activos en la misma prueba |
| KittenML/kitten-tts-2-pico | no disponible | fr (entre otros) | 4 en frances | no disponible | 7 frames activos en 24 grabaciones con las mismas frases |

No se dispone de datos de benchmarks de otros TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta frances; no hay evidencia de funcionamiento en otros idiomas.
- La evaluacion se basa en 18 grabaciones por grafo y en un reconocedor automatico (Whisper Small); no hay valoraciones humanas de calidad o pronunciacion.
- El reconocedor a veces omitio hesitaciones escritas o malinterpreto numeros, por lo que las metricas de primeras palabras son aproximadas.
- La limitacion de 250 ms reduce el tiempo en que puede aparecer sonido, pero no elimina palabras no deseadas; los frames activos incluyen respiraciones y partes de palabras reales.
- Puede haber variacion entre ejecuciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben respetarse; no se detallan restricciones adicionales.
- El despliegue en ebook2audiobook requiere reemplazar manualmente el fichero int8 en una copia de la carpeta Nano instalada; el preset integrado descarga el original.
- No hay datos sobre sesgos, riesgo de alucinacion (poco aplicable a TTS) ni limites de longitud de texto de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/KittenTTS-2-Nano-French-ONNX
- Modelo base: https://huggingface.co/KittenML/kitten-tts-2-nano
- Modelo Pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Libreria KittenML 0.9.9: https://pypi.org/project/kittenml/0.9.9/
- Issue 194 (reporte del sonido de apertura): https://github.com/KittenML/KittenTTS/issues/194
- Issue 196 (propuesta del limite de diez frames): https://github.com/KittenML/KittenTTS/issues/196
- Worker de ebook2audiobook: https://github.com/DrewThomasson/ebook2audiobook/blob/616129c3b498436f91ea3fc571fec777f1a10843/lib/classes/tts_engines/workers/kitten_tts_worker.py
- Whisper Small (faster-whisper): https://huggingface.co/Systran/faster-whisper-small/tree/536b0662742c02347bc0e980a01041f333bce120
