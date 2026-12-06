# redenbacher/qwen3-asr-0.6b-litert-exynos2500

## Resumen

Qwen3-ASR 0.6B LiteRT Exynos 2500 es una conversión y compilación anticipada (ahead-of-time) del modelo de reconocimiento automático de voz Qwen3-ASR 0.6B de Alibaba Cloud, adaptada específicamente para ejecutarse en la NPU del SoC Samsung Exynos 2500 (identificador E9955). El autor de la conversión es el usuario redenbacher, que parte del artefacto intermedio `qwen3_asr_0.6b_5s_f32.tflite` publicado por litert-community. El objetivo es claro: llevar un modelo ASR de 0,6 mil millones de parámetros a un teléfono móvil, ejecutándolo sobre la unidad de procesamiento neuronal en lugar de la CPU o la GPU.

La relevancia de esta ficha no está en el modelo base, sino en el proceso de adaptación: el grafo original no funcionaba en NPUs móviles y fue necesario reescribir partes de la arquitectura para que el compilador y el driver del dispositivo pudieran procesarlo. Se trata de un artefacto de despliegue, no de un modelo entrenado desde cero, y su utilidad práctica está acotada al hardware concreto para el que fue compilado.

El repositorio ocupa 2,0 GB e incluye los pesos ya compilados en formato LiteRT/TFLite. La licencia es Apache 2.0, heredada del modelo original de Qwen. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (Qwen3-ASR), compilado a LiteRT para NPU |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 5 s en las pruebas) |
| Tipos de cuantizacion | no disponible (el artefacto de origen es f32; la NPU opera en float de 16 bits) |
| Idiomas soportados | no disponible (se menciona una prueba con audio en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), compilado para NPU Exynos 2500 |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR 0.6B es un sistema de reconocimiento automático de voz de la familia Qwen, con un codificador de audio y un decodificador basado en transformer. Esta ficha no cubre el entrenamiento del modelo original: el artefacto descrito es una conversión de inferencia, no un modelo reentrenado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta conversión reside en los cambios aplicados al grafo antes de la compilación, necesarios para que funcione en una NPU móvil:

- Las NPU calculan en floats de 16 bits con un máximo representable de 65.504. Las RMS norms del decodificador elevan al cuadrado valores cercanos a 5.800, lo que provocaba desbordamiento. Se modificaron 75 de las 113 normas para escalar su entrada por una potencia de dos antes del cálculo, ajustando también el épsilon.
- Las cabezas key/value se repiten concatenando dos copias en el eje de cabezas en lugar de usar `BROADCAST_TO`, y las cabezas query se reordenan en los pesos de `q_proj` y `o_proj` para mantener la coherencia.
- Las tablas de seno y coseno de posición se convierten en constantes dentro del fichero.

La compilación se realizó con el plugin de Samsung para LiteRT 2.4.1 y Samsung Exynos AI LiteCore 1.3.0, con los parámetros `--soc_manufacturer=Samsung --soc_model=E9955 --samsung_soc_model=E9955`. El plugin incorpora dos modificaciones: indexa los tensores por tensor en lugar de por índice (los índices colisionan tras el inlineado de operaciones compuestas) y divide el decodificador en cuatro bloques entre capas, porque el driver de la NPU del teléfono no puede abrir un bloque único de 1,5 GB. La inferencia se ejecuta mediante `CompiledModel` de LiteRT sobre la NPU, a través de la librería de despacho de Samsung que usa el runtime propio del dispositivo (`libenn_public_api_cpp.so`). Las firmas `encode` y `decode` y sus entradas y salidas se mantienen sin cambios respecto al artefacto de origen.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) mediante las firmas `encode` y `decode`.
- Procesamiento de ventanas de audio de 5 segundos, según las pruebas realizadas por el autor.
- Ejecución sobre la NPU del Exynos 2500, con descarga de la CPU y la GPU del dispositivo.
- Compatibilidad funcional verificada con el grafo original: en PC produce los mismos tokens que el original en las cuatro ventanas de prueba de 5 s comprobadas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingües: no disponible; solo se documenta una prueba con audio en inglés.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo se ejecuta íntegramente en la NPU del Exynos 2500, lo que permite transcribir audio del micrófono sin enviar datos a la nube y sin consumir batería de CPU o GPU.
- Subtitulado local de notas de voz: una aplicación de grabación podría procesar clips cortos (ventanas de 5 s) en el propio dispositivo, manteniendo la privacidad del contenido.
- Asistentes de voz sin conexión: al no requerir red, el modelo puede alimentar un pipeline de comandos de voz en un teléfono con Exynos 2500, con la transcripción como primer paso antes de un clasificador de intenciones.
- Accesibilidad: transcripción de conversaciones presenciales para personas con discapacidad auditiva, ejecutada en el dispositivo y sin coste de API.
- Investigación en despliegue de ASR en NPUs: el repositorio sirve como referencia reproducible de las transformaciones de grafo necesarias (normalización de RMS, reordenación de cabezas, tablas de posición constantes) para portar modelos transformer a NPUs móviles.
- Pruebas de rendimiento en hardware móvil: con una referencia documentada de 52-53 s para un clip de 74 s en un Galaxy Z Flip7, sirve para comparar la NPU del Exynos 2500 frente a alternativas de CPU o GPU en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento documentado es una medición de latencia en dispositivo: un clip de 74 segundos en inglés tardó 52-53 segundos en procesarse en un Galaxy Z Flip7 con Exynos 2500, lo que equivale a un factor de tiempo real de aproximadamente 0,70-0,71 (el procesamiento es más rápido que la reproducción del audio).

## Requisitos de hardware

- Hardware objetivo: NPU del Samsung Exynos 2500 (E9955). El artefacto está compilado específicamente para este SoC y no es portable a otras NPUs sin recompilación.
- VRAM: no aplica; el modelo se ejecuta en la NPU del dispositivo, no en una GPU de escritorio.
- GPU recomendadas: no aplica para este artefacto. El modelo base Qwen3-ASR 0.6B podría ejecutarse en GPU, pero esta conversión concreta no está pensada para ello.
- Cabe en GPU de consumo: no aplica a este artefacto. El repositorio ocupa 2,0 GB, pero los pesos están compilados para la NPU del Exynos 2500.
- Opciones de despliegue: LiteRT (`CompiledModel`) con la librería de despacho de Samsung y el runtime `libenn_public_api_cpp.so` del dispositivo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52-53 s para 74 s de audio en un Galaxy Z Flip7 (Exynos 2500), según el autor. No se dispone de más mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| redenbacher/qwen3-asr-0.6b-litert-exynos2500 | 0,6 B | no disponible | Apache 2.0 | NPU Exynos 2500 (LiteRT) | Conversión compilada AOT para un SoC concreto |
| litert-community/Qwen3-ASR-0.6B | 0,6 B | no disponible | Apache 2.0 | LiteRT (genérico) | Artefacto de origen (`qwen3_asr_0.6b_5s_f32.tflite`) |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | Apache 2.0 | Framework original de Qwen | Modelo base sin conversión |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada. La diferencia principal entre ellas es el formato y el hardware objetivo, no la capacidad del modelo.

## Limitaciones y advertencias

- Dependencia total del hardware: el artefacto solo funciona en la NPU del Exynos 2500. No es ejecutable en otros SoCs, GPU de escritorio ni CPU sin recompilación.
- Ventanas de audio cortas: las pruebas se realizaron con ventanas de 5 segundos; no se documenta el comportamiento con audios más largos ni el mecanismo de segmentación.
- Idiomas: no se especifican los idiomas soportados; la única prueba documentada es con audio en inglés.
- Precisión numérica: la NPU opera en float de 16 bits, lo que puede introducir diferencias frente al modelo original en float de 32 bits, aunque el autor verificó la igualdad de tokens en las cuatro ventanas de prueba.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo ASR, puede producir transcripciones incorrectas en audio con ruido o acentos no representados en el entrenamiento.
- Sesgos: no documentados.
- Licencia: Apache 2.0, que permite uso comercial, pero el modelo base conserva su propia licencia y condiciones; conviene verificar la licencia de Qwen3-ASR 0.6B antes de un despliegue comercial.
- Madurez: el repositorio tiene 0 descargas y 1 like, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción.
- Tamaño del decodificador: el driver de la NPU no puede abrir un bloque de 1,5 GB, por lo que el decodificador se divide en cuatro bloques; esto puede afectar a la latencia y a la gestión de memoria en el dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/redenbacher/qwen3-asr-0.6b-litert-exynos2500
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Artefacto de origen (litert-community): https://huggingface.co/litert-community/Qwen3-ASR-0.6B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
