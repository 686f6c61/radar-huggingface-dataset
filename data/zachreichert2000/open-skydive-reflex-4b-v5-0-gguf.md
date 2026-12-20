# zachreichert2000/Open-Skydive-Reflex-4B-v5.0-GGUF

## Resumen

Open-Skydive-Reflex-4B-v5.0-GGUF es la version cuantizada en formato GGUF de Open-Skydive-Reflex-4B-v5.0, un modelo de vision-lenguaje (VLM) de 4.022 millones de parametros desarrollado por el usuario zachreichert2000. Se trata de un fine-tune de Qwen3-VL-4B-Instruct orientado a computer-use y GUI grounding, es decir, a interpretar capturas de pantalla y emitir acciones sobre interfaces graficas (clics, verificaciones, zoom, mapas de contacto, lectura de indicadores digitales y acciones raras de Windows).

El modelo emplea una arquitectura hibrida con un codificador visual ViT de 24 capas con mergers multi-escala DeepStack y un LLM de 36 capas con embeddings y cabeza de salida atados (tied). La publicacion incluye una escalera de cuantizacion certificada (FP8, Q5_K_M, Q4_K_M y Q3_K_M) evaluada sobre subconjuntos de validacion de ScreenSpot-Pro, tareas sinteticas de contacto y lectura, acciones raras y reproduccion de streaming con KV cache.

Su relevancia actual radica en que demuestra que un VLM de 4B puede ejecutarse en GPUs de consumo de 8 GB con latencias de decodificacion de 34-36 ms manteniendo metricas de seguridad (SafeFC) competitivas con BF16, siempre que se preserve el codificador visual y los embeddings en BF16/FP16 en lugar de cuantizarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrida: ViT de 24 capas con DeepStack multi-scale visual merger + LLM transformer de 36 capas (base Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en configuracion de despliegue GGUF documentada |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (LLM lineal), FP16 para embed_tokens/lm_head, BF16 para mmproj (codificador visual); tambien existe tier FP8 W8A8 128x128 y BF16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj BF16; el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct y le aplica un fine-tune especifico para tareas de computer-use. La arquitectura combina un codificador visual ViT de 24 bloques con patch embedding, positional embedding y mergers DeepStack y espaciales (~830,7 MB en BF16) con un LLM de 36 capas y 252 matrices lineales (~7,27 GB en BF16). Los embeddings de tokens y la cabeza de salida estan atados y suman ~777,9 MB en BF16.

La estrategia de cuantizacion es destacable: solo se comprimen las proyecciones lineales del LLM; el codificador visual completo, los embeddings atados y la KV cache se mantienen en BF16/FP16. El autor documenta que esta restriccion de precision es no negociable para preservar la geometria fina de grounding. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento visual sobre capturas de pantalla.
- GUI grounding: localizacion de elementos de interfaz en coordenadas de pantalla.
- Computer-use: emision de acciones estructuradas (clics, verificaciones, zoom, resize de columnas).
- Streaming VLM con KV replay sobre secuencias de video (evaluado con 15 videos).
- Verificacion de acciones y deteccion de estados ambiguos (metrica Verify Acc/F1, recuerdo AMBIGUOUS).
- Lectura de indicadores digitales (Digital Hand Readouts) y generacion de mapas de contacto.
- Acciones raras de Windows (Rare Type / G@5).
- Compatible con endpoints y con llama.cpp (llama-server).
- No se documenta soporte explicito de tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Automatizacion de escritorio en Windows: el modelo puede emitir acciones estructuradas sobre controles de interfaz (clics, resize de columnas) con un 71,67-72,22% de acierto en acciones raras, adecuado para RPA asistido por vision.
- Agentes de computer-use en tiempo real: con 34,6 ms de decodificacion y 158,5 ms de p50 a 1280x704 en Q4_K_M, es viable en bucles interactivos de un solo fotograma por accion.
- Grounding de interfaz en pantallas de alta resolucion: evaluado en ScreenSpot-Pro a 1920x1088 (46,33% en Q4_K_M sobre el subconjunto de 300 tareas) y con zoom nativo 768x768 (53,33%).
- Verificacion de acciones seguras: la metrica SafeFC (falsos clics de rechazo) de 1,90-2,86% en Q5_K_M/Q4_K_M lo hace apto para flujos donde un clic erroneo tiene coste alto.
- Lectura de indicadores y paneles digitales: 100% en el conjunto de 60 Digital Hand Readouts, util para extraer valores de dashboards o instrumentos.
- Despliegue en portatiles y GPUs de 8 GB: con Q4_K_M (3,58 GiB en disco, 6,41 GiB de VRAM pico a 8K de contexto) cabe en GPUs de consumo y iGPUs Vulkan.
- Analisis de secuencias de video de escritorio: el streaming KV replay con F1 de eventos de 0,49 en FP8 permite detectar acciones en grabaciones de sesiones.

## Benchmarks y rendimiento

Evaluados sobre subconjuntos de validacion (no sobre el conjunto completo de 1.581 tareas de ScreenSpot-Pro). El autor advierte que BF16 obtiene 47,12% Stage 1 / 56,67% Stage 2 en el conjunto completo y 1,54% SafeFC en el test bloqueado de apps no vistas.

| Tier | Disco (GiB) | VRAM pico (GiB) | 1280x704 p50 (ms) | SSP1 (300) | SSP2 Zoom (300) | SafeFC% (menor=mejor) | Verify Acc/F1 | Rare Type/G@5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,27 | 9,98 | 184,8 (dec 108,0) | 46,67% | 55,67% | 2,86% | 88,54% / 0,7617 | 70,56% / 37,78% |
| FP8 W8A8 | 4,88 | 6,34 | 283,0 (dec 84,1) | 48,33% | 57,00% | 2,86% | 89,17% / 0,7668 | 68,33% / 33,89% |
| GGUF Q5_K_M | 3,98 | 6,77 | 159,6 (dec 36,4) | 44,33% | 53,00% | 1,90% | 89,81% / 0,7719 | 72,22% / 38,89% |
| GGUF Q4_K_M | 3,58 | 6,41 | 158,5 (dec 34,6) | 46,33% | 53,33% | 2,86% | 88,54% / 0,7628 | 71,67% / 38,89% |
| GGUF Q3_K_M (rechazado) | 3,16 | ~5,9 | 161,8 (dec 33,7) | 42,00% | 51,67% | 11,43% | 85,35% / 0,7369 | 70,00% / 33,33% |

Streaming KV replay (15 videos, ReflexStreamingEngine): BF16 AR Event F1 0,5333, Grounded Event F1 0,4667, 7,01 falsas acciones/min, inc_p50 277,8 ms, VRAM pico 10,01 GiB. FP8: AR Event F1 0,5393, Grounded Event F1 0,4944, 6,66 falsas acciones/min, inc_p50 84,1 ms, VRAM pico 6,62 GiB. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: 6,41 GiB pico con Q4_K_M a 8K de contexto; 6,77 GiB con Q5_K_M; ~5,9 GiB con Q3_K_M; 9,98 GiB con BF16.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120) es la plataforma de evaluacion del autor; cualquier GPU con >=8 GB de VRAM es suficiente para Q4_K_M/Q5_K_M.
- Cabe en GPU de consumo: si, en GPUs de 8 GB (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070) con Q4_K_M. Tambien en iGPUs Vulkan y portatiles.
- Opciones de despliegue: llama.cpp / llama-server con `-ngl 99 -c 8192 -b 4096 -ub 2048`, mmproj BF16 y `--image-min-tokens 256`; para FP8/BF16, ReflexStreamingEngine (PyTorch/HF). No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: 158,5 ms p50 a 1280x704 y 372,9 ms a 1920x1088 con Q4_K_M; decodificacion 34,6 ms (Q4_K_M) y 36,4 ms (Q5_K_M) en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Skydive-Reflex-4B-v5.0 GGUF | 4,02 B | 8192 | GUI grounding / computer-use | Apache 2.0 | Hugging Face (GGUF + base) |
| Qwen3-VL-4B-Instruct (base) | ~4 B | no disponible | VLM generalista | no disponible | Hugging Face |
| Modelos computer-use de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Las metricas publicadas corresponden a subconjuntos de validacion, no al conjunto completo de 1.581 tareas de ScreenSpot-Pro ni al test bloqueado de apps no vistas (donde BF16 SafeFC es 1,54%, 2/130).
- El tier Q3_K_M fue rechazado por el autor: SafeFC empeora 4x (2,86% a 11,43%), el recuerdo AMBIGUOUS cae del 76% al 44% y los Contact Maps de RESIZE_COLUMN bajan de 100% a 73,3%.
- La diferencia de ~2,3% en Stage 2 entre GGUF y BF16 se atribuye al remuestreo bicubico de llama.cpp mtmd frente a Qwen3VLImageProcessor, no a la perdida de pesos 4-bit.
- El modelo esta especializado en computer-use y GUI grounding; no se documenta rendimiento en tareas generales de texto, codigo o matematicas.
- No se documentan sesgos conocidos ni idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-4B-Instruct puede tener condiciones adicionales no detalladas en la informacion disponible.
- El modelo tiene solo 403 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0-GGUF
- Modelo base: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0
- Paper, blog o demo: no disponible
