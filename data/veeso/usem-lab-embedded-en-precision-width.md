# veeso/usem-lab-embedded-en-precision-width

## Resumen

µSEM Lab embedded English precision-width es un artefacto de investigación publicado por el usuario veeso en Hugging Face, no un modelo de lenguaje generativo. Se trata de una colección de tablas de embeddings estáticas en inglés derivadas de un modelo Model2Vec (base `veeso/usem-lab-potion-2m-embedded-en`), empaquetadas en distintos anchos de dimensión (64, 32 y 16) y precisiones de almacenamiento (F32, F16, INT8 con escala por tabla e INT8 con escala por fila). El objetivo del estudio es medir cuánta calidad se pierde al reducir el número de valores por fila o los bytes por valor en un modelo de embeddings pensado para ejecutarse en microcontroladores.

El modelo es relevante para desarrolladores de sistemas embebidos que necesitan búsqueda semántica o clasificación de texto en dispositivos con memoria muy limitada, como el ESP32-S3. El repositorio incluye imágenes binarias empaquetadas (`packed.bin`) con un formato propio versionado, junto con los pesos decodificados a F32 en `model.safetensors` para poder evaluarlos con las herramientas estándar de Hugging Face.

La model card es explícita: se trata de un estudio para el issue `veeso/esp-agent#84`, no de un lanzamiento. Los resultados indican que F16 e INT8 con una escala por fila conservan la calidad de la tabla F32 de referencia a 64 dimensiones, mientras que INT8 con una única escala por tabla y las reducciones de anchura mediante PCA no lo consiguen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (Model2Vec), sin transformer ni atención |
| Parámetros totales | 16.000 filas × 64 dimensiones en la referencia (1.024.000 valores) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, no generativo) |
| Tipos de cuantización | F32, F16 (IEEE binary16, round to nearest even), INT8 simétrico con escala por tabla, INT8 simétrico con escala por fila |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, packed.bin (formato propio esp-agent-pack v1/v2) |
| Anchos de dimensión | 64, 32 y 16 |
| Tokenizador | El del modelo de referencia (compartido entre variantes) |
| Pooling | El del modelo de referencia |
| Tamaño del repositorio | 0.0 GB (según Hugging Face) |
| Librería | model2vec |

## Arquitectura y entrenamiento

El modelo no es un transformer: es una tabla de embeddings estáticos de Model2Vec, es decir, un mapeo directo de tokens a vectores densos sin capas de atención ni cómputo secuencial. La variante de referencia (`c3-embedded-adapted` del modelo base) contiene 16.000 filas de 64 dimensiones en F32, con un total de 4.340.136 bytes empaquetados. El tokenizador, el pooling y el vocabulario son los del modelo de referencia; solo cambian las filas.

Las variantes de anchura reducida se generan mediante PCA sobre las 16.000 filas de referencia, centradas, con SVD completa y semilla 42, tomando 32 o 16 componentes. Las variantes de precisión se generan por codificación directa: F16 con redondeo a par más cercano, e INT8 simétrico con escala `max(abs)/127` (el valor -128 no se usa), ya sea con una escala por tabla o con una escala por fila (una fila de ceros tiene escala 0). Cada carpeta incluye `recipe.json` con el error vectorial frente a la tabla F32 del mismo ancho, y `reference.json` con identificadores de token y vectores para comprobaciones en host y dispositivo.

La innovación técnica principal es el formato de imagen `esp-agent-pack` versión 2 (little-endian, campos u32, con offsets alineados y relleno de ceros), que permite almacenar directamente en firmware las tablas cuantizadas sin necesidad de decodificarlas a F32 en tiempo de ejecución. Las imágenes F32 usan la versión 1 del formato, la que escribe hoy `esp-agent-pack`.

## Capacidades

- Generación de embeddings estáticos de texto en inglés para búsqueda semántica, similitud y clasificación.
- Inferencia sin atención ni cómputo autoregresivo: cada token se resuelve con una búsqueda en tabla, lo que permite ejecución en microcontroladores.
- Variantes de precisión intercambiables (F32, F16, INT8 con escala por tabla o por fila) con el mismo tokenizador y vocabulario.
- Variantes de anchura reducida (64, 32, 16 dimensiones) para ajustar el consumo de memoria a la RAM disponible.
- Imágenes binarias listas para flashear en firmware, con cabecera que describe `vocab_size`, `dim`, `dtype`, `scale_mode` y offsets.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en dispositivos ESP32-S3: usar la variante `d64-int8-row` (1.332.152 bytes empaquetados, estimación de firmware de 1.553.904 bytes) para indexar y recuperar frases cortas en inglés sin conexión a red.
- Clasificación de comandos de voz o texto en firmware: comparar el embedding de una entrada con prototipos precalculados usando similitud coseno, con la variante `d16-f16` (756.152 bytes empaquetados) cuando la RAM sea crítica.
- Detección de intenciones en asistentes domésticos locales: el modelo permite mapear utterances a intenciones predefinidas con una tabla de embeddings de 64 dimensiones en INT8, reduciendo el firmware en un 69,3 % frente a F32.
- Enrutamiento de consultas en pasarelas IoT: decidir a qué servicio enviar un mensaje corto comparando su embedding con centroides de categorías, usando la variante `d32-int8-table` (756.156 bytes empaquetados).
- Filtrado de spam o duplicados en registros de sensores: calcular similitud entre descripciones de eventos y umbrales predefinidos, con la variante `d64-f16` (2.292.152 bytes) si se prioriza fidelidad sobre ahorro.
- Validación de pipelines de cuantización en laboratorio: usar `reference.json` y `recipe.json` para verificar en host y en dispositivo que la decodificación de `packed.bin` coincide con `model.safetensors`, antes de adoptar el formato v2 en producción.
- Investigación sobre compromiso precisión-calidad: comparar el error vectorial de cada variante frente a la referencia F32 para decidir qué combinación de ancho y precisión es aceptable en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo. La model card sí reporta métricas de tamaño y ahorro:

| Variante | Empaquetado (bytes) | Firmware (estimación host) | Ahorro frente a referencia |
|---|---:|---:|---:|
| `d64-f32` (referencia) | 4.340.136 | 4.561.888 | — |
| `d64-f16` | 2.292.152 | 2.513.904 | 47,2 % |
| `d64-int8-table` | 1.268.156 | 1.489.908 | 70,8 % |
| `d64-int8-row` | 1.332.152 | 1.553.904 | 69,3 % |
| `d32-f32` | 2.292.136 | 2.513.888 | 47,2 % |
| `d32-f16` | 1.268.152 | 1.489.904 | 70,8 % |
| `d32-int8-table` | 756.156 | 977.908 | 82,6 % |
| `d32-int8-row` | 820.152 | 1.041.904 | 81,1 % |
| `d16-f32` | 1.268.136 | 1.489.888 | 70,8 % |
| `d16-f16` | 756.152 | 977.904 | 82,6 % |

La model card indica que la cifra de firmware es una estimación en host: parte de la imagen medida del ESP32-S3 de la referencia (4.561.888 bytes) sustituyendo el modelo empaquetado, y no se compiló. Sobre calidad, el estudio concluye que F16 e INT8 con escala por fila mantienen la calidad de la tabla F32 a 64 dimensiones, mientras que INT8 con escala por tabla y las reducciones de anchura por PCA no lo hacen; no se aportan cifras numéricas de esa pérdida en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para memoria de microcontrolador. Las imágenes empaquetadas van de 756.152 bytes (`d16-f16`) a 4.340.136 bytes (`d64-f32`).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU y en microcontroladores. Para evaluación en host, cualquier CPU es suficiente.
- Cabe en GPU de consumo: sí, con enorme holgura (menos de 5 MB de pesos), pero ese no es su objetivo.
- Despliegue: firmware propio mediante el formato `esp-agent-pack` (versión 1 para F32, versión 2 propuesta para F16 e INT8); en host, la librería `model2vec` con los `model.safetensors` decodificados a F32.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser una búsqueda en tabla sin atención, la latencia por token depende del coste de acceso a memoria del dispositivo, no del cómputo.
- Hardware de referencia: ESP32-S3, con una imagen medida de 4.561.888 bytes para la variante F32 de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `veeso/usem-lab-embedded-en-precision-width` | Embeddings estáticos Model2Vec, estudio | 64, 32, 16 | No aplica | MIT | Hugging Face (0 descargas) |
| `veeso/usem-lab-potion-2m-embedded-en` (modelo base) | Embeddings estáticos Model2Vec | 64 (referencia) | No aplica | No disponible en la información | Hugging Face |
| Otros modelos Model2Vec de propósito general | Embeddings estáticos | Variable | No aplica | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada, por lo que no es posible comparar rendimiento de recuperación frente a otros modelos de embeddings.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona, no soporta tool calling ni agentes. Cualquier uso que espere esas capacidades es un error de categoría.
- Solo inglés: el vocabulario y el tokenizador están adaptados a inglés; el rendimiento en otros idiomas no está caracterizado.
- Es un estudio, no un lanzamiento: la model card lo declara explícitamente y lo vincula al issue `veeso/esp-agent#84`. No hay garantía de mantenimiento ni de estabilidad del formato v2, que está marcado como propuesto.
- Las cifras de firmware son estimaciones en host y no se compiló la imagen; el consumo real en el ESP32-S3 puede diferir.
- INT8 con una sola escala por tabla y las reducciones de anchura por PCA no conservan la calidad de la referencia a 64 dimensiones según el estudio; usarlas en producción requiere validación propia.
- Riesgo de sesgos y alucinación: al ser embeddings estáticos, no alucina texto, pero hereda los sesgos del corpus con el que se entrenó el modelo base, no documentados en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base, que no se detalla en la información proporcionada.
- Sin descargas ni likes: no hay evidencia de uso en producción ni de validación por terceros.
- El repositorio figura con tamaño 0.0 GB en Hugging Face, lo que puede indicar que los artefactos no están completamente subidos o que el tamaño se redondea; conviene verificar los ficheros antes de depender de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-embedded-en-precision-width
- Modelo base: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Carpeta de referencia del modelo base: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en/tree/24153ed1a280396342271b3163d1174b1764e4cb
- Issue del estudio: https://github.com/veeso/esp-agent/issues/84
- Dataset de splits: https://huggingface.co/datasets/veeso/usem-lab-en-splits
- Web del autor (sin relación técnica verificada con el modelo): https://veeso.ai/
