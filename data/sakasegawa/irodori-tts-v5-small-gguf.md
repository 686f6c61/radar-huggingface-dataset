# sakasegawa/Irodori-TTS-v5-Small-GGUF

## Resumen

Irodori-TTS-v5-Small-GGUF es una cuantizacion en formato GGUF del modelo de sintesis de voz Irodori-TTS v5-Small desarrollado por Aratako, publicada por el usuario sakasegawa para su uso exclusivo con el runtime speech.cpp a partir de la version 0.15.0. El modelo base es un sistema de text-to-speech para japones de aproximadamente 1.280 millones de parametros, que integra ademas el codec de audio Semantic-DACVAE-Japanese-32dim del mismo autor, con una frecuencia de muestreo de 48 kHz.

La relevancia de esta publicacion es practica: empaqueta en un unico archivo GGUF tanto el modelo generativo como su codec, permite clonar voces a partir de grabaciones de referencia de hasta 120 segundos, describir la voz mediante texto libre y controlar la prosodia con etiquetas inline. Todo ello con un peso que va desde 1,11 GB en Q4_K hasta 2,75 GB en F16, lo que lo hace viable en hardware de consumo.

Conviene subrayar que estos archivos no son compatibles con llama.cpp, Ollama, LM Studio ni ninguna otra herramienta que lea GGUF de forma generica: el layout es propio de speech.cpp y el modelo solo se ejecuta dentro de ese runtime. El modelo esta liberado bajo licencia MIT y esta especializado exclusivamente en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de sintesis de voz sobre el runtime speech.cpp; el modelo base es Irodori-TTS v5-Small) |
| Parametros totales | 1.279.598.980 (1,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta parrafos de hasta un minuto de audio por peticion; referencia de voz de hasta 120 s) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT (el codec base incluye tambien Apache 2.0) |
| Formato de pesos | GGUF (layout propio de speech.cpp; no compatible con llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Irodori-TTS v5-Small mas alla de su naturaleza como sistema de text-to-speech. Lo que si se documenta es la composicion del paquete GGUF: cada archivo contiene el modelo generativo y el codec Semantic-DACVAE-Japanese-32dim en F32, con muestreo de 48 kHz. La sintesis se realiza mediante 40 pasos de Euler por defecto, con guidance del runtime oficial, y el parametro `steps` permite modificarlo por peticion.

En las cuantizaciones Q6_K, Q5_K y Q4_K, las matrices cuyas filas no forman bloques completos de 256 valores se almacenan en Q8_0, y las proyecciones down del FFN de los codificadores de hablante y de prefijo, cuyas filas tampoco forman bloques completos de 32, se guardan en F16. El autor declara una verificacion de precision frente a la implementacion oficial en float32: 110 dB de SNR en CPU para texto y leyendas, 86 dB o mas por paso de muestreo en CPU, y 63 dB y 30 dB o mas respectivamente en Metal. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Sintesis de voz en japones a 48 kHz a partir de texto con etiquetas inline que dirigen la forma de hablar de cada fragmento (por ejemplo, susurro o narracion calmada).
- Clonacion de voz a partir de una grabacion WAV de referencia de hasta 120 segundos.
- Descripcion de la voz mediante texto libre (`voice_caption`), por ejemplo un hombre de mediana edad de voz grave y calmada.
- Descripcion del estilo de habla mediante `instructions` (por ejemplo, de forma pausada y serena).
- Seleccion automatica de voz por parte del modelo cuando se indica `none` sin descripcion.
- Continuacion de una grabacion existente manteniendo su voz, mediante audio original y su transcripcion.
- Generacion de archivos de voz reutilizables (`.voice.gguf`) a partir de una o varias referencias, con hash del codec que garantiza compatibilidad entre Irodori-TTS v4.1 y v5.
- Interfaz de linea de comandos, pagina web de prueba local y API HTTP compatible con la API de voz de OpenAI a traves de `speech serve`.

## Casos de uso

- Doblaje y localizacion al japones: el modelo permite generar narracion en la voz de un actor de referencia y controlar el tono por fragmentos con etiquetas, lo que encaja en flujos de subtitulado y doblaje donde se requiere consistencia de voz entre tomas.
- Audiolibros y contenido narrado: la continuacion de una grabacion previa manteniendo la misma voz permite generar capitulos largos por tramos de hasta un minuto sin romper la identidad vocal.
- Asistentes de voz embebidos: con un peso de 1,11 GB en Q4_K, el modelo cabe en dispositivos con recursos limitados y puede integrarse en aplicaciones de escritorio o moviles con speech.cpp como runtime.
- Prototipado de voces sinteticas: la descripcion de voz por texto libre permite explorar variantes de timbre sin necesidad de grabar referencias, util en diseno de personajes o pruebas de concepto.
- Accesibilidad y lectura de textos: conversion de documentos japoneses a audio con control de prosodia mediante etiquetas, adecuado para lectores de pantalla y sistemas de lectura asistida.
- Investigacion en TTS: la verificacion de precision frente a la implementacion oficial y la disponibilidad de varias cuantizaciones facilitan experimentos reproducibles sobre cuantizacion y calidad de sintesis.
- Integracion en servicios HTTP: la API compatible con OpenAI permite sustituir un backend de voz comercial por este modelo en pipelines existentes sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MOS, MCD, WER u otros) en la informacion disponible. El autor unicamente reporta comprobaciones de fidelidad numerica frente a la implementacion oficial en float32:

| Comprobacion | CPU, F32 | Metal, F32 |
|---|---|---|
| Texto y leyendas | 110 dB SNR | 63 dB |
| Cada paso de muestreo | 86 dB o mas | 30 dB o mas |
| Sintesis completa desde el ruido oficial | 38 a 10 (dato truncado en la model card) | No disponible |

## Requisitos de hardware

- VRAM estimada: entre 1,11 GB (Q4_K) y 2,75 GB (F16) solo para los pesos; hay que anadir el overhead del codec en F32 y el estado de inferencia del runtime.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y equivalentes con 8 GB o mas. Tambien puede ejecutarse en CPU, ya que el autor reporta verificaciones en CPU con F32.
- En Apple Silicon se soporta el backend Metal, con precision reportada de 63 dB en texto y leyendas y 30 dB o mas por paso de muestreo.
- Despliegue exclusivamente mediante speech.cpp 0.15.0 o superior. No funciona en vLLM, llama.cpp, Ollama, LM Studio, TGI ni en ningun otro runtime que lea GGUF de forma generica.
- El comando `speech` descarga por defecto el archivo Q8_0 del repositorio; se puede forzar otro tipo con el sufijo correspondiente (por ejemplo `irodori-tts-v5:f16`).
- Latencia y throughput: no disponibles. La sintesis emplea 40 pasos de Euler por defecto, lo que condiciona el coste por peticion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo base sin cuantizar es Aratako/Irodori-TTS-v5-Small, del que esta publicacion es una conversion; no se dispone de otros modelos comparables documentados en la informacion.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues documentadas.
- No es compatible con el ecosistema GGUF generico: requiere speech.cpp 0.15.0 o superior y no arrancara en llama.cpp, Ollama, LM Studio ni herramientas similares.
- La sintesis esta limitada a parrafos de hasta un minuto de audio por peticion, y las referencias de voz a 120 segundos como maximo.
- Riesgo de alucinacion y de prosodia incorrecta en textos con etiquetas mal formadas o vocabulario fuera de dominio; no se documentan tasas de error.
- La clonacion de voz plantea riesgos de suplantacion y uso indebido; la licencia MIT no impone restricciones de uso, por lo que la responsabilidad etica y legal recae en el desplegador.
- No se han publicado datos de sesgos del modelo base ni evaluaciones subjetivas de calidad (MOS).
- El repositorio registra cero descargas y cero likes en el momento de la consulta, y el autor de la cuantizacion no es el autor original del modelo; conviene validar la fidelidad de la conversion en el caso de uso concreto.
- Los datos de la model card sobre la sintesis completa desde el ruido oficial aparecen truncados, por lo que no puede confirmarse la precision declarada en ese punto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-GGUF
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Codec base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio del modelo original: https://github.com/Aratako/Irodori-TTS
- Runtime speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalacion de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentacion de Irodori-TTS en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/irodori-tts.md#irodori-tts-v5
- Documentacion de la linea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentacion del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
