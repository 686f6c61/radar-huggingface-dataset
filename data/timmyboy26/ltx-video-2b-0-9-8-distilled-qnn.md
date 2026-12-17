# timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN

## Resumen

LTX-Video-2B-0.9.8-distilled-QNN es una compilación del modelo de generación de vídeo LTX-Video 2B (versión 0.9.8 distilled) de Lightricks, empaquetada como context binaries QNN para ejecutarse en la NPU Hexagon de los SoC Qualcomm Snapdragon. El autor, timmyboy26, distribuye los grafos compilados por familia de chip (v69 a v85), de modo que el modelo corre íntegramente en el dispositivo, sin depender de la nube.

El modelo resuelve la generación de vídeo texto-a-vídeo e imagen-a-vídeo en teléfonos y tabletas Android de gama alta: un clip de 25 fotogramas a 768x512 tarda unos 25,9 s en un Snapdragon 8 Elite, con 8 pasos de denoising en NPU y el codificador de texto T5-XXL en CPU. Es relevante porque demuestra inferencia de difusión de vídeo de 2B parámetros completamente local en hardware móvil, con cuantización INT8/INT16 en las variantes sin FP16.

El repositorio ocupa 56,7 GB e incluye los pesos del transformer en cuatro context binaries por carpeta de chip, más el decodificador VAE 0.9.5. Los grafos tienen formas fijas, por lo que cada build produce una resolución y un número de fotogramas determinados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de vídeo (LTX-Video 2B 0.9.8 distilled), 28 bloques, compilado a grafos QNN para NPU Hexagon |
| Parametros totales | 2B (modelo base LTX-Video 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | FP16 en NPU con HTP FP16 y 8 MB de VTCM; variante `v73-int/` con pesos INT8 y activaciones INT16 para HTP sin FP16 y 4 MB de VTCM |
| Idiomas soportados | no disponible (el prompt se codifica con T5-XXL) |
| Licencia | ltx-video-open-weights-license-0.x |
| Formato de pesos | context binaries QNN (`.bin`); `ltxv_qnn_stub.safetensors` solo contiene tensores de forma; VAE en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es LTX-Video 2B en su variante 0.9.8 distilled, un transformer de difusión para vídeo que genera clips a partir de texto o de una imagen de entrada. La compilación QNN divide los 28 bloques del transformer en cuatro context binaries (`ltxv_chunk0.bin` a `ltxv_chunk3.bin`): el chunk 0 incluye las proyecciones de patchify, caption y timestep, y el chunk 3 incluye la cabeza de salida. El decodificador VAE es el de la versión 0.9.5, condicionado por timestep, con timestep de decodificación 0,05.

Los grafos tienen formas fijas, lo que impone la resolución y el número de fotogramas de cada build. En los chips con poca memoria de direccionamiento (8 Gen 1 y 8 Gen 2) no cabe 768x512; además, en el 8 Gen 1 los cuatro chunks no caben simultáneamente y el runner mantiene dos cargados y transmite los otros dos en cada paso. La variante `v73-int/` compila todos los operadores en entero (INT8 en pesos, INT16 en activaciones) para HTP v73 sin FP16 y 4 MB de VTCM; su salida del transformer presenta un 1,08 % de error frente a FP32 por chunk, comparable al 1,11 % del build FP16. No se han publicado detalles sobre el dataset de entrenamiento ni sobre el proceso de destilación en la información disponible.

## Capacidades

- Generación de vídeo texto-a-vídeo (text-to-video) con clips de 25 fotogramas a 512x320 o 768x512 según el chip.
- Generación de vídeo imagen-a-vídeo (image-to-video); la codificación de la imagen se hace en la NPU en menos de medio segundo y el codificador VAE de imagen corre en CPU.
- Clips largos de 5 s (121 fotogramas a 512x320) mediante decodificación por ventanas con el decodificador de 25 fotogramas, disponible en los builds v79, v75 y v73.
- Ejecución completamente en el dispositivo (on-device) en Android, sin conexión a servicios en la nube.
- Codificación de texto con T5-XXL en CPU (no en NPU), usando el GGUF `t5xxl_fp16-q4_0.gguf` de calcuis/ltxv-gguf.
- Integración con stable-diffusion.cpp mediante el fichero stub de safetensors para la detección del modelo.
- Consumo desde la aplicación LLM Hub, que descarga estos ficheros para su generador de vídeo local.

## Casos de uso

- Generación de vídeo local en teléfonos de gama alta: un Snapdragon 8 Elite produce un clip de 25 fotogramas a 768x512 en 25,9 s, lo que permite crear contenido sin subir prompts ni imágenes a servidores externos.
- Aplicaciones de privacidad sensible: al ejecutarse íntegramente en la NPU, el modelo es adecuado para generar vídeo a partir de imágenes personales o material corporativo que no debe salir del dispositivo.
- Creación de contenido para redes sociales en movilidad: clips cortos de 5 s a 512x320 (121 fotogramas) generados en 72-83 s en un Galaxy S25 Ultra, útiles para borradores o previsualizaciones.
- Prototipado de pipelines de vídeo generativo en Android: el repositorio sirve como referencia para compilar y desplegar modelos de difusión de vídeo sobre QNN y el runtime QAIRT.
- Integración en asistentes o apps de edición: el modelo puede invocarse desde LLM Hub o desde stable-diffusion.cpp para añadir generación de vídeo a herramientas existentes.
- Evaluación de rendimiento en NPU Hexagon: los distintos builds por familia de chip (v69, v73, v75, v79, v81, v85) permiten medir latencia y throughput en dispositivos reales y comparar FP16 frente a INT8/INT16.
- Generación de vídeo a partir de una imagen fija (image-to-video) en tableta o móvil, con la codificación de la imagen en NPU en menos de 0,5 s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de velocidad de inferencia:

| Dispositivo | Chip | Salida | Total | Text encoder (CPU) | 8 pasos denoising (NPU) | Decode VAE (NPU) |
|---|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | 8 Elite Extreme Gen 6 | 768x512x25 | 27,8 s | – | – | – |
| Galaxy Z Fold8 Ultra | 8 Elite Gen 5 | 768x512x25 | 26 s | – | – | – |
| Snapdragon 8 Elite | 8 Elite | 768x512x25 | 25,9 s | 6,1 s | 15,2 s | 4,4 s |
| Snapdragon 8 Elite | 8 Elite | 512x320x25 | 12,2 s | – | – | – |
| Snapdragon 8 Gen 3 | 8 Gen 3 | 768x512x25 | 39,8 s | 10,3 s | 22,7 s | 6,7 s |
| Galaxy Tab S9+ | 8 Gen 2 | 512x320x25 | 36 s | 22,9 s | 9,2 s | 4,1 s |
| Galaxy Tab S8 Ultra | 8 Gen 1 | 512x320x25 | 51,5 s | 24,6 s | 21,6 s | 4,8 s |
| motorola razr plus 2024 (`v73-int`) | 8s Gen 3 | 512x320x25 | 41 s | – | – | 12,5 s |

Clips de 5 s (512x320, 121 fotogramas), medidos en LLM Hub sobre dispositivos BrowserStack: Galaxy S25 Ultra (8 Elite) 72 s (text encoder 12 s, 8 pasos 45 s con recarga de chunks, decode por ventanas en NPU 11 s); Galaxy S25 (8 Elite) 83 s; Galaxy S24 Ultra (8 Gen 3) 2,5 min; Galaxy Tab S9+ (8 Gen 2) 3,0 min. Re-medición del 30-11-2026 con el runtime QAIRT 2.52: Galaxy S25 Ultra 768x512x25 en 46 s y Galaxy S24 Ultra 768x512x25 en 72 s, ambos con el decodificador en NPU.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de SoC Qualcomm Snapdragon con HTP v69, v73, v75, v79, v81 o v85.
- Chips soportados y salida máxima: 8 Gen 1 y 8+ Gen 1 (v69, 512x320x25), 8 Gen 2 (v73, 512x320x25), 8s Gen 4 / 8s Gen 3 / 7+ Gen 3 / 7 Gen 4 (v73-int, 512x320x25), 8 Gen 3 (v75, 768x512x25), 8 Elite (v79, 768x512x25), 8 Elite Gen 5 (v81, 768x512x25), 8 Elite Gen 6 y 8 Elite Extreme Gen 6 (v85, 768x512x25).
- Memoria: los builds FP16 requieren HTP con FP16 y 8 MB de VTCM; `v73-int/` requiere 4 MB de VTCM. Los chips 7 Gen 1 y 6 Gen 1 (2 MB de VTCM) no tienen build.
- RAM del dispositivo: en un motorola razr plus 2024 con 12 GB, Android mató la app al mantener simultáneamente los chunks del transformer y el codificador de texto; el runner libera los chunks antes del text encoder y los recarga para el muestreo.
- Repo de 56,7 GB, por lo que el almacenamiento del dispositivo debe contemplar el tamaño de la carpeta del chip correspondiente, no el total.
- Despliegue: context binaries QNN ejecutados con el runtime QAIRT (mediciones con la versión 2.52), integrados en la app LLM Hub; también se usa el stub de safetensors para detección en stable-diffusion.cpp.
- Dependencias adicionales: `t5xxl_fp16-q4_0.gguf` y `ltxv_0.9.5_vae_fp16.safetensors` de calcuis/ltxv-gguf para el text encoder en CPU y el VAE encoder de imagen-a-vídeo.
- Latencia y throughput: ver tabla de la sección de benchmarks (de 12,2 s a 51,5 s para 25 fotogramas; de 72 s a 3,0 min para 121 fotogramas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-Video-2B-0.9.8-distilled-QNN | 2B | 512x320 o 768x512, 25 o 121 fotogramas | 25,9 s (768x512x25) en 8 Elite | ltx-video-open-weights-license-0.x | Hugging Face, 56,7 GB |
| Lightricks/LTX-Video (base) | 2B (varias versiones) | no disponible en la información | no disponible | ltx-video-open-weights-license-0.x | Hugging Face |
| calcuis/ltxv-gguf | derivado de LTX-Video | no disponible | no disponible | no disponible | Hugging Face (GGUF para CPU) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Los grafos QNN tienen formas fijas: cada build produce exclusivamente la resolución y el número de fotogramas indicados en la tabla de carpetas; no hay generación a resoluciones arbitrarias.
- Los chips 8 Gen 1 y 8 Gen 2 no tienen espacio de direcciones suficiente para 768x512; en el 8 Gen 1 los cuatro chunks del transformer no caben a la vez y se transmiten dos en cada paso, con la penalización de latencia correspondiente.
- Los chips 7 Gen 1 y 6 Gen 1 (2 MB de VTCM) no tienen build; la variante `v73-int/` se ha ejecutado de extremo a extremo en un v73 (Snapdragon 8 Gen 2) pero no en los cuatro chips para los que está pensada.
- En el runtime QAIRT 2.52, el decodificador v81 falla en la NPU en 8 Elite Gen 5 (Galaxy S26 Ultra, Z Fold8 Ultra) y la app decodifica en CPU, con unos 12 minutos por clip; el transformer sí sigue ejecutándose en NPU.
- El codificador de texto T5-XXL corre en CPU, no en NPU, y consume entre 6,1 s y 24,6 s según el chip; en clips largos el runner debe liberar y recargar los chunks del transformer, lo que añade varios segundos.
- En dispositivos con 12 GB de RAM, Android puede matar la app si se mantienen en memoria a la vez el transformer y el codificador de texto.
- La licencia ltx-video-open-weights-license-0.x es de tipo "other" con términos propios; deben revisarse antes de cualquier uso comercial.
- No se han publicado datos sobre sesgos, tasas de alucinación ni calidad subjetiva de los vídeos generados en la información disponible.
- El modelo base es de difusión de vídeo, no de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/blob/main/LICENSE.txt
- Aplicación LLM Hub: https://github.com/timmyy123/LLM-Hub
- Dependencias (T5-XXL y VAE en GGUF/safetensors): https://huggingface.co/calcuis/ltxv-gguf
- Muestras de vídeo: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/resolve/main/media/8elite_city_768x512.mp4 y https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-QNN/resolve/main/media/8elite_puppy_512x320.mp4
