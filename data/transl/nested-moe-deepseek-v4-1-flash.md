# Transl/Nested-MoE-DeepSeek-V4.1-Flash

## Resumen

Nested-MoE-DeepSeek-V4.1-Flash es un ajuste fino (destilación) del modelo de mezcla de expertos multimodal DeepSeek-V4.1-Flash, publicado por el usuario Transl. El metodo propuesto, Nested-MoE, destila el modelo profesor sobre 16.000 pares imagen-pregunta durante aproximadamente una epoca (125 pasos) y permite exportar checkpoints con cualquier numero de expertos por capa entre 24 y 384 sin reentrenar, manteniendo siempre 6 expertos activos por token.

La relevancia practica esta en la gestion del presupuesto de memoria: se puede reducir el numero de expertos para elegir el mejor compromiso entre tamano de pesos y rendimiento. Con 192 de 384 expertos, el modelo reduce los pesos de 475,24 GiB a 340,69 GiB y obtiene una media de 76,88 en nueve benchmarks, un 98,4% del profesor congelado (78,16). La exportacion de mayor tamano (384 expertos, 475,24 GiB) corresponde al checkpoint destilado.

El modelo conserva el caracter multimodal (pipeline image-text-to-text), los expertos empaquetados en FP4 y los tensores FP8 con sus escalas, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts anidada (Nested-MoE), ajuste fino del transformer MoE DeepSeek-V4.1-Flash con capas DSpark |
| Parametros totales | No disponible (número de parametros no indicado; repo de 510,3 GB) |
| Parametros activos | 6 expertos activados por token (tamaño de parametros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP4 (expertos empaquetados), FP8 (tensores y escalas); tag 8-bit |
| Idiomas soportados | No disponible en la informacion proporcionada; existe guia de despliegue en chino (zh-CN) |
| Licencia | MIT |
| Formato de pesos | Safetensors (checkpoints shardeados; exportaciones por el CLI `nmoe`) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash, una arquitectura MoE multimodal. Nested-MoE ordena los expertos de cada capa enroutada y destila conjuntamente dos tamanos muestreados por paso durante 125 pasos (aproximadamente una epoca sobre 16.000 pares imagen-pregunta). Las exportaciones mas pequenas mantienen los primeros expertos del ranking de cada capa, de modo que un unico modelo entrenado da lugar a una familia de checkpoints con distintos presupuestos de memoria, todos con 6 expertos activos por token.

Las exportaciones conservan los expertos empaquetados en FP4, los tensores FP8 y sus escalas; las tres capas DSpark mantienen su numero original de expertos. Es posible exportar cualquier entero entre 24 y 384 expertos por capa sin reentrenar, aunque se recomiendan los ocho tamanos muestreados durante el entrenamiento (24, 48, 72, 96, 144, 192, 288, 384). El profesor congelado esta identificado en el repo de DeepSeek (revision 314113f8a7dadb388215396ba5fbee2c610a04d6) y el modelo incluye utilidades de inferencia (vision y procesador de imagen) referenciadas en la documentacion.

## Capacidades

- Generacion de texto e imagen-texto (pipeline image-text-to-text).
- Razonamiento multimodal sobre imagenes y preguntas, validado con prompts de tipo "que barra es la mas alta" sobre un grafico.
- Destilacion practica: permite ajustar el tamano del modelo (numero de expertos) al presupuesto de memoria sin perder demasiado rendimiento.
- Exportacion flexible: de 24 a 384 expertos por capa, con un unico checkpoint entrenado.
- Razonamiento conversacional (tag conversational).
- No hay informacion disponible en la model card sobre soporte de tool calling, agentes, vision extendida o modo de pensamiento (thinking mode).

## Casos de uso

- Analisis de graficos y documentos visuales en pipelines de datos: el modelo responde preguntas directas sobre imagenes (por ejemplo, comparar barras de un grafico) y puede ejecutarse en una exportacion reducida (96–192 expertos) para reducir costes de memoria.
- Despliegue en entornos con presupuesto de GPU limitado: gracias a la exportacion con 96 expertos (273,42 GiB) o menos, es posible adaptar el modelo al hardware disponible sin reentrenar.
- Servicio de asistencia multimodal en castellano o multilingue: el modelo acepta imagen y texto; la latencia concreta y el soporte de idiomas no estan documentados y deben validarse antes de produccion.
- Generacion de descripciones y respuestas sobre imagenes para catalogos o plataformas internas, aprovechando la capa de vision del modelo base.
- Investigacion en destilacion y compresion de MoE: los scripts, checkpoints y la documentacion de entrenamiento permiten reproducir la familia de modelos con distintos volumenes.
- Inferencia local/offline con el runtime CPU documentado: la guia proporciona verificacion con PyTorch compatible y permite probar el modelo sin GPU; util para validacion y prototipado.

## Benchmarks y rendimiento

La model card publica la media sin ponderar de nueve benchmarks, en escala 0–100, para las ocho exportaciones evaluadas:

| Expertos por capa | Pesos (GiB) | Media (9 benchmarks) |
|---:|---:|---:|
| 24 | 222,97 | 38,61 |
| 48 | 239,79 | 55,36 |
| 72 | 256,60 | 62,98 |
| 96 | 273,42 | 69,52 |
| 144 | 307,06 | 76,10 |
| 192 | 340,69 | 76,88 |
| 288 | 407,97 | 78,72 |
| 384 | 475,24 | 78,25 |

Referencia: profesor congelado con media 78,16; con 192 expertos se retiene el 98,4%. No se detallan los nombres individuales de los nueve benchmarks en la informacion proporcionada.

## Requisitos de hardware

- Tamano de pesos de las exportaciones: entre 222,97 GiB (24 expertos) y 475,24 GiB (384 expertos); 192 expertos ocupan 340,69 GiB y 96 expertos 273,42 GiB.
- Descarga inicial completa del modelo base: 475,26 GiB; se recomienda reservar espacio para un shard temporal de hasta 94,42 GiB (los dos shards grandes requieren Xet habilitado), ademas de metadatos y caches.
- No cabe en GPUs de consumo habitual (los pesos superan ampliamente la VRAM de una RTX 4090 o similar); el despliegue requiere clusters GPU de alto rango o el runtime CPU documentado.
- Opciones de despliegue: el repositorio Nested-MoE incluye CLI `nmoe` (plan, download, verify, export, run) y un runtime GPU nativo; tambien hay ejecucion en CPU con un build compatible de PyTorch y el paquete `.[hub,infer]`.
- RAM para la ejecucion en CPU: adicional a la necesaria para la cache KV y el runtime (no se dan cifras concretas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada sobre otros modelos de la misma categoria comparables en parametros, contexto o rendimiento. Los unicos puntos de comparacion disponibles son el propio profesor congelado DeepSeek-V4.1-Flash (media 78,16) y las distintas exportaciones del propio modelo (de 38,61 a 78,72 segun el numero de expertos).

## Limitaciones y advertencias

- La precision puede degradarse notablemente en exportaciones pequenas: con 24 expertos la media cae a 38,61 frente a 76,88 con 192. Debe validarse cada exportacion en las tareas propias.
- Requisitos de memoria elevados (al menos 222,97 GiB en pesos) incluso en la configuracion minima; hay que comprobar la memoria de GPU antes de desplegar.
- La model card no proporciona informacion sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni tamano de contexto; no pueden darse garantias sobre estos puntos.
- El modelo se basa en DeepSeek-V4.1-Flash y hereda sus caracteristicas; las modificaciones y el aviso legal aparecen en NOTICE.
- Licencia MIT: permite uso comercial con atribucion; revisar NOTICE para las modificaciones declaradas.
- No hay evidencia de benchmarks individuales detallados (nombres, prompts, evaluador) en la model card; las medias son agregados.
- El proyecto es un ajuste fino de un tercero con pocas descargas (39) y sin validacion externa aparente; conviene revisar el codigo y los checkpoints antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transl/Nested-MoE-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Articulo (arXiv): https://arxiv.org/abs/2612.37744
- Repositorio: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guia de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guia de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Metodo: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria y GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validacion: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
