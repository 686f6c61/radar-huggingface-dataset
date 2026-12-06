# Phoonnx/pocket-tts-english_2026-04

## Resumen

pocket-tts-english_2026-04 es un modelo de síntesis de voz (text-to-speech) del sistema Pocket TTS desarrollado originalmente por Kyutai y empaquetado en formato ONNX por Phoonnx para su uso con la librería phoonnx. El modelo convierte texto en inglés (incluyendo variantes en-CA y en-US) en audio, y está pensado para ejecutarse en CPU sin necesidad de GPU, lo que lo hace adecuado para asistentes de voz locales, sistemas embebidos y despliegues de bajo consumo.

La arquitectura Pocket TTS combina un modelo de flujo (flow matching) para la generación acústica con un codificador y decodificador Mimi, el códec neuronal de Kyutai. El paquete incluye cinco ficheros ONNX (flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder y mimi_encoder) que en fp32 ocupan 439,5 MB y en int8 165,1 MB, con un factor de tiempo real de 0,314 y 0,203 respectivamente sobre una CPU AMD Ryzen 5 7600.

Su relevancia actual radica en que ofrece TTS neuronal de calidad con un consumo de memoria máximo de 627 MiB en int8, lo que permite integrarlo en entornos sin acelerador hardware, como plugins de OVOS (Open Voice OS) o aplicaciones de escritorio. La licencia CC-BY-4.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (flow matching + codec Mimi de Kyutai) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | en, en-CA, en-US |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (flow_lm_main.onnx, text_conditioner.onnx, flow_lm_flow.onnx, mimi_decoder.onnx, mimi_encoder.onnx; variantes *_int8.onnx) |
| Tamano del repositorio | 0,8 GB |
| Voces incluidas | 26 voces en ingles (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera) |
| Entrada de texto | Codepoints Unicode del texto |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, que combina un modelo de lenguaje de flujo (flow_lm) con el codificador y decodificador del códec neuronal Mimi. El pipeline se compone de cinco etapas ONNX: `text_conditioner` procesa la entrada de texto, `flow_lm_main` y `flow_lm_flow` generan los tokens acústicos mediante flow matching, y `mimi_decoder` sintetiza la forma de onda final. El `mimi_encoder` se incluye para tareas de codificación de audio, aunque no es necesario para la síntesis pura.

La entrada de texto se realiza mediante codepoints Unicode, procesados por el fonemizador `UnicodeCodepointPhonemizer` de la librería scriptconv. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a ONNX fue realizada por KevinAHM y el empaquetado para phoonnx por Phoonnx. Los ficheros int8 provienen de la release upstream y mantienen `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32, igual que la voz fp32 de phoonnx.

## Capacidades

- Síntesis de voz a partir de texto en inglés (en, en-CA, en-US) con 26 voces predefinidas.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Ejecución en CPU sin GPU, con factor de tiempo real inferior a 1 (síntesis más rápida que el tiempo real).
- Cuantización int8 con calidad verificada: un reconocedor de voz midió un WER de 0,000 sobre las 5 frases de comprobación con la voz int8, frente a 0,000 y 0,016 en dos ejecuciones fp32.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.
- No dispone de modo thinking, visión ni audio de entrada (salvo el encoder Mimi para codificación, no para ASR).

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) y permite sintetizar respuestas en un asistente doméstico sin conexión a la nube, con 26 voces seleccionables desde `mycroft.conf`.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: con 627 MiB de memoria pico en int8 y un factor de tiempo real de 0,203, puede ejecutarse en segundo plano en un portátil convencional para leer correos, mensajes o alertas del sistema.
- Sistemas de megafonía y anuncios automatizados: la síntesis más rápida que el tiempo real (RTF 0,314 en fp32) permite generar avisos pregrabados en estaciones, aeropuertos o comercios sin latencia perceptible.
- Accesibilidad para personas con discapacidad visual: lectura de textos largos en pantalla con voces naturales, ejecutándose en CPU y sin depender de servicios externos, lo que preserva la privacidad del contenido leído.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten un TTS ligero para probar pipelines de diálogo pueden instalarlo con `pip install --pre phoonnx` y cargar una voz en pocas líneas de Python.
- Generación de audiolibros o contenido educativo: las múltiples voces (masculinas y femeninas, con nombres como alba, charles, mary o stuart_bell) permiten narrar materiales con variedad de timbres, y la licencia CC-BY-4.0 autoriza su uso comercial con atribución.
- Sistemas embebidos y dispositivos IoT con recursos limitados: el tamaño de 165,1 MB en int8 y la ejecución exclusiva en CPU lo hacen viable en placas como Raspberry Pi, siempre que se valide el rendimiento en el hardware concreto.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son medidas de velocidad y memoria, no benchmarks de calidad estándar (MOS, MCD, etc.).

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 439,5 MB | 165,1 MB |
| Memoria pico (RSS) | 918 MiB | 627 MiB |
| Factor de tiempo real (RTF) | 0,314 | 0,203 |
| WER en 5 frases de comprobacion | 0,000 y 0,016 (dos ejecuciones) | 0,000 |

Medido en CPU AMD Ryzen 5 7600 con 4 hilos; el RTF es la mediana de 3 ejecuciones. No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas con otros sistemas TTS en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU. La memoria pico es de 918 MiB en fp32 y 627 MiB en int8.
- GPU: no requiere GPU. No se han publicado datos de aceleración por GPU para esta conversión ONNX.
- CPU de referencia: AMD Ryzen 5 7600 con 4 hilos (RTF 0,314 en fp32 y 0,203 en int8).
- Cabe en cualquier equipo de consumo con al menos 1 GB de RAM libre; también en placas de bajo consumo tipo Raspberry Pi, aunque el rendimiento no está documentado en esa plataforma.
- Opciones de despliegue: librería phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, o cualquier runtime ONNX compatible con los ficheros incluidos.
- Latencia y throughput: el RTF inferior a 1 implica que la síntesis es más rápida que la reproducción del audio generado; no se dispone de cifras de throughput en tokens o caracteres por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros sistemas TTS en la información proporcionada. A continuación se comparan características técnicas con alternativas conocidas, indicando cuando un dato no está disponible.

| Modelo | Parametros | Contexto | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|
| pocket-tts-english_2026-04 | no disponible | no disponible | CC-BY-4.0 | CPU (ONNX) | 26 voces, 165-440 MB, RTF 0,2-0,3 |
| Piper TTS | no disponible | no disponible | MIT (segun proyecto) | CPU (ONNX) | Alternativa ligera para CPU; comparativa de calidad no disponible |
| Coqui TTS (XTTS) | no disponible | no disponible | CPML (no comercial en algunas variantes) | CPU/GPU | Soporta clonación de voz; licencia más restrictiva |
| Kokoro TTS | no disponible | no disponible | Apache 2.0 (segun proyecto) | CPU/GPU | Modelo ligero de 82M parametros; comparativa directa no disponible |

Los datos de los modelos alternativos no provienen de la información proporcionada y deben verificarse en sus respectivas fichas antes de tomar decisiones.

## Limitaciones y advertencias

- Solo soporta inglés (en, en-CA, en-US); no hay soporte documentado para castellano ni otros idiomas.
- No se han publicado datos sobre sesgos de género, acento o etnia en las voces; las 26 voces incluyen nombres masculinos y femeninos, pero no se detalla su composición demográfica.
- Riesgo de alucinación no aplica en el sentido habitual de los LLM, pero la síntesis puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento, siglas o nombres propios.
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles sesgos acústicos.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor original (Kyutai) y respetar los términos de la licencia.
- El modelo depende de la librería phoonnx en versión preliminar (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.
- El rendimiento medido corresponde a una CPU concreta (Ryzen 5 7600); en hardware más lento el RTF podría superar 1 y provocar latencia en aplicaciones de tiempo real.
- No se han publicado métricas de calidad subjetiva (MOS) ni comparativas formales con otros sistemas TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pocket-tts-english_2026-04
- Modelo upstream de Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/english_2026-04
- Conversión ONNX de KevinAHM: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/english_2026-04
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
