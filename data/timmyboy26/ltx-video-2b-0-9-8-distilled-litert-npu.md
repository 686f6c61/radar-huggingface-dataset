# timmyboy26/LTX-Video-2B-0.9.8-distilled-LiteRT-NPU

## Resumen

LTX-Video 2B 0.9.8 distilled es un modelo de generacion de video texto-a-video desarrollado originalmente por Lightricks, aqui redistribuido por el usuario timmyboy26 en formato LiteRT/TFLite compilado de forma anticipada (AOT) para ejecutarse en las NPU de los SoC moviles Google Tensor y MediaTek Dimensity. El modelo base es Lightricks/LTX-Video, un transformer de difusion de aproximadamente 2.000 millones de parametros especializado en sintesis de video de corta duracion a resolucion 512x320, con un VAE causal propio y codificacion de texto mediante T5.

Esta variante no es un modelo nuevo: es un port orientado a inferencia en dispositivo (on-device) para Android. El transformer se divide en cuatro trozos (bloques 0-6, 7-13, 14-20 y 21-27 con la cabeza de salida) y se compila para NPU con pesos en fp16, mientras que la codificacion T5 y el muestreo se delegan a stable-diffusion.cpp y el decodificador VAE se ejecuta en la NPU (MediaTek) o en CPU por teselas (Tensor G6). Su relevancia radica en que demuestra generacion de video de 1 a 5 segundos directamente en un telefono o tableta, con latencias de entre 46 segundos y 8,4 minutos segun el chip.

El paquete incluye tres recortes de duracion (25, 97 y 121 fotogramas a 24 fps), builds por SoC, entradas de ejemplo reales y un manifiesto con hashes SHA-256. Esta pensado para integrarse en la aplicacion LLM Hub (Android) y no como checkpoint generico de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (LTX-Video) convertido a LiteRT/TFLite; VAE causal; codificador de texto T5 |
| Parametros totales | aproximadamente 2.000 millones (modelo base LTX-Video 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; clips de 25, 97 y 121 fotogramas) |
| Tipos de cuantizacion | fp16 (pesos y builds AOT) |
| Idiomas soportados | no disponible |
| Licencia | ltxv-open-weights (LTXV Open Weights License 0.X) |
| Formato de pesos | TFLite / LiteRT (source/ sin compilar y builds AOT por SoC); VAE en `.tflite` |
| Resolucion de video | 512x320 |
| Duracion de clip | 25 fotogramas (aprox. 1 s), 97 fotogramas (aprox. 4 s), 121 fotogramas (aprox. 5 s) a 24 fps |
| SoC soportados | MediaTek MT6989 (Dimensity 9300), MT6991 (Dimensity 9400), MT6993 (Dimensity 9500); Google Tensor G6 |
| Tamano del repositorio | 83,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-Video 2B 0.9.8 en su variante destilada, un transformer de difusion para generacion de video condicionada por texto. La destilacion reduce el numero de pasos de muestreo necesarios (la app usa 8 pasos). La codificacion de texto se realiza con T5 y la decodificacion a pixeles con un VAE causal propio de LTX (`ltxv_vae.tflite`).

La innovacion de este port es de ingenieria de despliegue, no de entrenamiento: el transformer se parte en cuatro chunks que se cargan de uno en uno (1-1,4 GB cada uno) para caber en memoria movil; las tablas de timestep y RoPE se calculan en el host; las normalizaciones RMSNorm y LayerNorm se reescriben para dividir cada fila por su maximo antes de elevar al cuadrado, evitando desbordamiento a float16 en la NPU. En Tensor G6 el compilador de Google no puede construir el decodificador, por lo que se usa un decodificador por teselas en CPU (`ltxv_vae_tile_cpu.tflite`, 320x192x25) sobre una rejilla 2x2 solapada, con una diferencia de hasta el 2,7% respecto a una decodificacion de fotograma completo. No se detallan en la informacion disponible los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de video texto-a-video a 512x320 con clips de 1, 4 y 5 segundos (25, 97 y 121 fotogramas a 24 fps).
- Generacion condicionada por imagen: soporta imagen inicial, imagen final y fotogramas clave intermedios mediante el codificador VAE (`ltxv_vae_enc.tflite`), que produce latentes de forma [1, 128, 10, 16] a partir de una imagen [1, 3, 320, 512].
- Inferencia en dispositivo en NPU (MediaTek Dimensity 9300/9400/9500 y Google Tensor G6) con builds AOT especificos por SoC.
- Ejecucion por ventanas para clips largos: el transformer procesa 2560 tokens en NPU y el decodificador de 25 fotogramas decodifica ventanas de 4 fotogramas latentes con solapamiento de 2.
- Integracion con stable-diffusion.cpp para la codificacion T5 y el bucle de muestreo.
- Empaquetado reproducible: `manifest.json` con SHA-256 de cada fichero e `inputs/` con entradas reales capturadas de una ejecucion de LTX.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento (no aplica a un modelo de video).

## Casos de uso

- Generacion de video en aplicaciones Android: integrar el paquete en una app movil (como LLM Hub) para crear clips de 1 a 5 segundos a partir de un prompt de texto sin conexion a servidores, usando las builds AOT por SoC.
- Prototipado de efectos visuales en movil: usar la condicion por imagen inicial y final para interpolar transiciones entre dos fotogramas en herramientas de edicion en telefono, con codificacion de imagen de 0,3 a 1,3 segundos.
- Demostraciones de IA generativa on-device: exhibir generacion de video en ferias o demos tecnicas sobre Galaxy Tab o Pixel sin depender de la nube, con tiempos totales de 46 s a 8,4 min documentados.
- Investigacion en despliegue de difusion en NPU: reutilizar los scripts de conversion (`android/tools/ltxv_litert`) y los chunks del transformer para estudiar particionado de modelos y precision fp16 en aceleradores moviles.
- Generacion de contenido para redes sociales en dispositivo: crear clips cortos en bucle (keyframe a fotograma 12 o 60) para publicacion inmediata desde el telefono.
- Evaluacion comparativa de hardware movil: usar las tablas de latencia por chip (MT6993, MT6991, MT6989, Tensor G6) como referencia para seleccionar dispositivos en pruebas de rendimiento de IA generativa.

## Benchmarks y rendimiento

Generacion completa en la app (T5, 8 pasos, decodificacion, MP4), 512x320, 25 fotogramas, mismo prompt y semilla 42, medido el 2026-11-30:

| Chip | Dispositivo | Carga | 8 pasos | Decodificacion | Total |
|---|---|---|---|---|---|
| Dimensity 9500 (MT6993) | Galaxy Tab S12 | 2,2 s | 32 s | NPU, 4,0 s | 46 s |
| Dimensity 9300 (MT6989) | Galaxy Tab S10 Plus | 2,2 s | 63 s | NPU, 5,0 s | 86 s |
| Dimensity 9400 (MT6991) | Galaxy Tab S11 | 7,3 s | 66 s | NPU, 5,5 s | 90 s |
| Tensor G6 | Pixel 11 | 5,8 s | 14 s | CPU por teselas, 53 s | 82 s |

Clips de 5 s (512x320, 121 fotogramas), transformer en NPU para 2560 tokens y decodificacion por ventanas:

| Chip | Dispositivo | Decodificacion | Total |
|---|---|---|---|
| Dimensity 9500 (MT6993) | Galaxy Tab S12 Plus | NPU por ventanas, 15 s | 2,9 min |
| Dimensity 9400 (MT6991) | Galaxy Tab S11 | NPU por ventanas, 24 s | 4,1 min |
| Dimensity 9300 (MT6989) | Galaxy Tab S10 Plus | NPU por ventanas, 26 s | 3,9 min |
| Tensor G6 | Pixel 11 | CPU por teselas sobre ventanas, 4,6 min | 8,4 min |

Entrada por imagen (imagen inicial + imagen final + keyframe, clip de 1 s): codificacion de imagen de 0,6-1,1 s en MediaTek y 0,3-0,9 s en Tensor G6; total de 68-99 s. En clips de 5 s con tres imagenes, la codificacion tarda 0,58-1,29 s por imagen y el total va de 2,9 a 8,4 min.

## Requisitos de hardware

- Inferencia exclusivamente en dispositivo movil; no se documenta despliegue en GPU de servidor.
- SoC soportados: MediaTek MT6989 (Dimensity 9300), MT6991 (Dimensity 9400), MT6993 (Dimensity 9500) y Google Tensor G6.
- Memoria: cada chunk del transformer se carga solo para su turno y ocupa 1-1,4 GB; el repositorio completo pesa 83,1 GB, por lo que conviene descargar solo la carpeta del SoC objetivo.
- No cabe en GPU de consumo tipo RTX 4090 en este formato: los artefactos son TFLite/LiteRT para NPU movil, no safetensors ni GGUF.
- Opciones de despliegue: LiteRT en Android con builds AOT por SoC; stable-diffusion.cpp para T5 y muestreo; decodificador VAE en NPU (MediaTek) o en CPU por teselas (Tensor G6).
- Latencia y throughput: de 46 s (Tab S12, 1 s de video) a 8,4 min (Pixel 11, 5 s de video); el decodificador VAE en CPU de Tensor G6 es el principal cuello de botella (53 s para 25 fotogramas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Destino | Licencia | Estado |
|---|---|---|---|---|---|
| LTX-Video-2B-0.9.8-distilled-LiteRT-NPU (esta ficha) | aprox. 2B | clips de 25/97/121 fotogramas, 512x320 | NPU Android (Tensor, Dimensity) | ltxv-open-weights | publico en HF |
| Lightricks/LTX-Video (base) | aprox. 2B | clips de video, resolucion variable | GPU de servidor | ltxv-open-weights | publico en HF |
| stable-diffusion.cpp (runtime) | no aplica | no aplica | CPU/GPU generico | no disponible | usado aqui para T5 y muestreo |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos frente a otros modelos de video on-device, por lo que la comparacion cuantitativa de calidad queda como no disponible.

## Limitaciones y advertencias

- Resolucion fija de 512x320 y duracion maxima de 121 fotogramas (aprox. 5 s); no se documenta soporte de mayor resolucion ni clips mas largos.
- Solo funciona en los SoC listados; en Tensor G6 el decodificador VAE cae a CPU por teselas con hasta un 2,7% de diferencia respecto a la decodificacion completa, y los clips de 5 s tardan 8,4 min.
- Los builds AOT estan atados a cada SoC; no son portables a otros aceleradores ni a GPU de escritorio.
- Pesos en fp16 con reescritura de normalizaciones para evitar NaN en MediaTek; cualquier modificacion del grafo puede reintroducir desbordamientos.
- Licencia ltxv-open-weights: es necesario revisar el texto de la licencia de Lightricks para uso comercial; la model card remite a `LTX-Video-Open-Weights-License-0.X.txt`.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion de video; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no disponibles: la cobertura multilingue del prompt depende del codificador T5 del modelo base y no se detalla.
- El repositorio ocupa 83,1 GB; la descarga completa puede ser inviable en muchos entornos, conviene seleccionar solo la carpeta del SoC.
- No se documentan datos de entrenamiento, composicion del dataset ni procesos de alineacion del modelo base en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-LiteRT-NPU
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia LTXV Open Weights: https://huggingface.co/Lightricks/LTX-Video/blob/main/LTX-Video-Open-Weights-License-0.X.txt
- Repositorio LLM Hub (app Android y scripts de conversion): https://github.com/timmyy123/LLM-Hub
