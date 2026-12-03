# timmyboy26/LTX-Video-2B-0.9.8-distilled-LiteRT-NPU

## Resumen

LTX-Video 2B 0.9.8 distilled es un modelo de generación de vídeo texto-a-vídeo desarrollado originalmente por Lightricks, del que aquí se presenta una conversión comunitaria a LiteRT (formato TFLite) y compilación ahead-of-time (AOT) para unidades de procesamiento neuronal (NPU) de móviles Android. El modelo base es un transformer de difusión de 2.000 millones de parámetros, destilado para reducir el número de pasos de muestreo necesarios, y esta conversión lo hace ejecutable en hardware móvil de Google Tensor y MediaTek Dimensity.

La relevancia de esta ficha reside en que permite generar clips de vídeo de hasta 5 segundos (512x320, 121 fotogramas a 24 fps) íntegramente en un dispositivo Android, sin depender de la nube. La conversión divide el transformer en cuatro bloques, reescribe las normalizaciones para evitar desbordamientos en float16 y sustituye el decodificador VAE por una versión por teselas cuando el compilador de Tensor no puede construir el grafo completo.

El repositorio ocupa 83,1 GB e incluye pesos fp16 sin compilar, compilaciones AOT por SoC, entradas reales capturadas y un manifiesto con hashes SHA-256. Está pensado para integrarse en la aplicación LLM Hub y se distribuye bajo la licencia LTXV Open Weights.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (modelo base LTX-Video), convertido a LiteRT/TFLite y compilado AOT para NPU |
| Parámetros totales | 2.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generación de vídeo; ventana de 25 a 121 fotogramas) |
| Tipos de cuantización | fp16 (pesos); normalizaciones reescritas para rango float16 |
| Idiomas soportados | no disponible |
| Licencia | ltxv-open-weights (LTXV Open Weights License 0.X) |
| Formato de pesos | LiteRT/TFLite (fp16, compilados AOT por SoC); modelo base en safetensors |
| Resolución y duración | 512x320; 25, 97 o 121 fotogramas (aprox. 1 s, 4 s y 5 s a 24 fps) |
| SoCs soportados | MediaTek MT6989 (Dimensity 9300), MT6991 (Dimensity 9400), MT6993 (Dimensity 9500); Google Tensor G6 |
| Tamaño del repositorio | 83,1 GB |
| Librería | litert |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión de 2.000 millones de parámetros para texto-a-vídeo, en su variante 0.9.8 destilada, lo que reduce los pasos de muestreo necesarios (la app usa 8 pasos). La conversión a LiteRT mantiene los pesos en fp16 y divide el transformer en cuatro trozos (bloques 0-6 con las proyecciones de entrada, 7-13, 14-20 y 21-27 con la cabeza de salida). Las tablas de timestep y RoPE se calculan en el host, mientras que la codificación de texto T5 y el muestreo se ejecutan en stable-diffusion.cpp.

La innovación técnica principal es la adaptación numérica para NPU: RMSNorm y LayerNorm se reescriben dividiendo cada fila por su máximo antes de elevar al cuadrado, de modo que los valores permanecen dentro del rango de float16 en la NPU (una normalización estándar desbordaba a NaN en MediaTek). El decodificador VAE se ejecuta en NPU como `ltxv_vae.tflite`, salvo en Tensor G6, donde el compilador de Google no puede construirlo y se usa `ltxv_vae_tile_cpu.tflite` (320x192x25) sobre una rejilla 2x2 de teselas solapadas, con una desviación del 2,7 % respecto a una decodificación de fotograma completo. No se detallan en la información disponible los datos de entrenamiento ni el uso de RLHF/DPO del modelo base.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 512x320 píxeles.
- Generación de clips de 25 fotogramas (aprox. 1 s), 97 fotogramas (aprox. 4 s) y 121 fotogramas (aprox. 5 s) a 24 fps.
- Entrada de imágenes de inicio, fin y fotograma clave (keyframe) mediante el codificador VAE `ltxv_vae_enc.tflite`, que acepta imágenes [1, 3, 320, 512] en [-1, 1] y produce latentes [1, 128, 10, 16].
- Ejecución en NPU de móvil (MediaTek Dimensity y Google Tensor G6) con compilaciones AOT específicas por SoC.
- Muestreo destilado en 8 pasos.
- Codificación de texto T5 y muestreo gestionados por stable-diffusion.cpp.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento; el modelo es específicamente de generación de vídeo.

## Casos de uso

- Generación de vídeo en el dispositivo sin conexión: la app LLM Hub usa estas compilaciones para crear clips de 1 a 5 segundos en el propio móvil, lo que permite funcionar sin red y sin enviar prompts a servidores externos.
- Creación rápida de prototipos de vídeo: un desarrollador puede generar clips de 512x320 de aproximadamente 1 segundo en 46 s (Dimensity 9500) para validar ideas de guion o storyboard antes de producir en calidad superior.
- Animación de imágenes fijas: con el codificador VAE de imagen se pueden usar imágenes de inicio y fin para generar transiciones o animaciones a partir de una foto, útil en apps de edición móvil.
- Aplicaciones de demostración y educación: sirve para mostrar generación de vídeo generativa en ferias, aulas o demos técnicas con hardware Android de gama alta, sin infraestructura de servidores.
- Integración en apps de redes sociales o mensajería: la generación local de clips cortos permite crear contenido efímero sin coste de GPU en la nube, con latencias de 46 a 90 s para 1 segundo de vídeo.
- Investigación en eficiencia de modelos: el repositorio incluye pesos sin compilar, entradas reales y manifiestos con SHA-256, lo que facilita reproducir y comparar el rendimiento de conversiones LiteRT en distintos SoC.
- Evaluación de NPU móviles: los benchmarks por chip (Dimensity 9500, 9400, 9300 y Tensor G6) permiten usar el modelo como carga de trabajo de referencia para medir el rendimiento de NPU en dispositivos Android.

## Benchmarks y rendimiento

Generación completa en la app (T5, 8 pasos, decodificación, MP4), 512x320, 25 fotogramas, mismo prompt y semilla 42, medido en BrowserStack y Samsung Remote Test Lab el 2026-11-30:

| Chip | Dispositivo | Carga | 8 pasos | Decodificación | Total |
|---|---|---|---|---|---|
| Dimensity 9500 (MT6993) | Galaxy Tab S12 | 2,2 s | 32 s | NPU, 4,0 s | 46 s |
| Dimensity 9300 (MT6989) | Galaxy Tab S10 Plus | 2,2 s | 63 s | NPU, 5,0 s | 86 s |
| Dimensity 9400 (MT6991) | Galaxy Tab S11 | 7,3 s | 66 s | NPU, 5,5 s | 90 s |
| Tensor G6 | Pixel 11 | 5,8 s | 14 s | CPU por teselas, 53 s | 82 s |

Clips de 5 s (512x320, 121 fotogramas), transformer en NPU para 2560 tokens y decodificación por ventanas:

| Chip | Dispositivo | Decodificación | Total |
|---|---|---|---|
| Dimensity 9500 (MT6993) | Galaxy Tab S12 Plus | ventanas NPU, 15 s | 2,9 min |
| Dimensity 9400 (MT6991) | Galaxy Tab S11 | ventanas NPU, 24 s | 4,1 min |
| Dimensity 9300 (MT6989) | Galaxy Tab S10 Plus | ventanas NPU, 26 s | 3,9 min |
| Tensor G6 | Pixel 11 | teselas CPU sobre ventanas, 4,6 min | 8,4 min |

Entrada de imagen (inicio + fin + keyframe en el fotograma 12, clip de 1 s):

| Dispositivo | SoC | Codificación de imagen (cada una) | Total |
|---|---|---|---|
| Galaxy Tab S10+ | Dimensity 9300 | 0,6-1,1 s | 86 s |
| Galaxy Tab S11 | Dimensity 9400 | 0,6-1,1 s | 70-99 s |
| Galaxy Tab S12+ | Dimensity 9500 | 0,6-1,1 s | 70-99 s |
| Pixel 11 | Tensor G6 | 0,3-0,9 s | 68 s |

Clips de 5 s con imágenes de inicio y fin y keyframe en el fotograma 60 (2026-12-01):

| Dispositivo | SoC | Codificación de imagen (cada una) | Total |
|---|---|---|---|
| Galaxy Tab S12+ | Dimensity 9500 | 0,58-0,90 s | 2,9 min |
| Galaxy Tab S10+ | Dimensity 9300 | 0,74-1,24 s | 4,1 min |
| Galaxy Tab S11 | Dimensity 9400 | 0,75-1,29 s | 4,3 min |
| Pixel 11 | Tensor G6 | 0,30-0,98 s | 8,4 min |

No se han publicado resultados de benchmarks de calidad de vídeo (FVD, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de móvil MediaTek MT6989 (Dimensity 9300), MT6991 (Dimensity 9400) y MT6993 (Dimensity 9500), y Google Tensor G6 (Pixel 11). No es un modelo para GPU de escritorio en este formato.
- Memoria: cada bloque del transformer se carga solo para su turno, con 1 a 1,4 GB por bloque; el repositorio completo ocupa 83,1 GB, pero la inferencia no requiere cargarlo entero a la vez.
- Almacenamiento: hay que prever espacio para los archivos TFLite por SoC y las entradas de prueba.
- Despliegue: LiteRT en Android, con compilaciones AOT por SoC; el codificador T5 y el muestreo se ejecutan en stable-diffusion.cpp.
- Codificador VAE de imagen: unos 466 MB, FP16, compilado AOT para NPU.
- No cabe en GPU de consumo convencional en este formato; para el modelo base en safetensors se necesitaría una GPU con suficiente VRAM (no especificada en la información disponible).
- Latencia medida: de 46 s (Dimensity 9500) a 90 s (Dimensity 9400) para un clip de 1 s; de 2,9 a 8,4 min para 5 s.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) no son aplicables a este formato LiteRT; no se documentan en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución/duración | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-Video 2B 0.9.8 distilled (esta conversión) | 2.000 M | 512x320, 25-121 fotogramas | no disponible | ltxv-open-weights | LiteRT/NPU Android |
| LTX-Video base (Lightricks) | 2.000 M | no disponible en la información | no disponible | ltxv-open-weights | safetensors en Hugging Face |
| Otros modelos texto-a-vídeo de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos de texto-a-vídeo; la comparativa se limita al modelo base y a esta conversión.

## Limitaciones y advertencias

- Resolución limitada a 512x320 píxeles y duración máxima de 5 segundos (121 fotogramas); no apto para producción de vídeo en alta definición.
- Solo funciona en los SoC indicados (MediaTek Dimensity 9300/9400/9500 y Google Tensor G6); no hay compilaciones para otros chips.
- En Tensor G6 el decodificador VAE no se puede compilar para NPU y se ejecuta en CPU por teselas, lo que multiplica los tiempos (hasta 8,4 min para 5 s).
- La carpeta de 97 fotogramas solo está compilada para MT6991 y la app no la usa.
- Riesgo de artefactos visuales y alucinaciones propias de los modelos de difusión; no se documentan evaluaciones de calidad.
- Sesgos de género, culturales o de representación heredados del dataset de entrenamiento del modelo base, no detallados en la información disponible.
- Idiomas soportados no disponibles; el prompt de texto depende del codificador T5.
- Licencia LTXV Open Weights: es necesario revisar sus términos para uso comercial; no es una licencia de código abierto estándar.
- El repositorio comunitario no está firmado ni verificado por el autor original; conviene comprobar los hashes SHA-256 del manifiesto antes de usar los pesos.
- La conversión depende de stable-diffusion.cpp y de scripts del repositorio LLM Hub, lo que añade dependencias externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timmyboy26/LTX-Video-2B-0.9.8-distilled-LiteRT-NPU
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia LTXV Open Weights: https://huggingface.co/Lightricks/LTX-Video/blob/main/LTX-Video-Open-Weights-License-0.X.txt
