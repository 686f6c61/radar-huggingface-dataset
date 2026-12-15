# precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD

## Resumen

Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD es una cuantización de precisión mixta en formato MLX del modelo multimodal Qwen/Qwen3.8-Flash-Next (180B parámetros totales, 335,28 GiB en BF16), publicada por el usuario precisit para Apple Silicon. El modelo base es un MoE multimodal con torre de visión, capaz de procesar imagen y texto, con 48 capas y 512 expertos enrutados por capa, además de una tabla n-gram PLE de 51,20B parámetros y una cabeza MTP.

La aportación principal de esta ficha es la asignación de bits guiada por sensibilidad (SegKGB) medida en el checkpoint BF16 completo, que concentra la precisión en la columna vertebral siempre activa (unos 5,0B parámetros: hyper_connection, self_attn, shared_expert, lm_head, linear_attn) y reduce la de tensores poco sensibles. El resultado son 3,859 bits por parámetro efectivos y un payload de 80,87 GiB en 17 shards, con la tabla PLE n-gram (29,80 GiB) transmitida por streaming desde NVMe SSD mediante ple_storage, lo que permite cargar el modelo completo en un Mac de 64 GB con unos 50,9 GiB de RAM.

Es relevante porque demuestra que un modelo de 180B con visión y sin poda de expertos puede ejecutarse en hardware de consumo Apple Silicon manteniendo, según el autor, mejor KL frente al BF16 verdadero que una cuantización uniforme de 4 bits de 105,5 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atención lineal tipo DeltaNet, atención dispersa, hyper_connection de 4 flujos, torre de visión y cabeza MTP) |
| Parametros totales | 179.999.981.459 (180B) en el checkpoint; 51,20B corresponden a la tabla n-gram PLE |
| Parametros activos | No disponible (el autor cita una columna vertebral siempre activa de ~5,0B parámetros, menos del 2,8% del total) |
| Longitud de contexto | No disponible (se mencionan pruebas a 1,6k tokens de contexto; la etiqueta long-context está presente) |
| Tipos de cuantizacion | Precisión mixta afín: 2@128, 2@64, 3@128, 3@64, 4@128, 4@32, 4@64, 5@64, 6@64, 8@32 y 8@64; tabla PLE uniforme 4@32; torre de visión y routers en BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiqueta license: other) |
| Formato de pesos | safetensors (MLX), 17 shards, 86.833.831.448 bytes (80,87 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE multimodal de 48 capas con 512 expertos enrutados por capa y cero expertos podados en esta cuantización. Incorpora mecanismos poco habituales: atención lineal DeltaNet (con tensores in_proj_a e in_proj_b mantenidos en BF16), atención dispersa con indexador propio, bloques hyper_connection de 4 flujos, expertos compartidos con compuertas, una cabeza MTP (multi-token prediction) y una tabla n-gram PLE (probablemente "per-layer embedding" o similar) de 128 shards y ancho 160. La torre de visión completa (333 tensores, 446,6M parámetros, 0,836 GiB) se conserva en BF16 byte a byte respecto al original.

El proceso de cuantización es el elemento diferencial: el autor aplica SegKGB, una medición de sensibilidad KL-Fisher de segundo orden en BF16 completo sobre el checkpoint de 335,28 GiB con un pico de 18,05 GiB de RAM mediante streaming O(1-layer). La asignación de bits se resuelve con optimización minimax RDO multi-eje (inglés, código y matemáticas) con ponderación de margen de decisión β = 1,0 y sin suelos manuales. Los routers MoE, compuertas de expertos compartidos, pesos de inyección de hyper_connection, indexador de atención dispersa, normas y conv1d se mantienen en BF16; los búferes de hash n-gram permanecen en I64. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento, con etiquetas think según las etiquetas del repositorio (reasoning).
- Comprensión de imágenes y texto (pipeline image-text-to-text), con torre de visión BF16 intacta y procesadores de imagen y vídeo incluidos.
- Generación de código y matemáticas, con asignación de bits optimizada específicamente para esos dominios.
- Soporte de tool calling y function calling (etiqueta tool-calling).
- Capacidades de agente y razonamiento multi-paso (etiqueta reasoning).
- Contexto largo (etiqueta long-context; longitud exacta no disponible).
- Cabeza MTP incluida para decodificación multi-token (aunque mlx-vlm la descarta al cargar).
- Streaming de la tabla PLE desde NVMe SSD con verificación bit-exacta (max_abs_diff = 0.0).

## Casos de uso

- Asistente multimodal local en Mac de 64 GB: el modelo completo con visión y 512 expertos se carga en unos 50,9 GiB de RAM, permitiendo describir imágenes, responder preguntas sobre capturas o documentos escaneados sin depender de la nube.
- Generación de código en estaciones de trabajo Apple Silicon: la asignación de bits protege las capas sensibles para código y el autor reporta 95,0% en HumanEval+, adecuado para autocompletado y refactorización asistida en local.
- Agentes con tool calling en flujos de automatización: la etiqueta tool-calling y el razonamiento multi-paso permiten encadenar llamadas a APIs o scripts en pipelines internos con datos que no deben salir del equipo.
- Análisis de documentos con imágenes: la torre de visión BF16 sin cuantizar procesa diagramas, gráficos y tablas en informes técnicos, con 8/8 pruebas de visión superadas según el autor.
- Investigación sobre cuantización de precisión mixta: el repositorio sirve como referencia reproducible de asignación de bits por sensibilidad KL-Fisher con streaming SSD, útil para estudiar el equilibrio entre memoria y calidad en modelos MoE.
- Prototipado de razonamiento de contexto largo en local: la etiqueta long-context y el streaming PLE permiten experimentar con ventanas amplias en hardware de consumo, aunque el rendimiento a contextos muy largos no está documentado.
- Despliegue offline en entornos con restricciones de conectividad: al ejecutarse íntegramente en Apple Silicon con mlx-vlm, es viable en laboratorios o entornos aislados sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Este modelo (3.85bpw SSD) | Uniforme 4-bit (105,5 GiB) | BF16 verdadero (335,3 GiB) |
|---|---|---|---|
| KL frente a BF16 (menor es mejor) | -6,98% relativo (p=0,0011) | Referencia | 0 |
| HumanEval+ | 95,0% | 93,3% | No disponible |
| RAM de carga | 50,90 GiB | No disponible | No disponible |
| RAM pico a 1,6k contexto | 51,75 GiB | No disponible | No disponible |
| Velocidad de decodificación | 32,1 tok/s (M5 Pro) | No disponible | No disponible |
| Velocidad de prefill | 754,6 tok/s | No disponible | No disponible |
| Pruebas de visión | 8/8 PASS | No disponible | No disponible |

Las mediciones se realizaron con el mismo profesor BF16 de 32.768 tokens, los mismos prompts, mlx 0.32.5 y mlx-vlm en el commit bb224121. No se han publicado resultados de MMLU, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 50,90 GiB de carga y 51,75 GiB de pico a 1,6k de contexto con streaming SSD-PLE activado; en modo residente (tabla PLE de 29,80 GiB en RAM) el requisito sube a unos 80 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada; validado en Mac mini M5 Pro de 64 GB con límite cableado de 56 GiB. En Mac de 96-128 GB se recomienda el modo residente.
- Cabe en GPU de consumo: sí, en Mac de 64 GB con streaming SSD; no está pensado para GPU NVIDIA (formato MLX).
- Opciones de despliegue: mlx-vlm (commit bb224121 o posterior) con mlx 0.32.5; requiere ulimit -n 4096 en macOS para el streaming de 128 shards. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,1 tok/s de decodificación y 754,6 tok/s de prefill en M5 Pro según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD | 180B (MoE) | No disponible | qwen-community-1.0 | MLX safetensors | Hugging Face |
| Qwen3.8-Flash-Next (BF16) | 180B (MoE) | No disponible | qwen-community-1.0 | safetensors | Hugging Face |
| mlx-community/Qwen3.8-Flash-Next-4bit-mtp | 180B (MoE) | No disponible | qwen-community-1.0 | MLX safetensors | Hugging Face |

La comparativa se limita al ecosistema del propio modelo base porque no se dispone de datos sobre alternativas de otros fabricantes en la información proporcionada. Frente a la cuantización uniforme de 4 bits de mlx-community, esta versión reduce el tamaño de 105,5 GiB a 80,87 GiB y mejora KL y HumanEval+ según las mediciones del autor.

## Limitaciones y advertencias

- Licencia qwen-community-1.0: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; las condiciones no se detallan en la información disponible.
- Riesgo de alucinación inherente a modelos de 180B cuantizados a 3,859 bits por parámetro; la cuantización mixta reduce pero no elimina la degradación frente al BF16.
- El modo por defecto depende de streaming desde NVMe SSD: requiere un SSD rápido y ulimit -n 4096 en macOS; un SSD lento o un límite de descriptores insuficiente degradará el rendimiento o impedirá la carga.
- La cabeza MTP se incluye en los pesos pero mlx-vlm la descarta al cargar, por lo que la decodificación especulativa multi-token no está aprovechada en el flujo estándar.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible; las pruebas de contexto se limitan a 1,6k tokens.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 15 de diciembre de 2026: es una publicación reciente sin validación independiente de la comunidad.
- El recuento de parámetros no está verificado según la propia plataforma; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- Dependencia de una versión concreta de mlx-vlm (commit bb224121) y de mlx 0.32.5; cambios posteriores en la librería pueden romper la compatibilidad con qwen4_exp y ple_storage.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Qwen3.8-Flash-Next-MLX-Mixed-3.85bpw-SSD
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Comparativa citada: mlx-community/Qwen3.8-Flash-Next-4bit-mtp (sin URL directa en la información disponible)
