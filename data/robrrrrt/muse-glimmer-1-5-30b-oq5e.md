# robrrrrt/Muse-Glimmer-1.5-30B-oQ5e

## Resumen

Muse-Glimmer-1.5-30B-oQ5e es una cuantizaci\u00f3n de precisi\u00f3n mixta del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario robrrrrt en Hugging Face. El checkpoint se ha generado con oQ (oMLX v0.8.9), el cuantizador de la aplicaci\u00f3n oMLX para Apple Silicon, combinando capas en 5, 6 y 8 bits afines con grupos de 64 par\u00e1metros y un residuo m\u00ednimo en BF16. El resultado es un checkpoint de texto con 27,855 mil millones de pesos l\u00f3gicos y una media efectiva de 5,700 bits por peso, pensado para ejecutarse en macOS mediante MLX.

El modelo base pertenece a la familia Muse Glimmer 1.5 de 30B par\u00e1metros, con una longitud de contexto declarada de hasta 1024K tokens. Esta versi\u00f3n cuantizada conserva \u00fanicamente la torre de texto: no incluye torres de visi\u00f3n ni de audio, ni cabeza MTP. Su inter\u00e9s pr\u00e1ctico radica en que reduce el espacio de almacenamiento a 19,8 GB, lo que permite cargar el modelo en Macs de 48 GB o m\u00e1s con contexto completo y obtener entre 26 y 69 tokens/s seg\u00fan se use o no el modelo borrador.

La ficha se centra en el checkpoint cuantizado publicado, por lo que la informaci\u00f3n sobre arquitectura interna, datos de entrenamiento, benchmarks y capacidades del modelo original es limitada: la model card solo documenta el proceso de cuantizaci\u00f3n, el reparto de bits y las mediciones de rendimiento en Apple Silicon.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; el checkpoint cuantizado emplea cuantizaci\u00f3n af\u00edn de precisi\u00f3n mixta con oQ) |
| Par\u00e1metros totales | 27,855B pesos l\u00f3gicos en el checkpoint cuantizado; el modelo base se denomina 30B, pero el n\u00famero exacto de par\u00e1metros del original no est\u00e1 disponible |
| Par\u00e1metros activos | no disponible |
| Longitud de contexto | hasta 1024K tokens (l\u00edmite del modelo); el contexto m\u00e1ximo sostenible depende de la memoria del Mac (164K en 36 GB, 1024K en 48 GB o m\u00e1s) |
| Tipos de cuantizaci\u00f3n | 5 bits af\u00edn grupo 64 (89,654% de los pesos), 6 bits af\u00edn grupo 64 (5,513%), 8 bits af\u00edn grupo 64 (4,828%), BF16 (0,005%); media efectiva 5,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, biblioteca MLX, formato oQ de oMLX |

## Arquitectura y entrenamiento

No se dispone de informaci\u00f3n detallada sobre la arquitectura interna del modelo base (tipo de transformer, atenci\u00f3n, n\u00famero de capas, composici\u00f3n del dataset de entrenamiento o fases de postentrenamiento como RLHF o DPO). La model card del checkpoint cuantizado \u00fanicamente indica que el modelo fuente es meta-models/Muse-Glimmer-1.5-30B en bfloat16, en la revisi\u00f3n 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa, y que la distribuci\u00f3n de pesos incluye atenci\u00f3n, expertos compartidos y otras capas (17,327 GB), as\u00ed como embeddings y cabeza de salida (2,522 GB), lo que sugiere la presencia de expertos en la arquitectura del modelo original.

El proceso de cuantizaci\u00f3n s\u00ed est\u00e1 documentado en detalle. Se realiz\u00f3 con oMLX 0.8.9 (build 4515) sobre un Apple M5 Max de 48 GB con macOS 27.2.1 y MLX 0.32.5, aplicando el parche jundot/omlx#7208 para corregir los nombres de los tensores de salida del build de texto de Muse Glimmer. La calibraci\u00f3n emple\u00f3 128 muestras de 512 tokens para la matriz de importancia, transmitidas capa a capa desde el checkpoint de precisi\u00f3n completa, y 240 muestras de 512 tokens para el refinado oQe. Una primera subida (revisi\u00f3n 54078bb5) se hizo sin calibraci\u00f3n porque la matriz de importancia y el refinado se omitieron silenciosamente; la reconstrucci\u00f3n del 29 de diciembre de 2026 aplica la matriz a 416 tensores y refina 416, con una reducci\u00f3n del error de Hessian del 9,2% y sin cambios en el plan de bits ni en el tama\u00f1o. El resultado ocupa 19,848 GB en disco (18,485 GiB de almacenamiento de tensores) y no incluye cabeza MTP ni torres de visi\u00f3n o audio.

## Capacidades

- Generaci\u00f3n de texto y conversaci\u00f3n multi-turno en modo texto.
- Razonamiento expl\u00edcito: la salida separa las etiquetas think del contenido de la respuesta final, seg\u00fan la prueba documentada en la model card.
- Tool calling o function calling: se verific\u00f3 un ciclo completo (llamada, resultado de herramienta y respuesta final) a trav\u00e9s del servidor de oMLX con la configuraci\u00f3n de muestreo por defecto (temperatura 1,0, top-p 0,95, top-k 64).
- Generaci\u00f3n de c\u00f3digo: se documenta una prueba con una petici\u00f3n de c\u00f3digo de 1.200 tokens.
- Contexto largo de hasta 1024K tokens en hardware con 48 GB o m\u00e1s.
- Decodificaci\u00f3n especulativa mediante un modelo borrador externo (meta-models/Muse-Glimmer-1.5-30B-assistant), no incluido en el repositorio y que requiere el parche jundot/omlx#7172.
- Multiling\u00fcismo: no disponible.
- Visi\u00f3n y audio: no soportados en este checkpoint.

## Casos de uso

- Asistente conversacional en local sobre Apple Silicon: el checkpoint carga en 20,84 GB y genera a unos 26 tokens/s en un M5 Max, lo que permite un asistente privado sin conexi\u00f3n con contexto largo de hasta 1024K tokens en equipos de 48 GB.
- Agentes con herramientas en escritorio: el ciclo de tool calling verificado permite integrar el modelo en agentes locales que ejecutan funciones, interpretan el resultado y formulan la respuesta final, con el razonamiento separado de la salida visible.
- Generaci\u00f3n de c\u00f3digo asistida en Mac: con el borrador externo se alcanzan 65 a 69 tokens/s en peticiones de 1.200 tokens, adecuado para autocompletado y generaci\u00f3n de funciones en editores locales.
- An\u00e1lisis de documentos extensos: el contexto de 1024K tokens en 48 GB o m\u00e1s permite procesar libros, contratos o informes completos en una sola pasada, repartiendo el presupuesto de tokens entre peticiones concurrentes.
- Prototipado y evaluaci\u00f3n de modelos cuantizados: el repositorio documenta el plan de bits, la calibraci\u00f3n y las medidas de memoria, lo que lo convierte en referencia para reproducir cuantizaciones oQ en MLX.
- Procesamiento por lotes sin GPU dedicada: al ejecutarse \u00edntegramente en metal a trav\u00e9s de MLX, permite tareas de clasificaci\u00f3n, resumen o extracci\u00f3n de informaci\u00f3n en estaciones de trabajo Mac sin depender de CUDA.
- Servidor local mediante oMLX: la API de oMLX expone el modelo para aplicaciones locales, con un presupuesto de memoria balanceado que reserva entre el 3% y el 8% de la RAM (3 a 8 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informaci\u00f3n disponible. La model card solo incluye mediciones de carga y velocidad, no de calidad:

| M\u00e9trica | Valor |
|---|---|
| Tama\u00f1o cargado (sin borrador) | 20,84 GB |
| Velocidad de decodificaci\u00f3n sin borrador | ~26 tokens/s (greedy y muestreo) |
| Tama\u00f1o cargado con borrador | 23,55 GB |
| Velocidad con borrador | 66\u201369 tokens/s greedy; 65\u201366 tokens/s con muestreo |
| Tasa de aceptaci\u00f3n del borrador | 70\u201374% |
| Cach\u00e9 KV | ~1,6 GiB por cada 128K tokens en fp16 |

Las mediciones se tomaron en un Apple M5 Max de 48 GB con macOS 27.2.1, oMLX 0.8.9, batch 1 y la guarda de memoria equilibrada por defecto, en un hardware y software distintos de los usados para cuantizar.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 19,8 GB en disco; oMLX carga 20,84 GB sin borrador y 23,55 GB con el borrador cuantizado a 4 bits.
- Encaje por memoria en Mac, con la guarda equilibrada de oMLX: 24 GB no encaja; 36 GB admite 164K tokens (l\u00edmite del 66%) o 382K (l\u00edmite del 75%); 48, 64, 96 y 128 GB admiten los 1024K completos.
- Cach\u00e9 KV: aproximadamente 1,6 GiB por cada 128K tokens en fp16, computado sobre el total de peticiones concurrentes.
- GPU: el checkpoint requiere Apple Silicon mediante MLX; no es un formato GGUF ni est\u00e1 pensado para GPU NVIDIA o AMD. El equipo de referencia es un Apple M5 Max de 48 GB; no hay datos para otros chips.
- Opciones de despliegue: oMLX 0.8.9 o 0.8.10.dev1 (aplicaci\u00f3n y servidor local); vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato de pesos.
- El borrador externo solo se puede adjuntar con oMLX 0.8.9 o 0.8.10.dev1 si se aplica el parche jundot/omlx#7172, a\u00fan abierto y sin publicar.
- Latencia y rendimiento: 26 tokens/s sin borrador y 65\u201369 tokens/s con borrador en M5 Max; no se documenta el tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone de datos de calidad de los modelos de la misma categor\u00eda en la informaci\u00f3n proporcionada, por lo que no es posible elaborar una comparativa de rendimiento.

| Modelo | Par\u00e1metros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ5e (este) | 27,855B l\u00f3gicos (5,700 bits/peso) | hasta 1024K | Apache 2.0 | Hugging Face, formato MLX/oQ, solo texto |
| meta-models/Muse-Glimmer-1.5-30B | denominaci\u00f3n 30B (par\u00e1metros exactos no disponibles) | hasta 1024K | Apache 2.0 | Hugging Face, bfloat16 |
| meta-models/Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | Hugging Face, borrador para decodificaci\u00f3n especulativa |

## Limitaciones y advertencias

- Sesgos: no hay informaci\u00f3n sobre sesgos del modelo base en la documentaci\u00f3n disponible.
- Alucinaci\u00f3n: riesgo inherente a los modelos de lenguaje; la cuantizaci\u00f3n a una media de 5,700 bits puede a\u00f1adir degradaci\u00f3n adicional, no evaluada en la informaci\u00f3n disponible.
- Idioma: no se especifican los idiomas soportados; no hay garant\u00edas documentadas para espa\u00f1ol u otras lenguas distintas del ingl\u00e9s.
- Compatibilidad: los pesos est\u00e1n en formato MLX/oQ y solo se pueden usar con oMLX; no se pueden cargar con llama.cpp, Ollama, vLLM o TGI, ni en GPU NVIDIA.
- Versiones: la cuantizaci\u00f3n depende de dos parches abiertos y no incluidos en release (jundot/omlx#7208, aplicado para el fix de calibraci\u00f3n, y jundot/omlx#7172, necesario para el borrador). Sin el primero, la calibraci\u00f3n se omit\u00eda en silencio.
- El borrador no forma parte del repositorio y debe descargarse aparte; adem\u00e1s se cuantiza a 4 bits al cargarse.
- El checkpoint es solo texto: no dispone de visi\u00f3n ni audio, y no incluye cabeza MTP.
- El n\u00famero de par\u00e1metros del ID (30B) no est\u00e1 verificado; no conviene inferir de \u00e9l el tama\u00f1o real de los pesos ni el consumo de VRAM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base debe considerarse en sus propios t\u00e9rminos.
- Publicaci\u00f3n: el repositorio tiene 110 descargas y 1 me gusta, con fechas de creaci\u00f3n y actualizaci\u00f3n del 28 y 29 de diciembre de 2026; es un checkpoint muy reciente con poca validaci\u00f3n comunitaria.

## Enlaces

- Repository en Hugging Face: https://huggingface.co/robrrrrt/Muse-Glimmer-1.5-30B-oQ5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizador oQ (omlx): https://github.com/jundot/omlx
- Parche de nombres de tensores: https://github.com/jundot/omlx/pull/7208
- Parche de adjuntado del borrador: https://github.com/jundot/omlx/pull/7172
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
