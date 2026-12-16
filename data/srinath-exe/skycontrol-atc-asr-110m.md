# srinath-exe/skycontrol-atc-asr-110m

## Resumen

OpenATC ATC-ASR 110M (v2) es un modelo de reconocimiento automatico del habla (ASR) especializado en comunicaciones de control de trafico aereo, desarrollado por el usuario srinath-exe como componente de voz del juego de navegador OpenATC. Se trata de un fine-tuning de NVIDIA Parakeet TDT-CTC 110M sobre datos de fraseologia ATC (indicativos, alfabeto fonetico, numeros agrupados) procedentes de ATCOSIM, UWB-ATCC, ATCO2 y llamadas sinteticas generadas con voces Kokoro y efectos de radio. El modelo se distribuye en formato ONNX int8 con arquitectura transducer (encoder, decoder y joiner en el layout de sherpa-onnx), lo que permite inferencia offline en navegador mediante ONNX Runtime Web y en telefonos.

La relevancia del modelo reside en su especializacion: con solo 110 millones de parametros y cuantizacion int8, alcanza un 3,2 % de WER en 211 clips reales de controlador, frente al 17,5 % de Whisper small.en (244 M) o el 17,7 % de Whisper large-v3-turbo (809 M) en el mismo conjunto. La version 2 anade 16.000 lineas sinteticas con acentos (espanol, frances, hindi, italiano y portugues), habla rapida y condiciones de audio mas duras (ruido VHF con cortes, transmisiones solapadas y clipping). Su licencia CC BY-NC-SA 4.0 limita el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT-CTC (encoder, decoder y joiner), exportado a ONNX |
| Parametros totales | 110 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; entrada de audio de 16 kHz mono, features log-mel de 80 bins) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-NC-SA 4.0 (no comercial) |
| Formato de pesos | ONNX int8 (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`), `tokens.txt`, `bpe.vocab` |
| Modelo base | nvidia/parakeet-tdt_ctc-110m |
| Decodificacion | Greedy TDT |
| Entrada de audio | 16 kHz mono, features log-mel de 80 bins (NeMo) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transducer TDT-CTC de NVIDIA Parakeet, compuesta por un encoder, un decoder y un joiner, exportada a ONNX en el layout de sherpa-onnx para ejecucion con ONNX Runtime Web. La decodificacion es greedy TDT, lo que reduce la latencia y el coste computacional en dispositivos cliente.

El entrenamiento se realizo en dos fases. La v1 se fine-tuneo desde nvidia/parakeet-tdt_ctc-110m sobre ATCOSIM, UWB-ATCC, ATCO2 y llamadas sinteticas del juego generadas con voces Kokoro y efectos de radio, portatil y telefono. La v2 anadio dos epocas adicionales con learning rate 5e-5 sobre una unica GPU L4, incorporando 16.000 lineas sinteticas nuevas: un 35 % con voces acentuadas (espanol, frances, hindi, italiano y portugues) y un 30 % con habla rapida. El audio se hizo mas agresivo con ruido VHF y cortes, llamadas solapadas con otra transmision debajo y un silbido de heterodino, y clipping duro.

## Capacidades

- Reconocimiento automatico del habla en ingles especializado en fraseologia ATC (FAA e ICAO).
- Transcripcion de indicativos (callsigns), alfabeto fonetico y numeros agrupados.
- Inferencia offline en navegador mediante ONNX Runtime Web y en telefonos.
- Ejecucion con sherpa-onnx en el layout de encoder, decoder y joiner.
- Robustez ante ruido VHF, cortes de transmision, transmisiones solapadas y clipping.
- Manejo de acentos no nativos (espanol, frances, hindi, italiano y portugues) y habla rapida.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Juego de control de trafico aereo por voz (OpenATC): el modelo transcribe las ordenes del jugador en el navegador sin conexion y alimenta la cadena de reglas, modelo de comandos y puerta de seguridad del juego, con un 0,62 % de WER en llamadas grabadas durante partidas.
- Simuladores de formacion ATC: permite practicar fraseologia estandar con reconocimiento en tiempo real en un portatil o telefono, sin depender de un servicio en la nube.
- Transcripcion de grabaciones de radio de bajo ruido: util para archivar y revisar comunicaciones de simulacion o entornos controlados donde el audio no alcanza los niveles de ATCO2.
- Prototipado de asistentes de voz para torre y aproximacion: al estar exportado a ONNX int8, se integra en aplicaciones web y moviles con baja huella de memoria.
- Evaluacion comparativa de ASR especializado: sirve como referencia para medir la ganancia de un fine-tuning de dominio frente a modelos generalistas como Whisper en tareas de fraseologia.
- Investigacion en ASR robusto a ruido: los datos sinteticos con acentos y efectos de radio documentados permiten reproducir experimentos de aumento de datos.

## Benchmarks y rendimiento

Word error rate (int8, los mismos ficheros que ejecuta el juego):

| Conjunto de test | v1 | v2 |
|---|---|---|
| Clips reales de controlador (211, held out) | 4,0 % | 3,2 % |
| ATCOSIM (split held-out) | 2,7 % | 2,3 % |
| UWB-ATCC (split held-out) | 18,9 % | 17,8 % |
| ATCO2 test | 24,3 % | 23,4 % |
| Llamadas grabadas jugando al juego | 0,62 % | 0,62 % |

Comparativa en los 211 clips reales frente a Whisper (faster-whisper int8 con prompt de indicativos en frecuencia):

| Modelo | Parametros | WER | Comandos correctos (de 211) | Comandos enviados mal |
|---|---|---|---|---|
| Whisper base.en | 74 M | 30,5 % | 73 | 2 |
| Whisper small.en | 244 M | 17,5 % | 110 | 3 |
| Whisper large-v3-turbo | 809 M | 17,7 % | 117 | 1 |
| ATC-ASR 110M v2 | 110 M | 3,2 % | 154 | 0 |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,3 GB en int8; la inferencia cabe en menos de 1 GB de memoria en dispositivos cliente.
- GPU recomendadas: no requiere GPU dedicada; el modelo esta disenado para CPU en navegador y telefonos. Para entrenamiento se uso una unica GPU L4.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en CPU, al estar cuantizado a int8 y tener 110 M de parametros.
- Opciones de despliegue: ONNX Runtime Web (navegador), sherpa-onnx (escritorio y movil), y ejecucion directa con los ficheros ONNX y el script `example.py` incluido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (211 clips reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATC-ASR 110M v2 | 110 M | No disponible | 3,2 % | CC BY-NC-SA 4.0 | Hugging Face, ONNX int8 |
| Whisper small.en | 244 M | No disponible | 17,5 % | MIT (modelo base) | Hugging Face, multiple formato |
| Whisper large-v3-turbo | 809 M | No disponible | 17,7 % | MIT (modelo base) | Hugging Face, multiple formato |
| Whisper base.en | 74 M | No disponible | 30,5 % | MIT (modelo base) | Hugging Face, multiple formato |

La ventaja de ATC-ASR 110M v2 es la especializacion en fraseologia ATC: con un tercio de los parametros de Whisper small.en reduce el WER en mas de cinco veces en el conjunto de clips reales. La contrapartida es una licencia no comercial y un dominio de aplicacion restringido al ingles y a comunicaciones ATC.

## Limitaciones y advertencias

- Es un modelo para un juego, no para control de trafico aereo operativo; no debe usarse en produccion aeronautica real.
- En radio real muy ruidosa (ATCO2) el WER sigue en torno al 23,4 %, aproximadamente una palabra de cada cuatro incorrecta.
- Solo soporta ingles; no hay soporte multilingue aunque el entrenamiento incluya acentos no nativos.
- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, porque parte de los datos de entrenamiento (UWB-ATCC, ATCOSIM) son no comerciales.
- El modelo base nvidia/parakeet-tdt_ctc-110m tiene licencia CC-BY-4.0; la obra derivada queda sujeta a la licencia mas restrictiva.
- Ajustado a fraseologia FAA e ICAO; puede degradarse con variantes no cubiertas.
- Riesgo de alucinacion en transcripciones de audio muy degradado no cuantificado en la informacion disponible.
- Sin datos publicados de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/srinath-exe/skycontrol-atc-asr-110m
- Juego OpenATC: https://openatc.aeon-labs.site
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
