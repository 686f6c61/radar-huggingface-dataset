# remixerdec/Chotu-TTS-v0.3-GGUF

## Resumen

Chotu-TTS-v0.3-GGUF es el repositorio de pesos cuantizados en formato GGUF del modelo de texto a voz Chotu-TTS v0.3, desarrollado originalmente por KingNish y convertido por remixerdec para el runtime en C++/GGML NanoVoice.cpp. Se trata de un modelo de sintesis de voz en streaming con tan solo 806K parametros entrenados (792K segun la model card original) y ocho voces en ingles, disenado para ejecutarse en microcontroladores como el ESP32-S3 sin depender de ONNX Runtime, Python, spaCy ni eSpeak.

El modelo combina un transformer con pesos ligados que predice duraciones y caracteristicas acusticas con una pequena red ConvNeXt que alimenta un vocoder source-filter de pulso y ruido basado en FFT. Su naturaleza de streaming permite que cada llamada comprometa un tramo de fonemas y lea los siguientes ocho como lookahead, de modo que las frases largas empiezan a reproducirse antes de terminar de procesarse. El port C++ reproduce la salida de ONNX Runtime con un error del orden de 1e-6 en todos los tensores de la red.

La relevancia de esta publicacion radica en que ofrece cuatro niveles de cuantizacion (`f32`, `q8_0`, `q4_0` y `q2_k`) con tamanos que van de 3,53 MB a 0,42 MB, manteniendo valores de UTMOS entre 4,180 y 4,379. El fichero `q2_k` de 0,42 MB permite TTS en tiempo real en hardware de muy bajos recursos, un nicho hasta ahora reservado a modelos propietarios en la nube o a runtimes demasiado pesados para microcontroladores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ligados (prediccion de duraciones y caracteristicas acusticas) + ConvNeXt + vocoder source-filter de pulso y ruido sobre FFT |
| Parametros totales | 806K entrenados (incluye ocho voces de 224 floats); el GGUF almacena 76K valores fijos adicionales (tablas del vocoder, frecuencias RoPE, estadisticas), por lo que el Hub cuenta 882K; la model card original declara 792K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por fonemas: cada llamada compromete hasta 8 fonemas upstream o hasta 32 en NanoVoice, con 8 fonemas de lookahead) |
| Tipos de cuantizacion | F32 (sin perdida), Q8_0, Q4_0 calibrado y Q2_K calibrado (encoder y capas de salida en Q4_0); la ruta de duracion permanece en F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria ggml); el modelo original se distribuye solo en ONNX |

## Arquitectura y entrenamiento

Chotu-TTS v0.3 es un modelo de sintesis de voz en streaming de 806K parametros entrenados. Un transformer con pesos ligados predice las duraciones de los fonemas y las caracteristicas acusticas; a continuacion, una red ConvNeXt de menor tamano alimenta un vocoder source-filter que combina fuente de pulso y ruido mediante FFT. El modelo integra ocho voces de 224 floats cada una, lo que proporciona sintesis multi-hablante sin aumentar significativamente el coste de inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion principal reside en el bucle de streaming: cada llamada al modelo compromete una secuencia de fonemas y lee los ocho siguientes como lookahead, de forma que la reproduccion comienza antes de completar la frase. El upstream fija ocho fonemas por llamada, mientras que NanoVoice permite hasta 32. El repositorio GGUF anade ademas una conversion sin perdida del export ONNX fp32 con matrices almacenadas en `[out, in]` y nombres estables, y un conjunto de ficheros cuantizados generados con `quantize_chotu.py`. Las cuantizaciones `q4_0` y `q2_k` estan calibradas para minimizar el error de salida de cada capa sobre entradas reales; en `q2_k` se conservan en Q4_0 el encoder y las cuatro capas mas sensibles. El runtime mantiene los bloques cuantizados en memoria y expande filas en scratch durante la multiplicacion, por lo que el consumo de pesos se aproxima al tamano del fichero.

## Capacidades

- Sintesis de voz en ingles a 24 kHz con ocho voces (`af_heart`, `af_bella`, `af_nicole`, y el resto identificadas en las muestras del repositorio).
- Streaming con latencia reducida: la reproduccion arranca tras el primer tramo de fonemas, sin esperar a completar la frase.
- Inferencia local sin dependencias de Python, ONNX Runtime, spaCy ni eSpeak; el lexicon de pronunciacion (`lexicon.nvl`, 1,99 MB) se lee bajo demanda.
- Ejecucion en microcontroladores: NanoVoice.cpp lleva la inferencia TTS en tiempo real a ESP32-S3.
- Prediccion explicita de duraciones y features acusticas mediante el transformer de pesos ligados.
- Cuantizaciones calibradas (Q4_0 y Q2_K) con encoder y ruta de duracion protegidos en F16 o Q4_0.
- Vocoder source-filter con fuente de pulso y ruido sobre FFT para reducir el coste de sintesis.
- No soporta otras modalidades: no es un modelo multimodal, no ofrece tool calling ni razonamiento de multiples pasos.

## Casos de uso

- Asistentes de voz embebidos en ESP32-S3: el modelo Q2_K de 0,42 MB y las 8 voces permiten sintetizar respuestas cortas en dispositivos con decenas de kilobytes de RAM, sin llamadas a la nube ni stack de Python.
- Interfaces de voz en dispositivos de domotica: un termostato, un altavoz inteligente o un panel de control pueden confirmar comandos en ingles con latencia baja gracias al modo streaming por fonemas.
- Maquetas de productos IoT con audio: prototipos que deben hablar (electrodomesticos, juguetes, señalizacion accesible) pueden integrar el Q8_0 de 1,16 MB en una memoria flash pequena sin comprometer la calidad (UTMOS 4,377).
- Generacion de avisos en tiempo real en Edge AI: sistemas de seguridad industrial o agricultura de precision que operan sin conectividad pueden emitir alertas en ingles desde una placa con un solo core y menos de 4 MB de almacenamiento.
- Pruebas de sintesis multi-voz offline: equipos que necesitan generar muestras habladas en entornos aislados (laboratorios, entornos air-gapped) pueden usar el fichero F32 de 3,53 MB sin diferencia apreciable respecto al original.
- Investigacion en TTS de muy baja huella: el modelo sirve como plataforma para estudiar compresion, calibracion de cuantizacion y politicas de lookahead en synthesis de voz, con metricas reproducibles (UTMOS, MCD, F0 RMSE) ya publicadas.
- Sistemas de lectura de notificaciones en quioscos o pantallas informativas: un unico binario C++ con GGUF puede servir frases cortas en ingles sin infraestructura de servidor.

## Benchmarks y rendimiento

Las metricas publicadas en la model card se miden sobre las ocho muestras de voz del repositorio frente a las del modelo original, salvo la SNR de caracteristicas y los cambios de duracion, medidos contra F32. El modelo original reporta un UTMOS medio de 4,348.

| Fichero | Contenido | Tamano | UTMOS | Feature SNR | Duraciones cambiadas | MCD | Mel80 L1 | F0 RMSE | F0 Corr |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| `f32` | Conversion F32 sin perdida, ocho voces | 3,53 MB | 4,379 | sin perdida | 0 de 110 | 1,32 dB | 0,680 | 11,39 Hz | 0,844 |
| `q8_0` | Q8_0, ruta de duracion en F16 | 1,16 MB | 4,377 | 44,6 dB | 0 de 110 | 1,31 dB | 0,678 | 11,11 Hz | 0,844 |
| `q4_0` | Q4_0 calibrado, ruta de duracion en F16 | 0,75 MB | 4,354 | 28,4 dB | 0 de 110 | 1,35 dB | 0,696 | 11,03 Hz | 0,836 |
| `q2_k` | Q2_K calibrado, encoder y capas de salida en Q4_0 | 0,42 MB | 4,180 | 17,2 dB | 14 de 110 | 1,62 dB | 0,809 | 13,08 Hz | 0,790 |

Conteo de parametros: 806K entrenados (incluyendo las ocho voces de 224 floats); el GGUF anade 76K valores fijos, por lo que el Hub contabiliza 882K. El fichero `lexicon.nvl` (1,99 MB) es un diccionario de pronunciacion y no forma parte del modelo.

## Requisitos de hardware

- Almacenamiento de pesos: de 0,42 MB (`q2_k`) a 3,53 MB (`f32`); el lexicon opcional suma 1,99 MB.
- VRAM / RAM necesaria para inferencia: aproximadamente el tamano del fichero, ya que el runtime mantiene los bloques cuantizados en memoria y expande filas en scratch durante la multiplicacion.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU y microcontroladores, no a GPU.
- Cabe en microcontroladores: ESP32-S3 es el objetivo declarado por el autor. Tambien cabe en cualquier Raspberry Pi, placa ARM o dispositivo embebido con unos kilobytes de RAM libre.
- Opciones de despliegue: NanoVoice.cpp (C++/GGML) es el runtime de referencia; no consta soporte en vLLM, llama.cpp, Ollama ni TGI, al ser un modelo TTS y no un LLM.
- Latencia y throughput: no disponible como cifra especifica; la model card solo indica que NanoVoice lleva la inferencia TTS en tiempo real a ESP32-S3 y que el streaming por fonemas reduce la latencia percibida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / unidad | Idiomas | Licencia | Renderimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Chotu-TTS v0.3 GGUF (este) | 806K entrenados (882K contados en Hub) | Streaming por fonemas, 8-32 fonemas por llamada, lookahead de 8 | Ingles | Apache-2.0 | UTMOS 4,18-4,38; MCD 1,31-1,62 dB | GGUF en HF; runtime NanoVoice.cpp |
| Chotu-TTS v0.3 original (KingNish) | 792K segun su card | Mismo esquema de streaming (8 fonemas por llamada) | Ingles | Apache-2.0 | UTMOS medio 4,348 | Solo ONNX en HF |
| Kokoro (no disponible en la informacion) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos verificados de otros modelos TTS comparables (tamanos, contexto, licencia o benchmarks), por lo que la comparativa con alternativas queda marcada como no disponible. El unico punto de referencia documentado es el propio modelo original del que deriva este GGUF.

## Limitaciones y advertencias

- Solo admite ingles; no hay soporte multilingue y las ocho voces son anglosajonas.
- La model card no documenta sesgos de los datos de entrenamiento, ni la composicion del dataset ni el numero de tokens empleados.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta: pese al lexicon (`lexicon.nvl`), palabras fuera del diccionario o nombres propios pueden pronunciarse de forma erronea.
- Las cifras de UTMOS, MCD y F0 provienen de las ocho muestras del repositorio; no hay evaluacion a mayor escala publicada.
- En `q2_k` se degradan claramente algunas metricas: Feature SNR de 17,2 dB frente a 44,6 dB de `q8_0`, 14 de 110 duraciones cambiadas, MCD de 1,62 dB y F0 Corr de 0,790. Es una opcion aceptable para avisos cortos, no para narracion.
- La cuantizacion Q2_K no cambia las duraciones en frecuencia, pero si altera 14 fonemas en posicion de frontera de frame, lo que puede generar pequeñas desalineaciones.
- Licencia Apache-2.0: permite uso comercial y modificacion con las condiciones habituales de atribucion y aviso de cambios.
- No es un LLM: no sirve para generacion de texto, codigo, razonamiento ni uso como agente.
- El pipeline de inferencia depende de NanoVoice.cpp; no hay integracion con los servidores habituales de la comunidad (vLLM, TGI, llama.cpp) al no tratarse de un modelo autoregresivo de texto.
- La ruta de duracion permanece en F16 en todas las cuantizaciones; mezclar precisiones en despliegues propios requiere respetar esa restriccion para no degradar las fronteras de frame.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/remixerdec/Chotu-TTS-v0.3-GGUF
- Modelo original: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Runtime C++/GGML NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Script de cuantizacion: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/quantize_chotu.py
- Autor del modelo original: https://huggingface.co/KingNish
- Canal comunitario del autor del quant: https://t.me/genaimon
