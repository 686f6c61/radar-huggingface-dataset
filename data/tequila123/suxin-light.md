# TEQUILA123/suxin-light

## Resumen

Suxin-Light (苏心) es un modelo de sintesis de voz (text-to-speech) bilingue chino-ingles orientado a dispositivos edge, desarrollado por el usuario TEQUILA123 y publicado en Hugging Face con licencia MIT. Se trata de un estudiante VITS de 28,65 millones de parametros, destilado a partir de Fun-CosyVoice3-0.5B, que genera audio a 22,05 kHz mediante un decoder propio denominado SuxinVoc con salida a tasa de trama y sin red de sobremuestreo.

Su relevancia radica en que resuelve el problema del TTS bilingue con code-switching en hardware muy limitado: en un SoC ARM Cortex-A55 de 8 nucleos a 1,5 GHz, sin NPU y con 4 hilos, alcanza un RTF de 0,164 (unas seis veces mas rapido que el tiempo real) y reduce la latencia de primer paquete a una mediana de 828 ms. El repositorio distribuye grafos ONNX listos para despliegue en int8 y fp32 con un frontend propio (pypinyin para chino y espeak-ng para ingles).

El hecho de que Piper stock no pueda cargar el campo `phoneme_type: mixed` hace que este modelo necesite su propio frontend (`suxin_tts`), lo que conviene tener en cuenta antes de integrarlo en pipelines basados en Piper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper VITS) con decoder propio SuxinVoc |
| Parametros totales | 28,65 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo TTS, sin ventana de contexto textual) |
| Tipos de cuantizacion | int8 (QDQ, `int8-excldec`, con decoder y cadena de duracion en coma flotante) y fp32 |
| Idiomas soportados | Chino mandarin (zh) e ingles (en), con soporte de code-switching |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos dinamicos y `fixedT1024` de forma fija), con `.onnx.json` de fonemas |
| Frecuencia de muestreo | 22,05 kHz |
| Tamano del repositorio | 0,2 GB |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

Suxin-Light es un estudiante VITS de 28,65 M de parametros destilado desde Fun-CosyVoice3-0.5B (los pesos del profesor no se distribuyen). La particularidad arquitectonica es el decoder SuxinVoc, que produce salida a tasa de trama (sin red de sobremuestreo) y emplea un mapeo de fase monotono `φ = π tanh(h)`. El modelo no es un ajuste fino de CosyVoice, sino un Piper VITS independiente destilado.

El frontend es hibrido: `pypinyin` para chino y espeak-ng para ingles, con relleno (PAD) tras el final de cada silaba y palabra. El repositorio incluye tres variantes de grafo: la int8 `int8-excldec` de 67,3 MB (la predeterminada), la fp32 original de 87,7 MB y una fp32 `fixedT1024` de forma fija pensada para aceleracion en GPU (requiere `fixed_input_len=256`). La cuantizacion excluye el decoder (`/dec/`), la cadena de duracion y los nodos que consumen `scales` para evitar corromper el cabezal iSTFT y fijar el `length_scale` al valor de calibracion.

No se ha publicado informacion sobre el numero de tokens o horas de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento tipo RLHF/DPO, que no son habituales en este tipo de modelos TTS.

## Capacidades

- Sintesis de voz en chino mandarin, ingles y mezcla de ambos dentro de una misma frase (code-switching).
- Generacion de audio a 22,05 kHz en formato float32 mono.
- Despliegue en CPU ARM (probado en Cortex-A55) y en GPU mediante el Execution Provider de CUDA de ONNX Runtime.
- Modo de aceleracion fp32 sobre GPU con grafo de forma fija (`fixedT1024`) para amortiguar la reconstruccion de planes cuDNN.
- Segmentacion agresiva de la primera frase en la primera coma, orientada a reducir la latencia de primer paquete.
- Ajuste de parametros de inferencia como `noise_scale`, `noise_w`, `pad_mode`, `use_lang_tags`, `length_scale` e `intra_op_num_threads`.
- API Python (`SuxinTTS.from_pretrained`, `synthesize_long`) y CLI (`suxin-tts`).
- No dispone de tool calling, capacidad de agentes, vision ni audio de entrada; no es un modelo de lenguaje.

## Casos de uso

- Asistentes de voz embebidos en dispositivos ARM: el modelo cabe en 67,3 MB en int8 y alcanza RTF de 0,164 con 4 hilos en un Cortex-A55 de 8 nucleos, lo que permite sintetizar respuestas largas en tiempo real sin NPU.
- Anuncios y avisos hospitalarios o bancarios bilingues: frases tipicas como "请到三号窗口办理 registration" ilustran el code-switching nativo; util en entornos donde los terminos tecnicos aparecen en ingles dentro de una frase en mandarin.
- Sistemas de atencion al cliente en kioscos o puntos de atencion fisicos: la segmentacion agresiva de la primera frase reduce la mediana de primer paquete de 1411 a 828 ms, lo que mejora la percepcion de inmediatez al inicio de cada respuesta.
- Lectura de notificaciones y alertas en ingles o chino en dispositivos de bajo consumo: el modelo funciona con un unico hilo por debajo del tiempo real (RTF 0,515), por lo que puede convivir con procesos de ASR, VAD y KWS sin desplomarse.
- Integracion en pipelines de CI/CD o runners de tests de audio: la API Python permite sintetizar frases de prueba con `synthesize_long` y verificar resultados con metricas CER (el autor reporta CER 0,128 en re-reconocimiento del audio generado).
- Prototipado y evaluacion comparativa de TTS bilingue: el repositorio incluye muestras de audio en chino, ingles y mezcla, lo que facilita una evaluacion cualitativa rapida frente a alternativas como Matcha-Vocos o MeloTTS.
- Portabilidad a Raspberry Pi o placas similares: aunque las pruebas son sobre Cortex-A55, el formato ONNX y la cuantizacion a int8 permiten desplegar en plataformas Linux ARM64 con ONNX Runtime 1.23.2.

## Benchmarks y rendimiento

RTF medido en ARM Cortex-A55 de 8 nucleos a 1,5 GHz, Linux 6.1.83, ONNX Runtime 1.23.2 CPU EP, grafo int8-excldec y estado en caliente (mediana de 3 ejecuciones):

| Hilos | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| Sin carga | 0,515 | 0,278 | 0,202 | **0,164** | 0,129 |
| Con 3 nucleos ocupados | — | 0,282 | 0,205 | **0,167** | 0,212 |

Comparativa con Matcha + Vocos int8 en la misma placa:

| Hilos | Suxin-Light int8 | Matcha + Vocos int8 | Aceleracion |
|---|---|---|---|
| 1 | 0,515 | 0,910 | 1,77x |
| 2 | 0,278 | 0,501 | 1,80x |
| 3 | 0,202 | 0,373 | 1,85x |
| 4 | 0,164 | 0,302 | 1,84x |
| 6 | 0,129 | 0,262 | 2,03x |

Comparativa con baselines publicados (datos de Raspberry Pi 4 con 4xCortex-A72, solo como referencia contextual):

| Modelo | RTF @4T | Tamano |
|---|---|---|
| Suxin-Light int8 (A55 x8) | 0,164 | 67 MB |
| Matcha zh-en del mismo autor (misma placa) | 0,302 | 90 MB |
| matcha-icefall-zh-baker, zh mono (RPi 4) | 0,391 | 73 MB |
| en_US-lessac-medium, Piper VITS (RPi 4) | 0,357 | 61 MB |
| vits-melo-tts-zh_en (RPi 4) | 2,518 | 163 MB |
| kokoro-multi-lang-v1_1 (RPi 4) | 3,191 | 311 MB |

Latencia de primer paquete (4 hilos, ms):

| Caso | Sin division | Division agresiva | Variacion |
|---|---|---|---|
| Frase corta, 36 caracteres | 1279 | **832** | -35 % |
| Frase corta, 39 caracteres | 1358 | **501** | -63 % |
| Frase larga, 118 caracteres | 1626 | **824** | -49 % |
| Sin puntuacion, 33 caracteres | 1465 | 1446 | 0 |
| Mediana | **1411** | **828** | **-41 %** |

Otros datos reportados: carga mas precalentamiento de 14,3 s, CER de 0,128 en re-reconocimiento, tiempo de carga aproximadamente 2,5 s menor que Matcha+Vocos y primer paquete de inferencia pura de TTS de 855 a 571 ms.

## Requisitos de hardware

- CPU ARM de 8 nucleos tipo Cortex-A55 a 1,5 GHz: despliegue de referencia, RTF 0,164 con 4 hilos en int8.
- Memoria: el grafo int8 ocupa 67,3 MB y el fp32 original 87,7 MB; el repositorio completo pesa 0,2 GB. El pico de memoria de trabajo no esta indicado.
- GPU: soportada mediante `onnxruntime-gpu` (1.23.x corresponde a CUDA 12 y cuDNN 9), con grafos fp32 y vehiculo opcional `fixedT1024` para forma fija.
- No requiere NPU; en el dispositivo de prueba no se usa ninguna.
- Despliegue mediante ONNX Runtime CPU o CUDA EP; la libreria `piper-tts` stock no carga el modelo por el campo `phoneme_type: mixed`.
- Configuracion recomendada: `intra_op_num_threads: 4`, `noise_scale` y `noise_w` a 0, `pad_mode: group`, `use_lang_tags: false`, `aggressive_first_sentence: true`.
- Entorno Python 3.10+ con `uv` (`uv sync`, `uv run suxin-tts`) o `pip install -r requirements.txt`. Version fijada de `onnxruntime==1.23.2`, ultima que soporta cp310.
- Throughput y latencias en GPU no estan cuantificados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RTF (referencia) | Tamano | Licencia |
|---|---|---|---|---|---|
| Suxin-Light int8 | 28,65 M | No aplica | 0,164 (A55 x8, 4T) | 67 MB | MIT |
| Matcha + Vocos zh-en | No disponible | No aplica | 0,302 (misma placa) | 90 MB | No disponible |
| vits-melo-tts-zh_en | No disponible | No aplica | 2,518 (RPi 4) | 163 MB | No disponible |
| kokoro-multi-lang-v1_1 | No disponible | No aplica | 3,191 (RPi 4) | 311 MB | No disponible |
| en_US-lessac-medium (Piper VITS) | No disponible | No aplica | 0,357 (RPi 4) | 61 MB | No disponible |

Cabe senalar que los datos de raspberry corresponden a una placa distinta (Cortex-A72) y que el propio autor advierte de que el A55 tiene en torno al 60-70 % del rendimiento por nucleo del A72, por lo que la comparacion es solo orientativa.

## Limitaciones y advertencias

- El campo `phoneme_type: mixed` impide cargar el modelo en `piper-tts` stock; es obligatorio usar el frontend `suxin_tts` incluido.
- Cuantizar el grafo completo a int8 destruye el cabezal iSTFT y fija `length_scale` en el valor de calibracion; hay que usar la variante `int8-excldec` que ya excluye esas partes.
- El re-reconocimiento del audio sintetizado tiene un CER de 0,128, con errores concentrados en normalizacion de numeros y unidades y en palabras inglesas dentro de frases mixtas.
- Las frases sin puntuacion no mejoran con la division agresiva; la latencia de primer paquete se mantiene alrededor de 1446-1465 ms.
- En GPU, el grafo fp32 sin forma fija provoca reconstruccion de planes cuDNN cada vez que cambia la longitud de entrada; para evitar el problema hay que usar `fixedT1024` con `fixed_input_len=256`.
- Solo se soportan chino e ingles; no hay idiomas adicionales ni audio de entrada.
- Los pesos del profesor (Fun-CosyVoice3-0.5B) no se incluyen en el repositorio.
- No se publican datos de sesgos, robustez ante texto adversarial ni evaluaciones MOS subjetivas.
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta; la validacion comunitaria es limitada.
- No se han publicado resultados de benchmarks en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TEQUILA123/suxin-light
- Muestras de audio incluidas en el repositorio: `examples/zh.wav`, `examples/en.wav`, `examples/mixed.wav`
- No se ha proporcionado en la model card ningun enlace a paper, blog, repositorio de codigo externo ni demostracion online.
