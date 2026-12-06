# Phoonnx/pocket-tts-italian

## Resumen

Phoonnx/pocket-tts-italian es un modelo de sintesis de voz (text-to-speech) en italiano empaquetado en formato ONNX para la libreria phoonnx. El modelo original procede de Kyutai (familia Pocket TTS, subconjunto italiano) y ha sido convertido a ONNX por KevinAHM; el autor del repositorio, Phoonnx, lo distribuye listo para su uso dentro del ecosistema phoonnx y OVOS (Open Voice OS).

No se trata de un modelo de lenguaje generativo sino de un sistema TTS completo compuesto por varios grafos ONNX: un modelo de flujo (`flow_lm_main`), un acondicionador de texto (`text_conditioner`), un modulo de flujo (`flow_lm_flow`), y los codificadores/decodificadores de audio Mimi (`mimi_encoder`, `mimi_decoder`). El paquete ocupa 0.8 GB en el repositorio, con variantes fp32 (439.5 MB) e int8 (165.1 MB), lo que lo hace adecuado para despliegue en CPU y entornos con recursos limitados.

Su relevancia radica en que ofrece sintesis de voz italiana con un factor de tiempo real (RTF) de 0.196 en int8 sobre una CPU de consumo (AMD Ryzen 5 7600), es decir, sintetiza aproximadamente 5 veces mas rapido que el tiempo real. Incluye 26 voces predefinidas y se integra como plugin de OVOS, lo que facilita su uso en asistentes de voz y aplicaciones de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), compuesta por flow_lm_main, text_conditioner, flow_lm_flow, mimi_encoder y mimi_decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 (grafos ONNX int8 para flow_lm_main, flow_lm_flow y mimi_decoder; text_conditioner y mimi_encoder en fp32) |
| Idiomas soportados | italiano (`it`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos separados por modulo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, un sistema TTS neural que combina un modelo de flujo condicionado por texto con un codec de audio Mimi (encoder y decoder). El pipeline se divide en cinco grafos ONNX: `text_conditioner` procesa la entrada de texto, `flow_lm_main` y `flow_lm_flow` generan las representaciones latentes de audio, y `mimi_decoder` las convierte en forma de onda. El `mimi_encoder` se incluye para tareas de codificacion de audio de referencia.

La entrada de texto se realiza mediante puntos de codigo Unicode (el front-end usa `UnicodeCodepointPhonemizer` de la libreria scriptconv), sin fonemizacion linguistica especifica para italiano. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no los detalla. La innovacion practica es el empaquetado ONNX con cuantizacion int8 selectiva, que reduce el tamano a 165.1 MB y el pico de memoria a 640 MiB manteniendo una calidad de reconocimiento aceptable (WER de 0.074 en int8 frente a 0.077 y 0.083 en fp32).

## Capacidades

- Sintesis de voz (text-to-speech) en italiano a partir de texto Unicode.
- 26 voces predefinidas disponibles en el paquete (`pockettts/it/alba`, `anna`, `azelma`, `bill_boerst`, `caro_davy`, `charles`, `cosette`, `eponine`, `estelle`, `eve`, `fantine`, `george`, `giovanni`, `jane`, `javert`, `jean`, `juergen`, `lola`, `marius`, `mary`, `michael`, `paul`, `peter_yearsley`, `rafael`, `stuart_bell`, `vera`).
- Generacion de audio en formato WAV mediante `synthesize_wav`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU sin GPU, con grafos ONNX optimizados para inferencia.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona la voz en `mycroft.conf`; es adecuado porque el RTF de 0.196 en int8 permite respuestas habladas en tiempo real en hardware de consumo.
- Lectura de textos largos en italiano: la API `synthesize_wav` permite generar audio por frases; el bajo consumo de memoria (640 MiB en int8) facilita el procesamiento por lotes en servidores sin GPU.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o aplicaciones que conviertan texto a voz en italiano, con 26 voces para elegir segun preferencia.
- Audiolibros y contenido narrado: el modelo puede sintetizar parrafos completos con una voz consistente; el RTF bajo reduce el tiempo de produccion frente a la duracion del audio final.
- Sistemas de anuncios o notificaciones por voz: generacion dinamica de mensajes cortos en italiano en aplicaciones de domotica o telemetria, donde el bajo pico de memoria permite ejecutarlo junto a otros servicios.
- Pruebas de integracion continua (CI): al ser ONNX y funcionar en CPU, se puede incluir en pipelines de CI para validar la sintesis de textos de prueba sin depender de GPU ni servicios externos.
- Prototipado de interfaces conversacionales en italiano: permite evaluar la experiencia de usuario con voz sintetica antes de invertir en modelos TTS mas grandes o servicios en la nube.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de archivos | 439.5 MB | 165.1 MB |
| Pico de memoria (proceso nuevo, una frase) | 915 MiB | 640 MiB |
| Factor de tiempo real (RTF, mediana de 3 ejecuciones) | 0.310 | 0.196 |
| WER segun reconocedor de voz | 0.077 y 0.083 (dos ejecuciones) | 0.074 |
| Chequeo de 30 frases frente a fp32 | referencia | falla la frase 9 (1.72x la longitud fp32, permitido 0.80-1.25) |

Medido en CPU AMD Ryzen 5 7600 con 4 hilos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el pico de memoria RAM es de 915 MiB en fp32 y 640 MiB en int8.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU compatible con ONNX Runtime podria ejecutarlo, pero no se proporcionan datos de rendimiento en GPU.
- Cabe en cualquier equipo de consumo: el pico de 640 MiB en int8 permite ejecutarlo en Raspberry Pi y mini-PC junto a otros servicios.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente.
- Latencia y throughput: RTF de 0.196 en int8 con 4 hilos en Ryzen 5 7600 (aproximadamente 5 veces mas rapido que tiempo real); RTF de 0.310 en fp32.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/pocket-tts-italian | TTS ONNX (Pocket TTS) | Italiano | 165-440 MB | CC-BY-4.0 | Hugging Face, phoonnx, OVOS |
| kyutai/pocket-tts (italian) | TTS original (Pocket TTS) | Italiano | no disponible | CC-BY-4.0 | Hugging Face |
| KevinAHM/pocket-tts-onnx (italian) | TTS ONNX | Italiano | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos TTS (por ejemplo, Piper, Coqui XTTS o VITS) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta italiano; no es multilingue.
- La variante int8 falla el chequeo de consistencia en la frase 9 de 30 (1.72x la longitud de fp32, fuera del rango permitido 0.80-1.25), lo que indica posibles artefactos de duracion en algunas entradas.
- El front-end usa puntos de codigo Unicode sin fonemizacion especifica del italiano, lo que puede degradar la pronunciacion de palabras extranas, siglas o numeros.
- No se dispone de informacion sobre sesgos de voces, datos de entrenamiento ni evaluacion subjetiva de calidad (MOS).
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero si puede producir pronunciaciones incorrectas o audio defectuoso en entradas atipicas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio citar al autor original (Kyutai) y respetar los terminos de la licencia.
- Para produccion, conviene validar la calidad de la voz elegida y considerar fp32 si la consistencia de duracion es critica.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Phoonnx/pocket-tts-italian
- Modelo original de Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/italian
- Conversion ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/italian
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
