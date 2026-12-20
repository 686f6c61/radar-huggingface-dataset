# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen

Xylolabs/Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, preparada por Xylolabs para su ejecucion en Apple Silicon mediante `mlx-lm` y `oMLX`. El modelo base emplea una arquitectura hibrida de atencion lineal y atencion dispersa (sparse attention) con embeddings n-gram, disenada para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. El sufijo A3B indica una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la serie Qwen4 en equipos Mac con memoria unificada, algo impracticable con los pesos BF16 originales. El repositorio ocupa 35,7 GB e incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB) para decodificacion especulativa. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y atencion dispersa, mas embeddings n-gram (familia Qwen4) |
| Parametros totales | 35B (segun nomenclatura A3B del modelo base; recuento no verificado) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; recuento no verificado) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo base; en esta cuantizacion MLX se documentan configuraciones practicas de 32K, 128K y 256K segun memoria |
| Tipos de cuantizacion | 4 bits (MLX); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | No disponible (la model card menciona evaluacion en coreano, codigo y prosa, pero no lista idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` para el drafter MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B pertenece a la arquitectura Qwen4, que combina atencion lineal con atencion dispersa para reducir el coste de cache y acelerar la inferencia en secuencias largas. Incorpora embeddings n-gram para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. La nomenclatura A3B corresponde a un modelo MoE con unos 35B parametros totales y unos 3B activos por token. La model card del modelo base menciona entrenamiento orientado a capacidades agenticas de largo horizonte y a codigo, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

Esta cuantizacion concreta ha sido producida por Xylolabs convirtiendo los pesos de texto a MLX y aplicando cuantizacion de 4 bits, con un drafter MTP de 8 bits anadido el 20 de diciembre de 2026. El drafter contiene 76 tensores `mtp.*` extraidos de la revision `e45bb9529f` del modelo base y se emplea para decodificacion especulativa en `oMLX`. La model card original indica que el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, mientras que esta version MLX requiere `mlx >= 0.32.5` y `mlx-lm` con soporte para Qwen4 (PR #2140).

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles y otros idiomas (no se detalla la lista oficial).
- Capacidades de codigo, incluyendo codigo para tareas visuales segun la model card del modelo base.
- Procesamiento de imagen y texto (`image-text-to-text` en el pipeline tag del repositorio), aunque la cuantizacion se describe como "text-only MLX 4-bit", por lo que la parte multimodal puede no estar operativa en esta variante.
- Soporte para tareas agenticas de largo horizonte y razonamiento multi-paso, segun la documentacion de Qwen4.
- Decodificacion especulativa mediante drafter MTP de 8 bits (solo en `oMLX` con `mtp_enabled = true`).
- Ventana de contexto nativa de hasta 1.000.000 de tokens en el modelo base; en la practica limitada por la memoria unificada disponible.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente local en Mac para desarrollo: ejecutar el modelo con `mlx-lm` o `oMLX` en un Mac Studio de 64 GB o mas permite tener un asistente de codigo y texto sin conexion, con contexto de 32K a 256K tokens segun la memoria disponible.
- Analisis de documentos largos: la ventana nativa de hasta 1M tokens del modelo base, combinada con atencion lineal y dispersa, permite resumir o consultar repositorios, contratos o libros completos en un solo prompt (limitado por la memoria del equipo).
- Prototipado de agentes de largo horizonte: el modelo base esta optimizado para tareas agenticas sostenidas, por lo que puede usarse en Mac para desarrollar y depurar flujos multi-paso antes de desplegarlos en infraestructura mayor.
- Evaluacion de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con metricas KL y top-1 frente a BF16, lo que lo convierte en un caso practico para estudiar el impacto de la cuantizacion de 4 bits en modelos MoE.
- Generacion de codigo en local: con el drafter MTP activado en `oMLX`, se puede acelerar la generacion de codigo en tareas de autocompletado o refactorizacion en equipos Apple Silicon.
- Investigacion en inferencia eficiente: util para reproducir mediciones de divergencia KL y aceptacion MTP en WikiText-2, Chat y conjuntos held-out (coreano, codigo y prosa) sin necesidad de GPUs dedicadas.
- Despliegue de bajo coste en estaciones de trabajo Mac: para equipos con 128 GB o 256 GB de memoria unificada, permite servir el modelo con contextos de 128K o 256K en un entorno de desarrollo interno.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de cuantizacion frente a la referencia BF16 en `mlx-lm` (WikiText-2 con 80 chunks, Chat con 40 chunks y held-out con 40 chunks), no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 35,7 GB; se necesita memoria unificada libre suficiente para los pesos mas la cache KV. La model card indica que en un Mac de 48 GB hay que elevar el limite de memoria de la GPU en macOS.
- Configuraciones recomendadas por el autor:
  - MacBook Pro / Mac mini M4 o M5 Max con 48 GB: ejecutable con el limite de memoria GPU elevado.
  - MacBook Pro / Mac Studio M4 o M5 Max con 64 GB: contexto de 32K.
  - Mac Studio M5 Max con 128 GB: contexto de 128K.
  - Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- GPU no Apple: no disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y la PR #2140) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para usar el drafter MTP.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo; la model card menciona metricas de aceptacion MTP en `BENCHMARKS.md`, pero no se incluyen en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | 35B totales / ~3B activos | Hasta 1M en base; 32K-256K practico en MLX | 4 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 35B totales / ~3B activos | Igual que el anterior | 8 bits MLX (60,26 GB) | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 1M nativo | BF16 | Apache 2.0 | Hugging Face (Transformers, vLLM, SGLang) |
| Xylolabs/Qwen4-35B-A3B-MLX-3bit | 35B totales / ~3B activos | Igual que el anterior | 3 bits MLX (28,67 GB) | Apache 2.0 | Hugging Face (MLX) |

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce divergencia respecto a BF16: KL de 0,053613 en WikiText-2 y 0,063852 en held-out, con top-1 del 90,36% y 91,72% respectivamente. Para tareas sensibles a precision puede ser preferible la variante de 6 u 8 bits.
- La model card describe esta variante como "text-only MLX 4-bit", aunque el pipeline tag sea `image-text-to-text`; conviene verificar si las capacidades multimodales del modelo base estan operativas.
- Requiere versiones especificas de software (`mlx >= 0.32.5` y una PR concreta de `mlx-lm`), lo que puede complicar la reproducibilidad en entornos gestionados.
- El contexto maximo practico depende de la memoria unificada del equipo; en 48 GB hay que ajustar el limite de memoria GPU de macOS y el contexto disponible sera reducido.
- El recuento de parametros (35B totales, ~3B activos) proviene de la nomenclatura del modelo base y no ha sido verificado en el repositorio.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los avisos del modelo base Qwen4-35B-A3B por si anaden condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Archivos de benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/accuracy-by-size.csv
