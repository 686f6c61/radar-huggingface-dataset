# qwegnai/Inkling-2-Mini-shvq4g32-nvfp4

## Resumen

Inkling-2-Mini-shvq4g32-nvfp4 es un paquete de pesos cuantizados de alta fidelidad para el modelo multimodal Inkling-2-Mini de Thinking Machines, distribuido por el usuario qwegnai. No es un modelo nuevo, sino una reempaquetado optimizado para el motor de inferencia Qwegn (Swift 6.2 + Metal 4) sobre Apple Silicon, que combina cuantización SHVQ4_G32 en el tronco denso con pesos MoE enrutados en NVFP4 sin pérdida adicional.

El modelo base emplea una arquitectura `inkling2_loop` de tipo transformer con bucles: 24 capas físicas que recorren el bloque `[6..<18]` tres veces, dando 48 visitas efectivas de capa. Incluye 128 expertos enrutados (8 activos por token), atención dispersa latente (LSA) con ventana nativa de 1.048.576 tokens, torre de visión de 23 capas y un cabezal especulativo DSpark de 3 capas. El paquete ocupa 15,15 GiB y logra 0,013170 de KL medio y 97,92 % de acuerdo Top-1 frente al checkpoint sin cuantizar.

Su relevancia radica en demostrar que es posible ejecutar un MoE multimodal de contexto millón en un Mac con memoria unificada a ~80 tok/s en decodificación y ~3.500 tok/s en prefill, con fidelidad prácticamente indistinguible del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (`inkling2_loop`): 24 capas físicas, 48 visitas efectivas, MoE con 128 expertos enrutados (8/tok), atención dispersa latente (LSA) Full-Slice Q4, torre de visión ViT de 23 capas, DSpark MTP de 3 capas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (8 de 128 expertos enrutados por token; `intermediate_size = 1152`) |
| Longitud de contexto | 1.048.576 tokens (1M); DSpark KV limitado a 16K |
| Tipos de cuantización | SHVQ4_G32 (tronco, coda, cabezal), NVFP4 sin pérdida (expertos MoE enrutados), BF16/F32 (embeddings, ViT, normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propio de Qwegn: `model.qwp`, `dspark.qwp`, `model.qlsa`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini utiliza una arquitectura de transformer con bucles donde 24 capas físicas recorren el bloque intermedio `[6..<18]` tres veces, resultando en 48 visitas efectivas (4 de tronco, 36 de bucle, 4 de coda). Emplea atención con Sink+RelBias (4 capas full + 20 capas SWA-1024), mecanismos AttnRes-6 y SConv-4, y una capa MoE con 128 expertos enrutados de los que se activan 8 por token con `intermediate_size = 1152`. La dimensión oculta es 2304, con 24 cabezales de consulta y 8 de clave/valor (`head_dim = 128`). El vocabulario tiene 201.024 entradas con padding (200.058 sin padding). Incorpora además una torre de visión de 23 capas con dimensión 1024 y un cabezal especulativo DSpark Markov/Tree MTP de 3 capas.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de este paquete es la combinación híbrida de cuantización: SHVQ4_G32 en el tronco denso y NVFP4 verbatim en los expertos MoE, lo que reduce el tráfico activo a 2,790 GB/token (1,99× menos que checkpoints mixtos NVFP4/MXFP8) manteniendo 97,92 % de acuerdo Top-1 con el modelo original. El motor Qwegn implementa decodificación especulativa con DSpark (d=3), atención dispersa latente (LSA) con ventana adaptativa k=2K→16K y modo de cuantización KV en f16/q8/q4.

## Capacidades

- Generación de texto conversacional multirrondo con ventana de hasta 1M tokens.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante torre ViT de 23 capas.
- Razonamiento de múltiples pasos y cadenas de pensamiento (soportado por el diseño de bucles y el cabezal DSpark).
- Generación de código: 13/13 en HumanEval, 20/25 en Code-25, 7/12 en MBPP.
- Conformidad de API: 89/89 pruebas de `llmprobe` aprobadas (compatible con API OpenAI, Anthropic y Ollama vía `qwg serve`).
- Contexto largo con recuperación de aguja en 16K (3/3 pruebas needle).
- Decodificación especulativa con DSpark (d=3) y opción Union MoE-Spec.
- Determinismo entre modos d=0 y d=3 verificado con SHA-256 en f16/q8/q4.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- **Asistente conversacional local en Mac**: el modelo puede gestionar conversaciones multiturno con contexto de hasta 1M tokens sobre Apple Silicon, aprovechando la ventana nativa para mantener historiales extensos sin truncamiento y la cuantización Q4 para caber en 16,79 GiB de RSS.
- **Generación de código en producción**: con 13/13 en HumanEval y soporte de API compatible con OpenAI/Anthropic/Ollama, puede integrarse en pipelines de CI/CD o editores mediante `qwg serve` exponiendo endpoints estándar.
- **Análisis de documentos largos con imágenes**: la combinación de contexto de 1M tokens y torre de visión permite procesar informes extensos con figuras, tablas o capturas, manteniendo la referencia cruzada entre texto e imagen.
- **Razonamiento matemático y demostraciones**: el modo de bucle de 48 visitas efectivas y el cabezal DSpark favorecen cadenas de razonamiento largas; el ejemplo de la model card es una demostración de que todo dominio de integrales finito es un cuerpo.
- **Prototipado de agentes con tool calling**: la conformidad 89/89 de API y el soporte de servidor compatible con múltiples interfaces permiten conectar el modelo a frameworks de agentes que esperan APIs OpenAI/Anthropic.
- **Investigación en cuantización y motores de inferencia**: el paquete sirve como referencia reproducible para estudiar el impacto de SHVQ4_G32 + NVFP4 en fidelidad (KL 0,013170) y rendimiento (80 tok/s decode, 3.503 tok/s prefill).
- **Despliegue en entornos con memoria unificada limitada**: con 15,15 GiB de pesos y 16,79 GiB de RSS en 8K, es viable en Mac con 32 GB o más de memoria unificada, sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

Medidos en un Apple M5 Max (18 núcleos CPU, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s DRAM) con `--kv-mode q4 --temperature 0 --no-profile`:

| Métrica | Resultado |
|---|---|
| Fidelidad vs upstream (KL medio / p95 / Top-1) | 0,013170 / 0,039308 / 97,92 % |
| Prefill NAX (512 / 2K / 4K / 8K / 16K / 32K) | 2.451,7 · 3.365,3 · 3.299,4 · **3.503,6** · 3.156,0 · 2.837,7 tok/s |
| Decode serial (d=0) | 60,38–66,37 tok/s |
| Decode especulativo DSpark d=3 (8K) | **80,07 tok/s** (3,94 tok/step) |
| Decode especulativo DSpark d=3 (2K var5) | **79,90 tok/s** (3,63 tok/step) |
| Union MoE-Spec opt-in (2K, budget 12) | 55,62 → **59,37 tok/s** (+7,04 %) |
| Determinismo d0==d3 (f16/q8/q4) | 3/3 SHA-256 (`54f6557154c8`) |
| Needle 16K | 3/3 |
| Conformidad `llmprobe` | 89/89 (100 %) |
| HumanEval | 13/13 (100 %) |
| Code-25 | 20/25 |
| MBPP | 7/12 |
| Law 28 QWServer QA (S1..S9) | 9/9 PASS |
| Tráfico activo | 2,790 GB/tok (1,99× menos que NVFP4/MXFP8 mixto) |
| RSS en 8K q4 | 16,79 GiB |

No hay comparativas con modelos de referencia externos (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: 15,24 GiB de pesos con DSpark d=3; 16,79 GiB de RSS en 8K con KV q4.
- **GPU recomendadas**: Apple Silicon con Metal 4 (medido en M5 Max, 40 núcleos GPU, 128 GB unificada). No hay datos para GPUs NVIDIA/AMD porque el runtime Qwegn es exclusivo para Apple Silicon.
- **Cabe en consumer GPU**: sí, en Mac con 32 GB o más de memoria unificada (los 16,79 GiB de RSS dejan margen para el sistema). No es compatible con GPUs dedicadas convencionales al depender de Metal 4.
- **Opciones de despliegue**: exclusivamente el motor Qwegn (v0.33.0+, recomendado v0.35.0+) mediante `qwg pull`, `qwg run` y `qwg serve` (API compatible con OpenAI, Anthropic y Ollama). No carga en vLLM, llama.cpp, Ollama nativo, TGI ni MLX.
- **Latencia y throughput**: prefill 3.503,6 tok/s en 8K; decode 80,07 tok/s con DSpark d=3 en 8K; 60,38–66,37 tok/s en modo serial d=0.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-shvq4g32-nvfp4 (este) | QWP1 (Qwegn) | 15,15 GiB | 1M tokens | Apache 2.0 | Solo Qwegn en Apple Silicon |
| Inkling-2-Mini-QWP-Mixed-Fast (qwegnai) | QWP1 (Qwegn) | 10,20 GiB | 1M tokens | Apache 2.0 | Solo Qwegn; hasta 99,89 tok/s decode / 3.637,9 tok/s prefill |
| thinkingmachines/Inkling-2-Mini (upstream) | safetensors (presumible) | no disponible | 1M tokens | Apache 2.0 | Hugging Face; referencia sin cuantizar |
| Modelos MoE de ~15 GiB en contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa es el paquete `Inkling-2-Mini-QWP-Mixed-Fast` del mismo autor, que sacrifica algo de fidelidad (no se reporta KL) a cambio de menor huella (10,20 GiB) y mayor throughput (hasta 99,89 tok/s). El upstream `thinkingmachines/Inkling-2-Mini` es la referencia de fidelidad, pero no está optimizado para Metal ni incluye cuantización.

## Limitaciones y advertencias

- **Exclusividad de runtime**: el formato QWP1 solo carga en Qwegn v0.33.0+; no es compatible con vLLM, llama.cpp, GGUF, MLX ni safetensors. Esto limita el despliegue a Apple Silicon con Metal 4.
- **Riesgo de alucinación**: como cualquier LLM, puede generar contenido plausible pero incorrecto; la fidelidad del 97,92 % Top-1 respecto al upstream no elimina este riesgo, solo lo iguala al del modelo base.
- **Idiomas**: no se especifican los idiomas soportados en la información disponible; no se puede asumir cobertura multilingüe amplia.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y del motor Qwegn (repositorio GitHub) antes de producción.
- **Dependencia de versión del motor**: el rendimiento y la fidelidad reportados se midieron en Qwegn v0.33.0–v0.35.0; versiones distintas pueden alterar resultados.
- **Contexto DSpark limitado**: aunque la ventana nativa es de 1M tokens, el KV de DSpark está limitado a 16K, lo que puede afectar la decodificación especulativa en contextos muy largos.
- **Sin benchmarks estándar**: no hay resultados publicados de MMLU, GSM8K u otros benchmarks académicos en la información disponible; las métricas reportadas son internas del autor.
- **Adopción muy baja**: 38 descargas y 0 likes en el momento de la consulta; no hay validación independiente de las cifras reportadas.
- **Memoria**: 16,79 GiB de RSS en 8K deja poco margen en Mac de 32 GB si se ejecutan otras aplicaciones; se recomienda 64 GB o más para contextos largos.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/qwegnai/Inkling-2-Mini-shvq4g32-nvfp4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete alternativo Mixed-Fast: https://huggingface.co/qwegnai/Inkling-2-Mini-QWP-Mixed-Fast
- Motor Qwegn: https://github.com/qwegnai/qwegn
