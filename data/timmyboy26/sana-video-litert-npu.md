# timmyboy26/SANA-Video-LiteRT-NPU

## Resumen

SANA-Video LiteRT NPU es una conversión del modelo de generación de vídeo SANA-Video de NVIDIA (variante 2B, 720p) a LiteRT/TFLite y compilada *ahead-of-time* para las NPU de teléfonos Android. El autor del repositorio, timmyboy26, la publica como artefacto listo para usar dentro de la aplicación LLM Hub (Android), de modo que el modelo pueda ejecutarse en el dispositivo sin depender de la nube. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación de los pesos originales de NVIDIA en formatos `tflite`/LiteRT, con el transformer dividido en cuatro bloques y el VAE decodificador también compilado para NPU.

El modelo base es SANA-Video 2B de NVIDIA (720p, arquitectura de difusión con atención lineal), con el codificador de texto Gemma-2 2B ejecutado en GGUF Q8_0 mediante llama.cpp. La conversión mantiene los pesos en fp16 y aplica trucos numéricos (normalización por fila antes del cuadrado, división de claves por el número de tokens en las atenciones lineales) para que las activaciones no desborden el rango de float16 en la NPU. El resultado son clips de 832x480 píxeles, de 17 fotogramas (~1 s a 16 fps) o 81 fotogramas (~5 s), generados con DPM-Solver++ 2M, 20 pasos y classifier-free guidance 6.

Es relevante porque demuestra que la generación de vídeo con difusión cabe en hardware móvil de gama alta (Dimensity 9300/9400/9500, Tensor G5/G6) con latencias de entre 2,7 y 43 minutos según chip y duración del clip. La licencia del modelo base es Apache 2.0, aunque los decodificadores VAE proceden de LTX-2 de Lightricks y quedan sujetos a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (SANA-Video 2B) con atención lineal, convertido a LiteRT/TFLite y compilado AOT para NPU |
| Parametros totales | 2.614.341.888 (2,61 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | Pesos fp16 en el transformer y el VAE; codificador de texto Gemma-2 2B en GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base NVIDIA); decodificadores VAE de LTX-2 sujetos a licencia de Lightricks |
| Formato de pesos | TFLite/LiteRT (`.tflite`), GGUF (Q8_0) para el text encoder; `manifest.json` con SHA-256 por fichero |
| Tamano del repositorio | 134,2 GB |
| Resolucion de video | 832x480 |
| Duracion de clip | 17 fotogramas (~1 s a 16 fps) u 81 fotogramas (~5 s a 16 fps) |
| Muestreo | DPM-Solver++ 2M, flow shift 8, 20 pasos, CFG 6 |
| SoCs soportados | MediaTek MT6989, MT6991, MT6993; Google Tensor G5, G6 |
| Pipeline | text-to-video |

## Arquitectura y entrenamiento

El modelo subyacente es SANA-Video 2B de NVIDIA, un transformer de difusión para generación de vídeo texto-a-vídeo que emplea atención lineal en lugar de atención cuadrática completa, lo que reduce el coste computacional y de memoria. La conversión a LiteRT mantiene la estructura del transformer pero la divide en cuatro bloques independientes que se ejecutan secuencialmente en la NPU. El host (CPU del teléfono) calcula el sinusoide de timestep, las tablas RoPE y la máscara de caption, y ejecuta el codificador de texto Gemma-2 2B en GGUF Q8_0 mediante llama.cpp. El VAE decodificador, derivado de LTX-2 de Lightricks, se compila también para NPU en los SoCs que lo soportan.

No se especifican en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO), ya que esta ficha describe la conversión, no el entrenamiento. La innovación técnica destacable es la adaptación numérica para fp16 en NPU: RMSNorm y LayerNorm dividen cada fila por su máximo antes de elevar al cuadrado, y las atenciones lineales dividen las claves por el número de tokens antes de sumar, evitando desbordamientos. Además, se ofrecen compilaciones AOT por SoC y un decodificador por ventanas solapadas de 17 fotogramas para el Dimensity 9300, que no puede decodificar 81 fotogramas en una sola pasada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resolución 832x480, con clips de 17 u 81 fotogramas.
- Generación de clips cortos (~1 s) y medios (~5 s) a 16 fps.
- Codificación de texto con Gemma-2 2B (Q8_0 GGUF) para prompts en lenguaje natural.
- Ejecución en NPU de telefonía Android mediante LiteRT/TFLite con compilación AOT por SoC.
- Decodificación VAE en NPU (MediaTek) o en CPU por tiles (Tensor G5/G6).
- Integración en la aplicación LLM Hub para Android como generador de vídeo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Generación de vídeo en el dispositivo sin conexión: la app LLM Hub usa estos builds para crear clips de 1 o 5 s a partir de un prompt de texto directamente en la NPU del teléfono, sin enviar datos a la nube, lo que resulta adecuado para privacidad y para entornos sin conectividad.
- Prototipado rápido de vídeo en móvil: un desarrollador puede probar ideas de prompts y semillas en un Pixel 11 o Galaxy Tab S12 Plus y obtener un clip en 2,7-3,6 minutos (1 s) o 10-21 minutos (5 s), suficiente para iterar sin GPU dedicada.
- Demostraciones y ferias tecnológicas: al ejecutarse en hardware de consumo (tablets y móviles de gama alta), permite mostrar generación de vídeo en vivo en un stand sin infraestructura de servidores.
- Investigación sobre eficiencia en el borde: sirve como referencia para estudiar cómo se comportan transformers de difusión con atención lineal bajo fp16 en NPU, y para comparar latencias entre Dimensity y Tensor.
- Educación y divulgación: permite explicar el pipeline completo (text encoder, transformer de difusión, VAE) en un dispositivo asequible, con ficheros `manifest.json` que verifican la integridad de cada artefacto.
- Integración en apps Android de creación de contenido: un desarrollador puede empaquetar los `.tflite` por SoC y ofrecer generación de clips cortos como función nativa, aceptando la latencia de minutos como compromiso por la ejecución local.
- Benchmarking de NPUs móviles: los datos publicados (3,6 min en MT6993 vs. 43 min en MT6991 para 5 s) permiten comparar el rendimiento de distintas generaciones de SoC en una carga real de difusión.

## Benchmarks y rendimiento

Datos medidos en la app LLM Hub sobre dispositivos de Firebase Test Lab y BrowserStack el 30-11-2026, con el mismo prompt y semilla 42, incluyendo codificación del prompt, 20 pasos, decodificación y MP4:

| Chip | Dispositivo | Clip 1 s (17 fotogramas) | Clip 5 s (81 fotogramas) | Decodificación 5 s |
|---|---|---|---|---|
| Dimensity 9500 (MT6993) | Galaxy Tab S12 Plus | 3,6 min | 10-11 min | NPU, 21 s |
| Dimensity 9400 (MT6991) | Galaxy Tab S11 | 7,9 min | 43 min | NPU, 30 s |
| Dimensity 9300 (MT6989) | Galaxy Tab S10 Plus | 8,3 min | 42 min | NPU en ventanas de 17 fotogramas, 57 s |
| Tensor G6 | Pixel 11 | 2,7 min | 14-21 min | Tiles en CPU, 9-16 min |
| Tensor G5 (Android 17) | Pixel 10 | 4,1 min | 23,6 min | Tiles en CPU |

No se han publicado resultados de benchmarks de calidad visual (FVD, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- SoCs soportados: MediaTek MT6989 (Dimensity 9300), MT6991 (Dimensity 9400), MT6993 (Dimensity 9500); Google Tensor G5 y G6.
- El Tensor G5 requiere Android 17: la librería NPU del sistema en Android 16 no puede abrir estos builds.
- Snapdragon no está soportado: su NPU ejecuta estos grafos con precisión insuficiente y el vídeo sale como ruido.
- VRAM/RAM: no disponible de forma explícita; el repositorio ocupa 134,2 GB, por lo que el despliegue requiere descargar únicamente la carpeta del SoC y la forma de clip deseadas.
- Despliegue: LiteRT/TFLite con compilación AOT por SoC; el codificador de texto usa llama.cpp con GGUF Q8_0; el VAE se ejecuta en NPU (MediaTek) o en CPU por tiles (Tensor).
- Latencia: entre 2,7 y 8,3 minutos para clips de 1 s y entre 10 y 43 minutos para clips de 5 s, según chip (ver tabla de benchmarks).
- No se documentan opciones de despliegue en servidor (vLLM, TGI, Ollama) para estos artefactos, que están orientados a Android.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video LiteRT NPU (esta ficha) | 2,61 mil M | 832x480 | 17 u 81 fotogramas | Apache 2.0 (VAE LTX-2 aparte) | Hugging Face, app LLM Hub |
| SANA-Video 2B original (NVIDIA) | ~2 mil M | 720p | no disponible | Apache 2.0 | Hugging Face (Efficient-Large-Model) |
| SANA-Video 2.0 5B 720p 4step | ~5 mil M | 720p | no disponible | Apache 2.0 | Hugging Face (Efficient-Large-Model) |

No se dispone de datos de benchmarks comparativos de calidad entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en los SoCs listados; Snapdragon queda explícitamente excluido por pérdida de precisión en la NPU.
- El Tensor G5 exige Android 17; en Android 16 los builds no se pueden abrir.
- La latencia es alta para uso interactivo: de 2,7 a 43 minutos por clip según chip y duración.
- El Dimensity 9300 no puede decodificar 81 fotogramas en una pasada y recurre a ventanas solapadas de 17 fotogramas, lo que puede introducir artefactos en las uniones.
- Los decodificadores VAE proceden de LTX-2 de Lightricks y están sujetos a su licencia, distinta de la Apache 2.0 del modelo base; conviene revisarla antes de uso comercial.
- No se documentan sesgos, tasas de alucinación visual ni evaluación de calidad del vídeo generado.
- No hay información sobre idiomas soportados por el codificador de texto más allá de lo que Gemma-2 2B ofrezca por sí mismo.
- El repositorio es muy grande (134,2 GB); el despliegue requiere seleccionar cuidadosamente la carpeta del SoC y la forma de clip.
- Es una conversión de terceros, no una versión oficial de NVIDIA; la integridad depende de los SHA-256 de `manifest.json`.

## Enlaces

- Hugging Face: https://huggingface.co/timmyboy26/SANA-Video-LiteRT-NPU
- Repositorio LLM Hub (scripts de conversión en `android/tools/sana_litert`): https://github.com/timmyy123/LLM-Hub
- Modelo base SANA-Video 2B: https://huggingface.co/Efficient-Large-Model/SANA-Video_2B_720p_diffusers
- Modelo base SANA-Video 2.0 5B 720p 4step: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.0_5B_720p_4step
- No se han encontrado en la búsqueda web otros enlaces relevantes (papers, blogs o demos) sobre este modelo.
