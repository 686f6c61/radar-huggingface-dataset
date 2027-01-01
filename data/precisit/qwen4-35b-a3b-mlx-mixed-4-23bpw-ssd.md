# precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para su ejecucion en Apple Silicon. El modelo base es un MoE de Qwen con 35 480 millones de parametros cargados en lenguaje y vision (el checkpoint completo asciende a 56 823 millones, incluyendo una tabla n-gram de embeddings PLE de 20,48B y una torre de vision de 446,6M), y esta cuantizacion preserva la torre de vision completa en BF16 junto con las cabezas MTP.

La propuesta tecnica de esta ficha es relevante porque aplica una asignacion de bits guiada por sensibilidad (metodo SegKGB), midiendo la divergencia KL de segundo orden en BF16 sobre los 624 tensores cuantizables. El resultado es una mezcla heterogenea de anchos de bit (de 2 a 8 bits) que protege el "spine" siempre activo del MoE (hyper-connection, self_attn, shared_expert, lm_head) a costa de comprimir mas la tabla n-gram, mucho menos sensible por byte. El payload final es de 28,01 GiB con un tamano efectivo de 4,234 bits por parametro y 3,78 bits sobre los parametros realmente cargados en memoria.

La caracteristica diferencial es el soporte SSD-PLE: la tabla n-gram de 128 shards (11,92 GiB, cuantizada uniformemente a 4@32) se transmite desde un NVMe en macOS via mmap, reduciendo la RAM de carga a unos 15,63 GiB y unos 17,25 GiB a contexto de 1,6k, lo que permite ejecutar el modelo en Macs de 24 GB. El autor reporta mejoras sobre 4-bit uniforme en MATH-500, GPQA-Diamond y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion linear (DeltaNet, `linear_attn`), sparse-attention indexer y bloques hyper-connection; torre de vision multimodal |
| Parametros totales | 56 823 261 843 en el checkpoint completo (35 484 178 323 parametros cargados de lenguaje + vision) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, pero la model card no detalla el numero exacto de parametros activos) |
| Longitud de contexto | No disponible de forma explicita en la model card; se mencionan mediciones a 32K y un uso de memoria a 1,6k de contexto |
| Tipos de cuantizacion | MLX mixed-precision affine (2, 3, 4, 5, 6 y 8 bits con distintos group sizes: 32, 64 y 128); tamano efectivo 4,234 bpw en checkpoint / 3,78 bpw en memoria; tabla n-gram PLE uniforme 4@32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 30 070 706 168 bytes) con indice MLX; archivo `ple-store.json` para streaming SSD-PLE |
| Libreria | mlx (con mlx-vlm para generacion multimodal) |
| Pipeline | image-text-to-text |
| Repositorio | 30,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que incorpora innovaciones de eficiencia: atencion linear tipo DeltaNet (proyecciones `in_proj_a`/`in_proj_b`), un indexador de atencion dispersa, bloques de hyper-connection con pesos de inyeccion por bloques y un mecanismo PLE (probablemente positional/parametric language embeddings con hashing n-gram). La torre de vision se publica intacta en BF16 con 333 tensores y 446,6M de parametros. El checkpoint incluye ademas pesos de cabeza MTP (multi-token prediction), que `mlx-vlm` descarta al cargar.

La cuantizacion de precisit evalua la sensibilidad de cada uno de los 624 tensores cuantizables del lenguaje mediante KL-Fisher de segundo orden en BF16. El analisis revela un rango de sensibilidad de en torno a 1 000x por byte: el spine siempre activo (4,1 % de parametros, incluyendo hyper_connection con el 0,61 %, self_attn con el 0,49 %, shared_expert con el 0,23 %, lm_head con el 0,92 % y linear_attn con el 1,81 %) concentra el 79-85 % del error de una cuantizacion uniforme 4@64. Por eso SegKGB reasigna bits hacia ese spine (5-6-8 bits, con algunas unidades incluso a 2 y 3 bits) y comprime la tabla n-gram, ~1 000x menos sensible por byte, a 4@32. Los routers MoE, puertas de shared-expert, pesos de hyper-connection, proyecciones DeltaNet, indexador de atencion dispersa, normas y conv1d se mantienen en BF16. No se detallan los datos de entrenamiento ni si el modelo base uso RLHF/DPO; esa informacion pertenece a la model card upstream de Qwen.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text, con soporte de imagenes y video segun los procesadores incluidos).
- Razonamiento configurable mediante el chat template Jinja de Qwen: soporta `enable_thinking` y `reasoning_effort`.
- Tool calling y function calling, evaluado por el autor con una tasa reportada de 12/12 (100 %) en la suite `precisit_eval_v3`.
- Razonamiento matematico (MATH-500) y cientifico (GPQA-Diamond) con resultados superiores a la cuantizacion uniforme 4-bit.
- Decodificacion de contexto largo: se reportan mediciones a 32K de contexto en BF16 KL, y la arquitectura base incorpora atencion linear para eficiencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de streaming de la tabla n-gram PLE desde disco para reducir el uso de RAM.

## Casos de uso

- Inferencia multimodal en Macs de 24 GB: con SSD-PLE activado por defecto, la model card indica un pico de ~17,25 GiB a 1,6k de contexto, lo que permite usar modelos MoE de 35B (activos) con vision en un MacBook Pro de 24 GB, algo inviable con un checkpoint BF16.
- Asistentes de vision para descripcion y analisis de imagenes: la torre de vision se preserva integra en BF16 (446,6M de parametros), evitando la perdida de calidad que supondria cuantizarla; util para clasificacion, captioning o extraccion de informacion de fotogramas en video.
- Agentes tool-use en local: el autor reporta 12/12 (100 %) en tool-call, por lo que el modelo es adecuado para pipelines agenticos que requieran function calling sobre macOS sin depender de API externa.
- Razonamiento matematico y cientifico de nivel avanzado (MATH-500 nivel 4-5 y GPQA-Diamond): el modelo logra 77,5 % en MATH-500 y 67,7 % en GPQA-Diamond segun la evaluacion del autor, lo que lo hace apto para tutoria STEM o resolucion de problemas en entornos con requisitos de privacidad.
- Cuantizacion y despliegue de infraestructura MLX: este modelo sirve de ejemplo reproducible para desarrolladores que quieran portar modelos MoE grandes a Apple Silicon con precision mixta, comparando el "spine" siempre activo frente a tablas n-gram masivas.
- Investigacion sobre compresion: el articulo de la model card (sensibilidad KL-Fisher, asignacion SegKGB, con 624 unidades y mezcla 2@128 a 8@64) es util como metodologia de referencia para cuantizar otros MoE grandes con tablas de embedding masivas.
- Entornos educativos con Macs: gracias a la licencia Apache 2.0 y al streaming SSD, se puede distribuir un modelo multimodal clase 35B activo en aulas con hardware limited.

## Benchmarks y rendimiento

El autor publica resultados de su suite `precisit_eval_v3` en la model card; los datos exactos disponibles en la informacion proporcionada son:

| Metrica | Resultado reportado | Comparativa |
|---|---|---|
| MATH-500 (nivel 4-5) | 77,5 % | +3,3 pp frente a 4-bit uniforme |
| GPQA-Diamond | 67,7 % | +1,0 pp frente a 4-bit uniforme |
| Tool-Call | 12/12 (100 %) | — |
| Divergencia KL a 32K en BF16 | Reduccion del 48,1 % (1,93x menor) | Frente a 4-bit uniforme (30,43 GiB) |
| Throughput | 55,5 tok/s | — |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- RAM de carga: ~15,63 GiB en modo SSD-PLE (por defecto) y ~17,25 GiB a contexto de 1,6k. Con el modo residente (tabla n-gram en RAM) el autor indica que se necesita un Mac de 48-64 GB o superior.
- GPU recomendada: Apple Silicon. El autor disena esta quant concretamente para Macs de 24 GB.
- En consumer GPU NVIDIA: no disponible, el formato MLX esta pensado para Apple Silicon; para otros entornos seria necesario recurrir a otros formatos del modelo base.
- Despliegue: `mlx` (probado con mlx 0.32.5) y `mlx-vlm` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`). Se necesita `ulimit -n 4096` en macOS para los 384 handles de mmap de la tabla PLE (supera el limite por defecto de 256).
- Latencia y throughput estimados: 55,5 tok/s reportados por el autor (no especifica la maquina ni el contexto exacto).
- Capacidad de contexto practica: la model card reporta mediciones a 32K; a 1,6k el consumo de memoria reportado es ~17,25 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Precision / tamano | Licencia | Plataforma |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD (este) | 56,8B totales / 35,5B cargados | 4,23 bpw checkpoint, 3,78 bpw en memoria, SSD-PLE | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B (base, BF16) | 56,8B | BF16 (~113 GB) | Apache 2.0 | Multiplataforma |
| Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD | 56,8B | 3,78 bpw, linea 6@32, 24 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD | 56,8B | 5,45 bpw, 22,50 GiB cargados, 32 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD | 56,8B | 6,85 bpw, 28,28 GiB cargados, 48 GB | Apache 2.0 | Apple Silicon (MLX) |

Los datos de comparativa frente a otros modelos de tamano similar (por ejemplo, modelos MoE de otros proveedores) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El autor marca esta ficha como "superseded" por la linea unificada `6@32` SSD-PLE: para el mismo footprint en memoria (15,63 GiB) existe una version mas nueva (`3.78bpw-SSD`, 24 GB). Conviene evaluar cual usar antes de adoptarla en produccion.
- Alucinacion: no hay datos especificos, pero es un modelo cuantizado de 4 bits, por lo que la fidelidad respecto a BF16 depende de la precision efectiva; se recomienda validar en el dominio objetivo.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles; no se garantiza un buen rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero exige mantener avisos de atribucion. Verificar la licencia del modelo base Qwen4-35B-A3B, que es Apache 2.0.
- Requiere `mlx-vlm` en un commit concreto (`bb224121e7...`) y `mlx 0.32.5`; versiones distintas pueden romper la carga del modelo o del streaming SSD.
- El streaming SSD-PLE depende de un NVMe con 128 shards mmap y requiere elevar el limite de descriptores (`ulimit -n 4096`) en macOS; en entornos con I/O lenta o SSD no NVMe el rendimiento degrada.
- Los pesos MTP incluidos en el repositorio son descartados al cargar por `mlx-vlm`, por lo que no se aprovechan.
- El recuento de parametros publicado no esta verificado oficialmente; el tamano en disco (30,1 GB) y los datos de RAM de la ficha proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 3.78bpw (24 GB): https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.78bpw-SSD
- Version 5.45bpw (32 GB): https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-5.45bpw-SSD
- Version 6.85bpw (48 GB): https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-6.85bpw-SSD
- TensorLens (visualizacion de asignacion de bits): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.23bpw-SSD
- mlx-vlm (repositorio): https://github.com/Blaizzy/mlx-vlm
