# Transl/Nested-MoE-Qwen3.8-Flash-Next

## Resumen

Nested-MoE-Qwen3.8-Flash-Next es un modelo multimodal de tipo mixture-of-experts (MoE) anidado desarrollado por el autor Transl, obtenido por destilación del modelo Qwen/Qwen3.8-Flash-Next. Su propuesta central es una familia de exports que permiten elegir entre 32 y 512 expertos por capa enrutada sin reentrenar: cada token sigue activando 10 expertos, pero el peso total del modelo se ajusta al presupuesto de memoria disponible. El checkpoint publicado corresponde a la variante de 256 de 512 expertos, con 177.392.830.611 parámetros de pesos completos y un repositorio de 354,8 GB.

El modelo se entrenó mediante destilación sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos), combinando dos tamaños de export muestreados por paso. La variante de 256 expertos obtiene una media de 77,29 sobre nueve benchmarks, lo que representa el 97,9 % de la media del profesor congelado (78,93). Es relevante porque ofrece una vía práctica para desplegar un MoE multimodal de gran escala bajo restricciones de VRAM y disco, manteniendo una fracción muy alta del rendimiento del modelo base.

La pipeline declarada es image-text-to-text y la librería transformers, con pesos en safetensors y una tabla n-gram de 95,37 GiB incluida en todos los tamaños. La licencia es Qwen Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts anidado (nested MoE) multimodal, destilado de Qwen3.8-Flash-Next |
| Parametros totales | 177.392.830.611 (metadatos del Hub para el checkpoint de 256 expertos) |
| Parametros activos | 10 expertos por token en cada capa enrutada (parámetros activos totales no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; los exports varían por número de expertos) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Exports disponibles | 32, 64, 96, 128, 192, 256, 384 y 512 expertos por capa |
| Rango de export valido | Cualquier entero entre 32 y 512 |
| Tamano de pesos (256 expertos) | 217,86 GiB (frente a 330,42 GiB del export de 512) |
| Tabla n-gram incluida | 95,37 GiB en todos los tamaños |
| Tamano del repo en el Hub | 354,8 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer con capas de mezcla de expertos enrutadas. La innovación de Nested-MoE consiste en ordenar los expertos de cada capa y destilar conjuntamente dos tamaños de export muestreados en cada paso durante 125 pasos, lo que permite después conservar los primeros expertos del ranking de cada capa para producir un modelo más pequeño sin reentrenar. Cada token activa 10 expertos independientemente del tamaño del export, de modo que la reducción afecta al peso almacenado y no al cómputo por token de la capa enrutada.

El entrenamiento se realizó sobre 16.000 pares imagen-pregunta durante aproximadamente una época, partiendo del modelo base ya entrenado. No se especifican en la información disponible la composición detallada del dataset, la longitud de contexto de entrenamiento ni si se aplicaron etapas de RLHF o DPO. Los exports más pequeños mantienen los primeros expertos del ranking por capa; el export de 512 expertos corresponde al checkpoint destilado. El modelo recomienda los ocho tamaños evaluados durante el entrenamiento, aunque cualquier entero entre 32 y 512 es válido para exportar.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto: la pipeline declarada es image-text-to-text y el ejemplo de la model card resuelve una pregunta sobre un gráfico de barras.
- Razonamiento sobre imágenes con preguntas cerradas y abiertas (el ejemplo de validación pide responder con una única letra).
- Destilación y exportación configurable: permite generar variantes de 32 a 512 expertos por capa sin reentrenamiento.
- Conversacional: la model card incluye la etiqueta conversational.
- Capacidades multilingües: no se especifican idiomas soportados en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión: sí, entrada de imágenes según pipeline image-text-to-text y el ejemplo con examples/chart.png.

## Casos de uso

- Análisis de documentación gráfica: el modelo recibe una imagen (por ejemplo un gráfico de barras o un diagrama) y responde preguntas concretas sobre ella. Es adecuado porque está destilado específicamente sobre 16.000 pares imagen-pregunta y el ejemplo de validación muestra respuestas cerradas correctas.
- Evaluación de MoE bajo presupuesto de memoria: investigadores que quieren estudiar cómo degrada el rendimiento al reducir expertos pueden exportar variantes de 32 a 512 expertos con el CLI `nmoe export` y compararlas sobre sus propias tareas.
- Despliegue en servidores con VRAM limitada: eligiendo un export de 128 expertos (161,58 GiB de pesos) o 64 expertos (133,44 GiB) se reduce el peso almacenado frente a los 330,42 GiB del export completo, manteniendo 10 expertos activos por token.
- Inferencia en CPU con memoria mapeada: el flujo documentado con `--device cpu --mmap-ngram` permite ejecutar el modelo leyendo filas de la tabla n-gram bajo demanda, útil para entornos sin GPU dedicada.
- Investigación sobre familias de modelos dinámicos: el método de ranking de expertos y destilación conjunta de dos tamaños por paso sirve como referencia reproducible para crear familias de checkpoints desde un único MoE preentrenado.
- Integración en pipelines de transformers: al publicarse con librería transformers y safetensors, el checkpoint puede cargarse en herramientas compatibles con el Hub, aunque la model card recomienda el CLI `nmoe` para exportar y verificar.
- Prototipado de asistentes visuales en entornos con disco limitado: la verificación con `nmoe plan --model Qwen3.8-Flash-Next --experts 128` permite conocer el tamaño antes de descargar los 330,44 GiB de origen.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks de precisión (escala 0-100) para cada tamaño de export:

| Expertos por capa | Peso (GiB) | Media (9 benchmarks) |
|---:|---:|---:|
| 32 | 119,37 | 48,50 |
| 64 | 133,44 | 58,41 |
| 96 | 147,51 | 63,02 |
| 128 | 161,58 | 67,58 |
| 192 | 189,72 | 73,34 |
| 256 | 217,86 | 77,29 |
| 384 | 274,14 | 80,14 |
| 512 | 330,42 | 80,91 |
| Profesor congelado (referencia) | no disponible | 78,93 |

El export de 256 expertos alcanza 77,29, el 97,9 % de la media del profesor congelado (78,93). La card indica que las puntuaciones individuales por benchmark están en `results/budgets.csv` del repositorio, pero no se detallan en la información proporcionada. No se han publicado resultados desglosados de MMLU, HumanEval, GSM8K u otros benchmarks individuales en la información disponible.

## Requisitos de hardware

- Peso en disco de los exports: 119,37 GiB (32 expertos), 133,44 GiB (64), 147,51 GiB (96), 161,58 GiB (128), 189,72 GiB (192), 217,86 GiB (256), 274,14 GiB (384) y 330,42 GiB (512). A esto se suma una tabla n-gram de 95,37 GiB presente en todos los tamaños.
- Descarga inicial: el primer export descarga 330,44 GiB, un shard a la vez; se recomienda reservar espacio para un shard temporal de hasta 4,57 GiB además del peso final.
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; la model card remite a `docs/MEMORY.md` para comprobar memoria GPU antes del despliegue.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los pesos (entre 119 y 330 GiB), ningún export cabe en una GPU consumer individual ni en configuraciones de 80 GB sin reparto entre dispositivos o uso de memoria mapeada.
- Cabe en GPU consumer: no en ninguno de los tamaños evaluados según los pesos publicados.
- Opciones de despliegue: CLI propio `nmoe` (comandos `plan`, `download`, `verify`, `run`, `export`) con soporte de inferencia en CPU mediante mmap de la tabla n-gram (`--mmap-ngram`). Requiere PyTorch compatible con el entorno. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 9 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3.8-Flash-Next (256 expertos) | 177.392.830.611 | no disponible | 77,29 | Qwen Community License 1.0 | Hugging Face, safetensors |
| Nested-MoE-Qwen3.8-Flash-Next (512 expertos) | no disponible | no disponible | 80,91 | Qwen Community License 1.0 | Export desde el mismo repo |
| Qwen/Qwen3.8-Flash-Next (profesor congelado) | no disponible | no disponible | 78,93 | no disponible en la información | Modelo base en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

El único punto de comparación explícito en la información es el profesor congelado Qwen3.8-Flash-Next, con media 78,93 frente a los 77,29 del export de 256 expertos. No se han publicado comparativas con otros modelos MoE multimodales en la información disponible.

## Limitaciones y advertencias

- El export de 256 expertos conserva el 97,9 % de la media del profesor, pero los exports más pequeños degradan notablemente el rendimiento: 48,50 con 32 expertos y 58,41 con 64 expertos sobre la misma media.
- La model card advierte de que la precisión puede caer en tamaños reducidos y recomienda probar el export en las tareas propias antes de desplegar.
- Licencia Qwen Community License 1.0: exige una licencia adicional para determinados usos comerciales. Debe revisarse el archivo LICENSE y el archivo NOTICE de modificaciones antes de cualquier uso en producción.
- No se especifican los idiomas soportados; la cobertura multilingüe real no está documentada.
- La longitud de contexto no está documentada, lo que impide dimensionar el KV cache con datos oficiales.
- Riesgo de alucinación: no documentado explícitamente, pero es un riesgo estándar en modelos destilados sobre un conjunto relativamente pequeño de 16.000 pares imagen-pregunta y una única época.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El despliegue exige espacio en disco muy elevado (más de 100 GiB solo en pesos, más 95,37 GiB de tabla n-gram) y el primer export descarga 330,44 GiB, lo que limita su uso a infraestructuras con almacenamiento rápido y amplio.
- La tabla n-gram debe residir en un disco local rápido según la documentación de inferencia en CPU.
- El repositorio ocupa 354,8 GB, con descargas registradas muy bajas (33) y sin likes (0), por lo que la validación comunitaria del checkpoint es escasa.
- No se documentan integraciones con servidores de inferencia habituales (vLLM, TGI, llama.cpp), lo que puede complicar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper (arXiv:2612.37744): https://arxiv.org/abs/2612.37744
- Repositorio de código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue (inglés): https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue (chino): https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
