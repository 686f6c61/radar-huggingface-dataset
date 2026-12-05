# Phoonnx/f5tts-ar-habibi_msa-graphemes

## Resumen

f5tts-ar-habibi_msa-graphemes es un modelo de síntesis de voz (text-to-speech) para árabe estándar moderno (MSA), desarrollado por SWivid como parte del proyecto Habibi-TTS y empaquetado en formato ONNX por Phoonnx para su librería de TTS phoonnx. El modelo se basa en la arquitectura F5-TTS, un sistema de síntesis basado en modelos de flujo (flow matching) con transformador DiT, y genera audio a partir de texto en caracteres (graphemes) sin necesidad de fonemización compleja.

Su relevancia radica en tres aspectos: es uno de los pocos modelos TTS árabes de alta calidad con licencia Apache 2.0 (la variante MSA del repositorio Habibi-TTS se publica explícitamente bajo esta licencia, a diferencia de otras variantes del mismo repo bajo CC-BY-NC-SA), está cuantizado a int8 para funcionar en CPU con memoria moderada, y se integra de forma nativa con OVOS (Open Voice OS) como plugin de TTS, lo que lo hace idóneo para asistentes de voz autoalojados. El repositorio ocupa 1,9 GB e incluye los pesos en fp32 e int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (transformador DiT con flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 (cuantizacion dinamica ONNX en nodos MatMul y Gemm) |
| Idiomas soportados | arabe (estandar moderno, MSA) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, F5_Preprocess.onnx, F5_Decode.onnx y sus variantes int8) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura F5-TTS de SWivid, un sistema de text-to-speech basado en un transformador de difusion (DiT) entrenado con flow matching, capaz de generar voz natural con clonacion de voz a partir de un audio de referencia. La entrada de texto se procesa en forma de caracteres (graphemes), y phoonnx se apoya en la libreria scriptconv para la normalizacion del texto mediante un GraphemePhonemizer, evitando depender de fonemizadores externos pesados.

Sobre el entrenamiento original, la model card no detalla el numero de tokens ni la composicion del dataset; el modelo procede del checkpoint SWivid/Habibi-TTS/Specialized/MSA, especializado en arabe estandar moderno. El empaquetado por Phoonnx convierte los grafos a ONNX en fp32 y genera una version int8 mediante cuantizacion dinamica de onnxruntime aplicada solo a los nodos MatMul y Gemm. La calidad de la version int8 se validó con mel-cepstral distance: en 5 frases de comprobacion, el audio int8 esta a 1,01 veces la distancia del audio fp32 respecto a dos ejecuciones fp32 entre si, es decir, una degradacion practicamente imperceptible.

## Capacidades

- Sintesis de voz en arabe estandar moderno (MSA) a partir de texto sin procesar (graphemes)
- Generacion de audio con calidad validada frente a la version fp32, con degradacion minima en int8
- Ejecucion en CPU gracias a ONNX Runtime, con factor de tiempo real de 7,571 en int8
- Integracion con OVOS como plugin de TTS (ovos-tts-plugin-phoonnx), seleccionando la voz habibi/ar-msa
- Uso desde Python mediante la API de phoonnx (TTSModelManager), con salida directa a WAV
- Compatibilidad con el ecosistema de voces phoonnx y la coleccion F5-TTS empaquetada

No hay soporte documentado de tool calling, agentes, vision ni otros idiomas: es un modelo monolingue de TTS.

## Casos de uso

- Asistentes de voz autoalojados con OVOS: se configura como plugin de TTS en mycroft.conf con la voz habibi/ar-msa, ideal para dispositivos offline que necesiten responder en arabe sin depender de servicios en la nube.
- Lectura de noticias y contenido en arabe estandar: al trabajar con MSA, es adecuado para vocalizar textos formales como articulos, boletines o documentos administrativos.
- Aplicaciones de accesibilidad en arabe: lectores de pantalla o apps para personas con dificultades lectoras, ejecutandose localmente en CPU con la version int8 (483 MB, 1.113 MiB de memoria pico).
- Sistemas IVR y contestadores telefonicos: generacion precomputada de mensajes de bienvenida y menus en arabe estandar, con licencia Apache 2.0 que permite uso comercial sin regalias.
- Generacion de locuciones para video y multimedia: produccion de narraciones en MSA para materiales educativos o corporativos, integrando la salida WAV en pipelines de edicion.
- Pipelines de TTS en servidores modestos: gracias al bajo factor de tiempo real en CPU (7,571 en int8 con un Ryzen 5 7600 y 4 hilos), puede servir peticiones de sintesis sin GPU dedicada.
- Prototipado de aplicaciones de voz en arabe: la API de phoonnx permite sintetizar audio en pocas lineas de Python, acelerando el desarrollo de demos y pruebas de concepto.

## Benchmarks y rendimiento

| Precision | Tamano de archivos | Memoria pico | Factor de tiempo real (menor es mejor) |
|---|---|---|---|
| fp32 | 1.453,4 MB | 2.747 MiB | 19,244 |
| int8 | 483,4 MB | 1.113 MiB | 7,571 |

Mediciones realizadas en un AMD Ryzen 5 7600 con 4 hilos; el factor de tiempo real es la mediana de 3 ejecuciones (tiempo de sintesis dividido por duracion del audio). No se han publicado resultados de benchmarks estandarizados tipo MOS en la informacion disponible; la unica metrica de calidad es la verificacion mel-cepstral entre fp32 e int8 descrita arriba.

## Requisitos de hardware

- Memoria estimada: 1.113 MiB de pico en int8 y 2.747 MiB en fp32 para cargar el modelo y sintetizar una frase; no requiere GPU.
- CPU: cualquier procesador de escritorio moderno; las mediciones de referencia usan un AMD Ryzen 5 7600 con 4 hilos. No se documentan requisitos de GPU.
- Cabe con holgura en equipos sin GPU dedicada; la version int8 (483,4 MB) es adecuada para Raspberry Pi-class y SBC potentes, aunque sin datos medidos para esas plataformas.
- Despliegue: a traves de phoonnx (pip install --pre phoonnx) con ONNX Runtime, o como plugin ovos-tts-plugin-phoonnx en OVOS. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son librerias orientadas a LLM, no a TTS).
- Latencia: con factor de tiempo real 7,571 en int8, sintetizar 10 segundos de audio tarda aproximadamente 76 segundos en la CPU de referencia; la version fp32 es unas 2,5 veces mas lenta.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| f5tts-ar-habibi_msa-graphemes (este) | F5-TTS | arabe (MSA) | ONNX fp32/int8 | Apache 2.0 | Optimizado para CPU, integracion OVOS |
| SWivid/Habibi-TTS (otras variantes: SAU, UAE, Unified) | F5-TTS | arabe (dialectos) | no disponible | CC-BY-NC-SA 4.0 | Uso no comercial; este modelo MSA hereda Apache 2.0 |
| Otros modelos F5-TTS empaquetados por Phoonnx | F5-TTS | varios | ONNX | varia segun upstream | Disponibles en la coleccion F5-TTS de Phoonnx |

No hay datos de rendimiento comparables publicados para las alternativas en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo monolingue en arabe estandar moderno; no genera voz en dialectos arabes ni en otros idiomas.
- El factor de tiempo real en CPU es elevado (7,571 en int8), por lo que no es adecuado para sintesis en streaming o conversacional en tiempo real en hardware modesto; mejor para generacion precomputada o por lotes.
- La cuantizacion int8 se aplico solo a nodos MatMul y Gemm y se valido en 5 frases; en textos muy distintos a los de la validacion podria haber degradaciones no documentadas.
- La calidad perceptual (MOS) del modelo original no esta publicada en la informacion disponible; conviene evaluar el audio con casos propios antes de produccion.
- Como todo modelo TTS generativo, puede producir errores de pronunciacion en nombres propios, extranjerismos o abreviaturas no cubiertas por el normalizador scriptconv.
- Licencia: Apache 2.0 para la variante MSA, lo que permite uso comercial; ojo con otras variantes del repo Habibi-TTS (SAU, UAE, Unified) que estan bajo CC-BY-NC-SA 4.0 y no permiten uso comercial.
- No hay informacion sobre sesgos de voz (genero, acento) ni sobre los datos de entrenamiento del checkpoint upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/f5tts-ar-habibi_msa-graphemes
- Modelo upstream: https://huggingface.co/SWivid/Habibi-TTS/tree/main/Specialized/MSA
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion F5-TTS empaquetada por Phoonnx: https://huggingface.co/collections/Phoonnx/f5-tts-6af8ea7f407234f6f1f08b30
