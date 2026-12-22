# pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF

## Resumen

Qwen4-8.8B-A2.7B-Edge-VL-GGUF es una variante experimental de extrema compresión del modelo multimodal Qwen4-35B-A3B, publicada por el usuario pocis en Hugging Face. Se obtiene mediante poda progresiva de expertos enrutados del MoE original (se retienen 48 de 256 expertos, un 18,75 %), destilación de recuperación por divergencia KL y cuantización mixta Q4_0/Q4_K/Q6_K/Q8_0 orientada a ARMv8.2-A con instrucciones dotprod. Conserva la torre de visión nativa (proyector `mmproj` en F16) y una tabla externa de embeddings por capa (PLE/Engram) de 20,27 GiB que se carga mediante `mmap` perezoso desde SSD.

El objetivo es ejecutar un modelo multimodal MoE en dispositivos edge Linux con 16 GB de memoria o menos, incluido el SoC Rockchip RK3588 con NPU de 6 TOPS. El autor advierte explícitamente de que esta variante de 8,8B con `top_k=6` sufre una degradación notable del conocimiento general y está pensada para investigación en compresión y pruebas de memoria ultrarestringida; para calidad de producción recomienda sus hermanos de 14,8B y 18,9B. Es relevante porque documenta una receta reproducible de poda de expertos + cuantización + aceleración NPU que permite llevar un MoE multimodal de 35B a un footprint de unos 6,5 GiB con visión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone transformer con expertos enrutados + torre de visión ViT) |
| Parametros totales | 8.848.110.720 (8,85B) |
| Parametros activos | 2,7B (A2.7B, `top_k=6`) |
| Longitud de contexto | 16.384 tokens (configuración del script de arranque) |
| Tipos de cuantizacion | Mixta: Q4_0 (capas medias, alineada con QAT), Q4_K (capas frontera), Q6_K y Q8_0 (backbone); tabla PLE en Q4_0; proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); RKNN opcional para el codificador de visión |

## Arquitectura y entrenamiento

Parte de `Qwen/Qwen4-35B-A3B`, un MoE con 256 expertos enrutados. Esta variante aplica una poda progresiva del 81,25 % de los expertos, dejando 48 expertos y `top_k=6`, lo que reduce los parámetros activos a 2,7B. Tras la poda se aplica destilación de recuperación guiada por divergencia KL para mitigar la pérdida de capacidad. La cuantización es mixta y consciente de la arquitectura: Q4_0 en las capas medias (alineada con el entrenamiento con cuantización), Q4_K en las capas frontera y Q6_K/Q8_0 en el backbone, con una matriz de importancia (imatrix) para calibrar.

El paquete conserva la torre de visión nativa mediante el proyector `mmproj-Qwen4-Edge-VL-F16.gguf` (0,84 GiB) y separa la tabla PLE/Engram en un fichero externo de 20,27 GiB que se carga bajo demanda con `mmap` y modo perezoso, de modo que el residente en RAM se mantiene cerca de 6,5 GiB. Incluye un codificador de visión ViT precompilado para la NPU de tres núcleos del RK3588 (`qwen4_vit_512_fp16.rknn`, 0,88 GiB, salida 512×512 → 256 tokens de visión, coseno 0,998974 frente a FP32), con scripts de exportación ONNX/RKNN y un parche mínimo para `llama.cpp/tools/mtmd`.

## Capacidades

- Generación de texto conversacional y razonamiento general, con degradación acusada del conocimiento general por la poda agresiva.
- Comprensión de imagen y texto (`image-text-to-text`): descripción de imágenes y OCR mediante el proyector `mmproj`.
- Soporte multimodal con `--image-min-tokens 1024` para controlar el coste de tokens de visión.
- Inferencia en CPU/ARM64 y en GPU (CUDA, Metal, Vulkan) vía llama.cpp con `-ngl`.
- Aceleración opcional del codificador de visión en NPU RK3588 (ViT en 3,51 s, frente a 38–210 s en 4× Cortex-A76).
- Memoria externa PLE/Engram con carga perezosa por `mmap` desde NVMe.
- Soporte de tool calling y agentes: no disponible explícitamente en la model card.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Investigación en compresión de MoE: sirve como referencia para medir el impacto de podar del 256 a 48 expertos con `top_k=6`, comparando PPL (23,93 en WikiText-2) frente a las variantes de 10,8B, 14,8B y 18,9B.
- Pruebas de memoria ultrarestringida en SBC: permite arrancar un MoE multimodal en placas ARM64 con 16 GB o menos gracias al footprint de ~6,5 GiB y a la tabla PLE mapeada desde SSD.
- Asistentes de visión en edge con RK3588: el codificador ViT en NPU (3,51 s) habilita descripción de imágenes y OCR en dispositivos embebidos con aceleración 11×–60× frente a CPU.
- Pipelines de agente con YOLO11n + LLM: el repositorio complementario en GitHub incluye ejemplos de agente en tiempo real que combinan detección NPU y el LLM para tareas de inspección visual.
- Servidor local de chat multimodal: `run_edge_server.sh` levanta `llama-server` en Linux/ARM64 con contexto de 16.384 tokens y KV cache en q8_0, útil para prototipos de asistente de texto e imagen en red local.
- Benchmarking de cuantización mixta: permite evaluar el equilibrio entre Q4_0, Q4_K, Q6_K y Q8_0 en capas concretas como método de calibración para otros MoE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (8 chunks, menor es mejor) | 23,93 |
| Latencia ViT en NPU RK3588 (3 núcleos) | 3,51 s |
| Latencia ViT en 4× Cortex-A76 (CPU) | ~38–210 s |
| Aceleración ViT con NPU | 11×–60× (9,05× extremo a extremo) |
| Similitud coseno ViT RKNN vs FP32 | 0,998974 |

Comparativa de la familia (PPL WikiText-2):

| Variante | Expertos / `top_k` | Tamano GGUF | PPL |
|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL | 128 / 8 | 10,60 GiB | 9,88 |
| Qwen4-14.8B-A3B-Edge-VL | 96 / 8 | 8,48 GiB | 11,37 |
| Qwen4-10.8B-A2.7B-Edge-VL | 64 / 6 | 6,67 GiB | 17,86 |
| Qwen4-8.8B-A2.7B-Edge-VL | 48 / 6 | 5,61 GiB | 23,93 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~6,5 GiB con visión activada (backbone 5,61 GiB + proyector 0,84 GiB), más la tabla PLE de 20,27 GiB mapeada desde SSD en modo perezoso.
- Sin visión (`--mmproj` omitido) se ahorran ~0,84 GiB.
- GPU recomendadas: no hay cifras específicas; el script usa `-ngl 0` para CPU y `-ngl 99` para CUDA/Metal/Vulkan. Cualquier GPU con ≥8 GB de VRAM puede alojar el backbone cuantizado.
- Consumer GPU: cabe en GPUs de 8 GB o más (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4090) si se dispone de suficiente VRAM para el backbone; la tabla PLE puede residir en SSD.
- Despliegue: llama.cpp (`llama-server`) con soporte Qwen4 PLE y multimodal; `-ctk q8_0 -ctv q8_0`, `-fa on`, `-np 1`, `--fit off`. No se mencionan vLLM, Ollama ni TGI.
- Aceleración NPU: RK3588 con 3 núcleos NPU (6 TOPS) mediante `MTMD_RKNN_MODEL` y el parche `mtmd-rknn.h`.
- Latencia/throughput: solo se reporta la latencia del ViT (3,51 s en NPU); no hay cifras de tokens por segundo para el LLM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-8.8B-A2.7B-Edge-VL (este) | 8,85B | 2,7B | 16.384 | 23,93 | Apache 2.0 | GGUF en HF |
| Qwen4-10.8B-A2.7B-Edge-VL | ~10,8B | 2,7B | no disponible | 17,86 | Apache 2.0 | GGUF en HF |
| Qwen4-14.8B-A3B-Edge-VL | ~14,8B | 3B | no disponible | 11,37 | Apache 2.0 | GGUF en HF |
| Qwen4-18.9B-A3B-Edge-VL | ~18,9B | 3B | no disponible | 9,88 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | Apache 2.0 | HF oficial |

La comparativa con modelos de otros fabricantes de la misma categoría (edge multimodal) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Variante experimental: el propio autor advierte de una degradación significativa del conocimiento general por retener solo el 18,75 % de los expertos; no apta para producción de calidad.
- PPL de 23,93 en WikiText-2, muy superior a las variantes de 14,8B (11,37) y 18,9B (9,88), lo que refleja la pérdida de capacidad.
- Riesgo de alucinación elevado en preguntas de conocimiento factual debido a la poda agresiva.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Requiere una versión reciente de llama.cpp con soporte Qwen4 PLE y multimodal; el parche NPU RK3588 es específico de esa plataforma.
- La tabla PLE externa de 20,27 GiB exige almacenamiento NVMe/SSD con `mmap` perezoso; sin ella el modelo no funciona correctamente.
- La aceleración NPU depende del RK3588 y de los scripts de exportación incluidos; no es portable a otras NPU sin reexportar.
- Licencia Apache 2.0 permite uso comercial, pero la calidad degradada desaconseja su uso en producción.
- No hay soporte documentado de tool calling ni de modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada 18,9B: https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Variante recomendada 14,8B: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Variante 10,8B: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Repositorio GitHub complementario: https://github.com/Wither033/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
