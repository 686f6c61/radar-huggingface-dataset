# suryatmodulus/esp32-pie-asr-kroko-en

## Resumen

Kroko-ASR en 2 y 4 bits para ESP32-P4 es una version cuantizada del modelo de reconocimiento de voz en streaming en ingles de Banafo, comprimida de 71 MB a 26,65 MB para ejecutarse directamente en un microcontrolador ESP32-P4 sin acelerador neuronal ni conexion a la nube. El autor de esta adaptacion es suryatmodulus, y el motor y el firmware asociados son de codigo abierto. El modelo resuelve el problema de la transcripcion de voz abierta en tiempo real en hardware embebido de muy bajos recursos, usando unicamente los dos nucleos RISC-V a 400 MHz y las instrucciones SIMD PIE del chip.

Se trata de un transductor (transducer) de tipo Zipformer con 65,7 millones de parametros, derivado del modelo comunitario Kroko-EN (release sherpa-onnx del 2025-08-06) sin reentrenamiento: solo se cuantizan los pesos de las matrices grandes a 2 o 4 bits en grupos de 128 con una escala por grupo, y se usan activaciones enteras. El resultado mantiene una precision cercana al original (4,34 % WER en LibriSpeech test-clean y 10,26 % en test-other con beam search de 4 hipotesis) a cambio de 0,4 y 1,1 puntos de WER respectivamente.

Es relevante ahora porque demuestra que el reconocimiento de voz de vocabulario abierto y en streaming es viable en un microcontrolador de gama media-alta, con latencia de unos 2 segundos y velocidad de 0,70x tiempo real, y porque el motor es bit-exacto entre la compilacion de PC y el chip, lo que permite medir y reproducir los resultados fuera del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (transducer) Zipformer, streaming |
| Parametros totales | 65,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en trozos de 1,28 s) |
| Tipos de cuantizacion | 2 bits y 4 bits, en grupos de 128 con una escala por grupo; activaciones enteras (int16 entre productos, int8 en los productos) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Formato propietario `KRK1` del motor pieasr; no cargable por PyTorch ni ONNX Runtime; incluye `config.json` con tamano, CRC-32 y SHA-256 |

## Arquitectura y entrenamiento

El modelo base es un transductor Zipformer en streaming de 65,7 M de parametros, publicado por Banafo como Kroko-ASR en su version en ingles. Esta ficha no reentrena el modelo: parte del release comunitario de Kroko-EN del 2025-08-06 para sherpa-onnx y aplica una cuantizacion post-entrenamiento. Cada matriz grande se reduce a 2 o 4 bits en grupos de 128 valores con una escala por grupo, y las activaciones se fuerzan a enteros (int16 entre productos, int8 en los productos) eligiendo la configuracion de modo que la precision no se degrade mas alla de lo medido.

El empaquetado esta adaptado a los kernels SIMD PIE del ESP32-P4, que ejecutan los productos en ambos nucleos. El motor (pieasr) y el firmware son de codigo abierto, y la compilacion de PC del motor es bit-exacta con la del chip, lo que permite reproducir los WER en un ordenador. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens de audio ni si hubo ajuste fino con RLHF o DPO.

## Capacidades

- Reconocimiento de voz en ingles de vocabulario abierto, en streaming y en tiempo real.
- Transcripcion en el propio dispositivo (on-device) sin nube ni acelerador neuronal.
- Lista de frases y palabras clave (hotwords) configurable mediante un fichero de texto en la tarjeta microSD, con activacion y desactivacion individual en pantalla y sin reentrenamiento.
- Formas habladas alternativas para palabras que el modelo escribe distinto (por ejemplo, "ESP32" como "ESP thirty two").
- Salida de texto en pantalla a medida que se habla, con palabras finales unos 2 segundos despues de ser pronunciadas.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada mas alla del propio reconocimiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Domotica por voz local: integrar el modelo en un panel o dispositivo con ESP32-P4 para comandos y dictado sin enviar audio a la nube, con hotwords para nombres de estancias y dispositivos.
- Subtitulado en directo de baja latencia en dispositivos portatiles: la salida en pantalla con unos 2 segundos de retardo es suficiente para transcripcion de reuniones presenciales o clases.
- Interfaces de accesibilidad: dictado en tiempo real en dispositivos de bajo coste para personas con movilidad reducida, sin depender de conectividad.
- Registro de notas de voz en campo: dispositivos autonomos que transcriben y almacenan texto en la microSD, utiles en entornos sin red.
- Control industrial por voz en manos libres: activacion de ordenes mediante la lista de frases, con falsos positivos nulos en las pruebas del autor sobre 40 clips sin las palabras clave.
- Kioscos y terminales interactivos: reconocimiento de vocabulario abierto con hotwords para menus y nombres de productos, ejecutado integramente en el terminal.
- Prototipado e investigacion en ASR embebido: el motor bit-exacto entre PC y chip permite evaluar cambios de cuantizacion y de decodificacion sin depender del hardware.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre LibriSpeech con beam search de 4 hipotesis:

| Modelo | Parametros | Pesos | Hardware | Streaming | test-clean (WER) | test-other (WER) | Velocidad |
|---|---|---|---|---|---|---|---|
| Este modelo (kroko-en-q24-v1) | 65,7 M | 2/4 bits, 26,65 MB | ESP32-P4 (2 x 400 MHz RISC-V) | si | 4,34 % | 10,26 % | 0,70x tiempo real |
| Kroko tal como se publico (sherpa-onnx) | 65,7 M | int8, 71 MB | PC | si | 3,94 % | 9,17 % | no disponible |
| Oido, streaming | 13 M | int8 | ESP32-S3 (240 MHz Xtensa) | si | 4,86 % | 11,03 % | texto final 4,1 a 11,1 s tras clips de 3,6 a 10,6 s |
| Oido, utterance completa | 13 M | int8 | ESP32-S3 | no | 3,70 % | 8,23 % | 1,97x tiempo real (un nucleo) |
| Moonshine Tiny | 27,1 M | float | CPU | no | 4,52 % | 11,71 % | no disponible |
| Whisper tiny.en | 37,8 M | float | CPU | no | 5,66 % | 15,45 % | no disponible |

Rendimiento de hotwords sobre 140 clips de texto a voz (35 frases, 4 voces) con la lista por defecto:

| Configuracion | Palabras de la lista encontradas | Frases encontradas | Falsos positivos (40 clips sin ellas) | WER |
|---|---|---|---|---|
| Frases desactivadas | 0 de 60 | 62 de 72 | 0 | 19,5 % |
| Frases activadas | 46 de 60 | 70 de 72 | 0 | 3,4 % |

## Requisitos de hardware

- Placa ESP32-P4 de revision de chip v3 (ESP32-P4X) con 32 MB de PSRAM, microfono, pantalla y tarjeta microSD. El autor uso la ESP32-P4X-Function-EV-Board de Espressif.
- Los pesos se leen de la microSD al arrancar (2,9 s) y se cargan en la PSRAM junto con los 4 MB de estado del motor; quedan 121 KB de RAM interna libres.
- Consumo de almacenamiento: 26,65 MB para los pesos.
- Velocidad medida: 0,70x tiempo real con ambos nucleos a 400 MHz (1,28 s de audio procesados en 0,90 s).
- No requiere GPU ni acelerador neuronal. Para evaluacion en PC se usa la compilacion del motor del propio repositorio, bit-exacta con el chip.
- Despliegue: firmware ESP-IDF v6.1 con `idf.py set-target esp32p4` y flasheo por puerto serie; el fichero de pesos no es compatible con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 65,7 M | streaming, trozos de 1,28 s | 4,34 % / 10,26 % WER (LibriSpeech clean/other) | CC BY-SA 4.0 | Hugging Face, pesos en formato KRK1 |
| Kroko-ASR original | 65,7 M | streaming | 3,94 % / 9,17 % WER | no disponible en la informacion | Hugging Face (Banafo) |
| Oido | 13 M | streaming y utterance completa | 4,86 % / 11,03 % (streaming); 3,70 % / 8,23 % (completa) | no disponible | paper arXiv |
| Moonshine Tiny | 27,1 M | no streaming | 4,52 % / 11,71 % | no disponible | paper arXiv |
| Whisper tiny.en | 37,8 M | no streaming | 5,66 % / 15,45 % | no disponible | OpenAI |

## Limitaciones y advertencias

- Solo reconoce ingles; no hay soporte multilingue.
- La cuantizacion a 2 y 4 bits degrada la precision frente al Kroko original: 0,4 puntos de WER en test-clean y 1,1 en test-other.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; conviene reproducirlos con las herramientas del repositorio.
- El formato de pesos es propietario (`KRK1`): no se puede cargar con PyTorch ni ONNX Runtime, lo que limita su reutilizacion fuera del motor pieasr.
- Requiere hardware muy concreto (ESP32-P4 revision v3 con 32 MB de PSRAM); no funciona en otras variantes del ESP32.
- La latencia de salida es de unos 2 segundos de mediana y hasta 4,1 s en el percentil 95, no apta para aplicaciones que exijan respuesta inmediata.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integracion en productos comerciales cerrados.
- No se documentan sesgos especificos del modelo base ni tasas de alucinacion en la informacion disponible; en ASR, los errores se manifiestan como sustituciones y omisiones de palabras.
- El rendimiento con acentos no nativos, ruido de fondo o audio telefónico no esta medido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/esp32-pie-asr-kroko-en
- Modelo base: https://huggingface.co/Banafo/Kroko-ASR
- Paper del modelo: https://huggingface.co/papers/2610.38739
- Repositorio del motor y firmware: https://github.com/BoumedineBillal/esp32-pie-asr
- Paper de Oido: https://arxiv.org/abs/2610.13447
- Paper de Moonshine: https://arxiv.org/abs/2410.15608
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Documentacion de ESP-SR MultiNet: https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/speech_command_recognition/README.html
