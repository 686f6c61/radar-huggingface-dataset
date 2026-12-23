# precisit/Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw

## Resumen

Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw es una cuantizacion de precision mixta en formato MLX del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario precisit y orientada a Apple Silicon. El modelo base es un transformer MoE multimodal (image-text-to-text) de 180 000 millones de parametros totales (335,28 GiB en BF16), con 48 capas y 512 expertos enrutados por capa, torre de vision y cabeza MTP. Esta version reduce el peso a 95,37 GiB (102 403 065 024 bytes, 20 shards) con una media efectiva de 4,551 bits por parametro.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 180B con vision en Macs de 96-128 GB de memoria unificada, algo inviable con el checkpoint BF16 original. El autor emplea una asignacion de bits guiada por sensibilidad (algoritmo SegKGB) que protege la columna vertebral de computo siempre activa (unos 5 000 millones de parametros) con 5-8 bits, mientras comprime la tabla n-gram PLE de 51 200 millones de parametros a 3 bits por grupo de 32, con streaming opcional desde SSD NVMe.

No hay informacion disponible sobre el modelo base Qwen3.8-Flash-Next en la documentacion proporcionada mas alla de los datos de esta cuantizacion; los detalles de entrenamiento, idiomas y benchmarks del modelo original no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal DeltaNet, sparse attention, hyper-connection de 4 flujos y cabeza MTP; 48 capas x 512 expertos enrutados |
| Parametros totales | 179 999 981 459 (180B) en el checkpoint base; la cuantizacion conserva todos los parametros (incluida la torre de vision BF16 de 446,6M y la cabeza MTP) |
| Parametros activos | No disponible (el autor no publica el numero de parametros activos; la "columna vertebral" siempre activa se estima en ~5,0B segun la model card) |
| Longitud de contexto | No disponible (etiqueta long-context; mediciones a 1,6k y 32 768 tokens de profesor) |
| Tipos de cuantizacion | MLX affine de precision mixta: 3@128 (1 tensor), 3@32 (128), 4@128 (37), 4@32 (2), 4@64 (35), 5@64 (22), 6@64 (67), 8@32 (182), 8@64 (248); media efectiva 4,551 bpw; torre de vision, routers, gates, normas y conv1d en BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiqueta license: other) |
| Formato de pesos | safetensors en libreria MLX (20 shards); requiere mlx-vlm con soporte qwen4_exp y ple_storage |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 48 capas con 512 expertos enrutados por capa y cero poda de expertos en esta cuantizacion. Incorpora mecanismos poco habituales: atencion lineal DeltaNet (con `in_proj_a`/`in_proj_b` mantenidos en BF16), un indexador de atencion dispersa, bloques hyper-connection de 4 flujos, expertos compartidos con gates, una tabla n-gram PLE de 128 shards de ancho 160 (51 200 millones de parametros, 28,4% del total) y una cabeza MTP (multi-token prediction) cuyos pesos se incluyen pero mlx-vlm descarta al cargar. La torre de vision (333 tensores, 446,6M de parametros, 0,836 GiB) se mantiene byte-exacta en BF16 respecto a Qwen.

No hay informacion disponible sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO al modelo base. La innovacion tecnica destacable de esta version es el proceso de cuantizacion: medicion de sensibilidad KL-Fisher de segundo orden directamente sobre el checkpoint BF16 de 335,28 GiB mediante streaming O(1-layer) con 18,05 GiB de RAM pico, optimizacion RDO minimax multi-eje (ingles, codigo, matematicas) con ponderacion de margen de decision beta = 1,0 y sin suelos manuales. El autor reporta una reduccion del 63,79% en divergencia KL respecto a la cuantizacion uniforme de 4 bits (2,76 veces menor, 64 de 64 secuencias ganadas), usando 10,1 GiB menos de disco y hasta 43,3 GiB menos de RAM pico.

## Capacidades

- Generacion de texto y razonamiento, con etiquetas think y parametro `reasoning_effort` (las mediciones usan `reasoning_effort=low`).
- Comprension de imagenes y video (pipeline image-text-to-text; torre de vision BF16 intacta y procesadores de imagen/video incluidos).
- Tool calling y function calling (etiqueta tool-calling).
- Razonamiento multi-paso y uso en agentes (etiqueta reasoning).
- Contexto largo (etiqueta long-context; el autor mide a 32 768 tokens).
- Prediccion multi-token (cabeza MTP incluida en los pesos, aunque mlx-vlm la descarta al cargar).
- Capacidades multilingues: no disponible.
- Modo de pensamiento: etiquetas think mencionadas en la model card.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imagenes y texto con la torre de vision BF16 intacta, por lo que puede describir fotos, extraer texto de capturas o responder preguntas sobre diagramas sin salir del equipo, usando `mlx_vlm.generate` con `--image`.
- Razonamiento y analisis de documentos largos: con soporte de contexto largo y 48 capas MoE, es adecuado para resumir o extraer informacion de documentos extensos en local, manteniendo los datos en el Mac.
- Agentes con tool calling: las etiquetas tool-calling y reasoning indican soporte para function calling y razonamiento multi-paso, util en flujos de automatizacion locales que consultan APIs o ejecutan acciones.
- Generacion de codigo asistida en local: la cuantizacion se optimizo con RDO multi-eje que incluye codigo y matematicas, por lo que es una opcion para autocompletado y explicacion de codigo en entornos Apple Silicon sin conexion.
- Prototipado de investigacion en IA multimodal: investigadores con Mac de 128 GB pueden experimentar con un modelo de 180B y vision sin infraestructura de GPU, comparando contra el BF16 de referencia.
- Despliegue en Mac de 96 GB con streaming SSD: activando el toggle SSD-PLE (`config.ssd-ple.json`), la RAM de carga baja de 95,07 GiB a 71,09 GiB (72,15 GiB a 1,6k de contexto con vision), lo que permite servir el modelo en equipos de 96 GB con verificacion bit-exacta (`max_abs_diff = 0.0`).
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `ple-store.json` y configuraciones alternativas, util para reproducir mediciones de KL y PPL frente al profesor BF16.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de KL, PPL y benchmarks de capacidad frente al profesor BF16 de 335,3 GiB y a `mlx-community/Qwen3.8-Flash-Next-4bit-mtp`, pero el contenido citado se corta en la fila de KL (`True KL(p_BF16 |`) y no se muestran los valores numericos completos ni los benchmarks de capacidad. No se han publicado resultados de benchmarks completos en la informacion disponible.

Datos parciales si constan: reduccion de KL del 63,79% frente a 4 bits uniforme (2,76 veces menor, 64/64 secuencias ganadas), payload de 95,37 GiB frente a 105,5 GiB de `mlx-community/4bit-mtp`, y mediciones realizadas sobre el mismo profesor de 32 768 tokens con `mlx 0.32.5`, `mlx-vlm bb224121`, decodificacion greedy, `reasoning_effort=low` y `max_tokens=2048`.

## Requisitos de hardware

- VRAM/RAM estimada: 95,07 GiB de carga en modo residente; 95,99 GiB a 1,6k de contexto con vision. Con el toggle SSD-PLE: 71,09 GiB de carga y 72,15 GiB a 1,6k de contexto con vision.
- Equipos recomendados: Mac de 128 GB como configuracion principal (residente) y Mac de 96 GB con streaming SSD-PLE. El autor menciona que la reasignacion de bits permite encajar el modelo en un Mac de 64 GB, aunque sin cifras de RAM para ese caso.
- GPU: disenado para Apple Silicon (memoria unificada); no se indica soporte para A100, H100 ni RTX 4090.
- Despliegue: mlx-vlm en un commit concreto (`bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`) con `mlx 0.32.5`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Ajuste de sistema: en macOS con los 128 shards PLE hay que ejecutar `ulimit -n 4096` porque se abren 384 descriptores mmap y el limite por defecto es 256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next MLX Mixed 4.55bpw (este) | 180B totales, 48 capas x 512 expertos | No disponible (medido a 32 768 tokens) | 95,37 GiB | qwen-community-1.0 | Hugging Face, MLX |
| mlx-community/Qwen3.8-Flash-Next-4bit-mtp | 180B totales | No disponible | 105,5 GiB | No disponible en la informacion | Hugging Face, MLX |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B totales, 335,28 GiB | No disponible | 335,28 GiB | No disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B | ~35B (mencionado como referencia de sensibilidad) | No disponible | No disponible | No disponible | No disponible |

Frente a `mlx-community/4bit-mtp`, esta cuantizacion ocupa 10,1 GiB menos y logra una KL 2,76 veces menor segun el autor. Frente al BF16 original, reduce el tamano en un 71,5% aproximadamente (335,28 GiB a 95,37 GiB) manteniendo la torre de vision intacta.

## Limitaciones y advertencias

- Requiere una version muy concreta de mlx-vlm (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1`) y `mlx 0.32.5`; versiones distintas pueden no cargar el modelo por el soporte de qwen4_exp y ple_storage.
- La cabeza MTP se incluye en los pesos pero mlx-vlm la descarta al cargar, por lo que no se aprovecha la prediccion multi-token.
- El modo SSD-PLE exige copiar manualmente `config.ssd-ple.json` y `model.safetensors.index.ssd-ple.json`, ademas de ajustar `ulimit -n 4096` en macOS.
- La licencia qwen-community-1.0 ("other") puede imponer restricciones de uso comercial; no se detallan los terminos en la informacion disponible.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- El modelo base es de 180B con cuantizacion agresiva a 3 bits en la tabla PLE; aunque el autor reporta verificacion bit-exacta del streaming, la calidad del modelo cuantizado frente al BF16 solo esta documentada parcialmente (la tabla de benchmarks queda truncada).
- El recuento de parametros de Hugging Face esta sin verificar; el autor declara 179 999 981 459 parametros en el checkpoint.
- Solo es ejecutable en Apple Silicon con memoria unificada; no hay soporte documentado para GPUs NVIDIA o AMD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Visualizacion de asignacion de bits (TensorLens): https://tensorlens.dev/precisit/Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw
- Repositorio mlx-vlm (commit usado): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
