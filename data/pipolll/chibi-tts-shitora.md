# pipolll/chibi-tts-shitora

## Resumen

chibi-tts-shitora es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por el usuario pipolll, que añade la voz del personaje Hinata Shitora al modelo base chibi-tts de simulacra-inc mediante el procedimiento add-voice. El modelo resuelve un caso muy concreto: disponer de una voz adicional clonada y entrenada sobre una arquitectura TTS ligera, con permiso del titular de la voz, y con pesos de apenas 4,5 millones de parámetros que permiten ejecución en navegador o en CPU.

Es relevante por su extrema ligereza: el checkpoint en float32 ocupa 18,2 MB y las versiones cuantizadas GGUF int8 e int4 ocupan 4,9 MB y 3,0 MB respectivamente, lo que lo hace apto para despliegue en cliente (runtime de navegador vía npm) y para experimentación con voces personalizadas a bajo coste. La licencia Apache-2.0 facilita su reutilización, aunque el uso de la voz concreta depende de la autorización del titular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de chibi-tts de simulacra-inc) |
| Parametros totales | 4.533.451 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (checkpoint Python), int8 GGUF, int4 GGUF |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna en la información proporcionada; el modelo es un derivado de chibi-tts (simulacra-inc) al que se ha aplicado el flujo add-voice para incorporar una voz nueva. El entrenamiento se realizó con el procedimiento estándar de add-voice durante 1.000 pasos, usando como modelo profesor Irodori-TTS v5-MF (irodori-cpu) para generar 748 frases, de las cuales 744 pasaron la comprobación de lectura y se usaron para el entrenamiento. La voz de referencia tiene una duración de 9,28 segundos.

La composición de voces del modelo combina las voces base `yamato` y `mio` con la voz añadida `shitora`. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en japonés a partir de texto.
- Soporte de lectura con anotación de pronunciación (chibi-yomi) y diccionario de palabras (words.tsv).
- Selección de voz entre las disponibles en el modelo (`yamato`, `mio`, `shitora`).
- Ejecución en Python mediante la CLI de chibi-tts y en navegador mediante el runtime chibi-runtime (npm) con pesos GGUF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Locución de personajes en proyectos de ficción o videojuegos independientes: el modelo permite generar líneas de diálogo en japonés con la voz `shitora` a partir de texto, integrándose en pipelines de audio mediante la CLI de chibi-tts.
- Aplicaciones web de lectura en voz alta: las versiones GGUF int8 (4,9 MB) e int4 (3,0 MB) pueden cargarse desde chibi-runtime en el navegador, lo que permite síntesis en cliente sin servidor y con huella mínima.
- Prototipado de asistentes conversacionales en japonés: la ligereza del checkpoint (18,2 MB en float32) permite iterar rápidamente en CPU y desplegar en entornos con recursos limitados.
- Generación de avisos y anuncios cortos: el modelo está orientado a lectura calmada, adecuada para mensajes informativos, recordatorios o notificaciones de sistema en japonés.
- Investigación sobre clonación de voz con add-voice: el repositorio documenta el flujo completo (modelo profesor, número de frases, pasos de entrenamiento, voz de referencia), lo que sirve como referencia reproducible para añadir nuevas voces a chibi-tts.
- Evaluación comparativa de voces: los samples incluidos (voz añadida, voces base `mio` y `yamato`, y voz del profesor Irodori-TTS) permiten comparar calidad y naturalidad antes de adoptar el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye muestras de audio cualitativas y señala que la naturalidad del modelo no alcanza a la del profesor Irodori-TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier cuantización; el checkpoint float32 ocupa 18,2 MB y los GGUF int8 e int4 ocupan 4,9 MB y 3,0 MB respectivamente.
- GPU recomendadas: no se requiere GPU; el modelo está pensado para ejecución en CPU y en navegador.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: CLI de chibi-tts en Python, chibi-runtime (npm) para navegador con pesos GGUF. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| chibi-tts-shitora | 4.533.451 | no disponible | ja | Apache-2.0 | safetensors, GGUF |
| chibi-tts (simulacra-inc) | no disponible | no disponible | ja | Apache-2.0 (según model card) | no disponible |
| Irodori-TTS v5-MF | no disponible | no disponible | ja | no disponible | no disponible |

La comparativa se limita al modelo base chibi-tts y al modelo profesor Irodori-TTS v5-MF, ambos mencionados en la model card; no se dispone de datos de parámetros, contexto ni licencia de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- La naturalidad de la voz es inferior a la del modelo profesor Irodori-TTS; la model card lo indica explícitamente.
- Las frases que contienen el signo de exclamación pueden provocar saltos de tono; se recomienda separar con el punto japonés para estabilizar la prosodia.
- Los errores de lectura del sistema chibi-yomi se reflejan directamente en el audio generado.
- El modelo solo soporta japonés; no hay capacidades multilingües documentadas.
- El uso de la voz `shitora` está sujeto a la autorización del titular de la voz, aunque la licencia del código y los pesos sea Apache-2.0.
- El repositorio tiene un número muy bajo de descargas (7) y ningún like, lo que indica que no ha sido validado por la comunidad.
- No hay benchmarks ni métricas objetivas de calidad publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/pipolll/chibi-tts-shitora
- Modelo base chibi-tts: https://huggingface.co/simulacra-inc/chibi-tts
