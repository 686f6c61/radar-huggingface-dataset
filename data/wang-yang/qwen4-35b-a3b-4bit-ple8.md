# wang-yang/Qwen4-35B-A3B-4bit-ple8

## Resumen

Qwen4-35B-A3B-4bit-ple8 es una variante experimental del checkpoint cuantizado a 4 bits de Qwen4-35B-A3B, un modelo multimodal de tipo imagen-texto a texto desarrollado por el equipo Qwen de Alibaba. La modificación, publicada por el usuario wang-yang, no re-cuantiza ningún tensor: sustituye únicamente la tabla de embeddings n-gram del PLE (layer 1) del checkpoint de 4 bits por la versión de 8 bits procedente del checkpoint de 8 bits del mismo modelo. Todo lo demás es una copia byte a byte del repositorio original de 4 bits.

El modelo base emplea una arquitectura MoE (mixture of experts) con 35B parámetros nominales y 3B activos por token, e incorpora un codificador visual, lo que lo sitúa en la categoría de modelos multimodales eficientes. La innovación de esta ficha es puramente de empaquetado: aprovecha que la tabla n-gram se puede transmitir desde el SSD sin cargarse en RAM, de modo que aumentar su precisión de 4 a 8 bits cuesta espacio en disco (40 GB frente a 30 GB) pero no memoria ni velocidad de decodificación.

Es relevante para desarrolladores que trabajan con MLX en Apple Silicon y quieren preservar la calidad de los embeddings n-gram sin penalizar el rendimiento de inferencia. El checkpoint declara licencia Apache 2.0 y requiere runtimes específicos (Splash u oMLX) que soporten el offload de la tabla n-gram desde SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (imagen-texto a texto) con PLE (n-gram embedding table) |
| Parametros totales | 55.964.573.296 (~56B, segun safetensors) |
| Parametros activos | ~3B (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine grupo 64 (resto del modelo); 8-bit affine grupo 64 (tabla n-gram PLE); router y vision encoder en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards `model-ple8-{00..15}-of-16.safetensors`), libreria MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, complementado con un codificador visual que habilita la modalidad imagen-texto a texto. Una particularidad destacable es la presencia de una tabla de embeddings n-gram (PLE) en la capa 1, con unos 160 millones de filas por 128 dimensiones, que actúa como memoria léxica de gran tamaño. El checkpoint original de 4 bits almacena esta tabla como 16 subtablas por cabeza (`model.layers.1.ple.ple_embedding.ngram_embedding.{0..15}`) con recuentos de filas primos entre 10.000.019 y 10.000.339, sumando 160.003.086 filas.

Esta variante concreta no aporta entrenamiento nuevo: es un reempaquetado. La tabla de 8 bits del checkpoint de 8 bits (128 shards de 1.250.028 filas cada uno, equivalentes a las 16 tablas concatenadas más 498 filas de padding) se recorta de nuevo en las 16 subtablas por cabeza y se verifica byte a byte contra el origen. La similitud coseno entre las filas de 8 bits y las de 4 bits tras des-cuantizar es de 0,994 a 0,997. El `config.json` añade overrides por módulo (`group_size: 64`, `bits: 8`, `mode: affine`) para las 16 tablas tanto en `quantization` como en `quantization_config`. El checkpoint conserva el codificador visual y no incluye la cabeza MTP.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta textual (pipeline image-text-to-text).
- Razonamiento y matemáticas (heredado del modelo base, sin datos específicos publicados).
- Generación de código (capacidad presumible del modelo base, no verificada en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo thinking: la model card menciona que el KV cache en bf16 con `--cached-states exact` sirve de protección contra bucles de razonamiento (thinking loops), lo que implica la existencia de etiquetas think en el modelo base.
- Memoria léxica n-gram de alta precisión (8 bits) para mejorar la coherencia en la generación.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está pensado para ejecutarse en Macs con MLX, aprovechando el offload de la tabla n-gram desde SSD para mantener el consumo de RAM en torno a 23 GB en un M3 Max de 64 GB. Adecuado para desarrolladores que quieren un modelo multimodal grande en hardware de consumo Apple.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos de descripción de imágenes, extracción de información de capturas o documentos escaneados, con la ventaja de correr en local.
- Evaluación de calidad de embeddings n-gram: investigadores que estudian el impacto de la precisión de la tabla PLE pueden comparar este checkpoint (8 bits) con el de 4 bits manteniendo idéntico el resto de pesos, aislando la variable.
- Servicio de chat con decodificación especulativa: la model card reporta unos 186 tok/s de media en cuatro prompts cortos con Splash 1.8.0, lo que lo hace viable para servidores de inferencia interactiva en un solo equipo.
- Investigación sobre cuantización selectiva: caso de estudio de cómo cuantizar por módulo (8 bits solo en la tabla n-gram, 4 bits en el resto) sin re-cuantizar tensores, útil para quienes diseñan pipelines de compresión.
- Despliegue con oMLX en modo mmap: para entornos donde la RAM es escasa, la tabla se lee desde disco; útil en estaciones de trabajo con 32-64 GB que necesitan ejecutar un MoE multimodal de 35B.
- Generación de código asistida en local (si el modelo base lo soporta): integrable en editores o pipelines mediante el servidor de Splash, sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una medida de velocidad: 186 tok/s de media con decodificación especulativa en un M3 Max de 64 GB con Splash 1.8.0, frente a 180 tok/s del checkpoint de 4 bits original (la diferencia se atribuye al texto de salida distinto, no al rendimiento del motor).

## Requisitos de hardware

- VRAM/RAM estimada: el motor ocupa unos 23 GB en un M3 Max de 64 GB con Splash. La tabla n-gram (unos 20 GB) se transmite desde SSD y no se carga en memoria si el runtime lo soporta.
- Espacio en disco: 40 GB para el repositorio (frente a ~30 GB del checkpoint de 4 bits).
- GPU recomendadas: Apple Silicon (M3 Max 64 GB probado). No hay datos de funcionamiento en GPU NVIDIA.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 32-64 GB de memoria unificada; en NVIDIA no hay datos publicados.
- Opciones de despliegue: Splash 1.8.0 (recomendado, con `--kv-format bf16 --cached-states exact`), oMLX (con SSD N-gram Offload y Trust Remote Code activados), mlx-lm (rama `qwen4_exp`, commit `3c5fda5c`; requiere filtrar las claves `model.vision_tower.*` para carga estricta solo texto).
- Latencia y throughput: ~186 tok/s con decodificación especulativa en M3 Max 64 GB (Splash 1.8.0).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-ple8 (este) | ~56B | ~3B | no disponible | Apache 2.0 | MLX, safetensors |
| mlx-community/Qwen4-35B-A3B-4bit | ~56B | ~3B | no disponible | Apache 2.0 | MLX, safetensors |
| mlx-community/Qwen4-35B-A3B-8bit | ~56B | ~3B | no disponible | Apache 2.0 | MLX, safetensors |
| Qwen/Qwen4-35B-A3B (original) | ~56B | ~3B | no disponible | Apache 2.0 | safetensors |

La diferencia entre las tres variantes MLX es exclusivamente la precisión de cuantización: la de 4 bits ocupa ~30 GB, la de 8 bits ~40-60 GB, y esta variante híbrida 40 GB con tabla n-gram a 8 bits. No se dispone de datos de rendimiento comparativo entre ellas más allá de la velocidad reportada.

## Limitaciones y advertencias

- Checkpoint experimental con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni garantías de mantenimiento.
- Requiere runtimes muy específicos (Splash u oMLX) para aprovechar el offload de la tabla n-gram; en otros runtimes la tabla de 20 GB se cargaría en RAM y podría agotar la memoria.
- La carga estricta solo texto en mlx-lm falla porque las claves del vision tower no se filtran automáticamente; hay que eliminarlas manualmente.
- Riesgo de bucles de razonamiento si se cuantiza el KV cache; la model card recomienda mantenerlo en bf16 con `--cached-states exact`.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- Sesgos y alucinaciones: no hay información específica publicada para este checkpoint; hereda los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero al ser una modificación de pesos de un modelo base, conviene verificar las condiciones del modelo original Qwen4-35B-A3B.
- La generación con oMLX no fue probada por el autor; solo se verificó la carga perezosa.
- El rendimiento medido (186 tok/s) corresponde a un único hardware (M3 Max 64 GB) y a cuatro prompts cortos; no es representativo de cargas largas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/wang-yang/Qwen4-35B-A3B-4bit-ple8
- Checkpoint base de 4 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Checkpoint base de 8 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-8bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
