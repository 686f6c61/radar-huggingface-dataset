# yocchiiiii/cohere-transcribe-2.0-nano-metal-ja

## Resumen

Cohere Transcribe 2.0 Nano — cohere-metal compact (Japanese-calibrated) es una reempaquetación cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario yocchiiiii. El objetivo es ejecutar transcripción de voz en dispositivo (on-device) sobre iPhone mediante el motor Swift/Metal cohere-metal, concretamente su componente CompactEngine. El repositorio ocupa 0,2 GB y los pesos resultantes pesan aproximadamente 210 MB, frente a los 912 MB de la variante q8q4 del mismo motor.

La modificación respecto al modelo original es exclusivamente numérica: cuantización y disposición de los pesos. El encoder se cuantiza a 3 bits (formato q3bp, grupo 64) y el decoder y los embeddings a 4 bits, con calibración sobre el split de desarrollo `ja_jp` de FLEURS (266 clips). No se trata de un lanzamiento oficial de Cohere y no se ha reentrenado ni ajustado el modelo más allá de la calibración de cuantización.

Es relevante para desarrolladores que necesiten dictado por voz local en iOS con latencia muy baja y sin conexión: según la model card, un clip de 5 s tarda unos 35 ms y uno de 28 s unos 100 ms en un iPhone con A19 Pro tras una carga inicial de aproximadamente 1 s. El coste en precisión es reducido: 4,52 % de CER en FLEURS japonés frente al 4,20 % de la variante q8q4 de 912 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automático del habla; encoder + decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | encoder 3 bits (q3bp, grupo 64); decoder y embeddings 4 bits |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propio del motor cohere-metal (`weights.compact.bin` dividido en `part0` y `part1`, con `manifest.json` de tamanos y SHA-256) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano en la informacion proporcionada: no se detalla si es un transformer encoder-decoder, el numero de capas, la dimension de los estados ocultos ni el volumen de datos de entrenamiento. Lo unico confirmado es que se trata de un modelo de la familia Transcribe de Cohere Labs orientado a reconocimiento automático del habla.

La innovacion de este repositorio no esta en el entrenamiento sino en la compresion para inferencia en dispositivo. La cuantizacion es mixta por componente (3 bits en el encoder, 4 bits en decoder y embeddings) y se calibro sobre el split de desarrollo japones de FLEURS con 266 clips, lo que sugiere que los parametros de escala se ajustaron especificamente para ese idioma. Los pesos se distribuyen en un formato binario propio del motor cohere-metal (CompactEngine, revision `03ee5b8`), no en safetensors ni GGUF, y el archivo principal se parte en dos fragmentos que deben unirse en orden. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto (automatic-speech-recognition) en japones e ingles.
- Inferencia completamente local en Apple Silicon mediante Metal, sin dependencia de red.
- Ejecucion en iPhone con latencias de decenas de milisegundos por clip segun la model card.
- Modelo compacto (unos 210 MB) apto para integrarse en aplicaciones iOS de dictado por voz.
- Calibrado especificamente para audio en japones (FLEURS `ja_jp`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones iOS: el modelo se integra mediante el motor cohere-metal y transcribe en local con unos 35 ms para 5 s de audio, lo que permite retroalimentacion casi instantanea mientras el usuario habla.
- Notas de voz y transcripcion de reuniones en el dispositivo: al no requerir conexion, se puede transcribir audio almacenado localmente sin enviar datos a servidores, lo que simplifica el cumplimiento de privacidad.
- Subtitulado rapido de clips cortos en japones: la calibracion sobre FLEURS `ja_jp` y el CER del 4,52 % lo hacen adecuado para generar subtitulos de segmentos breves en esa lengua.
- Asistentes de voz integrados en apps: la latencia de ~100 ms para clips de 28 s permite encadenar turnos de conversacion con respuesta fluida en el propio telefono.
- Prototipado y evaluacion de pipelines ASR: el formato compacto y su manifiesto con SHA-256 facilitan verificar la integridad de los pesos en pruebas de integracion continua.
- Aplicaciones de accesibilidad: transcripcion local de voz a texto para usuarios con dificultades de escritura, sin coste de API ni envio de audio a terceros.
- Investigacion sobre cuantizacion mixta: sirve como referencia reproducible de cuantizacion 3/4 bits calibrada por idioma con metricas CER comparadas frente a una variante de mayor precision.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de CER sobre FLEURS japones:

| Modelo | Tamano | FLEURS ja (CER) |
|---|---|---|
| cohere-metal q8q4 | 912 MB | 4,20 % |
| Este modelo compacto | 210 MB | 4,52 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible, ya que no son aplicables a un modelo ASR. Tampoco se proporcionan metricas para ingles.

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional; el modelo esta pensado para memoria unificada de Apple Silicon y ocupa unos 210 MB de pesos.
- Hardware objetivo: iPhone con chip A19 Pro segun la model card; el motor cohere-metal esta orientado a Apple Silicon (tags `metal`, `ios`, `apple-silicon`).
- GPU dedicadas (A100, H100, RTX 4090): no se documenta soporte; el formato de pesos es propio del motor cohere-metal y no es compatible con stacks CUDA estandar.
- Opciones de despliegue: motor cohere-metal (CompactEngine) en Swift/Metal. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato binario propietario.
- Latencia: aproximadamente 35 ms para un clip de 5 s y 100 ms para uno de 28 s en iPhone A19 Pro, con una carga inicial de unos 1 s. No se publica throughput agregado ni consumo energetico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (cohere-metal compact ja) | no disponible | no disponible | CER 4,52 % en FLEURS ja | Apache 2.0 | Hugging Face, formato cohere-metal |
| cohere-metal q8q4 | no disponible | no disponible | CER 4,20 % en FLEURS ja | Apache 2.0 (derivado del mismo base) | Hugging Face, formato cohere-metal |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos ASR comparables (por ejemplo, Whisper u otros) en la informacion proporcionada, por lo que no se incluye una comparacion cuantitativa con ellos.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Cohere; es una reempaquetacion de terceros derivada del modelo base, sin validacion por parte del autor original.
- Solo se documentan japones e ingles; no hay evidencia de calidad en otras lenguas.
- El CER de 4,52 % corresponde exclusivamente a FLEURS japonés; no se publican metricas para ingles ni para audio fuera de dominio (ruido, acentos, habla espontanea).
- La cuantizacion a 3 bits en el encoder puede degradar la precision en condiciones acusticas adversas no representadas en el conjunto de calibracion.
- Riesgo de alucinacion y de transcripciones incorrectas inherente a los modelos ASR, especialmente con audio de baja calidad o vocabulario especializado.
- El formato de pesos es propietario del motor cohere-metal; no es portable a otros runtimes sin conversion.
- El archivo `weights.compact.bin` esta dividido en dos partes que deben unirse en orden y verificarse contra el `manifest.json`; un ensamblado incorrecto invalida los pesos.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del motor cohere-metal antes de un uso comercial.
- No se documentan sesgos especificos, pero al estar calibrado solo con FLEURS japones puede presentar sesgo hacia el dominio y la variedad de habla de ese corpus.

## Enlaces

- Repositorio del modelo: https://huggingface.co/yocchiiiii/cohere-transcribe-2.0-nano-metal-ja
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
- Conjunto de datos FLEURS: no disponible en la informacion proporcionada (sin enlace directo)
- Paper o blog oficial del modelo base: no disponible en la informacion proporcionada
