# remixerdec/SanoTTS-GGUF

## Resumen

SanoTTS-GGUF es un repositorio de pesos cuantizados en formato GGUF de la familia de modelos text-to-speech sanoTTS, publicados originalmente por Ampixa y empaquetados por el usuario remixerdec. Contiene ocho voces Piperlite (seis en ingles, una en vietnamita, una en indonesio y dos en ruso) con tres niveles de cuantizacion cada una: Q2_K, Q4_0 y Q8_0. El modelo base declarado es ampixa/sanoTTS y los pesos completos registrados en los metadatos del Hub suman 1.458.304 parametros.

El objetivo del proyecto es la sintesis de voz local en dispositivos de borde con memoria muy limitada, incluidos microcontroladores como el ESP32-S3. Los ficheros cuantizados ocupan entre 0,24 MiB y 1,91 MiB, lo que permite ejecutar TTS completo en hardware sin GPU y con decenas o cientos de kilobytes de RAM. La inferencia se realiza mediante NanoVoice.cpp, un motor disenado especificamente para este caso de uso.

La relevancia actual radica en que demuestra que la sintesis neuronal de voz puede llevarse a microcontroladores mediante cuantizacion agresiva (hasta 2 bits por peso) y tablas de fonemas compactas (formato SNL2), algo poco comun en el ecosistema TTS. La licencia GPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piperlite (familia sanoTTS); detalles internos no disponibles |
| Parametros totales | 1.458.304 (metadatos del Hub, pesos completos); por voz entre 0,51M y 1,8M segun el paquete base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | Q2_K, Q4_0, Q8_0 |
| Idiomas soportados | Ingles, ruso, vietnamita, indonesio (etiqueta de idioma del Hub: en) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (libreria ggml) |

Voces y tamanos de fichero:

| Voz | Paquete base | Q2_K | Q4_0 | Q8_0 |
|---|---|---|---|---|
| amy | amy-en-1p46m | 0,64 MiB | 0,84 MiB | 1,52 MiB |
| amy-small | amy-en-1p1m | 0,50 MiB | 0,63 MiB | 1,14 MiB |
| hfc | hfc-en-1p8m | 0,73 MiB | 1,07 MiB | 1,91 MiB |
| kristin | kristin-en-1p4m | 0,61 MiB | 0,80 MiB | 1,45 MiB |
| vi | vi-vais1000-1p46m | 0,64 MiB | 0,93 MiB | 1,64 MiB |
| id | id-newstts-1p46m | 0,64 MiB | 0,92 MiB | 1,63 MiB |
| ru-irina-0p51m | ru-irina-0p51m | 0,24 MiB | 0,32 MiB | 0,56 MiB |
| ru-irina-1p57m | ru-irina-1p57m | 0,64 MiB | 0,93 MiB | 1,64 MiB |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de modelos Piperlite de la familia sanoTTS, orientados a sintesis de voz con un frontend de texto basado en fonemas Piper. Cada voz incluye un fichero `lexicon.snl`, una tabla de busqueda SNL2 que mapea palabras a identificadores de fonemas Piper necesarios para el frontend. Los lexicones se generaron con `tools/compile-sano-lexicon.py --format snl2` a partir de la configuracion de fonemas y el diccionario de Piper correspondientes; las voces en ingles reutilizan el lexicón generado para Amy porque comparten el inventario de fonemas.

No se han publicado en la informacion disponible detalles sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica si la arquitectura es un transformer, un modelo convolucional o una variante hibrida. La innovacion tecnica destacable es la cuantizacion GGUF hasta Q2_K sobre modelos de menos de 2 millones de parametros, junto con el motor NanoVoice.cpp disenado para dispositivos de borde.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto de entrada en ingles, ruso, vietnamita e indonesio.
- Ocho voces distintas empaquetadas: amy, amy-small, hfc, kristin, vi, id, ru-irina-0p51m y ru-irina-1p57m.
- Tres niveles de cuantizacion por voz para ajustar el equilibrio entre calidad y huella de memoria.
- Ejecucion en CPU y en microcontroladores (ESP32-S3) mediante NanoVoice.cpp.
- Frontend de texto basado en fonemas Piper con lexicones SNL2 incluidos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo TTS, no un LLM.
- No dispone de modo de razonamiento ni de capacidades de vision o audio de entrada.

## Casos de uso

- Asistentes de voz en microcontroladores: el modelo Q4_0 de Amy ocupa 0,84 MiB y cabe en la memoria flash de un ESP32-S3, permitiendo generar frases cortas en aproximadamente cinco segundos sin conexion a red.
- Dispositivos IoT con avisos hablados: con la voz ru-irina-0p51m en Q2_K (0,24 MiB) se pueden emitir alertas en ruso desde sensores o actuadores con recursos minimos.
- Juguetes y dispositivos educativos: las voces amy y amy-small en cuantizacion Q4_0 ofrecen sintesis en ingles con menos de 1 MiB de almacenamiento, adecuada para hardware de bajo coste.
- Sistemas de navegacion o domotica locales: la voz kristin o hfc en Q8_0 (1,45-1,91 MiB) proporciona mayor fidelidad para anuncios de ruta o estados del hogar en dispositivos sin GPU.
- Prototipado de interfaces de voz sin nube: NanoVoice.cpp permite integrar TTS en aplicaciones de escritorio o embebidas sin depender de APIs externas, util en entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizacion en TTS: el repositorio incluye muestras originales y generadas por cada cuantizacion, lo que facilita medir la perdida de calidad entre Q2_K, Q4_0 y Q8_0 antes de desplegar.
- Localizacion de interfaces para mercados vietnamita e indonesio: las voces vi e id permiten anadir sintesis en esos idiomas a dispositivos de borde con menos de 2 MiB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento mencionado es que, en un ESP32-S3, el modelo Amy cuantizado en Q4_0 tarda aproximadamente cinco segundos en pronunciar una frase corta.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso objetivo; los pesos ocupan entre 0,24 MiB y 1,91 MiB segun voz y cuantizacion, y la inferencia se ejecuta en CPU.
- GPU recomendadas: no se requieren; el proyecto esta orientado a CPU y microcontroladores.
- Compatibilidad con GPU de consumo: irrelevante por el tamano del modelo; cualquier CPU moderna puede ejecutarlo.
- Opciones de despliegue: NanoVoice.cpp (motor oficial citado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente cinco segundos por frase corta en ESP32-S3 con Amy Q4_0; no hay datos para otras plataformas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la familia Piper tambien ofrece TTS local en CPU, pero no se dispone de cifras verificables para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SanoTTS-GGUF | 1,46M (total Hub); 0,51M-1,8M por voz | no disponible | GPL-3.0 | GGUF | Orientado a microcontroladores, 8 voces, 4 idiomas |
| Piper (referencia) | no disponible | no disponible | no disponible | no disponible | TTS local en CPU; sin datos comparativos en la informacion disponible |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft: integrar estos pesos en productos propietarios puede exigir liberar el codigo derivado; revisar con asesoria legal antes de uso comercial.
- El campo `inference: false` en la model card indica que el repositorio no esta pensado para inferencia directa con las librerias estandar del Hub; requiere NanoVoice.cpp u otro motor compatible con GGUF.
- La etiqueta de idioma del Hub solo declara `en`, aunque la model card lista en, ru, vi e id; conviene verificar el soporte real de cada voz.
- Los modelos Q2_K pueden degradar notablemente la calidad de la voz; las muestras de audio incluidas permiten evaluar la perdida antes de desplegar.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez; el riesgo de artefactos o pronunciaciones incorrectas en texto fuera de dominio es desconocido.
- El rendimiento medido (cinco segundos por frase corta en ESP32-S3) limita su uso a mensajes breves en ese hardware.
- No se especifican requisitos minimos de RAM ni de pila de ejecucion para NanoVoice.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/remixerdec/SanoTTS-GGUF
- Modelo base: https://huggingface.co/ampixa/sanoTTS
- Motor de inferencia NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Repositorio GitHub de sanoTTS: https://github.com/Ampixa/sanoTTS
- Canal de noticias citado en la model card: https://t.me/genaimon
