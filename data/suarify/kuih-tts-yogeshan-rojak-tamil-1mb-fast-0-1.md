# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.1

## Resumen

Yogeshan · Rojak Tamil · Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX, publicado por Suarify en Hugging Face. Se trata de una voz concreta dentro de la familia Kuih TTS, pensada para texto mezclado de Singlish, Manglish, malayo, mandarin y tamil experimental, con una huella de almacenamiento minima: el grafo ONNX ocupa 987.449 bytes (menos de 1 MB) y produce audio mono a 24 kHz.

El modelo deriva de `Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1`. La variante Fast 0.1 conserva los pesos del hablante, pero sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. Su interes practico es que permite sintetizar voz en entornos con recursos muy limitados (navegador, dispositivos embebidos o servicios ligeros) sin renunciar por completo a un sistema de procesamiento linguistico previo.

La version Fast tiene numeracion independiente de la version de entrenamiento. La ficha se publica bajo licencia Apache-2.0, aunque el autor advierte de que algunos recursos linguisticos de terceros pueden tener licencias propias (por ejemplo, CC BY-SA 4.0 o CC BY 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal generativa de sintesis de voz exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | No disponible (el grafo ONNX pesa 987.449 bytes; el recuento de parametros no se indica) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (Singlish), malayo (Manglish y malayo), mandarin y tamil experimental |
| Licencia | Apache-2.0 (con posibles restricciones de licencias de terceros) |
| Formato de pesos | ONNX (grafo `.onnx`), con requisitos de runtime y assets de pronunciacion adicionales |

## Arquitectura y entrenamiento

El modelo se distribuye como un grafo ONNX de 987.449 bytes que sintetiza audio mono a 24 kHz. Segun la model card, Fast 0.1 reutiliza los pesos del hablante de la version base (`kuih-tts-yogeshan-rojak-tamil-1mb-v0.1`) y aplica tres optimizaciones: reemplazo del banco armonico explicito por una suma en forma cerrada, precomputo de la normalizacion de solapamiento y simplificacion de la interpolacion del limitador. No se especifica la arquitectura interna concreta (por ejemplo, si se trata de un modelo autoregresivo, un vocoder neural o un hibrido).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se detalla el proceso de entrenamiento de la version v0.1 original. La model card indica que el runtime y los assets de pronunciacion necesitan almacenamiento adicional, de modo que el peso de 1 MB no refleja el coste total del despliegue. El autor declara la sintesis de texto mixto en Singlish, Manglish, malayo y mandarin, con tamil experimental mediante romanizacion y reglas de pronunciacion malaya.

## Capacidades

- Sintesis de voz (text-to-speech) en audio mono a 24 kHz.
- Soporte de texto mixto con singlish, manglish, malayo y mandarin en una misma frase.
- Control de sintesis mediante parametros de pitch (en semitonos), rango y velocidad.
- Tamil etiquetado como experimental, procesado mediante romanizacion con reglas de pronunciacion malaya.
- Normalizacion linguistica previa mediante spaCy (`en_core_web_sm`).
- Ejecucion local desde el repositorio con `synth.py` y una demo de navegador con streaming gestionado por separado.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Anuncios y avisos ligados a voz en navegador: el grafo de menos de 1 MB puede cargarse como parte de una aplicacion web para leer mensajes cortos sin descargar un modelo de decenas de MB, a cambio de asumir el coste adicional del runtime y los assets de pronunciacion.
- Generacion de audio en dispositivos embebidos: al caber en menos de 1 MB de grafo ONNX, es adecuado para dispositivos con almacenamiento y memoria muy restringidos que solo necesitan una voz fija y frases cortas.
- Aplicaciones multilingues en Malaysia y Singapur: las mezclas singlish y manglish (por ejemplo, "Already close meh? Can wait lah.") son un caso habitual en asistentes locales, mensajeria o avisos al cliente; el modelo esta disenado precisamente para ese registro mezclado.
- Prototipado rapido de voces: los parametros `pitch`, `range` y `speed` permiten ajustar la locucion en semitonos y velocidad sin reentrenar, util en pruebas de UX y demos internas.
- Generacion de clips de audio para contenidos de prueba: el repositorio incluye `samples/preview.wav` y `samples/comparison.wav` para comprobar antes de integrar, y permite producir archivos WAV desde CLI para validar pipelines.
- Sintesis de apoyo en sistemas educativos o de lectura: puede leerse frases cortas en contexto multilingue (malayo, mandarin, ingles) con una voz conocida, siempre que se valide la pronunciacion antes de pasar a produccion.
- Integracion en pipelines CI: las comprobaciones de sintesis del autor (60 checks finitos y no silenciosos) sugieren un uso realistico como test de regresion de audio para detectar salidas vacias o saturadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card alude a una validacion de 60 comprobaciones de sintesis que produjeron salidas finitas, no silenciosas y por debajo del fondo de escala, y que las duraciones de la demo coincidian con la fuente compacta. El propio autor aclara que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra concreta; el grafo ONNX de 987.449 bytes es pequeno, pero el runtime y los assets de pronunciacion requieren almacenamiento y memoria adicionales no cuantificados.
- GPU recomendadas: no se indican; por el tamano del grafo es plausible ejecutar en CPU y en GPU de consumo (serie RTX, integradas), aunque sin datos oficiales de latencia no puede confirmarse el rendimiento.
- Ejecucion en GPU de consumo: cabe por tamano de grafo; el cuello de botella probable es el procesamiento linguistico y el vocoder, no los pesos.
- Opciones de despliegue: el repositorio usa ONNX y `synth.py` con `requirements.txt` y spaCy (`en_core_web_sm`). No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. El autor no publica cifras por dispositivo.
- Requisitos de puesta en marcha: descargar el repositorio completo y ejecutar desde la raiz; el modelo es publico y no requiere token de Hugging Face.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables en la misma categoria (TTS multilingue de peso minimo en ONNX) ni cifras propias de benchmarks que permitan una comparacion objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos concretos; al estar entrenado con texto mixto de Singlish, Manglish, malayo y mandarin, puede presentar sesgo de habla por su registro geografico.
- Riesgo de alucinacion: no se documenta de forma especifica; la validacion de 60 comprobaciones no cubre precision de pronunciacion.
- Contexto y longitud: no se publica longitud de contexto ni maximos de texto de entrada; los clips de prueba del repositorio son cortos.
- Tamil experimental: segun la model card, el tamil funciona mediante romanizacion con reglas de pronunciacion malaya, por lo que la pronunciacion no puede considerarse equivalente a un sistema de TTS nativo de tamil.
- Licencias de terceros: aunque el modelo y el runtime se publican bajo Apache-2.0, el propio autor advierte de recursos con licencias propias (por ejemplo, Wiktionary con CC BY-SA 4.0, lexicons hokkien o fuentes cantonesas CC BY 4.0). Todo uso que involucre esos recursos debe revisar `LICENSE` y `NOTICE` del repositorio GitHub `suarify/kuih-tts`.
- Uso comercial: permitido por Apache-2.0, sujeto a las excepciones de terceros anteriores y a la ausencia de garantia.
- Ausencia de garantia: el modelo y las salidas se proporcionan "AS IS", sin garantia expresa o implicita ni cobertura de responsabilidad por parte de Suarify.
- No listo para produccion sin validacion: el autor indica que las comprobaciones no establecen equivalencia perceptiva ni velocidad por dispositivo, y que la demo de navegador gestiona el streaming por separado.
- Datos de adopcion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial publico de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.1
- Version base: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.1/tree/3bf1c0cfa320c30040f143f3084d9a6ebc3f6bc2
- Repositorio GitHub (codigo, `LICENSE` y `NOTICE`): https://github.com/suarify/kuih-tts
- Grafo ONNX: `kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.1.onnx` (en el repositorio de Hugging Face)
- Muestras de audio: `samples/preview.wav` y `samples/comparison.wav` (en el repositorio de Hugging Face)
- Validacion: `validation.json` (en el repositorio de Hugging Face)
