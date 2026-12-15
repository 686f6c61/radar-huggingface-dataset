# summerAIO/Minidora-Audio

## Resumen

Minidora-Audio es un modelo experimental de texto a voz y generacion de texto en japones desarrollado por summerAIO. Se trata de un modelo extremadamente pequeno, con aproximadamente 3,60 millones de parametros, que integra la capacidad de sintesis de voz en japones y la generacion de texto en un unico checkpoint. Deriva del modelo base Minidora (3.420.160 parametros) y anade la funcionalidad de sintesis de voz sin pasos adicionales de entrenamiento.

El modelo utiliza la arquitectura PNRLM4, con un tamano de capa oculto de 256 y 4 capas, y una representacion a nivel de byte ("Byte-level RGB"). Genera audio mono a 24 kHz y puede ejecutarse en CPU en precision FP32, lo que lo hace adecuado para entornos con recursos muy limitados. Su principal interes reside en ser un ejemplo de integracion de TTS y generacion de texto en un modelo de escala minuscula, con soporte de generacion de voz en streaming y modo completamente offline mediante entrada en kana.

Es relevante ahora por su enfoque minimalista y su capacidad de funcionar sin motores TTS externos, aunque se trata de un modelo de investigacion experimental con calidad no garantizada y sin evaluacion humana de naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PNRLM4 |
| Parametros totales | 3.598.782 (3,60 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo FP32; no se soporta FP16/BF16) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT y CC BY 3.0 (mit-and-cc-by-3.0) |
| Formato de pesos | safetensors |

Datos adicionales de la model card: parametros base 3.420.160, hidden size 256, 4 capas, representacion byte-level RGB, frecuencia de muestreo 24.000 Hz, audio mono, precision FP32, framework PyTorch, 0 pasos de entrenamiento adicional.

## Arquitectura y entrenamiento

Minidora-Audio emplea la arquitectura PNRLM4, una arquitectura personalizada incluida en el codigo del modelo (el tag `custom_code` indica que requiere `trust_remote_code=True` para cargarse). El modelo tiene 4 capas y un tamano de capa oculto de 256, con una representacion a nivel de byte ("Byte-level RGB"). Deriva del modelo base Minidora y anade la funcionalidad de sintesis de voz mediante una integracion propia, sin pasos adicionales de entrenamiento (0 steps).

La sintesis de voz se apoya en parametros acusticos derivados de HTS Voice "Mei" (CC BY 3.0) que han sido convertidos y reestructurados para su integracion en Minidora-Audio, junto con un proceso de sintesis de forma de onda propio. El modelo soporta generacion de audio en streaming por segmentos y generacion offline completa mediante entrada en kana, sin necesidad de diccionarios externos. Para la lectura de textos con kanji se utiliza Open JTalk como frontend de analisis.

## Capacidades

- Generacion de texto en japones (metodo `generate_text()`).
- Sintesis de voz en japones a 24 kHz, mono (`generate_speech()`).
- Generacion de voz en streaming por segmentos (`stream_speech()`).
- Guardado de audio en WAV (`speak()`).
- Control de voz: velocidad (`speed`), tono (`pitch` en semitonos), semilla de ruido (`seed`) y frontend (`auto` o `kana`).
- Generacion offline de voz con entrada en kana sin diccionarios externos.
- Conversacion de voz: genera respuesta textual y la convierte en audio.
- Ejecucion en CPU en precision FP32.
- Integracion con Hugging Face Transformers (con `trust_remote_code=True`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta entrada de voz ni reconocimiento de voz.
- No soporta vision ni audio de entrada.

## Casos de uso

- Sintesis de voz offline en dispositivos embebidos: el modelo cabe en CPU y genera audio a 24 kHz sin motores TTS externos, lo que permite integrarlo en dispositivos con recursos muy limitados para avisos o respuestas habladas en japones.
- Prototipado de interfaces conversacionales en japones: combinando `generate_text()` y `generate_speech()` se puede construir un bucle de conversacion que responde al usuario y locuta la respuesta, util para demos y pruebas de concepto.
- Generacion de voz en streaming para aplicaciones de baja latencia: `stream_speech()` permite emitir audio por segmentos, adecuado para aplicaciones donde se quiere empezar a reproducir antes de completar la frase.
- Educacion e investigacion sobre modelos minimos: con 3,60 M de parametros y arquitectura PNRLM4, sirve como caso de estudio de integracion de TTS y generacion de texto en un unico checkpoint de escala minuscula.
- Lectura de textos en kana en entornos sin diccionarios: la entrada en kana permite generar voz completamente offline sin depender de Open JTalk ni de diccionarios externos.
- Pruebas de control prosodico: los parametros de velocidad, tono y semilla permiten experimentar con variaciones de locucion en un entorno controlado y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha realizado evaluacion humana de la naturalidad de la voz y que se trata de un modelo de investigacion experimental cuya calidad de generacion no esta garantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,60 M de parametros en FP32 el modelo ocupa del orden de decenas de MB, por lo que es viable en CPU.
- GPU recomendadas: no disponible; el modelo se ha verificado en CPU en FP32.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque no se han publicado requisitos especificos.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: no se soporta la conversion a FP16 ni a BF16; la inferencia verificada es en CPU y FP32.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Minidora (summerAIO/minidora) comparte arquitectura y tiene 3.420.160 parametros, frente a los 3.598.782 de Minidora-Audio, que anade la funcionalidad de sintesis de voz. No se conocen alternativas comparables de TTS integrado en un modelo de ~3,6 M de parametros en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental de investigacion; no garantiza calidad de generacion.
- No se ha realizado evaluacion humana de la naturalidad de la voz.
- Solo soporta un unico hablante en japones.
- No soporta entrada de voz ni reconocimiento de voz.
- No se soporta conversion a FP16 ni BF16; solo FP32 verificado en CPU.
- La lectura de textos con kanji depende de Open JTalk; solo la entrada en kana funciona sin diccionarios externos.
- Longitud de contexto no disponible; no hay datos sobre el maximo de texto procesable.
- Licencia compuesta: el modelo base y el codigo de integracion son MIT, pero los parametros acusticos derivados de HTS Voice "Mei" son CC BY 3.0, lo que exige atribucion a MMDAgent Project Team / Nagoya Institute of Technology. Revisar LICENSING.md y NOTICE.md antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/summerAIO/Minidora-Audio
- Modelo base Minidora: https://huggingface.co/summerAIO/minidora
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
- MMDAgent: http://www.mmdagent.jp/
- LICENSING.md: https://huggingface.co/summerAIO/Minidora-Audio/blob/main/LICENSING.md
- NOTICE.md: https://huggingface.co/summerAIO/Minidora-Audio/blob/main/NOTICE.md
- LICENSE: https://huggingface.co/summerAIO/Minidora-Audio/blob/main/LICENSE
