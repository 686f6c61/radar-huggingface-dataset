# remixerdec/SanoTTS-GGUF

## Resumen

SanoTTS-GGUF es la distribucion cuantizada en formato GGUF de la familia de modelos text-to-speech sanoTTS, publicada por el usuario remixerdec a partir del modelo base ampixa/sanoTTS. Incluye once voces: ocho voces Piperlite (amy, amy-small, hfc, kristin, vi, id, ru-irina-0p51m y ru-irina-1p57m) con cuantizaciones Q2_K, Q4_0 y Q8_0, y tres voces pequenas de sintesis armonica mas ruido (ru-irina-nano, en-hfc-26k y es-davefx-nano) con F32, Q8_0, Q4_0 y Q2_K.

El objetivo del proyecto es llevar la sintesis de voz a dispositivos de borde con memoria muy limitada, incluidos microcontroladores como el ESP32-S3. Los pesos van desde 31 KiB (en-hfc-26k Q2_K) hasta 1,91 MiB (hfc Q8_0), lo que permite ejecutar TTS completamente local sin GPU y con un consumo de memoria minimo. La inferencia se realiza mediante el motor NanoVoice.cpp, disenado especificamente para estos grafos GGUF.

La relevancia actual reside en la combinacion de tamano minimo, soporte multilingue (ingles, ruso, espanol, vietnamita e indonesio) y ejecucion en tiempo real o mas rapido que tiempo real en hardware de bajo coste. El modelo base declara 1.323.308 parametros en los metadatos del Hub, aunque el tamano real varia por voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz (familia sanoTTS); las voces nano y tiny usan grafos harmonic-plus-noise; las Piperlite usan el formato Piper |
| Parametros totales | 1.323.308 (metadatos del Hub; varia por voz) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, Q8_0, Q4_0, Q2_K (Q2_K_alt en ru-irina-nano) |
| Idiomas soportados | en, ru, es, vi, id |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF (libreria ggml) |

## Arquitectura y entrenamiento

SanoTTS es una familia de modelos de sintesis de voz que combina dos enfoques segun la voz. Las voces Piperlite derivan del formato Piper y se distribuyen como grafos GGUF con cuantizacion Q2_K, Q4_0 y Q8_0. Las voces nano y tiny emplean grafos de sintesis armonica mas ruido (harmonic-plus-noise), con pesos que van desde 31 KiB a 440 KiB en F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta el proceso de cuantizacion y su impacto: se midio la distancia log-mel respecto al modelo F32 en cinco frases de validacion, con valores que van de 2,8 dB a 12,5 dB para Q4_0 y de 4,6 dB a 8,1 dB para Q2_K tras una mejora del esquema de cuantizacion. Tambien se reporta el error de tono (en cents RMS sobre tramas sonoras) y el cambio maximo en la duracion de fonemas para las voces nano y tiny.

Cada voz incluye un fichero `lexicon.nvl` que mapea palabras a IDs de fonemas Piper, generado con `tools/compile-sano-lexicon.py --format snl2` y compactado sin perdidas con `tools/compile-ruleset.py`. El lexico espanol cubre las primeras 100.000 palabras de FrequencyWords 2018 (CC BY-SA 4.0).

## Capacidades

- Sintesis de voz (text-to-speech) completamente local y offline.
- Once voces distintas con nombres y paquetes base documentados.
- Soporte multilingue: ingles, ruso, espanol, vietnamita e indonesio.
- Ejecucion en CPU y en microcontroladores (ESP32-S3) mediante el motor NanoVoice.cpp.
- Cuantizacion agresiva hasta Q2_K con perdida de calidad medida y documentada.
- Incluye muestras de audio de referencia y muestras generadas por los modelos cuantizados.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en microcontroladores: el modelo cabe en la memoria de un ESP32-S3 y sintetiza mas rapido que tiempo real con las voces Q4_0 tiny y nano (factor de tiempo real 0,32-0,33 y 0,45-0,63), lo que permite integrar avisos hablados en dispositivos IoT sin conexion.
- Dispositivos de borde sin GPU: los pesos de 31 KiB a 1,91 MiB permiten ejecutar TTS en Raspberry Pi, routers o placas embebidas con CPU de baja potencia.
- Sistemas de accesibilidad offline: lectura de texto en pantalla para usuarios con discapacidad visual en entornos sin red, usando las voces inglesas o espanolas.
- Automatizacion industrial y domotica: mensajes de estado y alertas por voz en paneles de control locales, donde la latencia y la privacidad son criticas.
- Juguetes y gadgets interactivos: sintesis de voz embebida en productos de consumo con presupuesto de memoria muy reducido, aprovechando las voces nano de decenas de KiB.
- Prototipado de interfaces conversacionales: integracion en pipelines de CI/CD o pruebas automatizadas de sistemas de voz sin depender de servicios en la nube.
- Aplicaciones multilingues de bajo recurso: cobertura de vietnamita e indonesio en escenarios donde no hay modelos TTS ligeros disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si incluye metricas especificas de calidad de cuantizacion:

Distancia log-mel respecto al modelo F32 en cinco frases de validacion, en dB (menor es mejor):

| Voz | Q4_0 | Q2_K antes | Q2_K ahora |
|---|---|---|---|
| amy | 7,5 | 15,9 | 6,1 |
| amy-small | 6,5 | 14,7 | 6,1 |
| hfc | 5,8 | 15,3 | 6,0 |
| kristin | 3,9 | 8,3 | 4,6 |
| vi | 8,7 | 15,2 | 5,6 |
| id | 12,5 | 18,0 | 8,1 |
| ru-irina-0p51m | 6,7 | 10,9 | 5,5 |
| ru-irina-1p57m | 5,3 | 11,0 | 5,0 |
| ru-irina-nano | 4,4 | n/a | 6,2 |
| en-hfc-26k | 2,8 | n/a | 6,0 |
| es-davefx-nano | 3,2 | n/a | 5,1 |

Error de tono de las voces nano y tiny frente a F32 (cents RMS en tramas sonoras) y mayor cambio de duracion de fonemas:

| Voz | Q8_0 | Q4_0 | Q2_K |
|---|---|---|---|
| ru-irina-nano | 4,0 / 4,4, duraciones exactas | 43 / 51 (max 173), ±2 tramas | 116 / 101 (max 353), ±1 trama |
| en-hfc-26k | 5,7, duraciones exactas | 26 (max 73), exactas | 113 (max 288), ±1 trama |
| es-davefx-nano | 7,4 / 6,3, duraciones exactas | 29 / 28 (max 82), ±2 tramas | 120 / 96 (max 353), ±2 tramas |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoria de casos; los pesos ocupan entre 31 KiB y 1,91 MiB, por lo que la inferencia es viable en RAM de sistema o incluso en memoria interna de microcontroladores.
- GPU recomendadas: no se requieren GPU; el motor NanoVoice.cpp esta disenado para CPU y dispositivos de borde. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en consumer GPU: si, en cualquier GPU, aunque el caso de uso objetivo es CPU y microcontroladores.
- Opciones de despliegue: NanoVoice.cpp (motor oficial para estos grafos), con soporte para ESP32-S3 y otros dispositivos de borde. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en ESP32-S3, las voces Q4_0 tiny y nano sintetizan mas rapido que tiempo real (factor de tiempo real 0,32-0,33 y 0,45-0,63). Las voces Piperlite mas grandes son mas lentas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SanoTTS-GGUF | 1,32 M (metadatos) | no disponible | en, ru, es, vi, id | GPL-3.0 | GGUF |
| Piper (voces estandar) | no disponible | no disponible | multiples | MIT (segun proyecto Piper) | ONNX |
| Coqui TTS | no disponible | no disponible | multiples | MPL-2.0 | varios |
| Kokoro | no disponible | no disponible | varios | Apache-2.0 | ONNX/safetensors |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La ventaja diferencial de SanoTTS-GGUF es su tamano extremadamente reducido y la ejecucion en microcontroladores, frente a alternativas como Piper o Kokoro que requieren mas memoria y no estan pensadas para ESP32.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere revision legal, ya que puede obligar a liberar el codigo derivado.
- Riesgo de alucinacion y artefactos de sintesis: las cuantizaciones Q2_K introducen errores de tono de hasta 353 cents RMS en tramas sonoras y cambios de duracion de hasta ±2 tramas en las voces nano y tiny.
- La cuantizacion Q2_K degrada notablemente la calidad en algunas voces (por ejemplo, id con 8,1 dB de distancia log-mel frente a 5,6 dB en Q4_0).
- Cobertura limitada de idiomas: aunque se declaran cinco idiomas, cada voz esta asociada a un idioma concreto; no hay una voz multilingue unica.
- El lexico espanol cubre solo las primeras 100.000 palabras de FrequencyWords 2018; palabras fuera de ese vocabulario pueden no pronunciarse correctamente.
- La inferencia solo esta documentada mediante NanoVoice.cpp; no hay soporte confirmado en motores estandar como llama.cpp, vLLM o TGI.
- Las voces Piperlite mas grandes son mas lentas y pueden no alcanzar tiempo real en microcontroladores.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones subjetivas de calidad (MOS).

## Enlaces

- Hugging Face: https://huggingface.co/remixerdec/SanoTTS-GGUF
- Modelo base: https://huggingface.co/ampixa/sanoTTS
- Motor de inferencia NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Repositorio base sanoTTS: https://github.com/Ampixa/sanoTTS
- FrequencyWords (lexico espanol): https://github.com/hermitdave/FrequencyWords
