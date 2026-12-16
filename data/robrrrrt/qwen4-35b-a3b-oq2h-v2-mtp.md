# robrrrrt/Qwen4-35B-A3B-oQ2h-v2-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-v2-mtp es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario robrrrrt. Se trata de un checkpoint en formato oQh v2 (trellis-coded) generado con la herramienta oQ de oMLX, que combina una precisión efectiva media de 3,180 bits por peso (excluyendo la tabla de embeddings N-gram) o 3,836 bits por peso para el checkpoint completo. El modelo base es un MoE de Qwen con 35B de parámetros totales y 3B activos, orientado a tareas image-text-to-text.

El checkpoint incluye la torre de visión y una cabeza MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre de 2026, que acelera la generación. La cuantización se realizó en Linux con CUDA sobre una NVIDIA H200 (140 GiB), no en Apple silicon, y está pensada para ejecutarse en oMLX 0.8.6rc2 o superior. Es un build beta sin benchmarks de calidad publicados, con 90 descargas y 0 likes en el momento de la consulta.

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de hasta 1024K tokens en equipos Apple silicon de 48 GB o más, algo inviable con los pesos en bfloat16 originales. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | Hasta 1024K tokens (límite del modelo); en la práctica limitado por la memoria del equipo |
| Tipos de cuantizacion | oQh v2 trellis-coded, precisión mixta; media efectiva de 3,180 bits/peso (sin tabla N-gram) o 3,836 bits/peso (checkpoint completo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (oQh v2; requiere oMLX 0.8.6rc2+) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B de parámetros totales y 3B activos, según la nomenclatura del repositorio. Esta ficha describe la cuantización, no el entrenamiento original: el checkpoint se generó aplicando la cuantización oQ de oMLX en formato oQh v2 sobre los pesos bfloat16 de Qwen/Qwen4-35B-A3B (revisión c93e56b88723044caa5fb44d752795e41f7a0cc8).

La innovación principal de oQh v2 es que almacena la mayoría de los pesos como códigos trellis en lugar de niveles uniformemente espaciados, lo que conserva más calidad por bit que la cuantización estándar. Los expertos enrutados se guardan como códigos trellis v2 (tq_words, signos de rotación y escalas de fila por experto). El planificador oQ elige los bits por tensor, manteniendo un tamaño de archivo similar a oQe en el mismo nivel. La decodificación es unos pocos por ciento más lenta que oQe. La calibración usó 128 muestras de 512 tokens y matmuls en float32 completo (MLX_ENABLE_TF32=0). Incluye la cabeza MTP actualizada (mejora la velocidad de generación) y la torre de visión.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidades de visión: pipeline image-text-to-text, con torre de visión incluida.
- Generación de código: en pruebas informales del autor, aprobó 8 de 10 tareas pequeñas de programación con tests propios, y 3 de 4 ejecuciones de un parser de duración ISO-8601.
- Decodificación especulativa mediante la cabeza MTP incluida: entre el 77% y el 81% de los tokens redactados fueron aceptados en las pruebas del autor.
- Contexto largo: hasta 1024K tokens según el límite del modelo, sujeto a la memoria disponible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno con ventanas de hasta 1024K tokens en equipos de 96 GB o más, aunque en 48 GB el límite práctico es de 305K con la tabla N-gram en RAM o 946K con la tabla en SSD.
- Asistente de código local en Apple silicon: con un tamaño cargado de 25,98 GB y una velocidad de decodificación de 185-200 tokens/s en un M5 Max de 48 GB, es viable como copiloto de programación offline.
- Análisis de documentos e imágenes: al incluir la torre de visión y el pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Generación acelerada con MTP: en aplicaciones interactivas donde la latencia importa, activar la cabeza MTP acelera la generación con una tasa de aceptación del 77-81% de tokens redactados.
- Despliegue en portátiles o estaciones de trabajo Mac: el formato oQh v2 permite ejecutar un MoE de 35B en 48 GB de memoria unificada, algo imposible con los pesos bfloat16.
- Experimentación con cuantización trellis: investigadores que quieran evaluar la calidad de oQh v2 frente a oQe u otras cuantizaciones de 2-3 bits en el mismo modelo base.
- Procesamiento por lotes de contexto largo: con 64-128 GB de memoria, el modelo soporta el contexto completo de 1024K, útil para resúmenes de repositorios o libros completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor indica explícitamente que no hay benchmarks de calidad y que las pruebas realizadas son indicativas, no benchmarks. Los únicos datos de rendimiento son:

| Prueba | Resultado |
|---|---|
| Velocidad de decodificación (Apple M5 Max, 48 GB, oMLX) | 185-200 tokens/s |
| Tamaño cargado en memoria | 25,98 GB |
| Parser ISO-8601 (temperatura 1.0) | 3 de 4 ejecuciones con código que pasa sus tests |
| 10 tareas pequeñas de código | 8 de 10 aprobadas |
| Aceptación de tokens MTP | 77-81% |
| Comparación con oQ2h (oQh v1) | 1 de 4 y 7 de 10 |
| Comparación con oQ3e (~3,5 GB más grande) | 2 de 4 y 8 de 10 |
| Comparación con oQ3h (oQh v1) | 1 de 4 y 8 de 10 |

## Requisitos de hardware

- VRAM/memoria estimada: tamaño cargado de 25,98 GB en el M5 Max de 48 GB; el repo ocupa 27,2 GB, de los cuales 12,8 GB son la tabla de búsqueda N-gram. Caché KV de unos 2,5 GiB por cada 128K tokens en fp16.
- GPU recomendadas: NVIDIA H200 (140 GiB) para la conversión; para inferencia, Apple silicon con memoria unificada (probado en M5 Max de 48 GB). La información no detalla GPU NVIDIA para inferencia.
- Cabe en GPU consumer: no disponible confirmación; el formato oQh v2 solo lo carga oMLX, no mlx-lm ni mlx-vlm estándar.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (requiere Trust Remote Code y el paquete xgrammar). No es compatible con mlx-lm ni mlx-vlm estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 185-200 tokens/s de decodificación en M5 Max de 48 GB con batch 1.
- Ajuste de memoria en Apple silicon (contexto máximo con guardia de memoria equilibrada): 24 GB no cabe; 36 GB hasta 381K-522K con tabla en SSD; 48 GB hasta 305K (RAM) o 946K (SSD); 64 GB hasta 871K (RAM) o 1024K (SSD); 96 GB y 128 GB hasta 1024K completo.
- Desactivar MTP ahorra unos 0,7 GB a costa de velocidad, sin cambiar la calidad de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-v2-mtp | 35B totales / 3B activos | 1024K (límite del modelo) | oQh v2 (solo oMLX) | Apache 2.0 | HF, 90 descargas |
| Qwen4-35B-A3B-oQ2h (oQh v1) | 35B / 3B | 1024K | oQh v1 | Apache 2.0 | Build Mac del mismo autor |
| Qwen4-35B-A3B-oQ3e | 35B / 3B | 1024K | oQe (~3,5 GB más grande) | Apache 2.0 | Build Mac del mismo autor |
| Qwen4-35B-A3B-oQ3h (oQh v1) | 35B / 3B | 1024K | oQh v1 | Apache 2.0 | Build Mac del mismo autor |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1024K | bfloat16 safetensors | Apache 2.0 | HF oficial |

En las pruebas informales del autor, esta build de 2 bits (v2) igualó o superó a las builds Mac de 3 bits en las mismas tareas, con una muestra de 4 ejecuciones por build.

## Limitaciones y advertencias

- Build beta: generada con el conversor autónomo Linux/CUDA de oMLX, que no es una release oficial de oMLX. El autor pide reportar problemas en la pestaña Community del repo.
- Sin benchmarks de calidad publicados; las pruebas de código son indicativas y con muestra pequeña (4 ejecuciones por build).
- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargarlo. No es compatible con mlx-lm ni mlx-vlm estándar.
- Requiere Trust Remote Code activado: el tokenizer y el renderizado de chat ejecutan código Python incluido en el repositorio, lo que implica un riesgo de seguridad a evaluar.
- Requiere el paquete xgrammar (incluido en la app oMLX).
- La tabla N-gram de 12,8 GB domina el tamaño del repo y condiciona el ajuste en memoria; en equipos de 24 GB no cabe.
- El contexto máximo práctico depende de la memoria del equipo y del modo de la tabla N-gram (RAM o SSD), no solo del límite de 1024K del modelo.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el requisito de Trust Remote Code debe revisarse antes de desplegar en producción.
- La cuantización a ~3,18 bits/peso implica pérdida de calidad frente al modelo en bfloat16; no hay evaluación sistemática de dicha pérdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ2h-v2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR de oQh trellis: https://github.com/jundot/omlx/pull/6211
- Fork de oMLX del autor (rama feat/standalone-cuda-oqh): https://github.com/robrrrrt/omlx
- Commit de origen de la build: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor CUDA helper: https://hub.docker.com/r/jundot/omlx-cuda-helper (referencia sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599)
