# precisit/Hy4.1-flash-MLX-Mixed-4.71bpw

## Resumen

Hy4.1-flash-MLX-Mixed-4.71bpw es una cuantizacion mixta en formato MLX del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario precisit y orientada a equipos Apple Silicon con 128 GB de memoria unificada. El checkpoint original es un modelo MoE-MLA de 219.4B parametros con 42 capas, 512 expertos enrutados (16 activos mas 1 compartido), atencion dispersa DeepSeek y cuatro tablas Engram de n-gramas que suman 63.36B parametros. Esta version reduce el peso en disco a 120.41 GiB (4.714 bits por parametro efectivos) manteniendo la torre de vision `vit.*` sin cuantizar en BF16.

La propuesta de valor es la asignacion de precision guiada por sensibilidad (SegKGB v2.5) en lugar de una cuantizacion uniforme de 4 bits: el autor reporta 3.04x menos KLD medio a 16K en BF16 y 5.56x menos KL mediana frente a su control uniforme de 4 bits con huella identica. Ademas, las tablas Engram se descargan a SSD por NVMe en streaming automatico (36.88 GiB en disco, 0 GiB en GPU), lo que permite cargar el modelo completo en 84.34 GiB de RAM Metal activa.

Es relevante ahora porque demuestra que modelos MoE de mas de 200B parametros con contexto de 1M pueden ejecutarse en un solo Mac de 128 GB, combinando precision mixta granular, offload a SSD y una torre de vision intacta, algo que hasta hace poco requeria multiples aceleradores de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-MLA (transformer con atencion dispersa) de 42 capas: 512 expertos enrutados con 16 activos + 1 compartido; 12 capas de DeepSeek Sparse Attention + 30 capas de sliding-window attention; 4-stream hyper-connections; 4 tablas Engram de n-gramas |
| Parametros totales | 219.4B (219,405,515,525 en el checkpoint completo); 156,044,899,589 cargados en RAM (lenguaje + vision); 63.36B en tablas Engram descargadas a SSD |
| Parametros activos | 16 expertos enrutados + 1 compartido por token (el numero exacto de parametros activos no esta disponible) |
| Longitud de contexto | 1M (tag 1m-context); verificado Needle PASS a 128K con pico de 105.84 GiB |
| Tipos de cuantizacion | Mixta: affine y MXFP8 con grupos 8@64, 8@32, 6@64, 5@64, 4@128, 3@128, 4@64, 3@64, mxfp8@32, 4@32 y 3@32; tablas Engram en 4@32 uniforme; pesos criticos en BF16 (embed_tokens, lm_head, 36 proyecciones compressed_indexer, 41 routers MoE, 84 matrices hyper-connection, normas, buffers Engram, torre de vision completa) |
| Idiomas soportados | Ingles, chino y multilingue (segun la model card; la lista de idiomas del repo figura como no disponible) |
| Licencia | tencent-hy-license (licencia personalizada "other"; las condiciones de uso comercial no estan detalladas en la informacion disponible) |
| Formato de pesos | safetensors (formato MLX), 25 shards; libreria mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE-MLA de 42 capas con 512 expertos enrutados, de los cuales se activan 16 mas un experto compartido por token. Combina 12 capas de DeepSeek Sparse Attention (con proyecciones `compressed_indexer` que se mantienen en BF16) y 30 capas de atencion de ventana deslizante. Ademas incorpora 4-stream hyper-connections (matrices `hc_pre`/`hc_post`, 84 en total) y cuatro tablas Engram de n-gramas, situadas en las capas 1, 11, 21 y 31, con 63.36B parametros en total y una conv1d y buffers de lookup asociados. El contexto nativo alcanza 1M tokens.

La cuantizacion de precisit se calibro con KL-Fisher de segundo orden sobre full BF16 (metodo SegKGB v2.5) con RDO minimax en tres ejes (EN, Code y Math), sin minimos manuales. Los datos revelaron una fuerte concentracion de sensibilidad: solo 3.22 GiB (2.8% del modelo) concentran la mayor parte de la sensibilidad. La mezcla resultante en los 562 modulos del backbone es `8@64` (209), `8@32` (189), `6@64` (56), `5@64` (40), `4@128` (26), `3@128` (19), `4@64` (16), `3@64` (3), `mxfp8@32` (2), `3@32` (1) y `4@32` (1). Las tablas Engram se cuantizan de forma uniforme en 4@32 y se transmiten desde NVMe SSD en tiempo de ejecucion con gather verificado bit-exacto (max_abs_diff = 0.0). No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y modo instructivo.
- Razonamiento explicito (tag `reasoning`), con evaluaciones de GPQA-Diamond y MATH-500 en la ficha del autor.
- Generacion de codigo: HumanEval+ reportado en 92.7% (152/164).
- Capacidades multimodales: entrada de imagen y video (image-text-to-text) mediante la torre de vision BF16 y el fork `mlx-vlm` (PRs 3061 y 3052), con 4/4 sondas de vision verificadas con pesos reales.
- Tool calling y function calling: 12/12 en el benchmark de esquemas de tool-call.
- Razonamiento multi-paso y soporte de agentes (tags `tool-calling`, `reasoning`).
- Contexto largo de hasta 1M tokens, con prueba Needle PASS a 128K en texto.
- Multilingue con foco en ingles y chino.
- Memoria Engram de n-gramas con streaming automatico desde SSD.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias al contexto de 1M tokens, gestionando documentos de producto o contratos largos sin truncar.
- Generacion de codigo en produccion: el 92.7% en HumanEval+ y el soporte de tool calling permiten integrarlo en revisiones de codigo o pipelines de CI/CD con llamadas a herramientas.
- Asistente de analisis de documentos largos con imagenes: la torre de vision BF16 sin cuantizar permite razonar sobre capturas, diagramas o paginas escaneadas junto al texto completo del documento.
- Agentes autonomos con herramientas: el 12/12 en esquemas de tool-call lo hace apto para orquestar APIs y flujos multi-paso en local, sin enviar datos a terceros.
- Prototipado de investigacion en Mac de 128 GB: evaluar un MoE de 219B con precision mixta y comparar contra la referencia BF16 con el control uniforme 4-bit del mismo autor.
- Analisis de video e imagen en local: el pipeline image-text-to-text con mlx-vlm permite tareas de descripcion, extraccion de informacion o control de calidad visual sin conexion.
- Procesamiento offline de lotes de texto en equipos Apple para entornos con requisitos de privacidad, dado que todo el modelo corre en memoria local.

## Benchmarks y rendimiento

Resultados reportados por el autor en `precisit_eval_v3` (grader `strict-v2`) frente a su control uniforme de 4 bits con huella identica:

| Benchmark | Mixed 4.71bpw | Control uniforme 4-bit |
|---|---|---|
| KLD medio a 16K (BF16) | 0.1476 | 0.4479 |
| P99 tail KLD | 2.56 | 7.30 |
| KL mediana | 0.0073 | 0.0408 |
| Acuerdo Top-1 con BF16 | 90.0% | 81.5% |
| GPQA-Diamond | 83.8% (166/198) | 18 peor en el corte |
| MATH-500 L4-5 | 88.3% (106/120) | no disponible |
| HumanEval+ | 92.7% (152/164) | no disponible |
| Tool-Call Schema | 12/12 | no disponible |
| Sondas de vision | 4/4 | no disponible |

Los resultados son mediciones internas del autor y no comparan contra modelos de terceros. No se han publicado resultados de benchmarks oficiales de tencent/Hy4.1-flash en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 84.34 GiB de RAM Metal activa al cargar con vision (83.47 GiB solo texto); pico de 85.58 GiB a 1K, 94.84 GiB a 64K y 105.84 GiB a 128K.
- Equipo objetivo: Apple M5 Max con 128 GB de RAM (requiere elevar el limite de GPU para 128K). Existen variantes del autor para 96 GB (4.20bpw, 71.28 GiB cargados) y 64 GB (2.88bpw, 52.28 GiB cargados, verificado en M5 Pro con limite GPU de 56 GiB).
- Disco: 120.41 GiB de payload en 25 shards, de los cuales 36.88 GiB (tablas Engram) se transmiten desde NVMe SSD en tiempo de ejecucion.
- GPU de datacenter: no disponible; esta version esta optimizada para Metal/MLX y no se evalua en A100, H100 ni RTX 4090.
- Despliegue: libreria MLX con mlx-vlm (PRs 3061 para multimodal o 3052 para solo texto). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-flash-MLX-Mixed-4.71bpw | 219.4B (MoE, 16+1 activos) | 1M | tencent-hy-license | Hugging Face, 412 descargas |
| Hy4.1-flash-MLX-Mixed-4.20bpw (precisit) | 219.4B | 1M | tencent-hy-license | Hugging Face; 96 GB Mac, 1.88x menor KLD medio que 4-bit uniforme |
| Hy4.1-flash-MLX-Mixed-2.88bpw (precisit) | 219.4B | 1M | tencent-hy-license | Hugging Face; 64 GB Mac, 52.28 GiB cargados |
| tencent/Hy4.1-flash (original) | 219.4B | 1M | tencent-hy-license | Hugging Face (revision 0db369642c550cab91645d0c4a6bc1739da2ac0c) |

La informacion disponible no incluye comparativas con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: no esta respaldada oficialmente por Tencent y los benchmarks son evaluaciones internas del autor.
- La licencia tencent-hy-license es personalizada; las condiciones de uso comercial no estan detalladas en la informacion disponible y deben revisarse antes de produccion.
- Requiere un Mac con al menos 64 GB de RAM; para maximizar calidad se necesita un equipo de 128 GB con limite de GPU elevado.
- A 128K tokens de contexto el pico de memoria alcanza 105.84 GiB, cerca del limite de un Mac de 128 GB; el contexto de 1M no esta verificado en esta configuracion.
- Dependencia de forks no fusionados de mlx-vlm (PRs 3061 y 3052); la disponibilidad y mantenimiento de esas ramas no esta garantizada.
- El rendimiento fuera de Apple Silicon no esta soportado ni documentado.
- Riesgo de alucinacion y sesgos heredados del modelo base: no se han publicado evaluaciones de sesgo en la informacion disponible.
- Las tablas Engram en SSD introducen dependencia de la velocidad de almacenamiento NVMe en la latencia de inferencia; no se han publicado mediciones de throughput.
- El soporte multilingue se limita, segun la descripcion, a ingles, chino y "multilingue" generico; el rendimiento en castellano no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Coleccion de cuantizaciones MLX: https://huggingface.co/collections/precisit/hy41-flash-219b-mlx-segkgb
- Variante 4.20bpw: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Variante 2.88bpw: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Mapa interactivo de bits (TensorLens): https://tensorlens.dev/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- PR multimodal de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3061
- PR solo texto de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
