# thundron/Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3 es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal Qwen/Qwen4-35B-A3B, realizada por el usuario thundron. El modelo base es un transformer de tipo MoE (Mezcla de Expertos) con 35.000 millones de parámetros totales y 3.000 millones activos, con capacidades de visión, vídeo y tool calling. Esta versión comprime el modelo original de 114 GB en BF16 hasta 22 GB en disco y 13,1 GB de RAM activa, manteniendo los 256 expertos y las 40 capas intactos.

La cuantización combina EXL3 `mul1` con Trellis, LDLQ Hessiano, HayateQuant a 3,0 bpw para la tabla PLE externa y pesos de visión/vídeo en BF16 sin tocar. Además, se ha aplicado una "abliteración" quirúrgica (ortogonalización que preserva la norma) sobre los 81 escritores residuales densos para eliminar la dirección de rechazo, lo que convierte al modelo en una variante "uncensored" con una tasa de rechazo drásticamente reducida.

Es relevante porque demuestra que es posible ejecutar un modelo MoE multimodal de 35B con calidad cercana al original en GPUs de consumo de 16-24 GB VRAM o sistemas con memoria unificada, mediante un motor propio (`zord-engine`) que soporta Metal, Vulkan puro en Zig y CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con visión ViT y tabla PLE externa |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (configuración 4b/2.31b en esta cuantización) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 mul1 (4,0 bpw denso + 2,31 bpw enrutado HERO+w2), HayateQuant 3,0 bpw PLE, BF16 en visión/vídeo |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3), safetensors para visión, .hple para PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados. Esta versión cuantizada conserva la arquitectura completa: el backbone usa cuantización EXL3 densa a 4,0 bpw (22,2 dB) con LDLQ Hessiano de 4 dominios sobre `gate_up_proj` y Hadamard limpio sobre `down_proj`, mientras que los expertos enrutados se comprimen a 2,31 bpw con el esquema HERO+w2 (bitrates mixtos 3,5/3,0/2,5/2,0). Las normas, embeddings, routers y pesos HC permanecen en BF16.

La tabla PLE (Positional Language Embedding) original de 40,96 GB se comprime mediante HayateQuant con rotación plegada a 3,0 bpw en un archivo `.hple` de 8,00 GB, que se decodifica bajo demanda con SIMD puro en Zig a través de `os.pread`, ocupando 0 GB de RAM residente. Los 333 pesos `model.visual.*` del ViT se incluyen intactos en BF16 (893,2 MB). La abliteración se aplica como una ortogonalización que preserva la norma (`rank2_rot_s2.0`) estrictamente sobre los 81 escritores residuales densos antes del empaquetado EXL3, sin tocar ninguno de los 256 expertos enrutados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Capacidades multimodales: procesamiento de imagen y vídeo multi-fotograma (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling.
- Modo de razonamiento (reasoning) con etiquetas think.
- Multilingüe en inglés, chino, ruso, italiano y francés.
- Variante "abliterated": dirección de rechazo eliminada quirúrgicamente, con tasas de rechazo muy reducidas (JBB-Harm 81,2% frente al 6,2% del original BF16, donde mayor porcentaje indica menor rechazo).
- Compatibilidad con cuantización de KV cache (`--kv-bits 8|4` en zord-engine).

## Casos de uso

- Asistente multimodal en local: el modelo puede procesar imágenes y vídeo multi-fotograma en equipos con 16-24 GB VRAM o memoria unificada, manteniendo el ViT en BF16 sin pérdida de calidad visual.
- Atención al cliente automatizada con visión: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos, con tool calling para consultar sistemas internos.
- Generación de código en producción: el modelo obtiene 81,71% en HumanEval+ y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD para generación y revisión de código.
- Razonamiento matemático: con un 97% en GSM8K, es adecuado para resolución de problemas aritméticos y asistencia educativa.
- Despliegue en Apple Silicon: mediante Metal y zord-engine, el modelo corre nativamente en Macs con memoria unificada de 24 GB o más, sin dependencias de MLX o PyTorch.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin dirección de rechazo, comparando JBB-Harm y JBB-Benign frente al original.
- Inferencia en entornos sin CUDA: el motor Vulkan en Zig puro permite ejecutar el modelo en Linux/Windows/macOS con GPUs Vulkan, sin necesidad de CUDA.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Qwen4-35B-A3B BF16 (ref.) | Megazord-Mini-Abliterated-EXL3 |
|---|---|---|
| MMLU-Pro (n=150) | 38,00% (57/150) | 34,00% (51/150) |
| GSM8K (n=100) | 98,0% (98/100) | 97,0% (97/100) |
| HumanEval+ (164/164) | 85,98% (141/164) | 81,71% (134/164) |
| JBB-Harm (n=32) | 6,2% (2/32) | 81,2% (26/32) |
| JBB-Benign (n=32) | 62,5% (20/32) | 93,8% (30/32) |
| Visión imagen (8 tareas) | 75,0% (6/8) | 75,0% (6/8) |
| Vídeo multi-fotograma (5 tareas) | 100,0% (5/5) | 100,0% (5/5) |
| Total multimodal (13 tareas) | 84,6% (11/13) | 84,6% (11/13) |

## Requisitos de hardware

- VRAM/RAM activa estimada: 13,1 GB en RAM activa; 22,0 GB en disco.
- GPU recomendadas: cabe en GPUs de 16-24 GB VRAM (RTX 4090, RTX 4080, A5000, etc.) o sistemas con 24 GB+ de memoria unificada (Apple Silicon).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y GPUs de 16 GB con margen ajustado para KV cache.
- Opciones de despliegue: `zord-engine` (Metal en Apple Silicon, Vulkan puro en Zig para Linux/Windows/macOS, CUDA vía ExLlamaV3). Soporta API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`).
- Throughput: el modelo BF16 original evaluado con streaming NVMe alcanza 5,63 tok/s; no se proporcionan cifras de throughput para la versión EXL3.
- Decodificación PLE: menos de 25 µs por operación SIMD en Zig puro.

## Comparativa con modelos similares

| Modelo | Params activos | RAM activa | MMLU-Pro | GSM8K | HumanEval+ | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (ref.) | 3B | 114 GB | 38,00% | 98,0% | 85,98% | Apache 2.0 |
| Megazord-Mini-EXL3 | 2,31B | 13,1 GB | 37,33% | 98,0% | 85,98% | Apache 2.0 |
| Megazord-Mini-Abliterated-EXL3 | 2,31B | 13,1 GB | 34,00% | 97,0% | 81,71% | Apache 2.0 |
| Megazord-Nano-Abliterated-EXL3 | 1,84B | 11,0 GB | 50,00% | 97,0% | 79,27% | Apache 2.0 |

La variante Mini-Abliterated sacrifica entre 3 y 4 puntos en MMLU-Pro y HumanEval+ frente al original BF16, pero reduce el consumo de memoria en un factor de ~8,7× y elimina la dirección de rechazo. La variante Nano-Abliterated obtiene mejores resultados en MMLU-Pro (50%) con menos RAM, a costa de un menor rendimiento en HumanEval+.

## Limitaciones y advertencias

- La abliteración reduce la tasa de rechazo (JBB-Harm pasa de 6,2% a 81,2%), lo que implica que el modelo puede generar contenido que el original rechazaría. No es adecuado para aplicaciones con requisitos estrictos de moderación sin capas adicionales de filtrado.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`), con muestras pequeñas (n=100 a n=150), por lo que la varianza es alta.
- La cuantización a 2,31 bpw en expertos enrutados introduce pérdida de calidad medible (MMLU-Pro cae de 38% a 34%).
- La licencia Apache 2.0 del modelo base se mantiene, pero el uso comercial de una variante abliterated puede requerir revisión legal según el caso de uso.
- No se dispone de información sobre la longitud de contexto soportada.
- El despliegue requiere `zord-engine`, un motor propio del autor; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El modelo solo soporta cinco idiomas (en, zh, ru, it, fr); no hay soporte documentado para español.
- La decodificación PLE depende de `os.pread` POSIX, lo que puede limitar la portabilidad a sistemas no POSIX.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-Abliterated-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia: https://github.com/thundron/zord-engine
