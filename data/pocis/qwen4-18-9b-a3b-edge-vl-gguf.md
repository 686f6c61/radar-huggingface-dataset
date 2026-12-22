# pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF

## Resumen

Qwen4-18.9B-A3B-Edge-VL-GGUF es una version podada y cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario pocis en Hugging Face. El modelo combina una arquitectura Mixture of Experts (MoE) con vision nativa, y aplica una poda estructurada del 50% de los expertos enrutados (128 de 256 retenidos, con top_k=8) junto con destilacion de recuperacion por divergencia KL. El resultado es un paquete GGUF autonomo orientado a dispositivos edge con 16 GB de RAM, como SoCs ARM64 y placas RK3588.

El paquete incluye el backbone MoE cuantizado de forma mixta (Q4_0, Q4_K, Q6_K y Q8_0), un proyector de vision mmproj en F16 (0,84 GiB) y una tabla externa PLE/Engram de 20,27 GiB que se carga de forma perezosa mediante mmap desde SSD. El modelo base tiene 18.920.993.920 parametros de pesos completos segun los metadatos del Hub, y el repo ocupa 35,0 GB. Es relevante porque demuestra que un modelo MoE multimodal de clase 35B puede comprimirse hasta un perfil de ~12,6 GiB de RAM en inferencia, con evaluacion nativa en llama.cpp y aceleracion opcional del codificador visual en la NPU de RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados y vision nativa), derivada de Qwen4-35B-A3B |
| Parametros totales | 18.920.993.920 (18,9B) |
| Parametros activos | 3B (A3B, top_k=8) |
| Longitud de contexto | Hasta 16384 tokens en la configuracion de ejemplo (`-c 16384`) |
| Tipos de cuantizacion | Mixta: Q4_0 (capas centrales, alineada con QAT), Q4_K (capas frontera), Q6_K y Q8_0 (atencion, SSM, routers, expertos compartidos); KV cache q8_0 |
| Idiomas soportados | No disponible (la model card no lista idiomas; incluye evaluacion en chino C-Eval) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con 256 expertos enrutados y vision nativa. La version Edge aplica poda estructurada de expertos (se retienen 128 de 256, es decir, 50%) manteniendo top_k=8, seguida de destilacion de recuperacion por divergencia KL para mitigar la perdida de calidad. La cuantizacion es mixta y esta afinada para ARMv8.2-A con instrucciones `dotprod` y para inferencia general en CPU/GPU: Q4_0 en capas centrales alineada con QAT, Q4_K en capas frontera, y Q6_K/Q8_0 en atencion, SSM, routers y expertos compartidos.

El paquete conserva la capacidad multimodal nativa mediante un proyector `mmproj` en F16 (0,84 GiB) y usa una tabla externa PLE/Engram de 20,27 GiB cargada por mmap perezoso desde NVMe, lo que permite ejecutar el modelo en dispositivos Linux edge de 16 GB de RAM (~12,6 GiB con vision y KV cache). Incluye ademas un codificador visual precompilado para la NPU de 3 nucleos de RK3588 (`qwen4_vit_512_fp16.rknn`, 0,88 GiB, 512x512 a 256 tokens visuales, similitud coseno 0,998974 frente a FP32), con scripts de exportacion ONNX/RKNN y un parche minimo para `llama.cpp/tools/mtmd`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con plantilla de chat oficial de Qwen4 (`chat_template.jinja`).
- Comprension de imagenes y OCR nativo mediante el proyector `mmproj` (pipeline image-text-to-text).
- Tool calling y function calling estructurado en JSON (evaluado con 100,0% de JSON valido y 93,8% de llamadas a herramienta correctas).
- Razonamiento matematico (GSM8K) y generacion de codigo Python (HumanEval).
- Seguimiento de instrucciones (IFEval).
- Capacidades multilingues parciales: la evaluacion incluye un subconjunto STEM/CS en chino (C-Eval), aunque la model card no declara la lista de idiomas.
- Ejecucion en edge con carga perezosa de la tabla PLE/Engram via mmap y aceleracion opcional del ViT en NPU RK3588.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp (`llama-server`).

## Casos de uso

- Atencion al cliente multimodal en dispositivos edge: el modelo gestiona conversaciones multi-turno con contexto de hasta 16384 tokens y puede recibir capturas o imagenes del usuario gracias al proyector de vision, ejecutandose en un dispositivo Linux ARM64 de 16 GB de RAM.
- OCR en consola o panel industrial: con OCRBench al 90% y 100% en OCR de consola/dashboard, es adecuado para leer pantallas, etiquetas o documentos en equipos embebidos sin conexion a la nube.
- Agente local con tool calling: el 100% de JSON valido en llamadas a herramientas permite integrarlo en flujos de agentes que invocan APIs o scripts locales (por ejemplo, junto a YOLO11n en NPU RK3588, segun el repositorio complementario).
- Generacion de codigo en pipelines offline: HumanEval Pass@1 del 90% en subconjunto de 40 tareas lo hace util para autocompletado o generacion de scripts en entornos sin acceso a modelos en la nube.
- Asistente de analisis de documentos escaneados: combinando vision y contexto largo, puede extraer y resumir informacion de imagenes de documentos en un flujo local.
- Razonamiento matematico asistido en entornos educativos o de calculo: GSM8K del 94% en subconjunto de 50 tareas permite resolver problemas aritmeticos paso a paso en local.
- Despliegue en placas RK3588 con aceleracion NPU: el codificador visual precompilado reduce la latencia de ViT de 38-210 s en CPU a 3,51 s en NPU (aceleracion end-to-end de 9,05x), habilitando aplicaciones de vision en tiempo casi real.

## Benchmarks y rendimiento

Evaluacion nativa en llama.cpp con `--ple` y `--mmproj --image-min-tokens 1024` activados:

| Benchmark | Resultado |
|---|---|
| WikiText-2 PPL (32 chunks, menor es mejor) | 9,88 |
| Structured JSON Tool-Calling (JSON valido / Tool / Strict Exact) | 100,0% / 93,8% / 87,5% |
| IFEval (Instruction Strict) | 74,6% |
| HumanEval (Python Pass@1, subconjunto de 40 tareas) | 90,0% |
| GSM8K (subconjunto de 50 tareas) | 94,0% |
| C-Eval (subconjunto STEM/CS en chino) | 50,0% |
| OCRBench (subconjunto de 30 imagenes reales) | 90,0% |
| Edge Console / Dashboard Vision OCR | 100,0% |

Comparativa dentro de la familia Edge (datos del autor):

| Variante | Expertos / top_k | Tamano GGUF | WikiText-2 PPL |
|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 128 / 8 | 10,60 GiB | 9,88 |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 96 / 8 | 8,48 GiB | 11,37 |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 64 / 6 | 6,67 GiB | 17,86 |
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF | 48 / 6 | 5,61 GiB | 23,93 |

## Requisitos de hardware

- VRAM/RAM estimada: ~12,6 GiB con vision y KV cache en configuracion edge; el backbone GGUF ocupa 10,60 GiB, el mmproj 0,84 GiB y la tabla PLE/Engram externa 20,27 GiB se carga por mmap desde SSD.
- Dispositivos objetivo: equipos Linux ARM64 de 16 GB de RAM (por ejemplo, SoCs con Cortex-A76 y NPU RK3588 de 3 nucleos y 6 TOPS).
- GPU: no se especifican modelos concretos; la model card indica usar `-ngl 99` en CUDA, Metal o Vulkan. No hay datos publicados sobre si cabe en GPU consumer concretas (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte PLE y multimodal; scripts incluidos `run_edge_server.sh`; parche opcional para NPU RK3588 (`mtmd-rknn.h`).
- Latencia y throughput: ViT en NPU RK3588 de 3,51 s (frente a ~38-210 s en 4x Cortex-A76 en CPU, 11x-60x mas rapido); aceleracion end-to-end multimodal de 9,05x. No se publican cifras de tokens por segundo para el LLM.
- Al activar `MTMD_RKNN_MODEL` se evita asignar el buffer CPU de `mmproj` de 858 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 18,9B totales, 3B activos (MoE) | 16384 en ejemplo | WikiText-2 PPL 9,88; HumanEval 90%; GSM8K 94% | Apache-2.0 | Hugging Face (GGUF) |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 14,8B totales, 3B activos | No disponible | WikiText-2 PPL 11,37 | Apache-2.0 | Hugging Face (GGUF) |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 10,8B totales, 2,7B activos | No disponible | WikiText-2 PPL 17,86 | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del 50% de expertos introduce degradacion de calidad frente al modelo base; el autor la mitiga con destilacion KL, pero no se publican metricas del base para cuantificar la perdida.
- Los benchmarks se han evaluado en subconjuntos pequenos (HumanEval 40 tareas, GSM8K 50 tareas, C-Eval 50%, OCRBench 30 imagenes), por lo que la varianza estadistica es alta.
- C-Eval en chino solo alcanza el 50,0%, lo que sugiere un rendimiento limitado en tareas en chino.
- La tabla PLE/Engram externa (20,27 GiB) requiere almacenamiento NVMe y carga por mmap; sin ella o sin el soporte PLE de llama.cpp el modelo no funciona correctamente.
- Riesgo de alucinacion no cuantificado en la model card; como en cualquier modelo generativo, requiere verificacion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y conviene revisar las condiciones del modelo base.
- La aceleracion NPU RK3588 requiere aplicar un parche a llama.cpp (`mtmd-rknn.h`) y compilar con soporte especifico.
- No se declara la lista de idiomas soportados ni datos de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Repositorio GitHub complementario: https://github.com/Wither033/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Variante equilibrada: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Variante ultra-compacta: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Variante extrema: https://huggingface.co/pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
