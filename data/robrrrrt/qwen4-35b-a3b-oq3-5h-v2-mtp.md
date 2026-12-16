# robrrrrt/Qwen4-35B-A3B-oQ3.5h-v2-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-v2-mtp es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario robrrrrt. Se trata de un checkpoint en formato oQh trellis v2, un esquema propietario de oMLX que almacena la mayoría de los pesos como códigos trellis en lugar de niveles equiespaciados, con el objetivo de conservar más calidad por bit en cuantizaciones agresivas de 3 bits. El checkpoint incluye la torre de visión y la cabeza MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre de 2026.

El modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, capaz de procesar imagen y texto (pipeline image-text-to-text) y con una ventana de contexto declarada de hasta 1.024K tokens. Esta versión cuantizada ocupa 31,8 GB en disco, de los cuales 12,8 GB corresponden a una tabla de embeddings N-gram, y está pensada para ejecutarse en Apple Silicon mediante oMLX 0.8.6rc2 o superior, no en motores MLX estándar como mlx-lm o mlx-vlm.

La relevancia de esta ficha radica en que documenta un artefacto experimental (marcado como beta por el propio autor) producido con un conversor CUDA independiente sobre Linux y NVIDIA H200, sin benchmarks de calidad publicados, y con requisitos de ejecución muy específicos: Trust Remote Code activado, formato oQh v2 y una versión concreta de oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con torre de visión y cabeza MTP; cuantización oQh trellis v2 |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | Hasta 1.024K tokens (límite del modelo); en la práctica limitado por la memoria del Mac (ver tabla de ajuste de memoria) |
| Tipos de cuantizacion | 3-bit efectivo: 4,178 bits/peso de media excluyendo la tabla de embeddings N-gram; 4,474 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato oQh trellis v2 (librería mlx); requiere oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE (mixture of experts) con 35B parámetros totales y 3B activos por token, con soporte multimodal imagen-texto y una cabeza MTP (multi-token prediction) para decodificación especulativa. Esta cuantización concreta no ha sido entrenada: es un proceso de compresión aplicado sobre los pesos bfloat16 de Qwen/Qwen4-35B-A3B en la revisión c93e56b88723044caa5fb44d752795e41f7a0cc8.

La cuantización se realizó con el escritor oQh v2 de oMLX (versión 2 de omlx_oqh) ejecutado en Linux con CUDA sobre una NVIDIA H200 de 140 GiB (driver 580.196.07). El backend CUDA de MLX calculó las matrices de Gram y el error feedback, un helper CUDA ejecutó la búsqueda trellis y las factorizaciones se hicieron en CPU con NumPy. La calibración usó 128 muestras de 512 tokens. Los expertos enrutados se almacenan como códigos trellis oQh v2 (tq_words, signos de rotación y escalas por fila y experto), no en el layout oQh v1. Se usó MLX_ENABLE_TF32=0 para que las matmuls float32 corrieran a precisión completa, por lo que el resultado no es idéntico byte a byte a una conversión hecha en Mac (donde las matmuls usan TF32 en GPUs clase M5).

La cabeza MTP incluida es la versión actualizada que Qwen publicó el 7 de diciembre de 2026 ("Update MTP weights (1207)"); los pesos del modelo principal no cambian con esa actualización. En las pruebas del autor, entre el 77% y el 93% de los tokens propuestos por MTP fueron aceptados. Desactivar MTP ahorra aproximadamente 0,7 GB (medido en el build oQ2h) a costa de velocidad, sin afectar a la calidad de salida.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, con torre de visión incluida en el checkpoint.
- Generación de código: en pruebas informales del autor, resolvió 3 de 4 ejecuciones de un parser de duraciones ISO-8601 con muestreo recomendado y pasó 8 de 10 tareas pequeñas de programación con tests propios.
- Decodificación especulativa mediante cabeza MTP incluida, con tasa de aceptación del 77–93% según el autor.
- Contexto largo: el modelo base admite hasta 1.024K tokens; el KV cache consume unos 2,5 GiB por cada 128K tokens en fp16.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado en el repositorio).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local sobre Apple Silicon: el checkpoint incluye la torre de visión y puede procesar imágenes y texto en un Mac con 48 GB o más, usando oMLX como motor. Es adecuado para prototipos de análisis de documentos o capturas sin enviar datos a la nube.
- Generación de código en un flujo de desarrollo personal: con 170–190 tokens/s en un M5 Max de 48 GB y soporte de contexto largo, sirve para autocompletado, refactorización y escritura de tests en un IDE local, siempre que se acepte la tasa de acierto observada (8/10 en tareas pequeñas).
- Procesamiento de documentos extensos: la ventana de hasta 1.024K tokens permite resumir o extraer información de contratos, informes o libros completos en un Mac de 64 GB o más, con la tabla N-gram en SSD si la memoria es ajustada.
- Experimentación con cuantización trellis: investigadores interesados en comparar oQh v2 frente a oQe u oQh v1 pueden usar este checkpoint como referencia, ya que el autor publica resultados comparativos preliminares entre builds de 3 bits.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite medir tasas de aceptación y ganancias de velocidad en inferencia local, con la opción de desactivarla para comparar.
- Chat multimodal de uso personal con privacidad: al ejecutarse íntegramente en local con oMLX, es apto para conversaciones con imágenes y texto donde no se quiera depender de APIs externas.
- Banco de pruebas de motores MLX: útil para desarrolladores de oMLX que necesiten validar la carga de checkpoints oQh v2 y el soporte de Trust Remote Code en sus builds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay benchmarks de calidad y que las pruebas realizadas son de carga y generación, no de calidad. Los únicos datos de rendimiento son:

| Prueba | Resultado |
|---|---|
| Tamaño cargado en M5 Max (48 GB) | 30,10 GB |
| Velocidad de decodificación (M5 Max, batch 1) | 170–190 tokens/s |
| Parser ISO-8601 (4 ejecuciones, muestreo recomendado) | 3/4 correctas |
| 10 tareas pequeñas de código con tests propios | 8/10 correctas |
| Comparación con oQ3e (Mac, 3-bit) | 2/4 y 8/10 |
| Comparación con oQ3h v1 (Mac, 3-bit) | 1/4 y 8/10 |
| Aceptación de tokens MTP | 77–93% |

El autor advierte que cuatro ejecuciones por build son una muestra pequeña y los resultados son indicativos, no un benchmark.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 31,8 GB en disco (30,10 GB cargado en oMLX), de los cuales 12,8 GB son la tabla de embeddings N-gram. El KV cache consume unos 2,5 GiB por cada 128K tokens en fp16.
- Ajuste en Apple Silicon (con el guard de memoria "balanced" de oMLX): no cabe en 24 GB; en 36 GB solo con la tabla N-gram en SSD (154K tokens al 2/3 del límite, 295K al 75%); en 48 GB caben 79K tokens con la tabla en RAM o 719K con la tabla en SSD; en 64 GB, 644K en RAM o 1.024K en SSD; en 96 GB y 128 GB, 1.024K completos en ambos casos.
- GPU recomendadas: no hay datos de ejecución en GPUs de consumo. El checkpoint se generó en una NVIDIA H200 (140 GiB), pero la inferencia probada es en Apple M5 Max (48 GB) con oMLX. No se ha verificado su funcionamiento en RTX 4090, A100 ni H100.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior (con Trust Remote Code activado y el paquete xgrammar). Stock mlx-lm y mlx-vlm no pueden cargar el formato oQh v2. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 170–190 tokens/s de decodificación en M5 Max de 48 GB con batch 1; la decodificación es "unos pocos por ciento más lenta" que oQe según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-v2-mtp (este) | 35B totales / 3B activos | Hasta 1.024K (limitado por RAM) | oQh trellis v2, safetensors | Apache 2.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.024K | bfloat16 safetensors | Apache 2.0 | Hugging Face |
| Builds oQ3e de este modelo (Mac) | 35B totales / 3B activos | Igual | MLX estándar (oQe) | Apache 2.0 | No referenciado en este repo |
| Build oQ3h v1 de este modelo (Mac) | 35B totales / 3B activos | Igual | oQh v1 | Apache 2.0 | No referenciado en este repo |

Los datos comparativos disponibles son solo los del propio autor: en las pruebas de código, el build oQ3.5h v2 obtuvo 3/4 y 8/10 frente a 2/4 y 8/10 de oQ3e y 1/4 y 8/10 de oQ3h v1. No hay comparación con modelos de otras familias.

## Limitaciones y advertencias

- Estado beta: el checkpoint se generó con un conversor CUDA independiente que no forma parte de una release de oMLX. Solo se ha probado la carga y generación en Apple Silicon; no hay benchmarks de calidad.
- Requisitos estrictos de ejecución: necesita oMLX 0.8.6rc2 o superior, Trust Remote Code activado (el tokenizer y el renderizado de chat ejecutan código Python incluido en el repositorio) y el paquete xgrammar. Versiones anteriores de oMLX no pueden cargarlo, y mlx-lm/mlx-vlm estándar tampoco.
- Muestreo: el autor recomienda usar la configuración de generation_config.json. Con decodificación greedy (temperatura 0) el modelo no entra en bucle, pero generó un parser con un bug (leyó un grupo de regex que nunca definió).
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de fiabilidad factual.
- Sesgos: no documentados en la información disponible.
- Idiomas: no se especifican los idiomas soportados en el repositorio.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y el código de tokenizer/chat incluido en el repositorio deben revisarse antes de un despliegue en producción.
- Tamaño de la tabla N-gram: 12,8 GB del checkpoint corresponden a una tabla de embeddings N-gram, lo que condiciona el ajuste en memoria y obliga a usar SSD en Macs de 36–48 GB.
- Muestra de pruebas muy pequeña: los resultados de código (4 y 10 tareas) son indicativos y no constituyen una evaluación rigurosa.
- Compatibilidad de cuantización: el resultado no es byte-idéntico a una conversión hecha en Mac (TF32 en GPUs M5 frente a float32 completo en el conversor CUDA).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ3.5h-v2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto oMLX (jundot/omlx): https://github.com/jundot/omlx
- Release más reciente de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Commit del fork usado para la conversión: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Imagen del helper CUDA: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
