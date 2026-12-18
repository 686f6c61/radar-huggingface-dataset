# redenbacher/gemma-4-e2b-it-litert-exynos2600

## Resumen

`redenbacher/gemma-4-e2b-it-litert-exynos2600` es una conversión del modelo `google/gemma-4-E2B-it` de Google a formato LiteRT-LM, compilada de forma anticipada (ahead-of-time) para la NPU del SoC Samsung Exynos 2600 (código `E9965`). El autor del repositorio es `redenbacher`, que parte del artefacto intermedio `litert-community/gemma-4-E2B-it-litert-lm` para generar un único fichero `.litertlm` ejecutable sobre el runtime NPU de Samsung. Se trata, por tanto, de un artefacto de despliegue para dispositivos móviles, no de un modelo entrenado desde cero.

El objetivo es ejecutar un modelo de la familia Gemma 4 (variante E2B, orientada a dispositivos de gama de entrada) en hardware móvil con aceleración NPU, reduciendo el consumo energético y la latencia frente a inferencia en CPU o GPU. La conversión es solo de texto: se eliminan las partes de imagen y audio del modelo original, y la longitud de contexto queda fijada en 4.096 tokens.

La relevancia de este repositorio es acotada y experimental: el propio autor advierte de que **no ha sido probado en un teléfono con Exynos 2600**, solo se construyó siguiendo el mismo procedimiento que la versión para Exynos 2500 (que sí se ejecutó en un Galaxy Z Flip7). El compilador de Samsung puede producir resultados numéricamente incorrectos sin emitir error, por lo que se recomienda validar las respuestas frente al modelo original antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B); detalles internos no disponibles |
| Parametros totales | No disponible (la nomenclatura E2B sugiere variante "effective 2B", sin confirmar en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos de 2 bits almacenados como 4 bits en el grafo compilado; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), compilado para NPU Samsung Exynos 2600 (`E9965`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 de Google en su variante instruct (post-entrenada para seguir instrucciones). No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF, DPO u otras técnicas de alineación.

La innovación técnica de este repositorio no reside en el entrenamiento, sino en el proceso de compilación para NPU. Antes de compilar se modificó el grafo principal para que la NPU pudiera ejecutarlo, con tres cambios verificados en PC (los 61 outputs fueron idénticos a los del original sobre entradas pseudoaleatorias): (1) los pesos de 2 bits se almacenan como 4 bits; (2) la operación `UNPACK` se sustituye por `SLICE` y `RESHAPE`; y (3) el scoring de los 262.144 tokens del vocabulario se divide en 32 grupos de 8.192, porque la NPU admite como máximo 16.383 canales.

La compilación se realizó con LiteRT 2.4.1 y el plugin de compilador de Samsung (Exynos AI LiteCore 1.3.0), con cuatro modificaciones en el plugin: pasar el eje de la RMS norm como entero de 32 bits, copiar operaciones cuyo resultado es a la vez salida de bloque y usado internamente, dividir los grafos en 6 bloques de escritura y 2 de lectura, y usar el modo de compartición de pesos del compilador. La parte NPU se coloca al principio del fichero porque la librería de Samsung usa offsets de 32 bits. La búsqueda de palabras (word look-ups) y las actualizaciones de memoria del modelo se ejecutan fuera de la NPU. Está pensado para LiteRT-LM 0.20.1 con `Backend.NPU`, a través de la librería de dispatch de Samsung que usa `libenn_public_api_cpp.so`.

## Capacidades

- Generación de texto en modo instruct (el modelo base es `gemma-4-E2B-it`).
- Inferencia acelerada en NPU Samsung Exynos 2600 mediante LiteRT-LM con `Backend.NPU`.
- Contexto de 4.096 tokens para conversaciones y prompts de longitud moderada.
- **Sin capacidades multimodales**: las partes de imagen y audio del modelo original han sido eliminadas en esta conversión.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada (depende de las capacidades del modelo base, no documentadas aquí).
- Capacidades multilingües: no disponible.

## Casos de uso

- **Asistentes de texto en dispositivo (on-device)**: ejecución local de un modelo instruct en un smartphone con Exynos 2600, sin conexión a la nube, aprovechando la NPU para reducir consumo energético en tareas de respuesta a preguntas y resumen de textos cortos.
- **Autocompletado y corrección de texto en aplicaciones móviles**: integración en teclados o apps de notas para sugerencias y reescritura de párrafos, con un contexto de 4.096 tokens suficiente para documentos breves.
- **Procesamiento de lenguaje natural en el borde (edge)**: clasificación y extracción de información de textos de hasta unos pocos miles de tokens en dispositivos sin conectividad, manteniendo los datos en el terminal.
- **Prototipado de pipelines LiteRT-LM con backend NPU**: validación de la cadena de compilación y del runtime de Samsung en entornos de desarrollo antes de desplegar modelos mayores o versiones estables.
- **Investigación sobre cuantización y compilación para NPU**: el repositorio documenta transformaciones de grafo (2 bits a 4 bits, división de vocabulario en grupos, troceado en bloques) que sirven como referencia para otras conversiones a NPU.
- **Evaluación comparativa de artefactos compilados**: uso del fichero para contrastar numéricamente las salidas de la versión compilada frente al modelo original, tal como recomienda el autor, como paso previo a cualquier despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de validación numérica aportado por el autor es que, antes de compilar, los 61 outputs del grafo modificado fueron idénticos a los del original sobre entradas pseudoaleatorias en PC. No hay mediciones de latencia, throughput ni calidad en dispositivo.

## Requisitos de hardware

- **Hardware objetivo**: NPU del SoC Samsung Exynos 2600 (código `E9965`). No está diseñado para GPU ni CPU genéricas.
- **VRAM/VRAM equivalente**: no aplica; el modelo se ejecuta en la NPU del móvil. El tamaño del repositorio es de 2,4 GB, lo que da una cota superior del espacio de almacenamiento necesario para el fichero `.litertlm`.
- **GPU recomendadas**: no aplica (artefacto específico para NPU Exynos 2600).
- **Consumer GPU**: no es ejecutable en GPU de consumo; requiere un dispositivo con Exynos 2600 y el runtime NPU de Samsung.
- **Opciones de despliegue**: LiteRT-LM 0.20.1 con `Backend.NPU`, a través de la librería de dispatch de Samsung y `libenn_public_api_cpp.so`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El autor no ha ejecutado el artefacto en un Exynos 2600, por lo que no hay mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Estado |
|---|---|---|---|---|---|
| `redenbacher/gemma-4-e2b-it-litert-exynos2600` | No disponible (familia E2B) | 4.096 | LiteRT-LM, NPU Exynos 2600 | Apache 2.0 | No probado en dispositivo |
| `redenbacher/gemma-4-e2b-it-litert-exynos2500` | No disponible (familia E2B) | No disponible | LiteRT-LM, NPU Exynos 2500 | Apache 2.0 | Probado en Galaxy Z Flip7 |
| `litert-community/gemma-4-E2B-it-litert-lm` | No disponible (familia E2B) | No disponible | LiteRT-LM (sin compilar para NPU) | Apache 2.0 | Artefacto base de la conversión |
| `google/gemma-4-E2B-it` | No disponible (familia E2B) | No disponible | Pesos originales (multimodal) | Apache 2.0 | Modelo de referencia |

## Limitaciones y advertencias

- **No validado en Exynos 2600**: el autor indica explícitamente que el artefacto no se ha ejecutado en un teléfono con Exynos 2600. Solo se construyó con el mismo procedimiento que la versión de Exynos 2500.
- **Riesgo de resultados numéricamente incorrectos**: el compilador de Samsung puede producir números erróneos sin emitir error. Se recomienda comparar las respuestas con las del modelo original antes de confiar en él.
- **Troceado en bloques no verificado para Exynos 2600**: los bloques se cortaron como en la versión de Exynos 2500 (cuyo driver NPU rechazaba un bloque único de 1 GB); no se comprobó si el Exynos 2600 necesita ese troceado.
- **Similitud no explicada con la versión de Exynos 2500**: el fichero tiene el mismo tamaño que el de Exynos 2500 y, en sus primeros 64 MB, solo difieren unos 120 bytes aparte del id y la fecha del fichero. El autor no investigó por qué las partes compiladas son tan parecidas.
- **Solo texto**: se han eliminado las capacidades de imagen y audio del modelo original.
- **Contexto limitado**: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- **Dependencia de runtime propietario**: requiere LiteRT-LM 0.20.1, la librería de dispatch de Samsung y `libenn_public_api_cpp.so`; no es portable a otras plataformas.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero el uso en producción está condicionado por la falta de validación en dispositivo.
- **Sesgos y alucinaciones**: no hay información específica en la documentación proporcionada; son los heredados del modelo base `google/gemma-4-E2B-it`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/redenbacher/gemma-4-e2b-it-litert-exynos2600
- Versión para Exynos 2500: https://huggingface.co/redenbacher/gemma-4-e2b-it-litert-exynos2500
- Artefacto LiteRT-LM de referencia: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
