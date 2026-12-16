# sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ6h-mtp es un checkpoint cuantizado en formato oQh (trellis, version 2) de 6 bits del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino orientado a razonamiento eficiente sobre Qwen/Qwen4-35B-A3B. Lo publica el usuario sprisa en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante oMLX (version 0.8.6rc2 o superior), no siendo compatible con mlx-lm, mlx-vlm ni versiones anteriores de oMLX.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B (35.038B parametros logicos en el lenguaje, con 3B activos segun el sufijo A3B del nombre base) e incluye ademas la tabla de embeddings n-gram (20.480B parametros logicos), el codificador de vision (0.447B) y la cabeza de prediccion multi-token MTP (0.859B), lo que habilita decodificacion especulativa Lightning MTP en oMLX. El pipeline declarado es image-text-to-text, por lo que cubre tareas multimodales de imagen y texto.

Su relevancia practica radica en el ahorro de memoria: con la opcion SSD N-gram Offload activada, los pesos en memoria rondan los 30.6 GB, ya que la tabla n-gram de 17.9 GB puede permanecer en SSD leyendo solo las filas necesarias por token. La cuantizacion efectiva es de 6.741 bits por peso (6.834 incluyendo la tabla n-gram), con un plan de bits ajustado sobre las sensibilidades del propio fine-tune y no del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con embeddings n-gram, vision encoder y cabeza MTP |
| Parametros totales | 56.823B logicos en el checkpoint completo (35.038B en el modelo de lenguaje) |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere 3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh trellis 6-bit (formato oQh v2), afin 6-bit grupo 64, afin 8-bit grupo 64 y 128, BF16, MTP a 8-bit, tabla n-gram afin 6-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria mlx (requiere oMLX >= 0.8.6rc2) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con 35.038B parametros logicos en el modelo de lenguaje y 3B activos segun la denominacion A3B. Sobre esa base, el checkpoint anade una tabla de embeddings n-gram de 20.480B parametros logicos (17.920 GB en disco), un codificador de vision de 0.447B y una cabeza de prediccion multi-token (MTP) de 0.859B que permite decodificacion especulativa. El ajuste fino original (Swift) fue entrenado y evaluado con esfuerzo de razonamiento `xhigh`, segun indica la model card.

La cuantizacion se realizo con oQ en oMLX v0.8.6rc2, nivel oQ6 y precision oQh, partiendo de los pesos BF16 de ukisai/Swift-Qwen4-35B-A3B. La sensibilidad se midio sobre ukisai/Swift-Qwen4-35B-A3B-MLX-8bit, de modo que el plan de bits sigue los pesos del fine-tune y no los del modelo base. La calibracion uso la matriz de importancia oQe del conjunto `oqe_code_multilingual`, con 384 muestras de 512 tokens, y 31.473 de 31.488 expertos enrutados estuvieron activos durante la calibracion (99.95%). La cabeza MTP se mantiene a 8 bits; dado que Swift conserva la cabeza MTP del modelo base sin cambios, la tasa de aceptacion del borrador puede ser algo inferior a la del base. Los bloques MoE completos promovidos a 8 bits son las capas 13, 17, 21, 22, 23, 25 y 26 (frente a 17, 22, 23, 25, 26, 33 y 36 en un build oQ6h del base).

## Capacidades

- Generacion de texto y razonamiento en modo `xhigh`, orientado a eficiencia de razonamiento segun el fine-tune Swift.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision incluido en el checkpoint.
- Decodificacion especulativa mediante cabeza MTP (Lightning MTP en oMLX).
- Embeddings n-gram con offload a SSD para reducir la memoria residente.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el conjunto de calibracion se llama `oqe_code_multilingual`, pero no se detallan los idiomas soportados).
- Modo thinking: la model card menciona esfuerzo de razonamiento `xhigh`, sin detallar etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para oMLX en Macs con memoria unificada, donde el offload de la tabla n-gram a SSD permite cargar el modelo en torno a 30.6 GB de pesos en memoria mas KV cache y buffers.
- Razonamiento multimodal: al incluir el codificador de vision y el pipeline image-text-to-text, sirve para tareas que combinan imagenes y texto con razonamiento encadenado, por ejemplo analisis de capturas o documentos escaneados.
- Decodificacion especulativa en produccion local: la cabeza MTP integrada acelera la generacion en oMLX al proponer tokens borrador, reduciendo la latencia por token frente a decodificacion autoregresiva estandar.
- Evaluacion de cuantizacion de alta precision: el checkpoint incluye el informe `oq_imatrix_report.json` y un plan de bits detallado, util para investigar el impacto de la cuantizacion trellis de 6 bits sobre un MoE de 35B.
- Experimentacion con embeddings n-gram: la tabla n-gram de 20.480B parametros logicos permite estudiar el uso de offload selectivo por filas en escenarios con memoria limitada.
- Prototipado de asistentes de codigo y razonamiento: el conjunto de calibracion `oqe_code_multilingual` y el ajuste orientado a razonamiento sugieren su uso en tareas de codigo, aunque no se publican benchmarks que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo fuente (ukisai/Swift-Qwen4-35B-A3B) para benchmarks y ajustes recomendados.

## Requisitos de hardware

- Pesos en memoria: aproximadamente 30.6 GB con SSD N-gram Offload activado; el checkpoint completo ocupa 48.544 GB (45.210 GiB) en disco.
- KV cache y buffers de ejecucion adicionales no cuantificados en la informacion proporcionada.
- Entorno de ejecucion: exclusivamente oMLX 0.8.6rc2 o superior en Apple Silicon; mlx-lm, mlx-vlm y versiones anteriores de oMLX no pueden cargarlo.
- GPU recomendadas: no disponible (el formato esta orientado a memoria unificada de Apple Silicon, no a GPU NVIDIA).
- Cabe en GPU consumer: no disponible para GPU NVIDIA; en Apple Silicon depende de la memoria unificada disponible, con un minimo practico por encima de los 30.6 GB de pesos mas cache.
- Opciones de despliegue: oMLX con Trust Remote Code activado (obligatorio), SSD N-gram Offload (recomendado) y MTP (para decodificacion especulativa).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp | 56.823B logicos (35.038B LM) | no disponible | oQh trellis 6-bit, 6.834 bits/peso | Apache 2.0 | Hugging Face, solo oMLX >= 0.8.6rc2 |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-MLX-8bit | no disponible | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | BF16 | Apache 2.0 | Hugging Face |

El checkpoint oQ6h reduce el peso del modelo de lenguaje a 27.026 GiB frente a BF16, a costa de requerir oMLX 0.8.6rc2 o superior y Trust Remote Code. Frente al build MLX 8-bit del mismo fine-tune, ofrece menor huella con cuantizacion trellis de 6 bits y plan de bits especifico del fine-tune.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio.
- Incompatible con mlx-lm, mlx-vlm y versiones de oMLX anteriores a 0.8.6rc2; el formato oQh v2 no es portable a otros runtimes.
- La cabeza MTP se mantiene a 8 bits y Swift conserva la MTP del base sin cambios, por lo que la aceptacion del borrador puede ser inferior a la del modelo base.
- La cuantizacion de 6 bits puede degradar la precision respecto a BF16; no se publican benchmarks del checkpoint cuantizado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0, derivada de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud); se deben respetar las condiciones de la licencia del modelo base.
- El recuento de parametros no esta verificado por Hugging Face y no debe usarse para inferir el tamano de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sprisa/Swift-Qwen4-35B-A3B-oQ6h-mtp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Copia MLX 8-bit usada para sensibilidad: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX: https://github.com/jundot/omlx
