# rkcth/Qwen4-35B-A3B-MLX-3bit-SSD-PLE

## Resumen

Qwen4-35B-A3B-MLX-3bit-SSD-PLE es una cuantización mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario rkcth. El objetivo es hacer viable la inferencia de un transformer MoE de 35.000 millones de parámetros (con unos 3.000 millones activos por token) en un Mac de Apple Silicon con 32 GB de memoria unificada. Para lograrlo, el autor combina cuantización de precisión mixta (3/4/8 bits y BF16) sobre el núcleo del transformer con una técnica novedosa: mantener la tabla de embeddings N-gram PLE (Per-Layer Embeddings, 20.480 millones de parámetros) en el SSD NVMe en lugar de en memoria de GPU.

La innovación clave es el componente SSD-PLE: la tabla PLE, que en una conversión 4-bit estándar consumiría unos 10,74 GiB de memoria Metal cableada, se almacena en disco con precisión Int8 por fila y se consulta mediante llamadas `os.pread` con la bandera `F_NOCACHE` de macOS. Dado que cada token generado solo requiere 16 búsquedas de fila dispersas (2.080 bytes en total), el coste añadido es de aproximadamente 0,5-1,5 ms por token, mientras se liberan unos 10,7 GiB de RAM de GPU. El resultado es un modelo que ocupa 16,64 GiB de RAM cableada y 19,37 GiB en disco, con un total de 36,01 GiB de huella.

El modelo es relevante porque demuestra que es posible ejecutar modelos MoE de gran tamaño en hardware de consumo Apple sin renunciar a una calidad de cuantización razonable, aprovechando el almacenamiento NVMe como extensión de la memoria. La licencia es Apache 2.0 y el modelo está pensado exclusivamente para generación de texto (se excluyen la torre de visión y la cabeza MTP para maximizar el espacio disponible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con Gated DeltaNet, sparse attention (QSA) y Per-Layer N-Gram Embeddings (PLE) |
| Parametros totales | 35.037.607.040 (35,04B) |
| Parametros activos | ~3B por token (modelo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 3-bit affine (expertos MoE enrutados L2-L37), 4-bit affine (expertos sensibles L0, L1, L38, L39), 8-bit affine (Gated DeltaNet, sparse attention, shared experts, embeddings, LM head), BF16 sin pérdida (hyper-connections, routers, proyecciones PLE, normas), Int8 por fila con escala FP16 (tabla PLE N-gram en SSD) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (núcleo) + ficheros binarios `ple_ngram/head_XX.bin` (tabla PLE en SSD); librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con dos grupos de pesos diferenciados: el núcleo MoE de 35B parámetros (con ~3B activos por token) y una tabla de embeddings N-gram PLE de 20,48B parámetros situada en la capa 2, compuesta por 16 cabezas de aproximadamente 10 millones de filas y 128 dimensiones cada una. La arquitectura incorpora Gated DeltaNet (proyecciones de atención lineal), sparse attention con un indexador QSA, expertos compartidos y hyper-connections. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta ficha corresponde a una cuantización, no a un modelo entrenado desde cero. El autor aplicó cuantización directa con `mlx.core.quantize` sobre los pesos del modelo base, con una política de precisión mixta por componente: los expertos MoE enrutados de las capas 2 a 37 se cuantizan a 3 bits con grupo de 64, mientras que los expertos de las capas 0, 1, 38 y 39 (consideradas sensibles) se mantienen a 4 bits. Las proyecciones de atención lineal, sparse attention, expertos compartidos, embeddings de tokens y LM head se cuantizan a 8 bits. Los routers MoE, las scalar gates, las hyper-connections y las proyecciones densas de PLE se mantienen en BF16 sin pérdida. La tabla PLE se almacena en disco con Int8 por fila y escala FP16 (130 bytes por fila: 128 int8 + 2 bytes de escala), logrando un error RMSE relativo del 0,649% frente al 9,2% de una cuantización 4-bit. La innovación técnica destacable es el mecanismo SSD-PLE: carga perezosa del modelo con sustitución de `ple_embedding` por `SSDNgramEmbedding` antes de la evaluación de pesos, apertura de ficheros con `F_NOCACHE` para evitar que la caché de ficheros de macOS contamine la memoria unificada, y una caché LRU opcional de 64 MiB para filas n-gram calientes.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla de chat (`chat_template.jinja`).
- Razonamiento con modos de esfuerzo configurables: `reasoning_effort` alto (por defecto), bajo y desactivado (`--effort off`), con etiquetas think.
- Generación de código (el ejemplo de la model card incluye búsqueda binaria en Python y comprobador de primos en una línea).
- Explicación técnica de conceptos de arquitectura (Gated DeltaNet, QSA).
- Inferencia en streaming mediante `stream_generate` de mlx-lm.
- Muestreo configurable (temperatura, sampler).
- Capacidades multimodales: no disponibles en esta conversión (la torre de visión de 0,83 GiB se excluye explícitamente).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está poblado).

## Casos de uso

- Inferencia local en Mac de 32 GB: el caso de uso principal. Un desarrollador con un M1/M2/M3/M4 de 32 GB puede ejecutar un MoE de 35B parámetros con 16,64 GiB de RAM cableada, dejando ~15,4 GiB libres para macOS, aplicaciones y caché KV de contexto largo.
- Asistente de código en el portátil: con el modo `--effort off` se obtiene generación rápida no-thinking para autocompletado y escritura de funciones (por ejemplo, búsqueda binaria en Python), aprovechando que el modelo solo requiere 16 búsquedas de fila PLE por token.
- Chat interactivo multi-turno: el script `run_qwen4_mac_ssd_ple.py --interactive` permite mantener conversaciones con plantilla de chat y esfuerzo de razonamiento ajustable, adecuado para sesiones de depuración o exploración de conceptos.
- Explicación técnica y divulgación: el modelo puede explicar cómo interactúan Gated DeltaNet y QSA en Qwen4, lo que lo hace útil para documentación técnica y formación interna.
- Prototipado de pipelines con la API de Python: mediante `load_ssd_ple_model` y `stream_generate` se pueden integrar flujos de generación en scripts de investigación sin depender de servicios en la nube, manteniendo los datos en local.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia reproducible para estudiar el impacto de la precisión mixta y del almacenamiento en SSD de tablas de embeddings, comparando el RMSE relativo (0,649% Int8 frente a 9,2% en 4-bit).
- Despliegue con restricciones de memoria estricta: la opción `--ple-cache-mb 0` desactiva la caché LRU de 64 MiB para un modo de cero RAM adicional en la tabla PLE, útil en entornos donde cada mebibyte cuenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM cableada de GPU (Metal): 16,64 GiB para el núcleo del transformer.
- Huella en disco: 36,01 GiB totales (16,64 GiB de safetensors del núcleo + 19,37 GiB en 16 ficheros `ple_ngram/head_XX.bin`).
- RAM libre recomendada: ~15,4 GiB en un Mac de 32 GB para macOS, aplicaciones y caché KV de contexto largo.
- Hardware objetivo: Apple Silicon M1, M2, M3 o M4 con 32 GB de memoria unificada.
- Almacenamiento: SSD NVMe interno (se usa `os.pread` con `F_NOCACHE`); el rendimiento depende de la latencia del SSD.
- Latencia añadida por SSD-PLE: ~0,5-1,5 ms por token.
- Caché LRU opcional: 64 MiB por defecto (~16.384 filas calientes por cabeza, ~262K en total); configurable con `--ple-cache-mb` (0 para desactivar).
- Despliegue: librería `mlx` y `mlx-lm` (rama main con soporte `qwen4_exp`, o PR upstream #2140); scripts `run_qwen4_mac_ssd_ple.py` y `ssd_ple.py` incluidos en el repositorio.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable, esta conversión es específica para MLX y Apple Silicon.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | RAM GPU | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-3bit-SSD-PLE (esta ficha) | 35,04B | ~3B | no disponible | Mixta 3/4/8/BF16 + Int8 en SSD | 16,64 GiB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35,04B | ~3B | no disponible | BF16 original | no disponible | Apache 2.0 | Multiplataforma |
| Conversión MLX 4-bit estándar de Qwen4-35B-A3B (referencia en la model card) | 35,04B | ~3B | no disponible | 4-bit | ~29,1 GiB | Apache 2.0 | Apple Silicon (MLX) |

La comparación directa más relevante es con la conversión MLX 4-bit estándar mencionada en la model card: esta versión reduce la RAM cableada de ~29,1 GiB a 16,64 GiB, a costa de almacenar la tabla PLE en SSD y añadir 0,5-1,5 ms por token. No se dispone de datos de benchmarks para comparar calidad entre ambas conversiones.

## Limitaciones y advertencias

- Solo texto: la torre de visión (0,83 GiB) y la cabeza MTP (1,60 GiB) se excluyen deliberadamente, por lo que no hay capacidades multimodales ni de predicción multi-token.
- Requiere hardware Apple Silicon con 32 GB; no es portable a GPU NVIDIA ni a otros entornos sin recompilar o reconvertir.
- Dependencia de `mlx-lm` en rama main o del PR #2140 para el soporte `qwen4_exp`; hasta que se publique en PyPI, la instalación requiere `git+https://github.com/ml-explore/mlx-lm.git`.
- La latencia de inferencia depende de la velocidad del SSD NVMe; discos lentos o externos pueden degradar el rendimiento más allá de los 0,5-1,5 ms/token indicados.
- La cuantización a 3 bits de los expertos MoE enrutados introduce pérdida de calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esta degradación.
- El uso de `F_NOCACHE` evita la caché de ficheros, pero implica lecturas aleatorias frecuentes al SSD; un uso intensivo podría aumentar el desgaste del disco a largo plazo (no cuantificado en la información disponible).
- Idiomas soportados no especificados; no se puede garantizar un rendimiento multilingüe equilibrado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; se aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre la calidad del resultado cuantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-MLX-3bit-SSD-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- PR upstream #2140 de mlx-lm (soporte qwen4_exp): https://github.com/ml-explore/mlx-lm/pull/2140
- Documentación de MLX: https://ml-explore.github.io/mlx/
