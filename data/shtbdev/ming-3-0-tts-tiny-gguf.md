# shtbdev/ming-3.0-tts-tiny-gguf

## Resumen

`ming-3.0-tts-tiny-gguf` es una conversion cuantizada del modelo de sintesis de voz `inclusionAI/Ming-3.0-tts-tiny` (revision `4eda056fd56d6e368514b6f0aac6271f6e486f6c`) publicada por el usuario `shtbdev` en formato GGUF. El modelo original pertenece a inclusionAI y se distribuye bajo licencia MIT. El paquete incluye los pesos en GGUF Q4_K/Q8_0/BF16, el parche `ming3-tts-tiny.patch` que anade soporte para la familia `ming3_tts` a audio.cpp, el script de conversion `convert.py` y la licencia original.

El objetivo de esta conversion es ejecutar un modelo TTS de arquitectura mixta (backbone con capas de mezcla de expertos y modulos KDA, cabecera de flujo, agregador, VAE de audio y encoder de hablante) en entornos locales mediante audio.cpp, sin depender de llama.cpp. Segun el autor, no es compatible con llama.cpp y requiere audio.cpp en el commit `3c49dad` con el parche aplicado.

Es relevante porque demuestra que un TTS de inclusionAI con soporte para siete idiomas puede ejecutarse en un Apple M4 con 16 GB de memoria con un consumo maximo medido de 6,2 GB y una latencia inicial de aproximadamente 0,5 s en modo streaming. El repositorio ocupa 5,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone con capas de mezcla de expertos y modulos KDA; cabecera de flujo, agregador, VAE de audio y encoder de hablante |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo original trunca cada emision a los 15 s sin voz integrada; el parche divide el texto) |
| Tipos de cuantizacion | Q4_K (matrices de expertos), Q8_0 (resto del backbone, embeddings, cabecera de flujo, agregador y VAE de audio), BF16 y F32 (normas, router, convoluciones, speaker encoder y valores KDA) |
| Idiomas soportados | zh, en, ja, ko, de, fr, es |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `ming-3.0-tts-tiny-q4_k.gguf`) |

## Arquitectura y entrenamiento

La model card describe que los pesos no se entrenaron ni modificaron: cada tensor se copio o cuantizo a partir de los pesos publicados en BF16. Las matrices de los expertos de las capas de mezcla de expertos se cuantizaron a Q4_K; el resto del backbone, el token embedding, la cabecera de flujo, el agregador y el VAE de audio a Q8_0; las normas, pesos del router, convoluciones, cabecera de parada, proyeccion de hablante y matrices cuyo ancho no encaja en bloques Q8_0 se mantienen en BF16; y los sesgos del router, los valores `A_log` y `dt_bias` de KDA y el encoder de hablante en F32. La cabecera de salida de texto (`lm_head`) se omite porque la sintesis de voz no la utiliza.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original. La model card indica que el backbone cuantizado difiere poco de los pesos BF16 publicados: coseno medio de 0,999 tras las 24 capas y el mismo punto de parada en tres de tres clips. El parche anade la familia `ming3_tts` a audio.cpp, envia el idioma a las voces integradas para idiomas distintos de ingles y chino, divide el texto para respetar el limite de 15 segundos y usa solo la voz de una referencia cuando esta supera aproximadamente los 7 segundos.

## Capacidades

- Sintesis de voz (text-to-speech) en chino, ingles, japones, coreano, aleman, frances y espanol.
- Voces integradas (cuatro en las pruebas del autor) y clonacion de voz a partir de un clip de referencia.
- Modo streaming: el parche usa 7 pasos de flujo para que el habla pueda reproducirse mientras se genera.
- Control del idioma en la sintesis mediante el parche, que lo envia a las voces integradas salvo en ingles y chino.
- Gestion de textos largos: el parche divide el texto para evitar el corte a los 15 segundos del modelo original.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Lectura de articulos y documentos en local: el modelo sintetiza texto en siete idiomas y el parche divide los textos largos en fragmentos compatibles con el limite de 15 segundos, por lo que puede integrarse en lectores de pantalla o herramientas de accesibilidad sin conexion.
- Asistentes de voz en escritorio: con 6,2 GB de pico de memoria en un Apple M4 de 16 GB, cabe en un portatil para generar respuestas habladas en tiempo real con una latencia inicial de unos 0,5 s.
- Clonacion de voz para audiolibros o podcast: el modelo admite una referencia de voz de hasta aproximadamente 7 segundos, lo que permite generar narraciones con una voz concreta en ingles, chino, japones, aleman, frances o espanol.
- Pruebas de calidad de transcripcion: el autor valida las salidas con Whisper small, de modo que el modelo puede usarse como generador de datos sinteticos para evaluar sistemas ASR.
- Prototipado de interfaces conversacionales multilingues: cubre siete idiomas con un unico checkpoint, lo que reduce el numero de modelos a desplegar en un asistente de atencion al cliente en fase de prueba.
- Investigacion sobre TTS cuantizado: el repositorio incluye `convert.py` y el parche, lo que permite reproducir la conversion y comparar el backbone cuantizado con los pesos BF16 originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de comportamiento en un Apple M4 con 16 GB de memoria y backend Metal:

| Flujo (`num_inference_steps`) | Segundos de trabajo por segundo de habla | Primer sonido |
|---|---|---|
| 10 (valor publicado) | aproximadamente 1,2 | aproximadamente 0,6 s |
| 7 (valor por defecto del parche) | aproximadamente 0,9 | aproximadamente 0,5 s |

Ademas, con 7 pasos, 30 de 30 clips de prueba en ingles (cuatro voces integradas y una clonada, seis semillas) se transcribieron sin errores de palabra con Whisper small. Con el envio de idioma del parche, 22 de 22 clips en japones, aleman, frances, espanol y coreano se transcribieron sin errores de palabra. El consumo maximo de memoria es de 6,2 GB y cada sesion abierta carga su propia copia de los pesos.

## Requisitos de hardware

- VRAM o memoria estimada: pico medido de 6,2 GB en un Apple M4 con 16 GB de memoria y backend Metal; cada sesion abierta carga su propia copia de los pesos.
- GPU recomendadas: no disponible; el unico entorno medido en la model card es un Apple M4 con Metal. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: el modelo cabe en un Apple M4 de 16 GB; no hay datos sobre GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: audio.cpp en el commit `3c49dad` con `ming3-tts-tiny.patch` aplicado. No funciona con llama.cpp. La compilacion de referencia usa el backend ggml con `-DBUILD_SHARED_LIBS=ON -DGGML_METAL=OFF -DGGML_BLAS=OFF` y la libreria `libggml-base`.
- Latencia y throughput: aproximadamente 0,5 s hasta el primer sonido y aproximadamente 0,9 s de trabajo por segundo de habla con 7 pasos. Con 5 o 6 pasos es mas rapido, pero sube el volumen y puede saturar.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base del que procede esta conversion:

| Modelo | Formato | Cuantizacion | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `shtbdev/ming-3.0-tts-tiny-gguf` | GGUF | Q4_K / Q8_0 / BF16 / F32 | zh, en, ja, ko, de, fr, es | MIT | Requiere audio.cpp con parche; omite `lm_head` |
| `inclusionAI/Ming-3.0-tts-tiny` | no disponible | BF16 | zh, en, ja, ko, de, fr, es | MIT | Modelo original; sin datos de rendimiento en la informacion disponible |

## Limitaciones y advertencias

- Dependencia de un fork y un parche: el GGUF no funciona con llama.cpp ni con audio.cpp sin el parche `ming3-tts-tiny.patch` en el commit `3c49dad`.
- El modelo original trunca cada emision a los 15 segundos cuando no se usa una voz integrada y descarta las palabras restantes; el parche divide el texto para evitarlo, pero esa logica reside en el parche, no en los pesos.
- Sin el parche, el codigo publicado no envia el idioma a las voces integradas y estas leen kanji japones como chino y pronuncian mal algunas palabras alemanas.
- Con 5 o 6 pasos de flujo aumenta el volumen y puede producir saturacion; el valor recomendado por el parche es 7.
- Cada sesion abierta carga una copia propia de los pesos, por lo que el consumo de memoria crece con la concurrencia.
- El autor advierte de que una nueva ejecucion de `convert.py` produce los mismos tipos por tensor pero no los mismos bytes, porque la cabecera de flujo se cuantizo en un paso separado y la lista de opciones del archivo se actualizo despues.
- La cuantizacion solo esta validada con coseno medio de 0,999 tras 24 capas y el mismo punto de parada en tres clips; no hay evaluacion subjetiva de calidad de voz publicada.
- No hay datos sobre sesgos de voz, idioma o hablante ni sobre el dataset de entrenamiento del modelo original.
- El repositorio tiene 5,9 GB y no registra descargas ni likes a fecha de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shtbdev/ming-3.0-tts-tiny-gguf
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
