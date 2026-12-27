# Xylolabs/whisper-medium.en-DX-M1

## Resumen

`Xylolabs/whisper-medium.en-DX-M1` es una conversion a INT8 del modelo de reconocimiento automatico del habla `openai/whisper-medium.en`, empaquetada en grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime `dx-open-runtime`. La desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd. El modelo resuelve la inferencia de ASR en ingles en hardware de borde con acelerador NPU en lugar de GPU, manteniendo la licencia Apache 2.0 del modelo original.

La particularidad tecnica es el reparto de trabajo entre NPU y host: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host se encarga del log-mel, las LayerNorm, la atencion del decoder y la decodificacion voraz. El paquete ocupa 1,2 GB en el repositorio y requiere 1.157,8 MB de memoria de dispositivo repartidos en 206 grafos.

Es relevante ahora porque demuestra una ruta de despliegue de Whisper medium (769 M de parametros en su version original) sobre una NPU de bajo consumo con una tasa de error de palabra ligeramente inferior a la referencia en FP32 en el conjunto de evaluacion reportado. El modelo esta creado el 15 de diciembre de 2026 y actualizado el 26 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a grafos DXNN con cuantizacion INT8 |
| Parametros totales | no disponible (modelo base: whisper-medium.en, 769 M en su version original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la ventana de audio admitida por el ejemplo de uso es de hasta 30 s a 16 kHz mono |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos DXNN (206 grafos) para `dx-open-runtime`; no se distribuyen safetensors ni GGUF |
| Libreria | `dxrt` |
| Tamano del repositorio | 1,2 GB |
| Memoria de dispositivo requerida | 1157,8 MB |
| Modelo base | `openai/whisper-medium.en` (revision `2e98eb6279ed`) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper de OpenAI: un encoder que procesa espectrogramas log-mel y un decoder autorregresivo que genera tokens de texto. En esta distribucion, la cuantizacion a INT8 se materializa en grafos DXNN para la NPU DX-M1, y la ejecucion se divide entre dispositivo y host: la NPU asume el encoder, las proyecciones del decoder y la cabeza de vocabulario; el host ejecuta el preprocesado log-mel, las LayerNorm, la atencion del decoder y la decodificacion voraz. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que el modelo es una conversion del checkpoint original de OpenAI y no un entrenamiento nuevo.

La innovacion destacable es de despliegue, no de arquitectura: la conversion permite ejecutar un modelo de reconocimiento del habla de tamano medio sobre una NPU de borde con un factor de tiempo real (RTF) de 0,2351 en el clip de referencia. El modo `WHISPER_MODE=fast` fija unos 24 MiB de memoria DMA (`ulimit -l`), lo que acota la huella de memoria del host. El modelo no admite marcas de tiempo en la salida segun la documentacion del ejemplo de uso.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono de 16 kHz, con clips de hasta 30 segundos en el ejemplo de uso.
- Transcripcion sin marcas de tiempo (la model card indica "English without timestamps").
- Ejecucion sobre NPU DEEPX DX-M1 con runtime `dx-open-runtime` y driver `dxm1-open`.
- Interfaz de linea de comandos en C++20 (`src/whisper_dx.cpp`) que genera `out/ids.txt` y `out/timing.json`.
- Decodificacion voraz en host; no se documenta decodificacion por haz ni muestreo.
- No se documentan capacidades de traduccion, identificacion de idioma, vision, audio a texto con hablantes multiples ni tool calling.

## Casos de uso

- Transcripcion de voz en dispositivos de borde con NPU: el modelo se ejecuta sobre DX-M1 sin GPU, con un RTF de 0,2351 medido, lo que permite transcribir audio en tiempo casi real en equipos embebidos con Linux y OpenMP.
- Notas de voz y actas de reunion en ingles: los clips de hasta 30 segundos a 16 kHz mono se procesan y se decodifican con el tokenizer de `openai/whisper-medium.en`, integrandose en un flujo de troceado de audio largo.
- Subtitulado automatico sin marcas de tiempo: util en pipelines donde el alineado temporal se gestiona aguas abajo y solo se necesita el texto transcrito con WER bajo (3,83 % en 500 clips de LibriSpeech test-clean).
- Automatizacion de accesibilidad en kioscos o terminales: la ejecucion en NPU libera a la CPU del dispositivo para la interfaz de usuario mientras la transcripcion corre en el acelerador.
- Evaluacion y prototipado de cuantizacion INT8: el paquete sirve como referencia reproducible para comparar INT8 DXNN frente a PyTorch FP32 en la misma tarea ASR.
- Integracion en control industrial o sala limpia: la huella de 1157,8 MB de memoria de dispositivo y el modo `fast` con ~24 MiB de DMA encajan en equipos de bajo margen termico con inferencia local sin salida a la nube.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, driver `dxm1-open 3.2.2`, con media de 2 medianas de 10 ejecuciones cada una y temperatura de dispositivo igual o inferior a 70 °C.

| Metrica | Valor | Referencia |
|---|---:|---|
| Clip de 11,065 s (LibriSpeech test-clean `6930-75918-0004`) | 2,601 s (RTF 0,2351) | no disponible |
| Tiempo del encoder | 1,510 s | no disponible |
| Memoria de dispositivo | 1157,8 MB (206 grafos) | no disponible |
| Tokens del clip de benchmark | igual que PyTorch FP32 | PyTorch FP32 |
| WER (500 clips de test-clean, 10.027 palabras) | 3,83 % | PyTorch FP32: 3,96 % |

No se reportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al tratarse de un modelo de reconocimiento del habla. El detalle del metodo y las comparaciones se remite a `BENCHMARKS.md`.

## Requisitos de hardware

- VRAM equivalente en NPU: 1157,8 MB de memoria de dispositivo, repartidos en 206 grafos DXNN.
- Acelerador obligatorio: NPU DEEPX DX-M1 (probado en formato M.2 con PCIe 3.0 x4 y firmware 2.7.6).
- No funciona en GPU convencionales (RTX 4090, A100, H100) mediante este paquete: el formato es DXNN con runtime `dxrt`.
- Requisitos de host: Linux con driver `dxm1-open`, compilador C++20, OpenMP y `ffmpeg` para convertir audio a PCM f32le mono a 16 kHz.
- Memoria bloqueada: el modo `WHISPER_MODE=fast` fija unos 24 MiB de memoria DMA, sujeto a `ulimit -l`.
- Despliegue: compilacion directa con `g++ -O3 -std=c++20 -march=native -fopenmp -Isrc/rt src/whisper_dx.cpp src/rt/dx_open_rt.cpp -o whisper_dx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser formatos compatibles con este empaquetado.
- Latencia y throughput: RTF 0,2351 en un clip de 11,065 s; encoder en 1,510 s. El throughput en clips largos no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/whisper-medium.en-DX-M1` (este) | no disponible (base de 769 M) | clips de hasta 30 s a 16 kHz mono | WER 3,83 % (500 clips); RTF 0,2351 en DX-M1 | Apache 2.0 | DXNN/INT8 para NPU DX-M1 |
| `openai/whisper-medium.en` | 769 M | clips de 30 s a 16 kHz | WER 3,96 % en el mismo conjunto segun la model card | Apache 2.0 | checkpoint original en PyTorch |
| `openai/whisper-small.en` | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | checkpoint original en PyTorch |
| Cuantizaciones GGUF de Whisper medium | no disponible | no disponible | no disponible | Apache 2.0 | no disponible en esta consulta |

La comparativa se limita al modelo base original y a la variante small; no se dispone de datos de otras cuantizaciones ni de alternativas INT8 para el mismo acelerador.

## Limitaciones y advertencias

- Idioma unico: solo ingles; no admite audio en castellano ni otros idiomas sin el modelo correspondiente.
- Salida sin marcas de tiempo: la transcripcion no incluye timestamps.
- Ventana de audio: 30 segundos a 16 kHz mono en el ejemplo de uso; el manejo de audio mas largo requiere troceado y posible perdida de contextualidad entre segmentos.
- Cuantizacion INT8: aunque el WER reportado es ligeramente mejor que el de FP32 (3,83 % frente a 3,96 %), la evaluacion se limita a 500 clips de LibriSpeech test-clean, por lo que no esta garantizado en dominios con ruido, acentos o vocabulario tecnico.
- Hardware especifico: la ejecucion depende de la NPU DX-M1, el driver `dxm1-open` y el runtime `dx-open-runtime`; no hay ruta documentada para GPU convencionales.
- Licencia: Apache 2.0 heredada de `openai/whisper-medium.en`, con aviso y fichero NOTICE; el uso comercial esta permitido bajo las condiciones de dicha licencia.
- Marca: proyecto comunitario independiente, sin afiliacion, patrocinio ni respaldo de DEEPX Co., Ltd.
- Adopcion incipiente: 0 descargas y 0 likes en el momento de la consulta; el soporte y la documentacion dependen del repositorio del autor.
- No se documentan sesgos del adaptador; cabe remitirse a los sesgos conocidos del modelo base de OpenAI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/whisper-medium.en-deepx/
- Suite abierta: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md (dentro del repositorio del modelo)
- Licencia: LICENSE y NOTICE (dentro del repositorio del modelo)
