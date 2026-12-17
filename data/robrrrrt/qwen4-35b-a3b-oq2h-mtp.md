# robrrrrt/Qwen4-35B-A3B-oQ2h-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-mtp es una cuantización de precisión mixta del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos), publicada por el usuario robrrrrt mediante la herramienta oQ de oMLX en formato oQh trellis v2. No es un modelo nuevo: es un checkpoint cuantizado a un promedio efectivo de 3,180 bits por peso (excluyendo la tabla de embeddings N-gram) o 3,836 bits por peso para el checkpoint completo, pensado para reducir el espacio en disco y la memoria necesaria para ejecutar el modelo base.

El checkpoint conserva la torre de visión y la cabeza MTP (multi-token prediction) actualizada por Qwen el 7 de diciembre de 2026, lo que permite decodificación especulativa con una tasa de aceptación del 77-81 % según las pruebas del autor. Está empaquetado en la librería MLX y requiere oMLX 0.8.6rc2 o superior, además de Trust Remote Code activado, porque el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio.

Su relevancia radica en que demuestra que una cuantización de 2-3 bits en formato trellis puede igualar o superar a cuantizaciones de 3 bits en formato estándar en tareas de código, según las pruebas indicativas del autor (8/10 frente a 7/10 y 8/10 en tareas de programación). Es un artefacto experimental en fase beta, con 109 descargas y sin benchmarks de calidad publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con torre de visión y cabeza MTP; tag `qwen4_moe` |
| Parámetros totales | 35B (según el nombre del modelo base; no verificado en el repo) |
| Parámetros activos | 3B (según el nombre del modelo base; no verificado en el repo) |
| Longitud de contexto | 1024K tokens (límite del modelo base según la model card); en Apple silicon, entre 98K y 1024K según memoria disponible |
| Tipos de cuantización | oQh trellis v2, 2-bit nominal; promedio efectivo 3,180 bits/peso (sin tabla N-gram) y 3,836 bits/peso (checkpoint completo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX, formato oQh v2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos por token, e incluye una torre de visión (pipeline `image-text-to-text`) y una cabeza MTP para decodificación especulativa. La cuantización se realizó con el escritor oQh v2 de oMLX (`omlx_oqh` versión 2) ejecutado en Linux con CUDA sobre una NVIDIA H200 de 140 GiB, con driver 580.196.07. Los expertos enrutados se almacenan como códigos trellis v2 (`tq_words`, signos de rotación y escalas por fila y por experto), una codificación que conserva más calidad por bit que niveles uniformemente espaciados. El planificador oQ elige el número de bits por tensor.

La calibración utilizó 128 muestras de 512 tokens. Las matrices de Gram y la retroalimentación de error se calcularon con el backend CUDA de MLX, la búsqueda trellis con un helper CUDA y las factorizaciones en CPU con NumPy, con `MLX_ENABLE_TF32=0` para precisión float32 completa. El checkpoint se construyó con 22 commits sobre el upstream `8460f8d2` de oMLX, en la rama `feat/standalone-cuda-oqh` del repositorio de robrrrrt. La carga solo requiere oMLX estándar; mlx-lm y mlx-vlm de serie no pueden cargarlo porque no leen el formato oQh v2.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con renderizado de chat propio incluido en el repositorio.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), gracias a la torre de visión incluida en el checkpoint.
- Generación de código: en pruebas del autor, 8 de 10 tareas pequeñas de programación superadas con tests propios, y 3 de 4 ejecuciones correctas en un parser de duraciones ISO-8601.
- Decodificación especulativa mediante la cabeza MTP actualizada, con 77-81 % de tokens borrador aceptados.
- Contexto largo de hasta 1024K tokens (sujeto a la memoria disponible en Apple silicon).
- Capacidades multilingües: no disponible (los idiomas no están documentados en el repo).
- Tool calling y razonamiento multi-paso: no disponible (no documentado en la model card).

## Casos de uso

- Asistente de programación local en Apple silicon: el checkpoint cabe en 25,98 GB cargados y decodifica a 185-200 tokens/s en un M5 Max de 48 GB, lo que permite usarlo como copiloto de código con contexto largo en un portátil.
- Procesamiento de documentos extensos con contexto de hasta 1024K tokens: útil para resumir o consultar repositorios, contratos o expedientes completos en máquinas de 64-128 GB de RAM.
- Análisis de imágenes con texto asociado (capturas, diagramas, documentos escaneados): la torre de visión incluida permite tareas de image-text-to-text sin componentes adicionales.
- Generación de código en pipelines de integración: el modelo puede escribir parsers y utilidades pequeñas; el autor verificó un parser ISO-8601 con tests propios en 3 de 4 ejecuciones.
- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia para comparar oQh v2 frente a oQe, oQ2h v1 y oQ3h v1 en el mismo modelo base.
- Despliegue experimental en macOS con oMLX: adecuado para probar decodificación especulativa con MTP y medir el impacto de la tabla N-gram en RAM frente a SSD.
- Prototipado de agentes con contexto largo: la ventana de 1024K y la velocidad de decodificación permiten mantener conversaciones multi-turno extensas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta pruebas indicativas propias en Apple M5 Max (48 GB, macOS 27.2.1, oMLX 0.8.6rc1, batch 1):

| Prueba | oQ2h v2 (este repo) | oQ2h v1 | oQ3e | oQ3h v1 |
|---|---|---|---|---|
| Parser ISO-8601 (4 ejecuciones) | 3/4 | 1/4 | 2/4 | 1/4 |
| 10 tareas de código | 8/10 | 7/10 | 8/10 | 8/10 |
| Tamaño cargado | 25,98 GB | no disponible | ~3,5 GB más | no disponible |

El autor advierte que cuatro ejecuciones por build son una muestra pequeña y que los resultados son indicativos, no un benchmark. La decodificación medida fue de 185-200 tokens/s con MTP activo y 77-81 % de aceptación de tokens borrador.

## Requisitos de hardware

- Tamaño del repositorio: 27,2 GB, de los cuales 12,8 GB corresponden a la tabla de búsqueda N-gram.
- Memoria cargada en Apple silicon: 25,98 GB; la caché KV consume unos 2,5 GiB por cada 128K tokens en fp16.
- Ajuste en Apple silicon según la guarda de memoria equilibrada de oMLX (tabla del autor): 24 GB no cabe; 36 GB alcanza 381K-522K si la tabla N-gram está en SSD; 48 GB alcanza 305K con tabla en RAM y 946K con tabla en SSD; 64 GB alcanza 871K en RAM y 1024K en SSD; 96 GB y 128 GB alcanzan 1024K completos.
- GPU recomendadas: el autor probó la generación en Apple M5 Max de 48 GB; la cuantización se produjo en NVIDIA H200 de 140 GiB con CUDA. No hay datos de rendimiento en GPU NVIDIA para inferencia.
- Cabe en GPU de consumo: no disponible (no hay pruebas publicadas en RTX 4090 u otras).
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (requisito obligatorio); mlx-lm y mlx-vlm estándar no pueden cargar el formato oQh v2. Requiere Trust Remote Code activado y el paquete `xgrammar`.
- Latencia y throughput: 185-200 tokens/s en M5 Max de 48 GB, batch 1; la decodificación es unos pocos por ciento más lenta que oQe según el autor. Desactivar MTP ahorra unos 0,7 GB a cambio de velocidad, sin cambiar la calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-mtp (este repo) | 35B totales / 3B activos | 1024K | oQh trellis v2, ~3,18 bits/peso | Apache 2.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| Qwen4-35B-A3B-oQ2h (v1) | 35B / 3B | 1024K | oQh v1 | Apache 2.0 | Builds hechos en Mac, según el autor |
| Qwen4-35B-A3B-oQ3e | 35B / 3B | 1024K | oQe, ~3,5 GB más grande | Apache 2.0 | Recomendado en oMLX, formato MLX estándar |
| Qwen4-35B-A3B-oQ3h (v1) | 35B / 3B | 1024K | oQh v1 | Apache 2.0 | Builds hechos en Mac, según el autor |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1024K | bfloat16 | Apache 2.0 | Hugging Face |

La ventaja de este checkpoint frente a oQe es el menor tamaño a igual nivel de bits; frente a oQ2h v1, el formato trellis v2 y la cabeza MTP actualizada. La desventaja es la dependencia de una versión concreta de oMLX y de Trust Remote Code.

## Limitaciones y advertencias

- Estado beta: construido con el conversor CUDA independiente de oMLX, que no es una release oficial; solo se probó la carga y generación en Apple silicon.
- Sin benchmarks de calidad publicados; las pruebas del autor son indicativas y con muestras pequeñas (4 ejecuciones por build).
- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargarlo, y mlx-lm o mlx-vlm estándar tampoco.
- Requiere Trust Remote Code activado: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica riesgo de seguridad si no se audita.
- La tabla N-gram de 12,8 GB condiciona el ajuste en memoria: en equipos de 24-36 GB solo cabe con la tabla en SSD y contexto reducido.
- La cuantización a ~3,18 bits/peso puede degradar tareas sensibles a precisión; no hay evaluación sistemática de sesgos ni de alucinación.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el estado beta y la falta de benchmarks desaconsejan producción sin validación propia.
- El formato oQh v2 no es portable a otros motores MLX; la portabilidad queda limitada a oMLX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX (repositorio): https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Commit de la rama CUDA: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor CUDA helper: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
