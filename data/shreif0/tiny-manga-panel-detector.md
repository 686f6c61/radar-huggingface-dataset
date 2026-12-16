# shreif0/tiny-manga-panel-detector

## Resumen

tiny-manga-panel-detector es una cuantizacion INT8 en formato NCNN del detector de paneles de manga leoxs22/manga-panel-detector-yolo26n, basado en la arquitectura YOLO26n. Lo publica el usuario shreif0 y su objetivo es llevar la deteccion de paneles de manga a lectores de libros electronicos antiguos (e-readers con pantalla e-ink y CPU ARMv7 como el Kindle Paperwhite 4), sin Python y sin servidor.

El modelo resuelve un problema muy concreto: detectar automaticamente los paneles de una pagina de manga para permitir navegacion panel a panel en dispositivos con recursos muy limitados. La cuantizacion estatica PTQ en Tencent NCNN (pnnx, ncnn2table y ncnn2int8) reduce los pesos a 2,5 MB en INT8 y permite inferencia en 0,60 s por pagina con 21,9 MB de RAM pico en un Kindle Paperwhite 4 de 2018.

Es relevante porque demuestra que un detector de objetos puede ejecutarse en hardware de 2018 con Cortex-A9 a 1 GHz, integrandose como plugin de KOReader (2,9 MB) y con un daemon C++ estatico en musl para ARMv7-A con NEONv1. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos), cuantizado a INT8 en NCNN |
| Parametros totales | no disponible (pesos INT8 de 2,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 estatico (PTQ via pnnx, ncnn2table y ncnn2int8) |
| Idiomas soportados | no disponible (modelo de vision; el contenido objetivo es manga japones) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (.bin y .param) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de la familia YOLO26n, tomado como base de leoxs22/manga-panel-detector-yolo26n y cuantizado a INT8 mediante post-training quantization estatica en Tencent NCNN. El flujo de conversion es pnnx, seguido de ncnn2table para la calibracion y ncnn2int8 para generar los pesos enteros. El modelo base se entreno sobre el dataset Manga109-s (hal-utokyo/Manga109-s), un corpus de paginas de manga japones anotadas.

La innovacion tecnica principal es la compresion extrema: un unico fichero de pesos INT8 de 2,5 MB compartido por dos grafos .param con resoluciones de entrada de 320 px y 416 px. Ademas, el paquete incluye un daemon C++ estatico en musl para ARMv7-A con NEONv1 (1,7 MB) y para Linux x86_64, con una rutina de rescate de bocadillos de texto (speech-bubble rescue) de menos de 2 ms. No se dispone de informacion sobre el numero de tokens, composicion del dataset o uso de tecnicas de ajuste fino adicionales.

## Capacidades

- Deteccion de paneles de manga en paginas de e-reader, con dos resoluciones de entrada (320 px y 416 px).
- Inferencia en CPU ARMv7 sin Python ni dependencias de servidor.
- Rescate de bocadillos de texto (speech-bubble rescue) con latencia inferior a 2 ms.
- Orden de lectura por corte X-Y implementado en el codigo fuente del proyecto.
- Precarga en segundo plano de 3 paginas con prioridad reducida (nice -n 15), lo que permite un cambio de pagina de 0 ms percibido.
- Integracion como plugin de KOReader para Kindle y Kobo (tinypanel.koplugin-armv7.zip, 2,9 MB).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de objetos puro.

## Casos de uso

- Navegacion panel a panel en KOReader: el plugin detecta los paneles de cada pagina y permite saltar entre ellos con doble toque, mejorando la lectura de manga en pantallas e-ink pequenas.
- Lectura de manga en Kindle Paperwhite 4 y dispositivos similares: con 21,9 MB de RAM pico a 320 px y 0,60 s por pagina, cabe en dispositivos de 512 MB de RAM sin degradar la experiencia.
- Reordenacion de lectura (X-Y cut): el proyecto incluye logica de orden de lectura que usa las detecciones para presentar los paneles en el orden correcto de lectura japones.
- Integracion en pipelines de digitalizacion de manga: el daemon x86_64 permite procesar lotes de paginas en Linux para generar metadatos de paneles.
- Desarrollo de visores de manga en dispositivos embebidos: el daemon C++ estatico en musl y la API NCNN facilitan la integracion en firmware con recursos muy limitados.
- Prototipado de aplicaciones de lectura asistida: el demo interactivo en Hugging Face Spaces permite evaluar la deteccion antes de desplegar en hardware.
- Investigacion sobre cuantizacion INT8 en NCNN: el modelo sirve como referencia reproducible de PTQ estatica con pnnx, ncnn2table y ncnn2int8 sobre un detector YOLO26n.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones en un Kindle Paperwhite 4 (Cortex-A9 a 1 GHz):

| Entrada | RAM pico | RAM en reposo | Inferencia por pagina | Cambio de pagina |
|---|---|---|---|---|
| 320 px INT8 | 21,9 MB | 8,7 MB | 602-616 ms | 0 ms (precarga) |
| 416 px INT8 | 32,0 MB | 9,8 MB | 1009-1024 ms | 0 ms (precarga) |

No se han publicado resultados de benchmarks de precision (mAP, IoU) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. RAM pico de 21,9 MB (320 px) o 32,0 MB (416 px) en Kindle Paperwhite 4.
- GPU recomendadas: no aplica; el objetivo es CPU ARMv7-A con NEONv1. El daemon x86_64 tambien funciona en CPU de escritorio.
- Cabe en cualquier e-reader con ARMv7 y al menos 32 MB de RAM libre, incluido el Kindle Paperwhite 4 de 2018.
- Opciones de despliegue: NCNN (formato nativo), daemon C++ estatico en musl (ARMv7 y x86_64), plugin de KOReader. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia: 0,60 s por pagina a 320 px y 1,01 s por pagina a 416 px en Cortex-A9 a 1 GHz; el cambio de pagina percibido es de 0 ms gracias a la precarga en segundo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-manga-panel-detector | no disponible (2,5 MB INT8) | no aplica | 0,60-1,01 s/pagina en PW4 | AGPL-3.0 | Hugging Face, GitHub, KOReader |
| leoxs22/manga-panel-detector-yolo26n | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Detectores YOLO genericos (p. ej. YOLOv8n) | ~3,2 M | no aplica | no disponible para manga | AGPL-3.0 / otras | Amplia |

La comparativa con otros detectores de paneles de manga especificos no esta disponible en la informacion proporcionada. Frente al modelo base, la version INT8 reduce el tamano a 2,5 MB y habilita la ejecucion en ARMv7, a costa de una posible perdida de precision no cuantificada.

## Limitaciones y advertencias

- No se han publicado metricas de precision (mAP, IoU) tras la cuantizacion INT8; el impacto en calidad frente al modelo base es desconocido.
- El modelo esta entrenado sobre Manga109-s, por lo que puede degradarse en estilos de manga, webtoons o comics no representados en ese dataset.
- La licencia AGPL-3.0 impone obligaciones de copyleft: cualquier distribucion de software que lo integre debe liberar el codigo fuente bajo la misma licencia. Para uso comercial cerrado es problematica.
- Riesgo de alucinacion de detecciones en paginas con layouts atipicos (dobles paginas, paneles irregulares, fondos con textura) no cuantificado.
- El modelo no procesa texto ni idioma; no debe usarse para tareas de comprension lectora.
- La latencia de ~1 s por pagina a 416 px puede ser perceptible en dispositivos mas lentos que el Cortex-A9.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es minimo.
- El demo y el plugin dependen de un proyecto GitHub externo (shreif0/tiny-manga-panel-detector) cuya continuidad no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/shreif0/tiny-manga-panel-detector
- Modelo base: https://huggingface.co/leoxs22/manga-panel-detector-yolo26n
- Dataset: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- Demo interactivo: https://huggingface.co/spaces/skeha/tiny-manga-panel-detector
- Repositorio GitHub: https://github.com/shreif0/tiny-manga-panel-detector
- Plugin KOReader: https://github.com/shreif0/tiny-manga-panel-detector/releases/latest/download/tinypanel.koplugin-armv7.zip
