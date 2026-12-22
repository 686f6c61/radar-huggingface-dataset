# precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD

## Resumen

`precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD` es una cuantización mixta en precisión de 3,859 bits por parámetro del modelo multimodal `Qwen/Qwen3.8-Flash-Next` (180.000 millones de parámetros totales, 335,28 GiB en BF16), publicada por el usuario `precisit` para Apple Silicon mediante la librería MLX y `mlx-vlm`. No es un modelo nuevo: es una redistribución optimizada del checkpoint base de Qwen con asignación de bits guiada por sensibilidad (método `SegKGB`), orientada a ejecutar el modelo completo en Macs de 64 GB de memoria unificada.

La innovación principal es doble. Por un lado, la asignación de precisión se calcula con una medición de sensibilidad KL-Fisher de segundo orden sobre el checkpoint BF16 completo, protegiendo el "spine" computacional siempre activo (hiper-conexiones, atención, expertos compartidos, `lm_head`) con 5-8 bits y comprimiendo agresivamente las partes de baja sensibilidad. Por otro, la tabla n-gram PLE de 51,20 mil millones de parámetros (29,80 GiB) se transmite desde SSD NVMe con `group_size=32` de forma bit-exacta, liberando entre 24 y 30 GiB de RAM.

El resultado declarado por el autor es que el modelo multimodal completo (512/512 expertos, sin poda, torre de visión BF16 intacta) cabe en un Mac de 64 GB con unos 50,9 GiB de RAM de carga y 32,1 tok/s de decodificación en un M5 Pro, superando estadísticamente a una cuantización uniforme de 4 bits de 105,5 GiB en KL frente al BF16 verdadero (-6,98%, p=0,0011) y en HumanEval+ (95,0% frente a 93,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (48 capas x 512 expertos enrutados, 0 podados) con hiper-conexiones de 4 flujos, DeltaNet/atención lineal, atención dispersa con indexador y cabeza MTP; librería MLX / mlx-vlm (`qwen4_exp`) |
| Parametros totales | 179.999.981.459 (~180B), según la model card; incluye torre de visión de 446,6M parámetros y tabla n-gram PLE de 51,20B |
| Parametros activos | No disponible (la model card menciona un "spine" siempre activo de ~5,0B parámetros, <2,8% del total) |
| Longitud de contexto | No disponible (etiqueta `long-context`; las mediciones se hicieron con contexto de 1,6k tokens y ventana de referencia de 32.768 tokens en el profesor BF16) |
| Tipos de cuantizacion | Mixta afín con asignación por sensibilidad: `2@128` (5), `2@64` (4), `3@128` (67), `3@64` (18), `4@128` (4), `4@32` (128), `4@64` (1), `5@64` (97), `6@64` (213), `8@32` (88), `8@64` (97); tabla PLE uniforme `4@32`; efectivo 3,859 bpw |
| Idiomas soportados | No disponible |
| Licencia | `qwen-community-1.0` (etiqueta `license: other`, enlace a `LICENSE`) |
| Formato de pesos | Safetensors (MLX), 17 shards, 86.833.831.448 bytes (80,87 GiB); incluye `ple-store.json` para streaming SSD y ficheros `config.resident.json` / `model.safetensors.index.resident.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 48 capas con 512 expertos enrutados por capa, sin poda alguna en esta cuantización. Incluye componentes estructurales poco habituales: bloques de hiper-conexión de 4 flujos (`hyper_connection`), capas de atención lineal tipo DeltaNet (`linear_attn`), atención dispersa con indexador, expertos compartidos con compuertas, y una cabeza MTP (multi-token prediction) cuyos pesos se incluyen en `4@64` aunque `mlx-vlm` los descarta al cargar. La torre de visión (333 tensores, 446,6M parámetros, 0,836 GiB) se mantiene íntegramente en BF16, byte a byte idéntica a la de Qwen. También quedan sin cuantizar los routers MoE, las compuertas de expertos compartidos, los pesos de inyección por bloques de hiper-conexión, `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atención dispersa, normas y conv1d, y los búferes hash n-gram en I64.

No se describe en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se detalla es el proceso de cuantización: `SegKGB` mide la sensibilidad KL-Fisher de segundo orden directamente sobre el checkpoint BF16 de 335,28 GiB con un pico de solo 18,05 GiB de RAM mediante streaming de una capa, con optimización minimax RDO multi-eje (inglés, código, matemáticas), ponderación por margen de decisión β = 1,0 y sin suelos manuales de bits. La tabla n-gram PLE (128 shards, ancho 160) se cuantiza uniformemente a `4@32` y se transmite desde SSD NVMe con `ple_storage`, verificado bit-exacto (`max_abs_diff = 0.0`).

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto), con etiquetas think para modo de razonamiento según las etiquetas del repositorio.
- Comprensión de imágenes y vídeo: la torre de visión BF16 se mantiene intacta y se incluyen los configs del procesador de imagen y vídeo; el autor reporta 8/8 pruebas de visión superadas.
- Soporte de tool calling / function calling (etiqueta `tool-calling`).
- Razonamiento multi-paso y uso en agentes (etiquetas `reasoning`, `tool-calling`).
- Contexto largo (etiqueta `long-context`), aunque la longitud exacta no está disponible.
- Generación de código y matemáticas, optimizadas explícitamente durante la asignación de bits (ejes EN + Code + Math).
- Predicción multi-token (cabeza MTP incluida en los pesos, descartada por `mlx-vlm` al cargar).
- Ejecución en Apple Silicon con MLX y `mlx-vlm`, con streaming de la tabla PLE desde SSD NVMe.

## Casos de uso

- Asistente multimodal local en Mac de 64 GB: el modelo completo (180B, 512 expertos, torre de visión BF16) cabe en unos 51,75 GiB de pico a 1,6k de contexto, lo que permite describir imágenes, responder preguntas sobre capturas o documentos escaneados sin conexión a la nube.
- Análisis de documentos e imágenes en flujos de trabajo de oficina: con la torre de visión intacta y soporte de tool calling, se puede encadenar OCR visual con llamadas a funciones para extraer datos estructurados de facturas o formularios.
- Generación y revisión de código asistida por agente: las etiquetas `reasoning` y `tool-calling`, junto con la protección de bits en el eje Code, lo hacen adecuado para tareas de edición de código multi-paso con herramientas externas.
- Prototipado de investigación en cuantización: al ser una cuantización documentada con mediciones de KL frente al BF16 verdadero, sirve como referencia reproducible para estudiar asignación de bits por sensibilidad en modelos MoE de gran tamaño.
- Razonamiento matemático de contexto largo: el eje Math optimizado en el RDO y la ventana de contexto extendida permiten resolver problemas con enunciados largos y cadenas de razonamiento.
- Evaluación de calidad de cuantizaciones: el autor publica comparaciones frente a `mlx-community/Qwen3.8-Flash-Next-4bit-mtp` y al BF16 de 335,3 GiB, útil para decidir qué cuantización desplegar en producción local.
- Servicio de inferencia local con privacidad estricta: al ejecutarse íntegramente en un Mac, los datos de imagen y texto no salen del equipo, lo que encaja en entornos sanitarios, legales o financieros.

## Benchmarks y rendimiento

Los datos disponibles se limitan a mediciones del autor frente al BF16 verdadero (32.768 tokens) y a una cuantización uniforme de 4 bits:

| Metrica | Este modelo (3.85bpw SSD) | Uniforme 4-bit (105.5 GiB) | Notas |
|---|---|---|---|
| KL frente a BF16 verdadero | -6,98% (mejor) | Referencia | p = 0,0011 |
| HumanEval+ | 95,0% | 93,3% | Mismos prompts y `mlx 0.32.5` |
| RAM de carga | 50,90 GiB | 105,5 GiB | Mac mini M5 Pro, 56 GiB wired cap |
| Pico de RAM a 1,6k ctx | 51,75 GiB | No disponible | — |
| Decodificacion | 32,1 tok/s | No disponible | M5 Pro |
| Prefill | 754,6 tok/s | No disponible | M5 Pro |
| Pruebas de vision | 8/8 PASS | No disponible | — |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~50,9 GiB de RAM de carga y ~51,75 GiB de pico a 1,6k de contexto con streaming SSD-PLE activado (por defecto). En modo residente (tabla PLE de 29,80 GiB en RAM) se necesita bastante más memoria; el autor indica que es para Macs de 96-128+ GB.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor verificó en un Mac mini M5 Pro con 56 GiB de límite wired y un Mac de 64 GB. No hay datos para GPUs NVIDIA.
- Cabe en consumer GPU: no aplica directamente; el objetivo declarado son Macs de 64 GB. En GPUs NVIDIA de consumo no está soportado porque el formato es MLX.
- Opciones de despliegue: `mlx-vlm` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`) con `mlx 0.32.5`, soporte de `qwen4_exp` y `ple_storage`. Requiere `ulimit -n 4096` en macOS para los 128 shards mmap. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,1 tok/s de decodificación y 754,6 tok/s de prefill en M5 Pro, medidos a 1,6k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD` | 180B (3,859 bpw, 80,87 GiB) | No disponible | HumanEval+ 95,0%; KL -6,98% frente a uniforme 4-bit | `qwen-community-1.0` | Hugging Face, MLX |
| `mlx-community/Qwen3.8-Flash-Next-4bit-mtp` | 180B (uniforme 4-bit, 105,5 GiB) | No disponible | HumanEval+ 93,3%; KL de referencia | No disponible | Hugging Face, MLX |
| `Qwen/Qwen3.8-Flash-Next` (BF16) | 180B (335,28 GiB) | No disponible | Referencia de verdad (profesor) | Licencia Qwen | Hugging Face |

## Limitaciones y advertencias

- El modelo solo funciona con `mlx-vlm` y MLX en Apple Silicon; no es portable a CUDA, vLLM, llama.cpp ni Ollama.
- Requiere una versión concreta de `mlx-vlm` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`) y `mlx 0.32.5`; versiones distintas pueden no cargar el formato `ple_storage`.
- En macOS es necesario elevar el límite de descriptores de fichero (`ulimit -n 4096`) por los 128 shards mmap.
- El streaming SSD-PLE depende de un disco NVMe rápido; el rendimiento caerá con almacenamiento lento, y el modo residente exige 96-128+ GB de RAM.
- La licencia `qwen-community-1.0` impone restricciones de uso comercial que deben revisarse en el fichero `LICENSE`; no es una licencia permisiva estándar.
- La cabeza MTP incluida se descarta al cargar con `mlx-vlm`, por lo que la predicción multi-token no se aprovecha de serie.
- Los datos de benchmarks son escasos y provienen únicamente del autor (KL, HumanEval+, pruebas de visión); no hay MMLU, GSM8K ni evaluaciones independientes.
- Riesgo de alucinación y sesgos: no hay información disponible sobre evaluación de sesgos ni sobre tasas de alucinación en la model card.
- El recuento de parámetros no está verificado por la plataforma; el tamaño del repo (86,8 GB) es la referencia fiable de almacenamiento.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe más allá de lo que indique el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD
- Librería `mlx-vlm` (commit usado): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Licencia: fichero `LICENSE` dentro del repositorio de Hugging Face
