# ttsfree/mirror-drmhse-nano-edge-tts-swahili-3m

## Resumen

Mirror no modificado del modelo de síntesis de voz (text-to-speech) `nano-edge-tts-swahili-3M`, un TTS en suajili de 3,25 millones de parámetros desarrollado por drmhse y redistribuido por el usuario ttsfree para garantizar la disponibilidad de las voces que consume la aplicación TTSFree4U. El repositorio espejo fija la revisión `2dee5bdd006b33d1df522ecbf8043dc5093f1c57` del repositorio original y verifica con SHA-256 todos los ficheros de runtime, incluyendo los grafos ONNX y el lexicon del frontend.

El modelo está diseñado para inferencia en el edge: se ejecuta en un único hilo de CPU aproximadamente 170 veces más rápido que el tiempo real, sin necesidad de GPU, y se distribuye como grafos ONNX (sin requerir PyTorch) y como pesos PyTorch. La versión 2 incorpora dos voces (Zawadi, femenina, y Baraka, masculina) construidas a partir de grabaciones de estudio de lectores en suajili, y añade normalización de texto para números, monedas, horas, unidades, acrónimos y palabras en inglés.

Su relevancia radica en que ofrece una alternativa de licencia permisiva para uso comercial (CC BY-SA 4.0) frente a `facebook/mms-tts-swh`, que es no comercial (CC BY-NC 4.0), con una huella de memoria muy inferior (0,34 GB frente a 2,24 GB) y una inteligibilidad notablemente mejor según los datos publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz en grafos ONNX (text_encoder, text_frames, decoder); arquitectura interna concreta no disponible |
| Parámetros totales | 3,25 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | No disponible; se distribuye en ONNX y pesos PyTorch en precisión nativa |
| Idiomas soportados | Suajili (sw / kiswahili) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`decoder.onnx`, `text_encoder.onnx`, `text_frames.onnx` con ficheros `.data`), `voices.safetensors`, `nano-tts-sw.safetensors` (PyTorch) |
| Frecuencia de salida | 24 kHz mono |
| Voces | 2: Zawadi (femenina) y Baraka (masculina) |
| Tamaño de descarga | 20 MB (ONNX), 15 MB (PyTorch) |
| Runtimes | ONNX Runtime, PyTorch |
| Dataset citado | google/WaxalNLP |

## Arquitectura y entrenamiento

El modelo se compone de tres grafos ONNX separados (`text_encoder`, `text_frames` y `decoder`) más un fichero `voices.safetensors` de 1.168 bytes que encapsula los embeddings de las dos voces. Los grafos no contienen muestreo aleatorio; el script `onnx_tts.py` aporta el ruido y documenta la secuencia completa de llamadas, lo que permite portar el modelo a cualquier runtime ONNX (móvil, web, C++). Existe también una implementación en PyTorch con pesos `nano-tts-sw.safetensors`. El detalle del bloque de atención, los tipos de capa o los mecanismos de normalización interna no está disponible en la información proporcionada.

Los datos de entrenamiento citados son `google/WaxalNLP`, con voces diseñadas a partir de grabaciones de estudio de lectores en suajili (licencias CC BY-SA 4.0 / CC BY 4.0). No se indica el número de tokens o horas de audio, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente a TTS, pero no confirmado). Como innovación destacable, el modelo incluye un frontend de normalización de texto (`sw_frontend.py` y `frontend/lexicon-gb.tsv.gz`) que convierte números, importes, horas, unidades, acrónimos y palabras en inglés antes de la síntesis, una capacidad que el autor señala como ausente en `facebook/mms-tts-swh`.

## Capacidades

- Síntesis de voz en suajili a 24 kHz mono con dos voces seleccionables (Zawadi, femenina; Baraka, masculina).
- Normalización de texto integrada: números, moneda, horas (por ejemplo «saa 3:30»), unidades, acrónimos y palabras en inglés.
- Inferencia sin GPU en un único hilo de CPU, aproximadamente 165-175 veces más rápido que el tiempo real.
- Distribución en ONNX Runtime, sin dependencia de PyTorch, lo que permite ejecución en móvil, web o C++.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multistep ni visión: es un modelo exclusivamente TTS.

## Casos de uso

- Aplicaciones móviles sin GPU para accesibilidad en suajili: el modelo se ejecuta en ONNX Runtime con 0,34 GB de memoria pico, por lo que puede sintetizar menús, avisos y notificaciones en el propio dispositivo sin conexión a la nube.
- Sistemas de megafonía e información pública en Kenia y Tanzania: con dos voces y normalización de horas, cifras y monedas, genera avisos de transporte, salud o meteorología a partir de texto con baja latencia (32 ms por frase de 6 s).
- Asistentes de voz embebidos en Raspberry Pi o dispositivos IoT: al correr en un hilo de CPU con 20 MB de descarga, es viable en placas sin acelerador GPU.
- Lectura de contenidos en aplicaciones de noticias o radio comunitaria en suajili: el throughput de 165-175 veces el tiempo real permite convertir artículos o guiones en audio en lote con un coste de cómputo mínimo.
- Atención telefónica automatizada o IVR en suajili: las etiquetas de tiempo y números normalizadas («saa 3:30», «25%», «Dkt.») evitan errores de pronunciación habituales en voces TTS sin preprocesado.
- Educación y accesibilidad para hablantes de suajili: lectura de textos escolares con dos voces para distinguir turnos de diálogo en materiales de aprendizaje.
- Integración en pipelines de datos sintéticos para ASR: con 170 veces el tiempo real, se pueden generar miles de horas de audio suajili etiquetado para entrenar modelos de reconocimiento de voz.

## Benchmarks y rendimiento

El autor publica una comparativa frente a `facebook/mms-tts-swh` con mediciones propias de latencia, memoria e inteligibilidad. La tabla siguiente reproduce los datos disponibles:

| Métrica | nano-edge-tts-swahili-3M (Zawadi) | nano-edge-tts-swahili-3M (Baraka) | facebook/mms-tts-swh |
|---|---|---|---|
| Licencia | CC BY-SA 4.0 | CC BY-SA 4.0 | CC BY-NC 4.0 |
| Descarga | 20 MB (ONNX) | 20 MB (ONNX) | 145 MB |
| Memoria pico | 0,34 GB | 0,34 GB | 2,24 GB |
| Tiempo de carga | 0,2 s | 0,2 s | 5,7 s |
| Latencia, frase de 6 s | 32 ms | 32 ms | 627 ms |
| Velocidad, 1 hilo de CPU | 165-175× tiempo real | 165-175× tiempo real | 8× tiempo real |
| Voces | 2 (femenina, masculina) | 2 (femenina, masculina) | 1 |
| Inteligibilidad FLEURS (WER / CER) | 6,1 % / 1,2 % | 7,9 % / 1,6 % | 15,7 % / 3,3 % |
| Inteligibilidad Common Voice (WER / CER) | 8,8 % / 1,7 % | 9,8 % / 1,8 % | 17,8 % / 3,5 % |
| Naturalidad, UTMOS (FLEURS) | 3,61 | 3,54 | 2,59 |
| Normalización de texto | Sí | Sí | No |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible (no son aplicables a un modelo TTS).

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo funciona en CPU. Memoria pico medida: 0,34 GB.
- GPU recomendadas: no requerida; el autor reporta 165-175× tiempo real en un único hilo de CPU.
- Cabe en cualquier GPU de consumo (no es necesario) y en dispositivos sin GPU como Raspberry Pi o móviles con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (móvil, web, C++), PyTorch, llama.cpp y Ollama no aplican; vLLM y TGI no están soportados.
- Latencia y throughput: 32 ms por frase de 6 s, carga en 0,2 s, 165-175× tiempo real en 1 hilo de CPU (datos del autor).
- Scripts de referencia: `onnx_tts.py` (ONNX Runtime) y `nano_tts.py` (PyTorch), con 24 kHz float32 de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Tamaño descarga | Memoria pico | Voces | Inteligibilidad FLEURS (WER) |
|---|---|---|---|---|---|---|
| nano-edge-tts-swahili-3M | 3,25 M | CC BY-SA 4.0 | 20 MB (ONNX) | 0,34 GB | 2 | 6,1 % (Zawadi) / 7,9 % (Baraka) |
| facebook/mms-tts-swh | No disponible | CC BY-NC 4.0 | 145 MB | 2,24 GB | 1 | 15,7 % |
| Otros TTS en suajili | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Frente a `facebook/mms-tts-swh`, el modelo de drmhse es aproximadamente 7 veces menor en descarga, 6,6 veces menor en memoria pico, unas 20 veces más rápido en CPU y con menos de la mitad de WER en FLEURS y Common Voice. Además, permite uso comercial con atribución (CC BY-SA 4.0) frente a la restricción no comercial de MMS. No se dispone de datos de otros modelos TTS en suajili comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un mirror no modificado: los derechos pertenecen a los autores originales y este repositorio no añade ninguna licencia nueva. Cualquier fallo o actualización debe consultarse en el repositorio origen `drmhse/nano-edge-tts-swahili-3M`.
- Cobertura lingüística limitada a suajili; no se han documentado capacidades en otros idiomas.
- Sin datos de sesgos, robustez ante texto mal formado ni manejo de caracteres fuera del alfabeto latino.
- No se han publicado métricas de naturalidad fuera de UTMOS en FLEURS; el riesgo de artefactos de pronunciación con nombres propios o neologismos suajili no está cuantificado.
- Uso comercial permitido bajo CC BY-SA 4.0 con atribución obligatoria y obligación de compartir obras derivadas bajo la misma licencia (carácter copyleft).
- El repositorio espejo tiene 0 descargas y 0 likes en el momento de la consulta; para producción se recomienda fijar la revisión del origen o verificar los hashes SHA-256 listados antes de desplegar.
- El modelo requiere el script de frontend (`sw_frontend.py`) y el lexicon (`frontend/lexicon-gb.tsv.gz`) para la normalización de texto; sin ellos, la pronunciación de números, horas y unidades empeora.
- No dispone de control de prosodia, emoción ni marcas SSML documentadas; la entonación es fija por voz.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-drmhse-nano-edge-tts-swahili-3M
- Repositorio original: https://huggingface.co/drmhse/nano-edge-tts-swahili-3M
- Revisión fijada del origen: `2dee5bdd006b33d1df522ecbf8043dc5093f1c57`
- Aplicación que consume el modelo: https://ttsfree4u.vercel.app
- Dataset citado: https://huggingface.co/datasets/google/WaxalNLP
- Modelo comparable: https://huggingface.co/facebook/mms-tts-swh
