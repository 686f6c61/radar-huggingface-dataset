# precisit/Hy4.1-flash-MLX-Mixed-4.20bpw

## Resumen

Hy4.1-flash MLX Mixed 4.20bpw es una cuantizacion mixta de precision del modelo multimodal tencent/Hy4.1-flash, un MoE de 219.4B parametros con arquitectura MoE-MLA (atención multi-cabezal latente dispersa), 4-stream hyper-connections, contexto de 1M tokens y tablas Engram apagables a SSD. La publica el usuario precisit en Hugging Face el 25 de diciembre de 2026, con licencia tencent-hy-license y librería MLX, y esta diseñada especificamente para Macs Apple Silicon de 96 GB.

El problema que resuelve es el ajuste de un checkpoint de 219.4B en memoria unificada de Mac sin sacrificar calidad: mediante asignacion de bits guiada por sensibilidad (SegKGB v2.5), redistribuye bits desde expertos enrutados frios (2-4 bits) hacia la columna vertebral de razonamiento siempre activa (5-8 bits) y deja las tablas Engram en streaming desde NVMe SSD, logrando 71.28 GiB de RAM activa con la torre de vision BF16 intacta. Es relevante porque demuestra que un modelo de 1M de contexto y multimodal puede ejecutarse en hardware de consumo Apple Silicon con calidad cercana a BF16 en tareas de razonamiento, codigo y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-MLA (Mixture of Experts con Multi-head Latent Attention), 4-stream hyper-connections, tablas Engram con offload a SSD |
| Parametros totales | 219.405.515.525 (checkpoint cuantizado); modelo base tencent/Hy4.1-flash de 219.4B |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens segun tags; retrieval verificado con needle hasta 128K (PASS hasta 128K) |
| Tipos de cuantizacion | Mixta: affine 2/3/4/5/6/8 bits con grupos de 32/64/128 y MXFP4; 4.203 bits/parametro efectivos |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | tencent-hy-license (licencia "other" con nombre propio) |
| Formato de pesos | safetensors (MLX), 22 shards, 107.35 GiB en disco (115.261.214.196 bytes) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un transformer MoE con atencion latente multi-cabezal dispersa (36 modulos de atencion con proyecciones compressed_indexer), 41 routers MoE, 84 matrices 4-stream hyper-connection (hc_pre/hc_post) y tablas Engram en 4 capas (1, 11, 21, 31) con buffers conv1d y de lookup. La cuantizacion de precisit mantiene sin cuantizar en BF16: embed_tokens (708 MiB), lm_head (708 MiB), las 36 proyecciones compressed_indexer, los 41 routers, las 84 matrices de hyper-connection, normas y buffers Engram, asi como la torre de vision vit.* completa (BF16 intacta).

La asignacion de bits se realiza con SegKGB v2.5 sobre el modelo completo en BF16 con analisis O(1-layer), aplicando optimizacion minimax RDO en 3 ejes (ingles, codigo y matematicas) sin umbrales manuales. De los 562 modulos del backbone, 188 usan 8@64, 116 usan 6@64, 96 usan 8@32, 42 usan 4@128, 41 usan 5@64, y el resto se reparte entre 3, 4 y 2 bits. Las 4 tablas Engram se cuantizan de forma uniforme a 4@32 y residen en NVMe SSD (36.88 GiB) con streaming automatico y 0 GiB de RAM en la GPU Metal; el gather verificado es bit-exacto (max_abs_diff = 0.0). No se dispone de datos sobre el dataset de entrenamiento del modelo base, numero de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto, razonamiento (modo thinking con etiquetas think segun tags "reasoning"), matematicas y codigo.
- Multimodal: comprension de imagen y video mediante la torre de vision vit.* (pipeline image-text-to-text; verificados 4/4 probes de vision con pesos reales).
- Tool calling / function calling: 12/12 de esquema de tool-call verificados.
- Agentes y razonamiento multi-paso (tags instruct, tool-calling).
- Contexto largo de hasta 1M tokens, con retrieval tipo needle pass hasta 128K.
- Capacidades multilingues (en, zh, multilingual).

## Casos de uso

- Desarrollo asistido en local en Mac: el modelo puede generar y revisar codigo en una estacion Apple Silicon de 96 GB, integrandose en editores o scripts con tool calling para ejecutar tests y comandos de build.
- Analisis de documentos largos: con contexto de 1M tokens permite cargar bases documentales, contratos o codigo fuente extenso en una sola pasada sin troceado engineering.
- Revision de capturas e interfaz: la torre de vision BF16 intacta permite analizar imagenes de UI, diagramas y errores en pantalla junto con texto, util en flujos de QA y prototipado.
- Agentes de automatizacion local con privacidad: al ejecutarse integramente en el Mac sin nube, hace viable un agente de tool calling 12/12 sobre datos sensibles de empresa.
- Investigacion sobre cuantizacion en MLX: sirve como caso de estudio reproducible de asignacion de bits por sensibilidad (SegKGB v2.5) y offload SSD-Engram para medir KLD, acuerdo Top-1 y rendimiento en hardware Apple Silicon.
- Inferencia multimodal en produccion offline: el streaming Engram desde NVMe libera RAM de GPU, permitiendo atender peticiones de imagen y texto con contexto moderado (hasta 64K con pico de 83 GiB).

## Benchmarks y rendimiento

Datos declarados por el autor de la cuantizacion, medidos en Mac M5 Max de 128 GB con vision cargada:

| Metrica | 4.20bpw | Control uniforme 4-bit (84.34 GiB) |
|---|---|---|
| KLD media (16K, BF16) | 0.2386 | 0.4479 (1.88× peor) |
| KLD P99 (cola) | 4.09 | 7.30 (1.78× peor) |
| Acuerdo Top-1 con BF16 | 86.8% | 81.5% (+5.3 pp) |
| Tool-Call Schema | 12/12 | no disponible |
| Probes de vision | 4/4 | no disponible |
| GPQA-Diamond | 80.8% | no disponible |
| MATH-500 L4-5 | 87.5% | no disponible |
| HumanEval+ | 90.2% | no disponible |
| Needle retrieval 64K | PASS (pico 83.00 GiB) | no disponible |
| Needle retrieval 128K | PASS (pico 94.35 GiB) | no disponible |

Como referencia del mismo autor, la variante de 128 GB (4.71bpw, 3.04× menor KLD media) alcanza 83.8% GPQA-Diamond, 88.3% MATH-500 L4-5 y 92.7% HumanEval+.

## Requisitos de hardware

- RAM activa: 71.28 GiB al cargar; pico de 72.52 GiB a 1K, 74.49 GiB a 16K, 83.00 GiB a 64K y 94.35 GiB a 128K.
- Disco: 107.35 GiB (22 shards), de los cuales 36.88 GiB son tablas Engram que permanecen en NVMe SSD y no consumen RAM de GPU.
- Hardware objetivo: Apple Silicon de 96 GB en adelante; requiere subir el limite de memoria GPU por encima del valor por defecto de macOS en un Mac de 96 GB. Medido en M5 Max de 128 GB (la variante 128 GB es la 4.71bpw).
- No apto para GPUs NVIDIA via MLX; en consumer GPU NVIDIA requeriria conversion a otro formato (no disponible en este repo).
- Despliegue: MLX y mlx-vlm, mediante PRs Neywa-Labs/mlx-vlm#3061 (multimodal) o #3052 (solo texto). vLLM, llama.cpp, Ollama y TGI no soportan MLX (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad / notas |
|---|---|---|---|---|---|
| precisit/Hy4.1-flash-MLX-Mixed-4.20bpw | 219.4B (4.203 bpw) | 1M | MLX safetensors | tencent-hy-license | 80.8% GPQA-Diamond, 87.5% MATH-500 L4-5, 90.2% HumanEval+; 71.28 GiB RAM activa |
| precisit/Hy4.1-flash-MLX-Mixed-2.88bpw | 219.4B (2.88 bpw) | 1M | MLX safetensors | tencent-hy-license | Variante para Mac 64 GB: 73.59 GiB disco / 52.28 GiB cargada |
| precisit/Hy4.1-flash-MLX-Mixed-4.71bpw | 219.4B (4.71 bpw) | 1M | MLX safetensors | tencent-hy-license | Mejor calidad para Mac 128 GB: 3.04× menor KLD, 83.8% GPQA, 92.7% HumanEval+ |
| tencent/Hy4.1-flash (base BF16) | 219.4B | 1M | safetensors BF16 | tencent-hy-license | Modelo original sin cuantizar; requiere varias veces mas memoria |

## Limitaciones y advertencias

- Cuantizacion agresiva en expertos enrutados frios (2-4 bits): puede degradar tareas no cubiertas por los ejes EN/Codigo/Matematicas del RDO (idiomas distintos de en/zh, dominios raros).
- Riesgo de alucinacion heredado del modelo base, no medido en la informacion disponible.
- Contexto nominal de 1M pero pico de 94.35 GiB a 128K, lo que impide usar ventanas largas en Mac de 96 GB sin exceder el limite; en ese caso el aprovechamiento real es hasta 64K.
- Solo funciona en MLX (Apple Silicon); no hay formato GGUF ni soporte para CUDA.
- Licencia tencent-hy-license: restricciones comerciales no detalladas en la informacion disponible; revisar LICENSE antes de uso en produccion.
- La RAM pico se ha medido con vision cargada; el requisito de subir el limite de memoria GPU de macOS puede no ser aceptable en dispositivos gestionados.
- El recuento de parametros del repo no esta verificado; el dato de 219.4B procede de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Coleccion MLX: https://huggingface.co/collections/precisit/hy41-flash-219b-mlx-segkgb
- Variante 64 GB (2.88bpw): https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Variante 128 GB (4.71bpw): https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- Mapa de bits (TensorLens): https://tensorlens.dev/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Fact sheet PDF: ./assets/hy41-flash-fact-sheet.pdf
- PR multimodal mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3061
- PR solo texto mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
