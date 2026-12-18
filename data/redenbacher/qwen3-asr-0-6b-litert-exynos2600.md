# redenbacher/qwen3-asr-0.6b-litert-exynos2600

## Resumen

`redenbacher/qwen3-asr-0.6b-litert-exynos2600` es una conversión del modelo de reconocimiento automático de voz Qwen3-ASR 0.6B (desarrollado por el equipo Qwen de Alibaba Cloud) a LiteRT y compilada de forma anticipada (AOT) para la NPU del SoC Samsung Exynos 2600 (código `E9965`). Parte del fichero `qwen3_asr_0.6b_5s_f32.tflite` publicado por `litert-community`, revisión `5028edc410addd0f9cf0b35a58a38aeb8bea4604`, y aplica modificaciones en el grafo para que el modelo pueda ejecutarse en la NPU de un teléfono.

El problema que resuelve es la ejecución de un modelo ASR de 0,6 mil millones de parámetros íntegramente en la NPU de un móvil, sin depender de la CPU ni de la GPU. Para ello se han corregido desbordamientos en precisión de 16 bits en las normalizaciones RMS del decodificador, se ha sustituido la repetición de cabezas clave/valor mediante `BROADCAST_TO` por una concatenación en el eje de cabezas y se han convertido en constantes las tablas seno/coseno de posición.

Es relevante porque ilustra el flujo de trabajo de compilación AOT para NPUs móviles con LiteRT y el compilador de Samsung, y porque el modelo resultante mantiene las firmas `encode` y `decode` del original. El autor advierte explícitamente de que la compilación **no ha sido probada** en un teléfono Exynos 2600 real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en transformer, base Qwen3-ASR 0.6B; grafo LiteRT con firmas `encode` y `decode`) |
| Parámetros totales | 0,6 mil millones (según el nombre del modelo base Qwen3-ASR-0.6B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de audio de 5 s en las pruebas del autor) |
| Tipos de cuantización | float32 en el fichero TFLite (`f32`); la NPU opera internamente en float de 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT), compilado AOT para NPU Exynos 2600 |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3-ASR 0.6B original de Alibaba Cloud, convertido a LiteRT por `litert-community` y posteriormente modificado y compilado por `redenbacher` para la NPU Samsung Exynos 2600. No se dispone de información sobre la arquitectura interna detallada, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base.

Las modificaciones aplicadas sobre el grafo original son tres: (1) las normalizaciones RMS del decodificador, cuyos valores al cuadrado cerca de 5.800 desbordaban el rango de 16 bits (máximo 65.504), escalan ahora su entrada por una potencia de dos antes del cálculo, con el epsilon ajustado en consecuencia; 75 de las 113 normas están afectadas; (2) las cabezas clave/valor se repiten concatenando dos copias en el eje de cabezas en lugar de usar `BROADCAST_TO`, con las cabezas de consulta reordenadas en los pesos de `q_proj` y `o_proj` para que coincidan; (3) las tablas seno/coseno de posición son constantes dentro del fichero.

La compilación se realizó con LiteRT 2.4.1 y su plugin de compilador para Samsung, junto con Samsung Exynos AI LiteCore 1.3.0 (`apply_plugin_main --soc_manufacturer=Samsung --soc_model=E9965 --samsung_soc_model=E9965`). El plugin introduce dos cambios: indexa los tensores por tensor en lugar de por índice (los índices colisionan tras la inclusión de operaciones compuestas) y divide el decodificador en cuatro bloques entre capas, porque el driver de NPU del teléfono no puede abrir un único bloque de 1,5 GB. La ejecución se realiza con `CompiledModel` de LiteRT sobre la NPU mediante la librería de despacho de Samsung, que usa el runtime propio de la NPU del teléfono (`libenn_public_api_cpp.so`).

## Capacidades

- Reconocimiento automático de voz (pipeline `automatic-speech-recognition`).
- Firmas de ejecución `encode` y `decode` con entradas y salidas sin cambios respecto al TFLite original.
- Ejecución en la NPU del SoC Exynos 2600 mediante LiteRT `CompiledModel` y la librería de despacho de Samsung.
- Procesamiento de ventanas de audio de 5 segundos (según las cuatro ventanas de prueba verificadas por el autor).
- No se dispone de información sobre tool calling, capacidades de agente, multilingüismo, modo de razonamiento u otras modalidades.

## Casos de uso

- Transcripción en dispositivo en teléfonos con Exynos 2600: el modelo se ejecuta en la NPU sin enviar audio a la nube, lo que resulta adecuado para aplicaciones de dictado o notas de voz que requieren privacidad y funcionamiento sin conexión.
- Subtitulado de audio en tiempo casi real en aplicaciones móviles: con ventanas de 5 segundos y ejecución en NPU, puede integrarse en pipelines de captura de micrófono para generar transcripciones por fragmentos.
- Asistentes de voz locales: el modelo puede alimentar la etapa de ASR de un asistente embebido en el teléfono, dejando la CPU y la GPU libres para otras tareas.
- Procesamiento por lotes de grabaciones cortas en el dispositivo: llamadas, mensajes de voz o reuniones divididas en segmentos de 5 segundos pueden transcribirse localmente sin coste de API.
- Evaluación de viabilidad de NPUs móviles para modelos ASR: el repositorio sirve como referencia para desarrolladores que quieran compilar modelos ASR de 0,6B para NPUs Samsung con LiteRT.
- Integración en aplicaciones Android mediante LiteRT: al usar `CompiledModel` y la librería de despacho de Samsung, el modelo puede invocarse desde el runtime de LiteRT en aplicaciones que ya lo utilicen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente indica que, en PC, el grafo modificado produce los mismos tokens que el original en las cuatro ventanas de prueba de 5 segundos comprobadas. No se han publicado mediciones de latencia ni de throughput en NPU.

## Requisitos de hardware

- Tamaño del repositorio: 1,9 GB.
- El decodificador se divide en cuatro bloques entre capas porque el driver de NPU del teléfono no puede abrir un único bloque de 1,5 GB.
- Hardware objetivo: NPU del SoC Samsung Exynos 2600 (`E9965`). No se ha probado en un teléfono Exynos 2600 real.
- No cabe ni está pensado para GPU de consumo; la ejecución prevista es en NPU móvil mediante LiteRT.
- Opciones de despliegue: LiteRT `CompiledModel` con la librería de despacho de Samsung y el runtime `libenn_public_api_cpp.so` del teléfono. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `redenbacher/qwen3-asr-0.6b-litert-exynos2600` | 0,6B | no disponible | TFLite AOT para NPU Exynos 2600 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `litert-community/Qwen3-ASR-0.6B` | 0,6B | no disponible | TFLite (`qwen3_asr_0.6b_5s_f32.tflite`) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-ASR-0.6B` | 0,6B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `redenbacher/qwen3-asr-0.6b-litert-exynos2500` | 0,6B | no disponible | TFLite AOT para NPU Exynos 2500 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes.

## Limitaciones y advertencias

- El autor advierte de que la compilación **no ha sido ejecutada** en un teléfono Exynos 2600; recomienda comparar su salida con el fichero TFLite original antes de confiar en ella.
- Depende de hardware muy específico (NPU Exynos 2600, código `E9965`) y del runtime propietario de Samsung (`libenn_public_api_cpp.so`); no es portable a otras NPUs ni a GPU o CPU sin recompilación.
- El modelo está diseñado para ventanas de audio de 5 segundos; no se dispone de información sobre el comportamiento con audios más largos.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad de transcripción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las herramientas de compilación de Samsung pueden tener condiciones adicionales que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (18 de diciembre de 2026), lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/qwen3-asr-0.6b-litert-exynos2600
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Conversión LiteRT de referencia: https://huggingface.co/litert-community/Qwen3-ASR-0.6B
- Build para Exynos 2500: https://huggingface.co/redenbacher/qwen3-asr-0.6b-litert-exynos2500
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
