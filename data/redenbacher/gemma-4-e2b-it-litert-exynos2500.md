# redenbacher/gemma-4-e2b-it-litert-exynos2500

## Resumen

Gemma 4 E2B es un modelo de lenguaje de Google distribuido originalmente en formato LiteRT-LM. Esta variante concreta, publicada por el usuario redenbacher, es una conversión del checkpoint oficial `litert-community/gemma-4-E2B-it-litert-lm` compilada de forma anticipada (ahead-of-time) para ejecutarse sobre la NPU del SoC Samsung Exynos 2500 (identificador E9955). El objetivo es permitir la inferencia local en dispositivo móvil aprovechando el acelerador neuronal del teléfono en lugar de la CPU o la GPU.

La conversión elimina las capacidades multimodales del modelo original: es estrictamente texto. Además reduce la ventana de contexto a 4.096 tokens y modifica el grafo principal para que sea compatible con las restricciones del compilador de Samsung (límite de 16.383 canales por operación, offsets de fichero en 32 bits, tamaños de bloque limitados por el driver). El resultado es un artefacto de 4,4 GB que se ejecuta con LiteRT-LM 0.20.1 y el backend NPU.

Es relevante porque demuestra una ruta práctica para desplegar un modelo de la familia Gemma en la NPU de un smartphone comercial (Galaxy Z Flip7), con métricas medidas de carga, prefill y decodificación. No obstante, se trata de un artefacto de nicho, específico de hardware, sin descargas ni validación comunitaria en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4 E2B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos de 2 bits almacenados como 4 bits en el grafo; el compilador de Samsung los guarda como 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), compilado para NPU Exynos 2500 |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-E2B-it`, un modelo instructivo de la familia Gemma 4. La model card de esta variante no describe la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención ni composición del dataset de entrenamiento), por lo que esos datos deben consultarse en la ficha del modelo original de Google. Lo que sí documenta el autor es el proceso de conversión y compilación.

Las modificaciones aplicadas al grafo antes de compilar son tres: los pesos de 2 bits se almacenan como 4 bits; la operación `UNPACK` se sustituye por `SLICE` y `RESHAPE`; y la proyección de vocabulario de 262.144 palabras se divide en 32 grupos de 8.192 para respetar el límite de 16.383 canales por operación de la NPU. El compilador (plugin Samsung de LiteRT 2.4.1 con Exynos AI LiteCore 1.3.0) incorpora tres parches: pasa el eje de la normalización RMS como entero de 32 bits, copia operaciones cuyos resultados se usan tanto como salida de bloque como internamente, y fragmenta los grafos en 9 bloques de escritura y 5 de lectura porque el driver rechazaba un bloque único de 1 GB. Las búsquedas de vocabulario y las actualizaciones de memoria (KV cache) se ejecutan fuera de la NPU. En verificación sobre PC, las 61 salidas del grafo modificado coincidieron con las del original ante entradas pseudoaleatorias.

## Capacidades

- Generación de texto conversacional en modo instructivo, heredada del checkpoint `gemma-4-E2B-it`.
- Ejecución íntegra en la NPU del Exynos 2500 mediante LiteRT-LM 0.20.1 con `Backend.NPU`.
- Procesamiento de contexto de hasta 4.096 tokens.
- Sin capacidades de visión: las partes de imagen y audio del modelo original fueron eliminadas.
- Tool calling, function calling, modo thinking y razonamiento multi-paso: no documentados en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo permite mantener diálogos multi-turno de hasta 4.096 tokens sin salir del teléfono, lo que evita enviar datos del usuario a servidores externos.
- Resumen de textos locales: con aproximadamente 3.300 tokens procesados en 4,6 s en el Z Flip7, es viable resumir correos, notas o transcripciones de longitud media en tiempo interactivo.
- Autocompletado y predicción de texto en aplicaciones de escritura: el autor midió un 46% de acierto en la predicción de la siguiente palabra sobre una prueba de 150 palabras tras 2.000 tokens de transcripción real, lo que lo hace adecuado para teclados predictivos o asistencia de redacción.
- Procesamiento de transcripciones de voz: combinado con un motor ASR local, puede limpiar, puntuar o estructurar transcripciones sin conexión.
- Filtrado y clasificación de texto en el dispositivo: para moderación de contenido o etiquetado de mensajes en aplicaciones de mensajería, aprovechando la baja latencia de carga (unos 3 s).
- Demostraciones de investigación en eficiencia energética: sirve como banco de pruebas para estudiar el rendimiento de modelos LLM cuantizados sobre NPUs móviles con el stack LiteRT de Google y Samsung.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de ejecución medidas en un Galaxy Z Flip7 con Exynos 2500:

| Metrica | Valor medido |
|---|---|
| Tiempo de carga | ~3 s |
| Prefill | ~3.300 tokens en 4,6 s |
| Decodificacion | ~10 tokens/s |
| Similitud coseno media con el original (fase de lectura) | ~0,94 |
| Prediccion de siguiente palabra (150 palabras tras 2.000 tokens) | 46% (original: 45%) |

## Requisitos de hardware

- Hardware objetivo: NPU del Samsung Exynos 2500 (E9955), presente en dispositivos como el Galaxy Z Flip7. No es un artefacto portable a otras NPUs ni a GPU de escritorio.
- Almacenamiento: el fichero ocupa 4,4 GB, superior al original porque el compilador de Samsung almacena los pesos de 4 bits como 8 bits.
- Memoria: el driver rechazaba bloques de 1 GB, lo que obligó a fragmentar el grafo; se desconoce el pico de memoria en ejecución.
- Software: LiteRT-LM 0.20.1 con `Backend.NPU`, librería de despacho Samsung de LiteRT y runtime `libenn_public_api_cpp.so` del propio teléfono.
- No cabe en GPU de consumo convencionales en este formato; para ejecución en PC habría que usar el checkpoint original `litert-community/gemma-4-E2B-it-litert-lm` o el modelo base de Google.
- Throughput estimado: ~10 tokens/s de decodificación y ~715 tokens/s de prefill en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| redenbacher/gemma-4-e2b-it-litert-exynos2500 | no disponible | 4.096 | `.litertlm` compilado | NPU Exynos 2500 | Apache 2.0 |
| litert-community/gemma-4-E2B-it-litert-lm | no disponible | no disponible (el original conserva multimodalidad) | `.litertlm` sin compilar | CPU/GPU movil via LiteRT | Apache 2.0 |
| google/gemma-4-E2B-it | no disponible | no disponible | safetensors / LiteRT | Servidor o estacion de trabajo | Apache 2.0 |

La comparación cuantitativa de rendimiento entre estas variantes no está disponible en la información proporcionada; la única referencia es la similitud coseno de ~0,94 y el acierto de predicción prácticamente idéntico al original.

## Limitaciones y advertencias

- Artefacto específico de hardware: solo funciona en la NPU del Exynos 2500 con el stack LiteRT/Samsung indicado; no es reutilizable en otros SoC.
- Pérdida de multimodalidad: visión y audio eliminados respecto al modelo base.
- Contexto reducido a 4.096 tokens, muy por debajo de lo habitual en modelos actuales.
- Deriva numérica: los valores internos difieren del original (coseno medio ~0,94), lo que puede afectar a tareas sensibles a la precisión.
- Sin validación comunitaria: cero descargas y cero likes en el momento de la ficha; no hay evidencia independiente de calidad.
- Riesgo de alucinación y sesgos: no documentados en esta variante; deben evaluarse a partir del modelo base de Google.
- Idiomas soportados no declarados; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma de Google puede tener condiciones adicionales que deben revisarse en su ficha original.
- El tamaño del fichero (4,4 GB) y la dependencia de librerías propietarias del fabricante complican la auditoría y la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/redenbacher/gemma-4-e2b-it-litert-exynos2500
- Checkpoint LiteRT-LM de origen: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm (revisión `2e12bfd869b2962984f97a1f2a26807316d534cc`)
- Modelo base de Google: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
