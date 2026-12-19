# pjain001/Muse-Glimmer-1.5-30B-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-oQ8e es una version cuantizada del modelo Muse-Glimmer-1.5-30B, publicada por el usuario pjain001 en Hugging Face. Se trata de un checkpoint mixto de precision generado con la herramienta oQ (oMLX v0.8.7), una libreria de cuantizacion de precision mixta para el framework MLX de Apple. El modelo combina un componente de lenguaje de aproximadamente 27.855B parametros logicos con un componente de vision de 1.922B parametros, lo que indica que el modelo base es multimodal (texto e imagen).

La cuantizacion aplica un formato mixto: el 93.541% de los pesos logicos (27.853B) se almacena en affine 8-bit con grupos de 64, mientras que el 6.459% restante (1.923B) se mantiene en BF16. El resultado es una media efectiva de 8.984 bits por peso, con un almacenamiento total de 31.144 GiB (33.441 GB). El repositorio ocupa 33.5 GB.

Es relevante para desarrolladores que trabajan en Apple Silicon y necesitan ejecutar un modelo de ~30B con vision en memoria unificada, aprovechando la cuantizacion de 8 bits para reducir el peso del checkpoint frente a un BF16 completo. La informacion publicada es muy limitada: no consta licencia, idiomas, pipeline ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el checkpoint incluye un componente de lenguaje de 27.855B y un componente de vision de 1.922B; arquitectura interna no especificada) |
| Parametros totales | 29.777B (27.855B lenguaje + 1.922B vision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 8-bit con grupo 64 (93.541% de los pesos logicos) y BF16 (6.459%); media efectiva de 8.984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, libreria MLX |
| Tamano del repo | 33.5 GB (31.144 GiB de tensores) |
| Framework de ejecucion | MLX (Apple Silicon) |
| Herramienta de cuantizacion | oQ / oMLX v0.8.7 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base: la model card no describe si el componente de lenguaje usa un transformer denso, MoE o una arquitectura hibrida, ni detalla el mecanismo de atencion. Lo unico verificable es la composicion del checkpoint cuantizado: un bloque de lenguaje de 27.855B parametros logicos y un bloque de vision de 1.922B parametros logicos, lo que confirma que el modelo base es multimodal.

Tampoco se publican datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica innovacion tecnica documentada es la propia cuantizacion: oQ aplica precision mixta asignando 8 bits con grupos de 64 a la mayoria de las capas y manteniendo en BF16 un subconjunto del 6.459% de los pesos, presumiblemente capas sensibles a la cuantizacion. La model card indica que el checkpoint se re-cuantizo el 2026-12-19 con oMLX v0.8.7 y recomienda volver a descargarlo si se tenia una copia anterior.

## Capacidades

- Generacion de texto y procesamiento de lenguaje, segun el componente de lenguaje de 27.855B parametros.
- Procesamiento de imagenes, segun el componente de vision de 1.922B parametros (capacidades concretas de vision no detalladas en la informacion disponible).
- Razonamiento, codigo y matematicas: no disponible; no se documentan capacidades especificas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 31.144 GiB de tensores, por lo que puede cargarse en un Mac con memoria unificada de 48 GB o superior usando la libreria MLX, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones multimodales en local: al incluir un componente de vision de 1.922B parametros, permite experimentar con tareas de imagen y texto en un portatil o estacion de trabajo Apple sin enviar datos a la nube.
- Evaluacion de tecnicas de cuantizacion: el checkpoint documenta con detalle la distribucion de bits (8.984 bits/peso de media), lo que lo convierte en un caso de estudio para comparar calidad frente a un BF16 completo en el mismo hardware.
- Investigacion sobre precision mixta: util para analizar el impacto de mantener el 6.459% de los pesos en BF16 frente a cuantizar todo a 8 bits, midiendo degradacion en tareas concretas.
- Despliegue en entornos con memoria limitada: frente a un BF16 de ~60 GB, el checkpoint de 33.5 GB reduce el requisito de memoria a la mitad, lo que facilita ejecutar un modelo de ~30B en equipos de 48-64 GB de memoria unificada.
- Base para ajuste fino o destilacion: al estar en safetensors y MLX, puede servir como punto de partida para experimentos de fine-tuning con LoRA en Apple Silicon, siempre que la licencia del modelo base lo permita (dato no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los tensores ocupan 31.144 GiB (33.441 GB); con overhead de ejecucion (KV cache, activaciones, buffers), se recomienda un minimo de 40-48 GB de memoria unificada para contexto corto, y 64 GB o mas para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada (series M2 Max, M3 Max, M4 Max y M2/M3/M4 Ultra son las candidatas naturales, al ser un checkpoint MLX). No es ejecutable directamente en GPU NVIDIA sin conversion previa, ya que el formato es MLX.
- Cabe en consumer GPU: si, en equipos Apple con 48 GB o mas de memoria unificada. En GPUs NVIDIA consumer (24 GB) no cabe sin cuantizacion adicional o conversion a otro formato.
- Opciones de despliegue: MLX (libreria nativa del checkpoint) y mlx-lm para el componente de lenguaje. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; requeriria conversion a GGUF u otro formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos concretos: no consta el modelo base (Muse-Glimmer-1.5-30B) en la informacion proporcionada, ni sus benchmarks, licencia o contexto. La unica comparacion posible es frente a un hipotetico checkpoint BF16 del mismo modelo base:

| Aspecto | Muse-Glimmer-1.5-30B-oQ8e | Muse-Glimmer-1.5-30B en BF16 (estimado) |
|---|---|---|
| Parametros logicos | 29.777B | 29.777B |
| Almacenamiento de tensores | 31.144 GiB (8.984 bits/peso) | ~59.55 GiB (16 bits/peso) |
| Memoria unificada recomendada | 48-64 GB | 96 GB o mas |
| Framework | MLX | MLX / safetensors |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponible; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta indicada en la informacion disponible. Antes de cualquier uso comercial es imprescindible consultar la licencia del modelo base Muse-Glimmer-1.5-30B, ya que este checkpoint es una derivacion cuantizada.
- Cuantizacion: la precision mixta de 8 bits introduce degradacion frente a BF16, aunque el autor no publica mediciones de calidad. El 6.459% de los pesos en BF16 sugiere que ciertas capas son sensibles a la cuantizacion.
- Versionado: la model card advierte de que el checkpoint se re-cuantizo el 2026-12-19; copias anteriores deben descargarse de nuevo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Dependencia de plataforma: el formato MLX limita la ejecucion a Apple Silicon; en otros entornos requiere conversion.
- Parametros: el recuento de parametros figura como no verificado por la plataforma; los datos de la model card son la unica fuente.

## Enlaces

- Hugging Face: https://huggingface.co/pjain001/Muse-Glimmer-1.5-30B-oQ8e
- Repositorio de la herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
