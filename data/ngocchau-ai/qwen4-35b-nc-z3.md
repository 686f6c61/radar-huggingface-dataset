# ngocchau-ai/Qwen4-35b-NC-z3

## Resumen

Qwen4-35b-NC-z3 es una release experimental de NgocChau-AI que aplica un proceso propio de compresión asimétrica sobre Qwen4-35B-A3B, el modelo base de Qwen. El objetivo es reducir la tabla de embeddings por capa (`per_layer_token_embd`, 20.500 millones de valores, 40,96 GB en BF16) a entre 6,40 GB y 7,68 GB, manteniendo el núcleo del modelo en formato GGUF y sin modificar llama.cpp.

El repositorio incluye tres builds: 6.4x (tabla de 6,40 GB, total 26,95 GB), 6.1x (tabla de 6,72 GB, total 27,27 GB) y 5.3x (total 17,43 GB, con núcleo IQ1_S de Unsloth). Para leer la tabla comprimida se usan los programas `z3run` (Linux y Windows), del proyecto Tam, que presentan la tabla como un fichero ordinario y decodifican solo las filas solicitadas.

Es relevante porque demuestra una vía para desplegar un modelo de 35.000 millones de parámetros con tabla de embeddings masiva en hardware con poca VRAM o incluso solo CPU, aunque el autor la califica explícitamente como experimental y no apta para producción. Es un modelo solo de texto: no incluye la parte de visión ni las capas de predicción multi-token del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen4-35B-A3B), con tabla de embeddings por capa comprimida |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no especificada por el autor; los ejemplos de uso emplean `-c 4096` |
| Tipos de cuantizacion | Núcleo Q4 GGUF (NC-Q4, 20,55 GB) en 6.4x y 6.1x; IQ1_S de Unsloth (9,75 GB) en 5.3x; tabla comprimida en formato `.z3` |
| Idiomas soportados | no disponible (la model card menciona vietnamita e inglés implícitamente en las pruebas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF para el núcleo + fichero de tabla `.z3` (requiere `z3run`) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una cuantización del modelo base Qwen4-35B-A3B. La innovación está en la tabla `per_layer_token_embd`, que con 20.500 millones de valores supone 40,96 GB en BF16. NgocChau-AI aplica un esquema de compresión asimétrica que la reduce 6,4x, 6,1x o 5,3x según la build, empacando las filas con ajustes distintos. Un lector FUSE en espacio de usuario (`z3run`) expone esa tabla comprimida a llama.cpp como si fuese un fichero normal, decodificando únicamente las filas consultadas y sin volcarla a disco.

El núcleo se mantiene en GGUF Q4 para las builds 6.4x y 6.1x; la build 5.3x reutiliza el núcleo IQ1_S de Unsloth sin cambios. Según la documentación, la parte de visión y las capas de predicción multi-token del modelo original se eliminan, por lo que el resultado es exclusivamente de texto. No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO, porque el autor no reentrena el modelo: solo comprime la tabla y cuantiza el núcleo.

## Capacidades

- Generación de texto autorregresiva, con textos en inglés, vietnamita, código y matemáticas en las evaluaciones.
- Modelo conversacional según los metadatos del Hub, aunque el autor advierte que no es apto para producción.
- Compatible con llama.cpp (con soporte para Qwen4 y la opción `--ple`) y con `llama-server`.
- Ejecución en CPU con parámetros del ejemplo (`-ngl 0`), y soporte de GPU no validado por el autor.
- No incluye herramientas como tool calling, agentes o razonamiento multi-paso verificadas en la documentación.
- Sin modalidad de visión, sin audio y sin capas de predicción multi-token del modelo original.

## Casos de uso

- Evaluación de técnicas de compresión: investigadores que analizan el impacto de reducir tablas de embeddings por capa, puesto que el autor publica cambios de perplejidad en matemáticas, vietnamita, código y wikitext.
- Despliegue en equipos con poca memoria: permite probar un modelo de 35.000 millones de parámetros en una máquina con 31 GB de RAM y CPU, sin GPU, gracias a que la tabla comprimida ocupa 6,4 GB y se lee bajo demanda.
- Prototipado de aplicaciones conversacionales en local: compatible con `llama-server` y los endpoints locales de llama.cpp, útil para experimentar sin coste de inferencia en la nube.
- Generación de código en pruebas internas: la tabla 6.4x pierde solo un 0,92 % de perplejidad en el texto de código, lo que la convierte en la variante más indicada para experimentos con código.
- Investigación sobre compresión de memoria en modelos grandes: el mecanismo FUSE de `z3run` sirve como estudio de caso de lectura por filas sin descomprimir en disco.
- Experimentos multilingües con vietnamita: el autor incluye este idioma en los benchmarks, aunque el dato de pérdida (1,58 %) debe interpretarse con cautela por el tamaño reducido de las pruebas.

## Benchmarks y rendimiento

Perplejidad de las builds frente a la referencia (mismo núcleo con la tabla BF16 original), en máquina virtual Linux de 8 vCPU y 31 GB de RAM, solo CPU, contexto 256 y 32 ventanas por texto:

| Texto | Referencia | Tabla 6.4x | Cambio | Tabla 6.1x | Cambio |
|---|---|---|---|---|---|
| Matemáticas | 1,5679 | 1,6212 | +3,40 % | 1,6410 | +4,66 % |
| Vietnamita | 4,1984 | 4,2646 | +1,58 % | 4,2844 | +2,05 % |
| Código | 2,9298 | 2,9567 | +0,92 % | 2,9393 | +0,32 % |
| Wikitext | 9,2196 | 9,1183 | -1,10 % | 9,2675 | +0,52 % |
| Media geométrica | no disponible | no disponible | +1,19 % (IC 95 %: +0,25 % a +2,17 %) | no disponible | +1,87 % (IC 95 %: +1,05 % a +2,79 %) |

Velocidad con 8 hilos (media de 6 ejecuciones intercaladas para la 6.4x:

| Build | Prompt (tok/s) | Generación (tok/s) |
|---|---|---|
| Tabla sin comprimir | 41,4 | 9,40 |
| Tabla 6.4x | 41,3 | 9,28 |
| Tabla 6.1x (4 ejecuciones) | 41,3 | 9,39 |

Una segunda serie de textos (portátil con Windows, misma configuración) dio media geométrica +0,26 % para la 6.4x. El autor advierte de que estos números miden la pérdida añadida por la tabla, no la pérdida del núcleo frente al Qwen original, y que no ejecutó benchmarks de tareas, por lo que no deben asumirse las puntuaciones publicadas por Qwen.

## Requisitos de hardware

- Memoria: la build 6.4x ocupa 26,95 GB (20,55 GB de núcleo + 6,40 GB de tabla); la 6.1x, 27,27 GB; la 5.3x, 17,43 GB. Las pruebas se hicieron en una VM con 31 GB de RAM y solo CPU.
- GPU recomendadas: no especificadas por el autor; los ejemplos usan `-ngl 0` (offload desactivado).
- GPU consumidoras: no consta compatibilidad validada; el proyecto Tam solicita ayuda para soporte de GPU, macOS y ARM.
- Despliegue: llama.cpp con soporte para Qwen4 y la opción `--ple`; en Linux requiere `fusermount3` (paquete `fuse3`) y en Windows el controlador Dokan 2.
- Throughput medido en CPU de 8 hilos: 41,3 tok/s de prompt y entre 9,28 y 9,39 tok/s de generación.
- La build 6.4x requiere `z3run` del 25-12-2026 o posterior; la huella de control con `--check` debe ser `0fd836375e661af4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35b-NC-z3 (6.4x) | 35.037.607.040 | no disponible | GGUF + tabla `.z3` | apache-2.0 | Experimental, solo texto |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 | no disponible | Original completo, con visión y predicción multi-token |
| Qwen4-35B-A3B-GGUF (Unsloth) | no disponible | no disponible | GGUF | no disponible | Cuantización estándar, sin compresión de tabla |
| Qwen4-35b-NC-z3 (5.3x) | 35.037.607.040 | no disponible | GGUF (IQ1_S) + tabla `.z3` | apache-2.0 | Primera release, 17,43 GB totales |

## Limitaciones y advertencias

- El autor la califica como release experimental, no apta para producción.
- Sesgos conocidos: no disponibles; hereda los del modelo base y no se documentan.
- Riesgo de alucinación: no evaluado; no se ejecutaron benchmarks de tareas, por lo que no se pueden asumir las puntuaciones de Qwen.
- El aumento de perplejidad es mayor en matemáticas (+3,40 % en la 6.4x), donde el modelo es menos fiable.
- Los textos de evaluación son cortos (8.192 tokens), el contexto de prueba fue 256 y las cifras son orientativas.
- Solo texto: se omiten visión y capas de predicción multi-token del original.
- La build 6.4x exige una versión reciente de `z3run`; las antiguas devuelven "not a table file".
- Windows solo se probó con una muestra pequeña de la tabla; la build completa solo se ejecutó en Linux.
- Licencia apache-2.0, pero el modelo base debe verificarse antes de uso comercial; no hay declaración explícita sobre restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/ngocchau-ai/Qwen4-35b-NC-z3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Proyecto Tam (lector de tablas comprimidas): https://github.com/ngocchau-ai/tam
- Dokan 2 para Windows: https://github.com/dokan-dev/dokany/releases
