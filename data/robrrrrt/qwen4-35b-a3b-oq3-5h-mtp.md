# robrrrrt/Qwen4-35B-A3B-oQ3.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-mtp es una cuantización mixta de precisión del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario robrrrrt el 12 de diciembre de 2026. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado con la herramienta oQ (oMLX v0.8.6rc1) que preserva la torre de visión y la cabeza MTP (multi-token prediction) del modelo original. El resultado es un artefacto de 31,8 GB en formato safetensors compatible con la librería MLX, con un promedio efectivo de 4,178 bits por peso (excluyendo la tabla de embeddings N-gram) o 4,474 bits por peso para el checkpoint completo.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización híbrida producida en Linux con CUDA (sobre una NVIDIA H200) pero destinada a ejecutarse en Apple Silicon mediante MLX. El autor emplea un escritor oQh v2 con codificación trellis para los expertos enrutados, un formato que ni mlx-lm ni mlx-vlm estándar pueden cargar: requiere una compilación específica de oMLX. Además, el checkpoint se marca explícitamente como "beta" y sin benchmarks de calidad publicados.

El modelo base Qwen4-35B-A3B es un MoE de Qwen con 35B de parámetros totales y 3B activos, según se deduce de su nomenclatura, aunque los datos concretos de arquitectura, contexto e idiomas no están disponibles en la información proporcionada. Esta cuantización concreta está pensada para desarrolladores que quieran ejecutar el modelo en Macs con memoria unificada grande (probado en un M5 Max de 48 GB) a velocidades de decodificación de 170-190 tokens/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) según tag; detalles no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base; no verificado) |
| Parametros activos | 3B (según nomenclatura del modelo base; no verificado) |
| Longitud de contexto | no disponible (KV cache ~2,5 GiB por 128K tokens en fp16) |
| Tipos de cuantizacion | Mixta oQh v2 trellis; 4,178 bits/peso efectivos (sin embeddings) / 4,474 bits/peso completos; tag 3-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo Qwen/Qwen4-35B-A3B (revisión c93e56b88723044caa5fb44d752795e41f7a0cc8, pesos bfloat16). La cuantización se realizó con oMLX v0.8.6rc1 (commit f7239fd0, rama feat/standalone-cuda-oqh sobre upstream 8460f8d2), usando el escritor oQh v2 con búsqueda trellis para los expertos enrutados. Las matrices de Gram y la retroalimentación de error se calcularon en el backend CUDA de MLX, la búsqueda trellis en un helper CUDA y las factorizaciones en CPU con NumPy. El hardware empleado fue una NVIDIA H200 de 140 GiB con driver 580.196.07, y la calibración usó 128 muestras de 512 tokens. Se forzó MLX_ENABLE_TF32=0 para que todas las matmuls en float32 se ejecutaran a precisión completa.

El modelo base es un MoE con atención transformer estándar (según la nomenclatura qwen4_moe), del que no se detallan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF/DPO. La cuantización preserva dos componentes destacables del original: la cabeza MTP (multi-token prediction), en su versión actualizada publicada por Qwen el 7 de diciembre de 2026, y la torre de visión. La innovación técnica principal de este checkpoint es el uso de codificación trellis en formato oQh v2 para los expertos enrutados, que almacena códigos tq_words, signos de rotación y escalas de fila por experto. Este formato no es cargable por mlx-lm ni mlx-vlm estándar; requiere una build de oMLX que lea oQh v2.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la información disponible.
- Generación de código: el autor reporta que en pruebas propias el modelo escribió un parser de duraciones ISO-8601 que pasó sus propios tests en 3 de 4 ejecuciones, y superó 8 de 10 tareas pequeñas de código (falló en división de CSV y frecuencia de palabras).
- Visión: incluye la torre de visión del modelo original, por lo que soporta entrada de imágenes (capacidad heredada, no verificada en esta cuantización).
- Decodificación especulativa vía MTP: la cabeza multi-token prediction incluida permite drafting; se aceptaron entre el 77% y el 93% de los tokens propuestos en las pruebas del autor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está diseñado para ejecutarse con oMLX en Macs con memoria unificada grande; en un M5 Max de 48 GB carga en 30,10 GB y decodifica a 170-190 tokens/s, lo que lo hace adecuado para asistentes locales con privacidad total.
- Generación de código en el editor: con 8 de 10 tareas pequeñas superadas en las pruebas del autor, puede emplearse para autocompletado y generación de funciones en entornos de desarrollo sobre macOS, siempre con revisión humana dado el estado beta.
- Procesamiento de documentos con imágenes: al conservar la torre de visión, puede emplearse para tareas de comprensión de capturas, diagramas o documentos escaneados en local, sin enviar datos a la nube.
- Prototipado rápido de aplicaciones MLX: sirve como banco de pruebas para desarrolladores que quieran validar pipelines MLX con un MoE de 35B antes de invertir en infraestructura mayor.
- Investigación sobre cuantización: el checkpoint documenta con precisión el proceso (versiones, commits, hardware, calibración), por lo que es útil para estudiar el impacto del formato oQh v2 trellis frente a otras cuantizaciones del mismo modelo.
- Generación de código asistida con decodificación especulativa: la cabeza MTP con 77-93% de aceptación permite acelerar la generación en tareas de código donde la latencia importa, a costa de ~0,7 GB adicionales de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta únicamente pruebas cualitativas propias:

| Prueba | oQ3.5h-mtp (esta) | oQ3e | oQ3h |
|---|---|---|---|
| Parser ISO-8601 (4 ejecuciones, temp 1.0) | 3/4 | 2/4 | 1/4 |
| 10 tareas pequeñas de código | 8/10 | 8/10 | 8/10 |
| Decodificación (M5 Max 48 GB) | 170-190 tok/s | no disponible | no disponible |
| Aceptación de tokens MTP | 77-93% | no disponible | no disponible |

El autor advierte que cuatro ejecuciones por build constituyen una muestra pequeña y que los resultados son indicativos, no un benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint completo ocupa 31,8 GB en disco, de los cuales 12,8 GB corresponden a la tabla de búsqueda N-gram. Cargado en oMLX ocupa 30,10 GB. La KV cache consume ~2,5 GiB por cada 128K tokens en fp16.
- GPU recomendadas: el autor lo probó en Apple M5 Max con 48 GB de memoria unificada. Para conversión se usó una NVIDIA H200 de 140 GiB, pero esa no es la plataforma de inferencia objetivo.
- ¿Cabe en GPU consumer? No hay datos de ejecución en GPUs consumer NVIDIA; el formato oQh v2 requiere una build de oMLX que no está disponible como release estándar.
- Opciones de despliegue: exclusivamente oMLX (build que lea oQh v2), con Trust remote code activado y el paquete xgrammar. mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Latencia y throughput: 170-190 tokens/s de decodificación en M5 Max (48 GB) con batch 1 y guardia de memoria agresiva, según medición del autor.
- Ahorro de memoria: desactivar la cabeza MTP libera ~0,7 GB (medido en la build oQ2h) a costa de velocidad, sin cambios en calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5h-mtp (esta) | 35B totales / 3B activos (según nombre) | no disponible | safetensors MLX (oQh v2) | apache-2.0 | HF, requiere build oMLX específica |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | no disponible | bfloat16 safetensors | apache-2.0 | HF, cargable con stack estándar |
| oQ3e (misma familia, Mac) | 35B totales / 3B activos | no disponible | MLX | apache-2.0 | no disponible en esta búsqueda |
| oQ3h (misma familia, Mac) | 35B totales / 3B activos | no disponible | MLX | apache-2.0 | no disponible en esta búsqueda |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, otros MoE de ~35B) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Estado beta: el autor lo marca explícitamente como beta, sin benchmarks de calidad publicados. No debe usarse en producción sin validación propia.
- Compatibilidad restringida: requiere una build de oMLX que lea oQh v2 trellis; mlx-lm y mlx-vlm estándar no pueden cargarlo. No es un checkpoint portable a otros ecosistemas (vLLM, llama.cpp, TGI).
- Confianza en código remoto: es necesario activar Trust remote code en oMLX, lo que implica ejecutar código del repositorio con los riesgos de seguridad asociados.
- Muestreo obligatorio: el autor recomienda usar la configuración de generation_config.json (temperatura 1.0). La decodificación greedy produjo un parser con un bug (leyó un grupo regex nunca definido).
- Sesgos y alucinaciones: no hay información sobre sesgos del modelo base ni sobre tasas de alucinación en esta cuantización. Al ser una cuantización de 3-4 bits, puede degradar la precisión respecto al bfloat16 original, especialmente en tareas de razonamiento numérico o código complejo.
- Idiomas: no se especifican los idiomas soportados en la información disponible.
- Contexto: la longitud máxima de contexto no se detalla; solo se indica el consumo de KV cache por 128K tokens.
- Licencia: apache-2.0 permite uso comercial, pero el estado beta y la falta de benchmarks desaconsejan su uso en producción sin pruebas propias.
- Cabeza MTP: el autor indica que la calidad de salida es la misma con o sin MTP, pero desactivarla reduce la velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ3.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Rama de trabajo: feat/standalone-cuda-oqh en robrrrrt/omlx
- Contenedor CUDA helper: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
- Paper, blog o demo: no disponibles en la información proporcionada.
