# redenbacher/gemma-4-e2b-it-litert-exynos2500

## Resumen

Gemma 4 E2B para la NPU del Exynos 2500 es una conversión del modelo Gemma 4 E2B instruct de Google, publicada por el usuario redenbacher, compilada de forma anticipada (ahead of time) para ejecutarse en la unidad de procesamiento neuronal (NPU) del SoC Samsung Exynos 2500 (E9955). Parte del artefacto original de la comunidad litert-community, que ya había convertido el modelo al formato LiteRT-LM, y aplica una serie de transformaciones en el grafo principal para que el compilador de Samsung pueda ejecutarlo íntegramente en la NPU del dispositivo.

El modelo es de tipo solo texto: las capacidades de imagen y audio del Gemma 4 E2B original se han eliminado. La ventana de contexto se fija en 4.096 tokens. El artefacto resultante pesa 2,40 GB, frente a los 4,37 GB de la primera revisión, gracias a un almacenamiento de pesos ajustado a los bits necesarios. Está pensado para inferencia en dispositivo (on-device) en teléfonos con Exynos 2500, como el Galaxy Z Flip7.

Su relevancia es práctica: demuestra que un modelo de la familia Gemma 4 puede compilarse y ejecutarse en la NPU de un SoC móvil con latencias de decodificación de aproximadamente 20 fragmentos de texto por segundo y tiempos de carga de 2,6 segundos, además de permitir co-residencia con otros modelos (por ejemplo, un modelo vectorial) en la misma NPU sin rechazos por memoria en la mayoría de ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), grafo modificado y compilado para NPU Exynos 2500 |
| Parametros totales | no disponible (el modelo base es Gemma 4 E2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos de 2 bits almacenados como 4 bits (revision actual); revision anterior con pesos de mayor tamano (4,37 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), compilado para NPU |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B instruct de Google, un transformer de la familia Gemma 4. Sobre ese modelo, litert-community generó una conversión a LiteRT-LM y redenbacher aplicó tres modificaciones en el grafo principal antes de compilar: (1) los pesos de 2 bits se almacenan como 4 bits, (2) la operación `UNPACK` se sustituye por `SLICE` y `RESHAPE`, y (3) la proyección de vocabulario de 262.144 palabras se divide en 32 grupos de 8.192, ya que la NPU admite como máximo 16.383 canales. En pruebas en PC con entradas pseudoaleatorias, las 61 salidas del grafo modificado fueron idénticas a las del original.

La compilación se realizó con LiteRT 2.4.1 y el plugin del compilador de Samsung, junto con Samsung Exynos AI LiteCore 1.3.0. El plugin incorpora cuatro cambios: pasa el eje de la normalización RMS como entero de 32 bits, copia operaciones cuyos resultados son a la vez salida de un bloque y se usan dentro de él, divide los grafos en 6 bloques de escritura y 2 de lectura (el driver de la NPU rechazaba un único bloque de 1 GB) y usa el modo de compartición de pesos del compilador. La parte de NPU se coloca primero en el fichero porque la librería de Samsung mantiene los offsets en 32 bits. La inferencia se ejecuta con LiteRT-LM 0.20.1 y `Backend.NPU`, a través de la librería de despacho de Samsung y el runtime `libenn_public_api_cpp.so`; las búsquedas de vocabulario y las actualizaciones de memoria del modelo se ejecutan fuera de la NPU. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en modo instruct (conversacional), incluyendo respuestas de texto libre.
- Soporte de tool calling / function calling: se validaron 5 peticiones con herramientas en las pruebas de regresión.
- Razonamiento multi-turno dentro de la ventana de 4.096 tokens.
- Ejecución íntegra en la NPU del Exynos 2500, con las búsquedas de vocabulario y la gestión de memoria fuera de la NPU.
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información).
- Sin visión ni audio: el artefacto es solo texto.
- Co-ejecución con otros modelos en la misma NPU (probado con un modelo vectorial).

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo puede gestionar diálogos multi-turno dentro de su ventana de 4.096 tokens sin salir del teléfono, lo que evita enviar datos a la nube y reduce la latencia de red.
- Tool calling en aplicaciones móviles: al soportar function calling, puede invocar APIs locales (calendario, contactos, ajustes del sistema) en flujos de agente sencillos; las pruebas de regresión incluyeron 5 peticiones con herramientas.
- Generación de texto en tiempo real: con aproximadamente 20 fragmentos por segundo en el Galaxy Z Flip7, es adecuado para autocompletado, resúmenes breves o borradores en aplicaciones de notas.
- Procesamiento de transcripciones cortas: con 4.096 tokens de contexto y una velocidad de lectura de unos 3.300 tokens en 4,6 segundos (medido con la primera revisión), puede resumir o responder preguntas sobre transcripciones de reuniones de duración moderada.
- Clasificación y extracción de información local: útil para tareas de etiquetado, extracción de entidades o enrutamiento de consultas en el propio dispositivo, sin coste de API.
- Aplicaciones de privacidad estricta: sectores como salud o finanzas donde los datos no pueden salir del dispositivo pueden beneficiarse de un modelo que corre íntegramente en la NPU local.
- Coexistencia con recuperación semántica: al poder cargarse junto a un modelo vectorial en la misma NPU (sin rechazos en 92 ejecuciones), habilita pipelines RAG locales en el teléfono.

## Benchmarks y rendimiento

| Metrica | Revision actual | Primera revision |
|---|---|---|
| Velocidad de escritura | ~20 fragmentos/s | ~13 fragmentos/s |
| Tiempo de carga | 2,6 s | 3,9 s |
| Tamano del fichero | 2,40 GB | 4,37 GB |
| Coincidencia con la revision anterior | Identicas respuestas en 7 prompts (40 ejecuciones cada uno) | — |
| Co-residencia con modelo vectorial | 0 rechazos en 92 ejecuciones | 10 rechazos en 80 ejecuciones (out of memory) |
| Lectura de contexto | no probado con prompts largos en esta revision | ~3.300 tokens en 4,6 s |
| Prediccion de siguiente palabra (test de 150 palabras) | no disponible | 46% (original: 45%) |
| Similitud coseno media vs. original (PC) | no disponible | ~0,94 en lectura |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Las mediciones se realizaron en un Galaxy Z Flip7 con Exynos 2500, con una sola ejecución cada una, en batería y en caliente, con estado térmico 2.

## Requisitos de hardware

- NPU: Samsung Exynos 2500 (E9955), obligatoria para la ejecución compilada; el artefacto no está pensado para GPU ni CPU genéricas.
- Almacenamiento: 2,40 GB para el fichero `.litertlm`.
- Memoria: el driver de la NPU rechazaba bloques de 1 GB, por lo que el grafo se divide en bloques de escritura y lectura; se requiere espacio suficiente para cargar el modelo junto con otros modelos en la NPU (probado con un modelo vectorial).
- Software: LiteRT-LM 0.20.1, LiteRT 2.4.1 con plugin de Samsung, Samsung Exynos AI LiteCore 1.3.0 y el runtime `libenn_public_api_cpp.so`.
- GPU de sobremesa: no aplica; no se proporcionan requisitos de VRAM para inferencia en PC.
- Despliegue: exclusivamente mediante LiteRT-LM con `Backend.NPU`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~20 fragmentos/s de escritura y 2,6 s de carga en el dispositivo de prueba; lectura de ~3.300 tokens en 4,6 s con la primera revisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/gemma-4-e2b-it-litert-exynos2500 | no disponible (base Gemma 4 E2B) | 4.096 | `.litertlm` para NPU Exynos 2500 | Apache 2.0 | Hugging Face, 12 descargas |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible (base Gemma 4 E2B) | no disponible | LiteRT-LM (sin compilar para NPU) | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | no disponible (E2B) | no disponible | Pesos originales (safetensors, presumiblemente) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base mencionadas en la información; no se dispone de datos de rendimiento de alternativas de otros fabricantes para esta categoría.

## Limitaciones y advertencias

- Solo texto: se han eliminado las capacidades de imagen y audio del modelo original.
- Contexto limitado a 4.096 tokens; no se han probado prompts largos de varios miles de tokens con esta revisión.
- Dependencia total del hardware: solo funciona en la NPU del Exynos 2500; no es portable a otros SoC, GPU o CPU.
- Las mediciones de rendimiento provienen de una sola ejecución por prueba y de un único dispositivo (Galaxy Z Flip7), por lo que pueden no ser representativas.
- Las diferencias internas respecto al modelo original en PC (coseno medio ~0,94 en lectura con la primera revisión) indican que la compilación introduce desviaciones numéricas, aunque la calidad de predicción se mantiene similar (46% vs. 45%).
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia del modelo base de Google y las condiciones de uso de Gemma.
- El artefacto tiene solo 12 descargas y 0 likes, por lo que no cuenta con validación comunitaria amplia.
- Requiere versiones específicas de LiteRT-LM, LiteRT y el runtime de Samsung; incompatibilidades de versión pueden impedir la carga.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/redenbacher/gemma-4-e2b-it-litert-exynos2500)
- [Modelo base Gemma 4 E2B instruct](https://huggingface.co/google/gemma-4-E2B-it)
- [Conversión LiteRT-LM de litert-community](https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
