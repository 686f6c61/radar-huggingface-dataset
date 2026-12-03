# timmyboy26/SANA-Video-LiteRT-NPU

## Resumen

SANA-Video LiteRT NPU es una conversión del modelo de generación de vídeo a partir de texto SANA-Video 2B de NVIDIA, empaquetada por el usuario timmyboy26 en formato LiteRT/TFLite y compilada de forma anticipada (AOT) para las NPU de teléfonos Android. El objetivo no es servir el modelo en un servidor, sino ejecutar la generación de vídeo íntegramente en el dispositivo, sin conexión y aprovechando la unidad neuronal del móvil, tal como se usa en la función Video Generator de la aplicación LLM Hub para Android.

El repositorio contiene dos variantes de clip (832x480 con 17 fotogramas, unos 1 s a 16 fps, y 832x480 con 81 fotogramas, unos 5 s a 16 fps), cada una con builds específicos para las NPU de MediaTek (MT6989 Dimensity 9300, MT6991 Dimensity 9400 y MT6993 Dimensity 9500) y de Google (Tensor G5 y G6). El transformer se divide en cuatro bloques; el host calcula las tablas RoPE, la máscara de caption y el sinusoides de timestep, y ejecuta el codificador de texto Gemma-2 2B en formato GGUF Q8_0 mediante llama.cpp.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de despliegue de difusión de vídeo en NPU móvil con pesos fp16 y técnicas numéricas para mantener las activaciones dentro del rango de float16; por otro, sirve de referencia práctica sobre qué latencias caben esperar en hardware de consumo (desde 2,7 min hasta más de 40 min por clip según el chip). Los pesos reales declarados en safetensors suman 2.614.341.888 parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para vídeo (SANA-Video) con decodificador VAE LTX-2; conversión a LiteRT/TFLite con compilación AOT para NPU |
| Parametros totales | 2.614.341.888 (según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | Pesos del transformer en fp16; codificador de texto Gemma-2 2B en GGUF Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (los decodificadores VAE de LTX-2 quedan sujetos a la licencia de Lightricks) |
| Formato de pesos | LiteRT/TFLite (modelos sin compilar en `source/` y builds AOT por SoC), GGUF Q8_0 para el text encoder |

## Arquitectura y entrenamiento

El modelo subyacente es SANA-Video 2B de NVIDIA, un transformer de difusión para text-to-video que en esta conversión se despliega en formato LiteRT. El pipeline se reparte entre CPU y NPU: el host ejecuta el codificador de texto Gemma-2 2B (GGUF Q8_0 vía llama.cpp), calcula el sinusoides de timestep, las tablas RoPE y la máscara de caption, mientras que el transformer de difusión, dividido en cuatro bloques, y el decodificador VAE se ejecutan en la NPU. El muestreo usa DPM-Solver++ 2M con flow shift 8, 20 pasos y classifier-free guidance de 6, con los coeficientes en `pipeline/pipeline.json`.

La conversión incluye ajustes numéricos para que las activaciones no desborden float16 en la NPU: RMSNorm y LayerNorm dividen cada fila por su máximo antes de elevar al cuadrado, y las atenciones lineales dividen las claves por el número de tokens antes de sumar sobre ellos. El decodificador VAE proviene de LTX-2 de Lightricks: en Dimensity 9300 se ejecuta en ventanas solapadas de 17 fotogramas porque el chip no puede decodificar 81 fotogramas en una sola pasada; Tensor G5 y G6 no tienen decodificador en NPU y decodifican en CPU por tiles. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO, ya que esta ficha cubre la conversión y no el entrenamiento original.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en dos resoluciones de clip: 832x480 con 17 fotogramas (aprox. 1 s a 16 fps) y 832x480 con 81 fotogramas (aprox. 5 s a 16 fps).
- Ejecución íntegra en el dispositivo (on-device) sobre NPU de Android, sin necesidad de servidor ni conexión de red.
- Codificación de prompts mediante Gemma-2 2B cuantizado en Q8_0 y ejecutado con llama.cpp en el host.
- Muestreo configurable vía DPM-Solver++ 2M con flow shift, número de pasos y escala de classifier-free guidance especificados en el manifiesto del pipeline.
- Builds AOT específicos por SoC: MediaTek MT6989, MT6991 y MT6993; Google Tensor G5 y G6.
- Verificación de integridad mediante `manifest.json` con SHA-256 de cada fichero.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; es un modelo generativo de vídeo, no un LLM conversacional.

## Casos de uso

- Generación de clips cortos en aplicaciones móviles: integración en apps Android tipo LLM Hub para producir vídeos de 1 s o 5 s a 832x480 desde un prompt, sin salir del dispositivo y sin coste de inferencia en la nube.
- Prototipado de funciones creativas offline: creación de vídeo en modo avión o en entornos sin conectividad, útil para demos, educación o aplicaciones de campo donde no se puede enviar contenido a servidores externos.
- Privacidad por diseño: al ejecutarse en la NPU local, el prompt y el vídeo generado no abandonan el dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Pruebas de concepto de text-to-video en hardware de consumo: evaluación de la viabilidad de difusión de vídeo en móviles con presupuestos de latencia conocidos (de 2,7 min a más de 40 min por clip según el chip).
- Investigación sobre cuantización y numérica en NPU: el repositorio documenta técnicas concretas (normalización por máximo de fila, división de claves por número de tokens) reutilizables para portar otros modelos de difusión a float16 en NPU.
- Benchmarking de silicio móvil: comparación de NPU de MediaTek y Tensor con una carga real de difusión de vídeo, usando los tiempos publicados como referencia reproducible (mismo prompt y semilla 42).
- Integración en pipelines de generación de contenido para redes sociales: clips de 5 s a 832x480 generados localmente como borradores o storyboards antes de un render final de mayor calidad.

## Benchmarks y rendimiento

Datos medidos en la app LLM Hub sobre dispositivos de Firebase Test Lab y BrowserStack el 2026-11-30, con el mismo prompt y semilla 42 (codificación del prompt, 20 pasos, decodificación y MP4):

| Chip | Dispositivo | Clip 1 s (17 fotogramas) | Clip 5 s (81 fotogramas) | Decodificación 5 s |
|---|---|---|---|---|
| Dimensity 9500 (MT6993) | Galaxy Tab S12 Plus | 3,6 min | 10-11 min | NPU, 21 s |
| Dimensity 9400 (MT6991) | Galaxy Tab S11 | 7,9 min | 43 min | NPU, 30 s |
| Dimensity 9300 (MT6989) | Galaxy Tab S10 Plus | 8,3 min | 42 min | NPU en ventanas de 17 fotogramas, 57 s |
| Tensor G6 | Pixel 11 | 2,7 min | 14-21 min | Tiles en CPU, 9-16 min |
| Tensor G5 (Android 17) | Pixel 10 | 4,1 min | 23,6 min | Tiles en CPU |

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score u otras métricas de vídeo) en la información disponible; los datos anteriores son únicamente de latencia en dispositivo.

## Requisitos de hardware

- El modelo no está pensado para GPU de servidor ni para inferencia en tarjetas gráficas de consumo; el despliegue objetivo es la NPU de un SoC móvil Android.
- SoC soportados: MediaTek MT6989 (Dimensity 9300), MT6991 (Dimensity 9400) y MT6993 (Dimensity 9500); Google Tensor G5 y G6.
- Los builds para Tensor G5 requieren Android 17: la librería NPU del sistema en Android 16 no puede abrirlos.
- Snapdragon no está soportado: según el autor, su NPU ejecuta estos grafos con precisión insuficiente y el vídeo resultante sale como ruido.
- Tamaño del repositorio: 134,2 GB, lo que condiciona el almacenamiento necesario para desplegar todas las variantes y builds.
- Opciones de despliegue: LiteRT/TFLite con builds AOT por SoC, más llama.cpp para el codificador de texto Gemma-2 2B en GGUF Q8_0. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp como motor del transformer de vídeo.
- Latencia y throughput: ver tabla de benchmarks; el mejor caso es Tensor G6 con 2,7 min por clip de 1 s y el peor es Dimensity 9400 con 43 min por clip de 5 s.
- Memoria: no se especifica VRAM ni RAM requerida; el modelo se ejecuta sobre NPU con pesos fp16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video LiteRT NPU (esta ficha) | 2.614.341.888 | Vídeo 832x480, 17 o 81 fotogramas | NPU móvil Android (LiteRT AOT) | Apache 2.0 (VAE LTX-2 con licencia de Lightricks) | Hugging Face, 3.401 descargas |
| SANA-Video 2B (original de NVIDIA) | 2B (según nombre del modelo base) | Vídeo 720p en el modelo base | GPU (diffusers) | Apache 2.0 | Hugging Face (Efficient-Large-Model) |
| SANA-Video 2.0 5B 720p 4step | 5B (según nombre del modelo base) | Vídeo 720p, muestreo en 4 pasos | GPU (diffusers) | Apache 2.0 | Hugging Face (Efficient-Large-Model) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de estas variantes entre sí; la comparación anterior se limita a parámetros, resolución, formato de despliegue y licencia.

## Limitaciones y advertencias

- La generación es lenta en términos absolutos: entre 2,7 y 43 minutos por clip según chip y duración, lo que la hace apta para uso interactivo solo en el mejor hardware.
- Snapdragon queda explícitamente fuera de soporte por pérdida de precisión en la NPU; el vídeo resultante es ruido.
- Los builds de Tensor G5 exigen Android 17; en Android 16 no se pueden abrir.
- El decodificador VAE procede de LTX-2 de Lightricks y queda sujeto a la licencia de Lightricks, aunque el modelo SANA-Video sea Apache 2.0; conviene revisar esa licencia antes de uso comercial.
- El repositorio ocupa 134,2 GB, lo que puede ser inviable en muchos entornos de desarrollo y CI.
- No se documentan idiomas soportados ni evaluación de sesgos; el comportamiento multilingüe del codificador de texto Gemma-2 no se ha caracterizado en esta conversión.
- Riesgo de alucinación visual y de artefactos propios de la difusión de vídeo; no se aportan métricas de calidad (FVD, CLIP score) que permitan cuantificarlo.
- Es una conversión de terceros (timmyboy26), no una release oficial de NVIDIA; la reproducibilidad depende de los scripts `android/tools/sana_litert` del repositorio LLM Hub.
- Solo 2 likes y 3.401 descargas en el momento de la consulta: comunidad pequeña y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timmyboy26/SANA-Video-LiteRT-NPU
- Modelo base SANA-Video 2B: https://huggingface.co/Efficient-Large-Model/SANA-Video_2B_720p_diffusers
- Modelo base SANA-Video 2.0 5B 720p 4step: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.0_5B_720p_4step
- Scripts de conversión: `android/tools/sana_litert` en el repositorio LLM Hub (no se proporciona URL directa en la información disponible)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia de Lightricks (LTX-2, para los decodificadores VAE): no disponible
