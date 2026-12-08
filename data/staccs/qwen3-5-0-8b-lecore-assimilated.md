# staccs/Qwen3.5-0.8B-lecore-assimilated

## Resumen

Qwen3.5-0.8B-lecore-assimilated es una variante derivada de Qwen/Qwen3.5-0.8B (Apache-2.0) publicada por el usuario staccs, que aplica una pasada del motor de compresion espectral leCore/Unicron sobre las matrices de proyeccion de atencion y MLP del modelo base. El proceso filtra cada matriz por su espectro de valores singulares usando un criterio de Marchenko-Pastur: conserva los valores singulares que sobresalen del borde de la distribucion aleatoria y descarta el grueso que resulta indistinguible del ruido de inicializacion, reconstruyendo despues los pesos en la arquitectura original. No hay reentrenamiento: los nombres y formas de los tensores se mantienen, por lo que el modelo carga igual que el original.

El modelo tiene 873.438.784 parametros y se distribuye en safetensors, con un footprint base de 1,63 GiB y un minimo recomendado de 5 GiB de RAM/VRAM. La relevancia de esta ficha es metodologica: documenta un experimento reproducible de filtrado espectral con medicion de perplejidad antes y despues, y publica los informes por capa del filtro aplicado.

La model card incluye ademas un ecosistema promocional (Qwencoin, Leanify/1, servicio aichat.fyi) que no forma parte del modelo en si y que conviene tratar con cautela. El autor declara que la unica adaptacion realizada son los pesos filtrados, sin cambios en la arquitectura ni en el vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), sin cambios estructurales; filtrado espectral post-hoc de matrices de atencion y MLP |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; la model card menciona compatibilidad con llama.cpp y pesos MLX, sin detallar tipos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dense reconstruido) + `*.lecore.safetensors` (forma factorizada U, V) + `*.unicron_report.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con 873 millones de parametros. Sobre el se aplica una unica pasada de asimilacion Unicron: para cada matriz de proyeccion de atencion y MLP se calcula la descomposicion en valores singulares, se compara el espectro con la distribucion de Marchenko-Pastur correspondiente a la forma de la matriz y se conservan los valores singulares que superan el borde superior de esa distribucion, descartando el resto. Las capas cuyos outliers concentran menos del 1% de la energia se protegen en lugar de filtrarse. Los embeddings y las normas quedan excluidos por politica. El motor de reescritura de pesos usa solo NumPy y la libreria estandar; torch se emplea unicamente en el arnes de medicion.

No hay entrenamiento adicional, RLHF ni DPO en esta variante: es una transformacion determinista de los pesos del modelo base. La model card reporta que el pipeline es reproducible bit a bit, con deltas de perplejidad identicos en dos maquinas distintas (RTX 3060 y RTX 4090). El repositorio incluye informes por shard y por capa con el rango conservado y descartado, ademas de la forma factorizada (pares U, V) que representa el tamano de informacion real del modelo, aproximadamente 2 veces menor segun el autor; esa forma factorizada requiere la funcion `unicron_reconstruct` de leCore y un shim de transformers que la card describe como trabajo futuro.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento basico y respuesta a instrucciones propias de un modelo de 0,8B; no se documentan modos de pensamiento extendido en esta variante.
- Carga directa con transformers, llama.cpp y otros entornos compatibles con Qwen3.5-0.8B, sin cambios en nombres ni formas de tensores.
- Verificacion de integridad de pesos mediante el comando `qwencoin verify`, con shards laterales SHA-256.
- Inferencia en Apple Silicon via `mlx_lm.server`.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible, pese a que el tag del repo incluye `image-text-to-text` (probablemente heredado del pipeline del modelo base y no verificado para esta variante).

## Casos de uso

- Evaluacion de tecnicas de compresion espectral: el modelo sirve como caso de estudio reproducible para medir el impacto del filtrado Marchenko-Pastur en perplejidad, con informes por capa incluidos en el repo.
- Despliegue en entornos con poca VRAM: con 1,63 GiB de pesos en safetensors y un minimo declarado de 5 GiB, cabe en GPUs de gama media y en placas integradas para tareas de generacion de texto corto.
- Prototipado rapido de chatbots en ingles: al cargar con transformers sin adaptaciones, se puede integrar en scripts de generacion conversacional de baja latencia.
- Inferencia local en Apple Silicon: el soporte de `mlx_lm.server` permite levantar un endpoint compatible con OpenAI en un Mac sin GPU dedicada.
- Benchmarking de pipelines de cuantizacion: al mantener la arquitectura original, es util para comparar el comportamiento de llama.cpp y otras herramientas frente al modelo base sin filtrar.
- Verificacion de procedencia de pesos: los shards SHA-256 y los informes JSON permiten auditar que la transformacion aplicada es determinista y reproducible en distintas maquinas.
- Educacion e investigacion: ejemplo didactico de aplicacion de teoria de matrices aleatorias a pesos de redes neuronales, con codigo abierto del motor (MIT).

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de perplejidad del autor:

| Metrica | Original | Asimilado | Delta |
|---|---|---|---|
| Perplejidad, muestra de evaluacion del kit | 2,506 | 2,528 | +0,86% |
| Perplejidad, wikitext-2 test completo (ventana deslizante 2048/1024) | 15,2443 | 15,2389 | -0,04% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,63 GiB para los pesos en safetensors; minimo declarado de 5 GiB en la tabla de la model card.
- GPU recomendadas: el autor reporta ejecucion en RTX 3060 12 GB y reproduccion en RTX 4090; cualquier GPU con 5-6 GB o mas deberia bastar para inferencia en fp16.
- Cabe en GPUs de consumo: si, incluidas RTX 3060, RTX 4060 y similares; tambien en Apple Silicon via MLX.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp, `mlx_lm.server`, y endpoint alojado en aichat.fyi.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-0.8B-lecore-assimilated | 873 M | no disponible | Apache-2.0 | Variante filtrada espectralmente; perplejidad wikitext-2 de 15,2389 |
| Qwen/Qwen3.5-0.8B | 873 M | no disponible | Apache-2.0 | Modelo base sin filtrar; perplejidad wikitext-2 de 15,2443 |
| Otras variantes de compresion de Qwen3.5-0.8B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El filtrado espectral no aporta mejoras de calidad medibles: la ganancia en perplejidad sobre wikitext-2 (-0,04%) esta dentro del ruido y no se traduce en capacidades nuevas.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta verificado.
- No hay benchmarks de tareas (razonamiento, codigo, matematicas) que permitan afirmar que las capacidades del modelo base se conservan mas alla de la perplejidad.
- La forma factorizada (pares U, V) no es cargable directamente con transformers; requiere herramientas de leCore y un shim aun no publicado.
- El repositorio incluye contenido promocional de Qwencoin y Leanify/1 (servicios, colecciones, plugins) que no forma parte del modelo y cuya relevancia tecnica no esta verificada.
- El tag `image-text-to-text` aparece en el repo pese a que la model card no documenta capacidades multimodales; conviene no asumirlas.
- Riesgo de alucinacion y sesgos: heredados del modelo base de 0,8B, no evaluados en esta variante.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo filtrado en produccion.
- La publicacion la realiza un tercero (openzoo crew), no el autor del motor leCore; la trazabilidad del proceso depende de los informes incluidos en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Motor leCore: https://github.com/AnOversizedMooseWithSocks/leCore
- Herramienta qwencoin: https://github.com/staccDOTsol/qwencoin
- Chat alojado: https://aichat.fyi/?model=staccs/Qwen3.5-0.8B-lecore-assimilated
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3.5-0.8B-lecore-assimilated
- Coleccion Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
