# redenbacher/gemma-4-e2b-it-litert-exynos2600

## Resumen

`redenbacher/gemma-4-e2b-it-litert-exynos2600` es una conversión del modelo Google Gemma 4 E2B instruct (`google/gemma-4-E2B-it`) empaquetada en formato LiteRT-LM y compilada *ahead of time* para la NPU del SoC Samsung Exynos 2600 (identificador `E9965`). La pieza clave es que el grafo principal se ha modificado para que la NPU pueda ejecutarlo, y se ha compilado con el plugin de Samsung para LiteRT 2.4.1 y Exynos AI LiteCore 1.3.0. El resultado es un fichero `.litertlm` de 4,8 GB pensado para ejecutar inferencia de texto local en un móvil con ese chip, no en servidores.

El modelo es de tipo texto únicamente: se han eliminado las partes de imagen y sonido del modelo base, y la longitud de contexto queda fijada en 4.096 tokens. La conversión parte de `litert-community/gemma-4-E2B-it-litert-lm` (revisión `2e12bfd869b2962984f97a1f2a26807316d534cc`). Es relevante porque demuestra la ruta de despliegue de un LLM de Google en NPUs móviles propietarias, un terreno donde la portabilidad es escasa y donde la compilación específica por chip marca la diferencia entre ejecutar en local o no.

Hay que subrayar que el propio autor marca la build como **no probada** en un Exynos 2600: se generó igual que la variante para Exynos 2500 (que sí se ejecutó en un Galaxy Z Flip7), pero no se ha validado en un teléfono con el 2600. El compilador de Samsung puede producir resultados numéricamente incorrectos sin lanzar error, por lo que se recomienda comparar las respuestas con las del modelo original antes de confiar en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4 E2B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos de 2 bits almacenados como 4 bits (tras la modificacion del grafo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, compilado para NPU Exynos 2600) |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo base: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se detalla es el proceso de conversión y compilación, que es donde reside el valor técnico de este repositorio. Antes de compilar, el grafo principal se modificó en tres puntos para que la NPU pudiera ejecutarlo: los pesos de 2 bits se almacenan como 4 bits; la operación `UNPACK` se sustituye por `SLICE` y `RESHAPE`; y la proyección de vocabulario (scoring de 262.144 palabras) se divide en 32 grupos de 8.192, porque la NPU admite como máximo 16.383 canales. El autor verificó en PC que las 61 salidas del grafo modificado coincidían con las del original sobre entradas pseudoaleatorias.

La compilación usa el plugin de Samsung para LiteRT 2.4.1 con cuatro cambios: pasar el eje de la RMS norm como entero de 32 bits, copiar operaciones cuyo resultado es a la vez salida de un bloque y usado dentro de él, trocear el grafo en 6 bloques de escritura y 2 de lectura, y activar el modo de *weight sharing* del compilador (empaqueta los pesos y almacena los de las primeras capas una sola vez para lectura y escritura). La parte NPU se coloca al principio del fichero porque la librería de Samsung maneja offsets de fichero en 32 bits. El troceado en bloques se hereda del build para Exynos 2500, cuyo driver rechazaba un bloque único de 1 GB; no se comprobó si el 2600 necesita ese troceado. Está pensado para LiteRT-LM 0.20.1 con `Backend.NPU`, a través de la librería de dispatch de Samsung (`libenn_public_api_cpp.so`); las búsquedas de palabras y las actualizaciones de memoria del modelo se ejecutan fuera de la NPU.

## Capacidades

- Generación de texto en local sobre NPU móvil, en modo instruct (variante `-it`).
- Razonamiento y conversación multi-turno dentro de la ventana de 4.096 tokens.
- Capacidades de código y matemáticas heredadas del modelo base Gemma 4 E2B, aunque no se documentan resultados concretos en esta ficha.
- Sin visión ni audio: las partes de imagen y sonido se han eliminado explícitamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo *thinking* o etiquetas think: no disponible.

## Casos de uso

- **Asistente de texto offline en móvil**: el modelo se carga con LiteRT-LM 0.20.1 usando `Backend.NPU` en un dispositivo con Exynos 2600, permitiendo generar respuestas sin conexión y sin consumir cuota de nube, con un contexto de 4.096 tokens suficiente para conversaciones cortas.
- **Autocompletado y redacción en aplicaciones de teclado**: al ser un modelo instruct de tamaño pequeño y ejecutarse en la NPU, el consumo energético y la latencia son bajos frente a inferencia en CPU/GPU, lo que encaja con sugerencias de texto en tiempo real.
- **Resumen de notas y correos locales**: procesar documentos cortos (hasta 4.096 tokens) en el propio dispositivo evita enviar datos personales a servidores externos, un requisito habitual en aplicaciones de privacidad.
- **Prototipado de pipelines on-device**: sirve como banco de pruebas para desarrolladores que quieran validar la integración de LiteRT-LM con la NPU de Samsung antes de portar modelos mayores o de añadir capacidades multimodales.
- **Clasificación y extracción de información en formularios**: tareas de extracción estructurada sobre textos breves (respuestas de encuestas, campos de fichas) que no requieren contexto largo y se benefician de la ejecución local.
- **Generación de respuestas en asistentes de atención al cliente embebidos**: para consultas frecuentes de baja complejidad, el modelo puede resolver peticiones simples en el dispositivo y delegar en la nube solo los casos que superen la ventana de 4.096 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una verificación de equivalencia numérica: en PC, las 61 salidas del grafo modificado fueron idénticas a las del original sobre entradas pseudoaleatorias. No hay datos de latencia, throughput ni calidad de generación medidos en hardware Exynos 2600.

## Requisitos de hardware

- **Almacenamiento**: el repositorio ocupa 4,8 GB; el fichero `.litertlm` debe residir en el dispositivo.
- **Hardware objetivo**: NPU del Samsung Exynos 2600 (identificador `E9965`). No está pensado para GPU ni CPU de escritorio.
- **Compatibilidad con GPU de consumo**: no aplica; el formato `.litertlm` compilado para NPU Exynos no es ejecutable en A100, H100 ni RTX 4090.
- **Runtime**: LiteRT-LM 0.20.1 con `Backend.NPU` y la librería de dispatch de Samsung, que a su vez usa el runtime NPU del teléfono (`libenn_public_api_cpp.so`).
- **Requisito de memoria**: no disponible; el troceado en bloques de 6+2 se diseñó porque el driver del Exynos 2500 rechazaba un bloque único de 1 GB, pero no se especifica el consumo total de RAM.
- **Latencia y throughput**: no disponibles.
- **Estado de validación**: no probado en un Exynos 2600. La build anterior (revisión `bf2a31ae133990ba120a7e5b0ac7aff7139d4c1d`) se compiló por error para Exynos 2500 y fallaba con `NCP Ver(28) vs NpuUserDriver(29)`; esta revisión corrige el destino de compilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Estado |
|---|---|---|---|---|---|
| `redenbacher/gemma-4-e2b-it-litert-exynos2600` | no disponible | 4.096 tokens | `.litertlm` compilado para NPU Exynos 2600 | Apache 2.0 | No probado en Exynos 2600 |
| `redenbacher/gemma-4-e2b-it-litert-exynos2500` | no disponible | no disponible | `.litertlm` compilado para NPU Exynos 2500 | Apache 2.0 | Ejecutado en Galaxy Z Flip7 |
| `litert-community/gemma-4-E2B-it-litert-lm` | no disponible | no disponible | `.litertlm` sin compilar (incluye imagen y sonido) | Apache 2.0 | Build de referencia |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Pesos originales de Google | Apache 2.0 | Modelo base |

La diferencia principal frente a las alternativas no está en parámetros ni en contexto, sino en el destino de ejecución: las variantes de `litert-community` y `google` no están compiladas para la NPU de Samsung, y la de Exynos 2500 apunta a otro SoC. Esta build es la única de la lista orientada al Exynos 2600.

## Limitaciones y advertencias

- **No validada en hardware objetivo**: el autor indica explícitamente que no se ha ejecutado en un Exynos 2600. El compilador de Samsung puede generar resultados incorrectos sin emitir error, por lo que es obligatorio comparar las respuestas con las del modelo original antes de usarla.
- **Solo texto**: se han eliminado las capacidades de imagen y sonido presentes en el modelo base.
- **Contexto reducido**: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique para esta build.
- **Sesgos**: no disponible; no se documentan sesgos conocidos del modelo base en la información proporcionada.
- **Idiomas**: no disponible; no se especifica qué idiomas soporta la variante.
- **Compatibilidad frágil**: depende de LiteRT-LM 0.20.1, del plugin de Samsung para LiteRT 2.4.1, de Exynos AI LiteCore 1.3.0 y del runtime NPU del teléfono. Cambios de versión en cualquiera de esas capas pueden romper la ejecución.
- **Troceado heredado**: los bloques se cortaron según las restricciones del Exynos 2500; no se verificó si el 2600 necesita ese troceado, lo que puede penalizar el rendimiento.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero la compilación depende de componentes propietarios de Samsung cuya licencia no se detalla en la ficha.
- **Madurez**: 14 descargas y 0 likes en el momento de la consulta; es un artefacto experimental, no un despliegue de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/redenbacher/gemma-4-e2b-it-litert-exynos2600
- Build para Exynos 2500: https://huggingface.co/redenbacher/gemma-4-e2b-it-litert-exynos2500
- Conversión de referencia en LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Modelo base de Google: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
