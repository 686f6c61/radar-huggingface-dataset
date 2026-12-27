# tonimartir/Qwen4-35B-A3B-ngram-lowbit-QEngine

## Resumen

Repositorio de cuantización de la tabla de embeddings n-gram (PLE) del modelo Qwen/Qwen4-35B-A3B, publicada en formato compatible con el motor de inferencia QEngine (versión 1.7.3 o superior). Lo publica el usuario tonimartir y no es, en sentido estricto, un modelo completo: contiene únicamente la tabla n-gram original reconstruida y cuantizada a 4 y 6 bits, pensada para sustituir la tabla INT8 de 20,8 GB de un checkpoint QEngine de Qwen4-35B-A3B y reducir así el pico de memoria RAM hasta unos 11,5 GB (4 bits) o 15,7 GB (6 bits).

El objetivo práctico es permitir la ejecución del modelo base en equipos con 32 o 48 GB de RAM sin penalizar en exceso la calidad. El autor de QEngine recomienda la variante de 6 bits, con un error medio por fila del 2,7 % frente a la tabla INT8 y una divergencia KL que, en el modelo Qwen3.8-Flash-Next, queda dentro del ruido; la de 4 bits presenta un error del 9,1 % y una KL mediblemente peor.

Es relevante para desarrolladores que quieran ejecutar DeQwen4-35B-A3B (arquitectura MoE de 35B parámetros totales y 3B activos, según el identificador) en hardware consumer o estaciones con GPU de 24 GB, donde el cuello de botella no es el modelo sino la tabla n-gram. La licencia es Apache 2.0, heredada del modelo original de Qwen (Alibaba Cloud).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuantizacion de tabla de embeddings n-gram (PLE) del modelo base Qwen/Qwen4-35B-A3B (MoE segun identificador) |
| Parametros totales | 35B (segun ID: Qwen4-35B-A3B) |
| Parametros activos | 3B (segun ID: Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (q4g32: escala fp16 por cada 32 valores), 6 bits (q6: escala fp16 por fila), origen en INT8 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (modelo original de Qwen, Alibaba Cloud); QEngine: MIT (bpx03) |
| Formato de pesos | safetensors (ngram_q4g32.safetensors 11,5 GB; ngram_q6.safetensors 15,7 GB) |
| Tamano del repo | 27,2 GB |
| Tipo de artefacto | Tabla n-gram (no modelo completo): sustituye a la tabla INT8 de 20,8 GB |
| Error medio por fila vs INT8 | 9,1 % (4 bits) / 2,7 % (6 bits) |

## Arquitectura y entrenamiento

El artefacto no contiene un modelo entrenado, sino la cuantizacion de una componente del Qwen4-35B-A3B: la tabla de embeddings n-gram, también llamada tabla PLE. El proceso tiene dos pasos: la tabla BF16 del modelo original se convierte a INT8 con `tools/convert_ngram_int8.py` de QEngine; después, esa tabla INT8 se cuantiza a 4 y 6 bits con `tools/convert_ngram_lowbit.py` de QEngine 2.7.1, incluyendo su búsqueda de clip y verificación con `--verify 64`. La tabla INT8 de origen se validó frente a la conversión de la original: 1 024 000 filas comprobadas (8 000 de cada uno de los 128 shards), todas idénticas.

No hay entrenamiento adicional ni modificación de ningún otro peso: el artefacto solo reemplaza la tabla n-gram. La variante de 6 bits usa una escala fp16 por fila (15,7 GB); la de 4 bits, una escala fp16 por cada 32 valores (11,5 GB). El repositorio no documenta la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF/DPO, ni el número de tokens vistos durante el preentrenamiento, ya que esa información pertenece a la model card original de Qwen/Qwen4-35B-A3B, fuera de los datos disponibles.

## Capacidades

- Generación de texto y parámetros básicos del modelo base Qwen4-35B-A3B (hereda capacidades del modelo original, no evaluadas aquí).
- Sustitución de la tabla n-gram INT8 por una de 4 bits (11,5 GB) o 6 bits (15,7 GB) para reducir el uso de RAM.
- Selección de variante mediante la variable de entorno `FLASH_NGRAM=q4g32` o `FLASH_NGRAM=q6` en el servidor QEngine.
- Compatibilidad con QEngine 1.7.3 o superior (formato de tabla n-gram).
- No incluye tool calling, agentes, visión, audio ni thinking mode de forma independiente: esos comportamientos dependen del modelo base y no se documentan en la tarjeta.
- No es un modelo ejecutable por sí solo: requiere un checkpoint QEngine de Qwen4-35B-A3B.

## Casos de uso

- Ejecución de Qwen4-35B-A3B en equipos con 32 GB de RAM: al reemplazar la tabla INT8 de 20,8 GB por la de 4 bits (11,5 GB), el modelo puede cargarse en máquinas que antes no tenían memoria suficiente para la tabla.
- Ejecución en equipos con 48 GB de RAM priorizando calidad: la variante de 6 bits (15,7 GB, error del 2,7 %) mantiene la huella por debajo del límite mientras conserva fidelidad cercana al INT8.
- Despliegue en una estación con RTX 3090 y 32 GB de RAM: el autor documenta 8 738 tokens/s prefill con la tabla de 4 bits en RAM tras leer el fichero completo una vez.
- Inferencia local de larga duración en Windows: el servidor QEngine mapea la tabla desde disco; tras la primera lectura completa no se producen esperas de disco en prompts largos.
- Integración en pipelines de evaluación de calidad de cuantizaciones: `ngram_q4g32.safetensors` y `ngram_q6.safetensors` permiten comparar el impacto de 4 vs 6 bits en tareas concretas antes de decidir la variante de producción.
- Ahorro de memoria en servidores con múltiples instancias del modelo: reducir la tabla de 20,8 GB a 11,5–15,7 GB permite más procesos concurrentes por nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para Qwen4-35B-A3B con estas tablas. Sí se documentan dos métricas:

| Metrica | Valor |
|---|---|
| Error medio por fila vs tabla INT8, q4g32 (4 bits) | 9,1 % |
| Error medio por fila vs tabla INT8, q6 (6 bits) | 2,7 % |
| KL next-token en Qwen3.8-Flash-Next, tabla 4 bits | 0,1268 |
| KL next-token en Qwen3.8-Flash-Next, tabla 6 bits | 0,1142 (INT8: dentro del ruido) |
| Throughput prefill (RTX 3090, 32 GB RAM, tabla 4 bits, 100 000 tokens nuevos) | 8 738 tokens/s |

La calidad de las tablas en Qwen4-35B-A3B, según la tarjeta, no se ha medido.

## Requisitos de hardware

- RAM estimada para inferencia: 11,5 GB (tabla 4 bits) o 15,7 GB (tabla 6 bits) solo para la tabla n-gram, más el resto de pesos del checkpoint QEngine de Qwen4-35B-A3B.
- Objetivo declarado: equipos con 32 GB o 48 GB de RAM.
- GPU recomendadas: RTX 3090 (24 GB VRAM, usada por el autor para medir el throughput); no se han publicado otras referencias (A100, H100, RTX 4090).
- Cabida en GPU consumer: el rendimiento medido fue en una RTX 3090; el peso total del modelo no está en este repo, por lo que la viabilidad depende del checkpoint QEngine del modelo base.
- Motores de despliegue: QEngine 1.7.3 o superior (selector `FLASH_NGRAM`). No se documentan vLLM, llama.cpp, Ollama ni TGI, porque este artefacto no es un modelo GGUF/safetensors estándar.
- Latencia y throughput: 8 738 tokens/s en prefill con 100 000 tokens nuevos en una RTX 3090 y 32 GB de RAM con tabla 4 bits en memoria; no se menciona velocidad de generación.
- Advertencia de rendimiento en Windows: leer el fichero completo tras arrancar el servidor, porque QEngine lo mapea desde disco y hasta esa lectura los prompts nuevos esperan al disco.

## Comparativa con modelos similares

| Artefacto | Base | Tamano | Error vs INT8 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ngram_q4g32.safetensors | Qwen4-35B-A3B | 11,5 GB | 9,1 % | Apache 2.0 | En este repo |
| ngram_q6.safetensors | Qwen4-35B-A3B | 15,7 GB | 2,7 % | Apache 2.0 | En este repo |
| Tabla n-gram INT8 original | Qwen4-35B-A3B | 20,8 GB | 0 % (referencia) | Apache 2.0 | En el checkpoint QEngine |
| Tabla n-gram BF16 original | Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | En Qwen/Qwen4-35B-A3B |

No se han identificado repositorios equivalentes de tablas n-gram cuantizadas para otros modelos de la categoría en la información disponible.

## Limitaciones y advertencias

- Este repositorio no contiene un modelo completo: solo son tablas n-gram sustituibles; sin un checkpoint QEngine del modelo base no puede ejecutarse nada.
- La calidad de las tablas cuantizadas en Qwen4-35B-A3B no se ha medido; las cifras de KL publicadas (0,1268 y 0,1142) corresponden a Qwen3.8-Flash-Next.
- La tabla de 4 bits tiene un error medio por fila del 9,1 %, marcadamente superior al 2,7 % de la de 6 bits; el autor de QEngine recomienda la de 6 bits.
- En Windows, hasta leer el fichero completo tras arrancar el servidor, los prompts nuevos largos esperan al disco.
- Requiere QEngine 1.7.3 o superior; versiones anteriores no reconocen el formato.
- Licencia Apache 2.0 heredada del modelo original de Qwen (Alibaba Cloud); QEngine y sus herramientas son MIT (bpx03). El repositorio es no oficial y no está afiliado ni respaldado por Qwen ni por bpx03.
- No se publican idiomas soportados, longitud de contexto ni composición del entrenamiento; las sesgos, alucinaciones y capacidades efectivas dependen del modelo base, no de este artefacto.
- El repo pesa 27,2 GB (incluye ambas tablas y metadatos); prever espacio en disco adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tonimartir/Qwen4-35B-A3B-ngram-lowbit-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Motor QEngine: https://github.com/bpx03/QEngine
