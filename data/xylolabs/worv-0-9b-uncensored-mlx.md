# Xylolabs/WoRV-0-9B-Uncensored-MLX

## Resumen
WoRV-0-9B-Uncensored-MLX es una versión afinada y sin censura del modelo base worv-ai/WoRV-0-9B, publicada por Xylolabs en Hugging Face. Según las etiquetas del repositorio, se trata de un modelo de visión-lenguaje orientado a robótica (pipeline image-text-to-text), con pesos en formato MLX y safetensors y licencia Apache 2.0. El repo fue creado y actualizado el 1 de enero de 2027 y su acceso está restringido (gated).

La variante aplica técnicas de "abliteration" para eliminar las capas de rechazo o censura del modelo base, lo que cambia el comportamiento del asistente frente a solicitudes potencialmente sensibles. Está pensada para ejecutarse en Apple Silicon mediante MLX, por lo que su interés principal está en desarrolladores que trabajan en entornos macOS/iOS y quieren un modelo multimodal de 9.000 millones de parámetros en local.

Con 0 descargas y 0 likes en el momento de la ficha, es un modelo recién publicado y sin validación pública de la comunidad. Toda la información de arquitectura, entrenamiento y rendimiento que no aparece declarada explícitamente se indica como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (vision-language model, inferido de tags) |
| Parámetros totales | ~9.000 millones (derivado del sufijo "9B" del nombre; no confirmado en card) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento
El repositorio no publica detalles de la arquitectura más allá de las etiquetas: es un modelo vision-language (pipeline image-text-to-text) afinado a partir de worv-ai/WoRV-0-9B. El tag "robotics" indica que el modelo base está orientado a tareas robóticas, probablemente combinando un encoder visual con un modelo de lenguaje para interpretar imágenes y escenas.

El proceso de afinado incluye "abliteration" (tag "abliterated"), una técnica que modifica los pesos para suprimir la tendencia a rechazar peticiones. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, el uso de RLHF/DPO ni innovaciones técnicas adicionales. Tampoco se detalla si el modelo base usa atención completa, linear attention u otra variante.

## Capacidades
- Comprensión conjunta de imagen y texto (image-text-to-text): el modelo puede recibir imágenes y generar descripciones o respuestas asociadas.
- Aplicaciones robóticas declaradas en las etiquetas, presumiblemente relacionadas con la interpretación de escenas visuales en entornos de robótica.
- Generación de texto a partir de contexto visual; el alcance concreto (razonamiento, matemáticas, código) no está documentado.
- Comportamiento sin censura ("uncensored"/"abliterated"): el modelo tenderá a responder a solicitudes que el base rechazaría. Es una capacidad declarada por el autor, no verificada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).
- Modo "thinking" o razonamiento explícito: no disponible.

## Casos de uso
- Inferencia local en Apple Silicon: el formato MLX permite ejecutar el modelo en Mac con chip M-series mediante la librería MLX, evitando dependencia de GPUs NVIDIA o servicios en la nube.
- Prototipado rápido en macOS: para desarrolladores que quieran probar un VLM de 9B en local sin configurar CUDA, este formato simplifica el arranque con el ecosistema MLX.
- Investigación sobre abliteration: el modelo sirve como objeto de estudio para medir el efecto de la eliminación de capas de rechazo en un VLM orientado a robótica.
- Robótica experimental en laboratorio: dado el tag "robotics", puede usarse para generar descripciones de escenas o instrucciones a partir de capturas de cámara en prototipos de manipulación o navegación.
- Base para experimentos de visión en entornos aislados: si se necesita un modelo sin restricciones de contenido para investigación interna, este checkpoint evita filtros de seguridad del modelo original.
- Evaluación comparativa de formatos: útil para medir diferencias de latencia y memoria entre MLX y otras cuantizaciones del mismo modelo base (si se dispone de ellas).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: con ~9B parámetros en bf16 se necesitarían unos 18 GB de memoria; en cuantización 8-bit, alrededor de 9-10 GB; en 4-bit, unos 5-6 GB. Estos valores son estimaciones basadas en el tamaño del nombre, no cifras confirmadas por el autor.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 16 GB para cuantizaciones 8-bit, y 32 GB o más para bf16. No se indica compatibilidad con GPUs NVIDIA; el formato MLX es específico de Apple.
- Cabe en consumer GPU: en Mac con chip M1/M2/M3/M4 con 16-32 GB de memoria unificada, sí; en GPUs NVIDIA de consumo no es directamente ejecutable sin convertir los pesos a otro formato.
- Opciones de despliegue: librería MLX (mlx-lm / mlx-vlm), conversión a GGUF o safetensors estándar para llama.cpp/vLLM no confirmada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/WoRV-0-9B-Uncensored-MLX | ~9B (según nombre) | no disponible | MLX | Apache 2.0 | Gated |
| worv-ai/WoRV-0-9B (base) | ~9B | no disponible | no disponible | no disponible en esta ficha | Público (según referencia) |
| Otros VLM de ~9B (p. ej. Qwen2.5-VL-7B, Llama-3.2-Vision-11B) | 7-11B | 32K-128K (según modelo) | safetensors, GGUF | Apache 2.0 / Llama | Público |

La comparativa con modelos de terceros se basa en conocimiento general de la categoría y no en datos del repositorio; los datos concretos del modelo base y de esta variante MLX, como contexto y benchmarks, no están disponibles.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados. Al proceder de un proceso de abliteration, es esperable una mayor propensión a generar contenido ofensivo o inapropiado que el modelo base.
- Riesgo de alucinación: no evaluado. Como VLM de 9B, es probable que cometa errores en descripciones visuales detalladas; no hay métricas publicadas.
- Limitaciones de contexto e idioma: no se declara longitud de contexto ni idiomas soportados; el uso multilingüe no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. La eliminación de censura puede contravenir las condiciones de uso del modelo base; conviene revisar la licencia de worv-ai/WoRV-0-9B antes de usarlo en producción.
- Caveat de producción: 0 descargas y 0 likes implican ausencia de validación comunitaria; no se recomienda desplegar sin evaluaciones propias.
- Formato MLX: no es portable directamente a servidores con GPUs NVIDIA; requiere conversión o reentrenamiento de pesos.
- El tamaño del repo (29.4 GB) sugiere multiples precisiones o ficheros extra; la huella real de inferencia debe verificarse al descargar.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-Uncensored-MLX
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Paper referenciado (arxiv:2612.47164): https://arxiv.org/abs/2612.47164
