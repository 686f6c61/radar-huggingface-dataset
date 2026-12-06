# Phoonnx/pockettts-en-kyutai-2026_04

## Resumen

pockettts-en-kyutai-2026_04 es un modelo de sintesis de voz (text-to-speech) en ingles desarrollado originalmente por Kyutai y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo forma parte de la familia Pocket TTS, una arquitectura compacta de TTS disenada para inferencia eficiente en CPU, y esta disponible en dos precisiones (fp32 e int8) con tamanos que van desde los 165 MB hasta los 439 MB.

El problema que resuelve es la sintesis de voz de calidad en entornos con recursos limitados: con un factor de tiempo real de 0,203 en int8 sobre una CPU AMD Ryzen 5 7600 con 4 hilos, el modelo puede generar audio mas rapido que el tiempo real sin necesidad de GPU. Esto lo hace adecuado para asistentes de voz embebidos, sistemas OVOS (Open Voice OS) y aplicaciones de escritorio o edge computing.

La relevancia actual radica en su integracion con el ecosistema phoonnx y OVOS, que permite desplegar TTS local con una veintena de voces en ingles (en, en-CA, en-US) bajo licencia CC-BY-4.0. El modelo incluye un front-end de texto basado en puntos de codigo Unicode gestionado por la libreria scriptconv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (familia de TTS compacta de Kyutai) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | en, en-CA, en-US |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (multiples ficheros: flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder, mimi_encoder) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, una familia de TTS compacta. La inferencia se descompone en cinco componentes ONNX: `flow_lm_main.onnx` (modelo de lenguaje de flujo principal), `text_conditioner.onnx` (acondicionamiento de texto), `flow_lm_flow.onnx` (flujo de generacion), `mimi_decoder.onnx` (decodificador de audio Mimi) y `mimi_encoder.onnx` (codificador Mimi). La presencia de componentes Mimi sugiere el uso del codec neural Mimi de Kyutai para la representacion y decodificacion de audio.

El front-end de texto no usa fonemizacion tradicional: phoonnx delega en scriptconv, que aplica `UnicodeCodepointPhonemizer` para normalizar el texto y convertirlo en puntos de codigo Unicode, que son la entrada directa del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz en ingles (en, en-CA, en-US) a partir de texto Unicode.
- Dos precisiones de inferencia: fp32 (439,5 MB, factor de tiempo real 0,314) e int8 (165,1 MB, factor de tiempo real 0,203).
- Veintiseis voces empaquetadas para phoonnx (alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell, vera).
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU sin GPU, con pico de memoria de 918 MiB en fp32 y 627 MiB en int8.
- Salida de audio en formato WAV mediante la API `synthesize_wav`.
- No se documentan capacidades de clonacion de voz, control de emocion, multilinguismo mas alla del ingles ni tool calling.

## Casos de uso

- Asistentes de voz locales en OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y sintetizar respuestas en tiempo real en CPU, adecuado para dispositivos de hogar sin GPU.
- Lectura de notificaciones y accesibilidad: con un factor de tiempo real de 0,203 en int8, el modelo puede leer textos largos mas rapido que el tiempo real en una CPU de escritorio, lo que lo hace util para lectores de pantalla y sistemas de accesibilidad.
- Sintesis en edge computing y dispositivos embebidos: el tamano de 165 MB en int8 y el pico de memoria de 627 MiB permiten desplegarlo en equipos con recursos limitados sin acelerador dedicado.
- Generacion de avisos y mensajes dinamicos: la API `synthesize_wav` permite generar ficheros WAV bajo demanda para sistemas de megafonia, domotica o alertas automatizadas.
- Prototipado rapido de interfaces conversacionales: la instalacion via `pip install --pre phoonnx` y la carga de voces mediante `TTSModelManager` facilitan la integracion en prototipos Python sin infraestructura de GPU.
- Pruebas A/B de voces: al disponer de veintiseis voces en ingles, se pueden comparar timbres y estilos en un mismo pipeline para seleccionar la voz adecuada antes de desplegar en produccion.
- Generacion de audio para contenido educativo o narracion automatizada: la sustitucion de voces y la precision int8 permiten procesar lotes de frases en CPU con bajo coste de memoria.

## Benchmarks y rendimiento

| Metrica | fp32 | int8 |
|---|---|---|
| Tamano de ficheros | 439,5 MB | 165,1 MB |
| Pico de memoria | 918 MiB | 627 MiB |
| Factor de tiempo real (mediana de 3 ejecuciones) | 0,314 | 0,203 |
| Word error rate (reconocedor sobre 5 frases) | 0,000 y 0,016 (dos ejecuciones) | 0,000 |

Las mediciones se realizaron en una CPU AMD Ryzen 5 7600 con 4 hilos. El factor de tiempo real es el tiempo de sintesis dividido por la duracion del audio; un valor menor es mas rapido. El modelo int8 conserva `text_conditioner.onnx` y `mimi_encoder.onnx` en fp32. No se han publicado resultados de benchmarks estandar (MOS, MCD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU.
- Memoria RAM: pico de 918 MiB en fp32 y 627 MiB en int8 por proceso que carga la voz y sintetiza una frase.
- GPU recomendadas: no se documentan; el modelo se ejecuta en CPU (medido en AMD Ryzen 5 7600 con 4 hilos).
- Cabe en cualquier equipo de consumo con al menos 1 GB de RAM libre; no requiere GPU dedicada.
- Opciones de despliegue: libreria phoonnx (Python) y plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS ONNX).
- Latencia y throughput: factor de tiempo real de 0,314 en fp32 y 0,203 en int8 sobre la CPU de referencia, lo que implica sintesis mas rapida que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Ejecucion en CPU |
|---|---|---|---|---|---|
| pockettts-en-kyutai-2026_04 (este) | no disponible | no disponible | CC-BY-4.0 | ONNX | Si (RTF 0,203 int8) |
| Alternativas de la familia Pocket TTS (Phoonnx) | no disponible | no disponible | CC-BY-4.0 | ONNX | Si |
| Otros TTS ONNX para CPU | no disponible | no disponible | variable | ONNX | Si |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad (MOS, WER) frente a alternativas.

## Limitaciones y advertencias

- Solo soporta ingles (en, en-CA, en-US); no hay soporte multilingue documentado.
- No se dispone de informacion sobre sesgos de generacion, calidad percibida (MOS) ni robustez ante texto fuera de dominio.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede haber errores de pronunciacion en palabras fuera del vocabulario o nombres propios.
- La licencia CC-BY-4.0 exige atribucion al autor original (Kyutai) y permite uso comercial con atribucion; conviene revisar los terminos exactos de la licencia upstream.
- El modelo es una conversion ONNX de un modelo upstream; la calidad final depende de la fidelidad de la conversion y del front-end de texto (scriptconv).
- El factor de tiempo real se midio en una CPU concreta (Ryzen 5 7600, 4 hilos); el rendimiento puede variar en otros procesadores.
- No se documentan mecanismos de control de prosodia, emocion ni clonacion de voz.
- La version es preliminar (`pip install --pre phoonnx`), por lo que la API puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/pockettts-en-kyutai-2026_04
- Upstream Kyutai: https://huggingface.co/kyutai/pocket-tts/tree/main/languages/english_2026-04
- Conversion ONNX: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/english_2026-04
- Coleccion Pocket TTS (Phoonnx): https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
