# redenbacher/nemotron-3-diarization-litert-exynos

## Resumen

`redenbacher/nemotron-3-diarization-litert-exynos` es una conversión a LiteRT del modelo de diarización de hablantes y detección de actividad de voz (VAD) `nvidia/Nemotron-3-Diarization`, compilada de forma anticipada (AOT) para las NPU de los SoC Samsung Exynos 2500 (E9955) y Exynos 2600 (E9965). El autor del repositorio es el usuario `redenbacher`, que parte del trabajo previo de `litert-community/Nemotron-3-Diarization-LiteRT` y adapta los grafos para que se ejecuten íntegramente en la unidad NPU del teléfono mediante el compilador de Samsung y el runtime LiteRT.

El paquete contiene cuatro ficheros `.tflite`: el encoder en fp16 y el frontend, cada uno en una variante para Exynos 2500 y otra para Exynos 2600. La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue en dispositivo (edge), no de un modelo nuevo, y su validación es parcial. El encoder de Exynos 2500 se ejecutó una sola vez en un Galaxy Z Flip7 con entradas pseudoaleatorias, sin audio real; los ficheros de Exynos 2600 no se han probado en teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (encoder y frontend en grafos TFLite; el modelo base es Nemotron-3-Diarization de NVIDIA) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el encoder procesa ventanas de audio; una ejecución de 684 pasos equivale a unos 55 s de audio) |
| Tipos de cuantizacion | Pesos en float16 (el encoder se reempaqueta a float32 antes de compilar); frontend sin cambios |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | TFLite (LiteRT), compilado AOT para NPU Samsung Exynos |

## Arquitectura y entrenamiento

No se describe la arquitectura interna del modelo base en la información disponible. Lo que sí se documenta es el proceso de conversión y compilación: el encoder de `litert-community/Nemotron-3-Diarization-LiteRT` (revisión `c6e48fcb3519be365babc7bd74e3e0ae2dc5c855`) almacena sus pesos en float16 con una operación `DEQUANTIZE` delante de cada uso, lo que provoca un fallo del compilador de Samsung. Para evitarlo, los 190 pesos se reempaquetaron como float32 y se eliminaron las operaciones `DEQUANTIZE`; como todo float16 es representable exactamente en float32, el resultado en PC es idéntico al original con entradas pseudoaleatorias. El frontend no se modificó.

La compilación se realizó con el plugin de Samsung de LiteRT 2.4.1 (con cambios) y Samsung Exynos AI LiteCore 1.3.0, con un bloque NPU por grafo: las 2.729 operaciones del encoder y las dos del frontend se ejecutan en la NPU. En tiempo de ejecución se usa `CompiledModel` de LiteRT a través de la librería de despacho de Samsung, que invoca el runtime propio del dispositivo (`libenn_public_api_cpp.so`). En Exynos 2500 el encoder ocupa 930 MB frente a 215 MB en Exynos 2600, porque la unidad NPU principal del 2500 no puede ejecutar cerca de mil operaciones elementales con broadcasting y el compilador las reubica en otro sitio.

## Capacidades

- Diarización de hablantes: el encoder produce decisiones de hablante; en la prueba con entradas pseudoaleatorias se generaron 43.776 decisiones de hablante.
- Detección de actividad de voz (VAD), según el `pipeline_tag` del repositorio.
- Ejecución íntegra en NPU de Exynos 2500 y Exynos 2600 mediante LiteRT.
- Procesamiento de audio en ventanas largas: 684 pasos del encoder equivalen a unos 55 s de audio.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el artefacto es exclusivamente de audio.

## Casos de uso

- Diarización en tiempo real en dispositivos Samsung: integración en aplicaciones de notas de voz o transcripción que necesiten separar interlocutores sin enviar audio a la nube, aprovechando que el encoder corre en la NPU del Exynos 2500 en 613-994 ms para unos 55 s de audio.
- Detección de actividad de voz previa a un motor de reconocimiento de voz: el frontend (2-4 ms por ejecución en Exynos 2500) permite filtrar silencios y segmentar audio antes de invocar un ASR local.
- Transcripción de reuniones en el dispositivo: combinación del VAD y la diarización con un modelo ASR local para etiquetar turnos de palabra sin salida de datos del terminal.
- Aplicaciones de accesibilidad: subtitulado o resumen de conversaciones en directo en el propio teléfono, con la latencia de NPU documentada.
- Procesado por lotes de grabaciones en móvil: el rendimiento medido (55 s de audio en menos de un segundo) permite procesar horas de audio en segundo plano en el dispositivo.
- Evaluación y desarrollo de pipelines LiteRT: el repositorio sirve como referencia para compilar modelos con el plugin de Samsung y comparar la salida en NPU frente a la ejecución en PC (coseno 0,9999994 en el encoder y 1,0 en el frontend).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas son de ejecución y fidelidad numérica en Exynos 2500:

| Prueba | Resultado |
|---|---|
| Carga del encoder en Exynos 2500 (Galaxy Z Flip7) | 2,4 s |
| Ejecución del encoder, 684 pasos (~55 s de audio) | 613-994 ms |
| Repetibilidad del encoder (tres ejecuciones) | Salidas idénticas |
| Fidelidad del encoder frente a PC (entradas pseudoaleatorias) | Coseno 0,9999994, diferencia máxima 0,27, 0 de 43.776 decisiones de hablante distintas |
| Ejecución del frontend en Exynos 2500 | 2-4 ms por ejecución, coseno 1,0 frente a PC |
| Tamaño del encoder | 930 MB (Exynos 2500) frente a 215 MB (Exynos 2600) |

## Requisitos de hardware

- NPU Samsung Exynos 2500 (E9955) o Exynos 2600 (E9965); no se documenta ejecución en GPU ni CPU.
- Memoria: el encoder de Exynos 2500 ocupa 930 MB y el de Exynos 2600, 215 MB; el tamaño total del repositorio es de 1,1 GB.
- Runtime: LiteRT 2.4.1 con el plugin de compilador de Samsung y Samsung Exynos AI LiteCore 1.3.0; en el dispositivo, `libenn_public_api_cpp.so`.
- No cabe en GPU de consumo ni se ha probado en ellas; la única plataforma verificada es un Galaxy Z Flip7 con Exynos 2500.
- Opciones de despliegue: LiteRT `CompiledModel` con la librería de despacho de Samsung. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 613-994 ms por unos 55 s de audio en el encoder de Exynos 2500; 2-4 ms por ejecución en el frontend.

## Comparativa con modelos similares

| Modelo | Plataforma | Formato | Licencia | Estado de validación |
|---|---|---|---|---|
| `redenbacher/nemotron-3-diarization-litert-exynos` | NPU Exynos 2500 y 2600 | TFLite compilado AOT | OpenMDW 1.1 | Parcial: solo encoder y frontend de Exynos 2500 en un Z Flip7 con entradas pseudoaleatorias |
| `litert-community/Nemotron-3-Diarization-LiteRT` | LiteRT genérico | TFLite | OpenMDW 1.1 (heredada de NVIDIA) | Modelo de partida de esta conversión |
| `nvidia/Nemotron-3-Diarization` | No disponible | No disponible | OpenMDW 1.1 | Modelo base original de NVIDIA |

No se dispone de datos de otros modelos de diarización comparables en la información proporcionada.

## Limitaciones y advertencias

- Validación incompleta: el encoder de Exynos 2500 solo se probó con entradas pseudoaleatorias, en las que el modelo no detecta ningún hablante; no se ha verificado con audio real.
- Los ficheros de Exynos 2600 (encoder y frontend) no se han ejecutado en ningún teléfono.
- El compilador de Samsung puede producir resultados numéricamente incorrectos sin emitir error; el propio autor recomienda comparar las salidas con los ficheros sin compilar antes de confiar en ellos.
- El reempaquetado de pesos float16 a float32 y la eliminación de `DEQUANTIZE` son cambios respecto al modelo de partida; aunque la equivalencia es exacta en teoría y se comprobó en PC, conviene reverificarla en el dispositivo.
- El encoder de Exynos 2500 ocupa 930 MB, más de cuatro veces el de Exynos 2600, por limitaciones de la NPU principal de ese SoC.
- Licencia OpenMDW 1.1: deben revisarse las condiciones de uso comercial y los términos de atribución del modelo base de NVIDIA.
- No se documentan sesgos, tasas de alucinación ni cobertura de idiomas; al ser un modelo de audio, el riesgo de alucinación se traslada a falsos positivos o negativos en la detección de hablantes y actividad de voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/redenbacher/nemotron-3-diarization-litert-exynos
- Modelo LiteRT de partida: https://huggingface.co/litert-community/Nemotron-3-Diarization-LiteRT
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW 1.1: https://huggingface.co/redenbacher/nemotron-3-diarization-litert-exynos/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/redenbacher/nemotron-3-diarization-litert-exynos/blob/main/NOTICE
