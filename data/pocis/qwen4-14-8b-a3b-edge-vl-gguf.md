# pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF

## Resumen

Qwen4-14.8B-A3B-Edge-VL-GGUF es un paquete GGUF multimodal derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario pocis en Hugging Face. Se trata de una version podada y cuantizada del modelo base, disenada para inferencia en dispositivos edge con 16 GB de RAM, incluyendo SoCs ARM64 como el RK3588. El modelo combina una arquitectura MoE (Mixture of Experts) con vision nativa, y se distribuye como un conjunto de ficheros GGUF para su uso con llama.cpp.

La relevancia de este modelo radica en su enfoque de compresion agresiva: mediante poda estructurada de expertos MoE (se retienen 96 de 256 expertos enrutados, un 37,5%), destilacion con divergencia KL para recuperar calidad, y cuantizacion mixta Q4_0/Q4_K/Q6_K/Q8_0, consigue reducir el modelo base de 35B parametros a 14.891.840.640 parametros totales con 3B activos, manteniendo capacidades multimodales de vision, OCR y tool calling. Ademas, utiliza una tabla de embeddings externa (PLE/Engram) de 20,27 GiB que se carga de forma perezosa mediante mmap desde SSD, lo que permite ejecutar el modelo en equipos con memoria limitada.

El modelo esta orientado a aplicaciones edge como asistentes de consola, OCR en dashboards, agentes de vision en tiempo real y procesamiento multimodal en dispositivos Linux ARM64, con soporte opcional de aceleracion por NPU en RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con vision multimodal, derivada de Qwen4-35B-A3B |
| Parametros totales | 14.891.840.640 (14,8B) |
| Parametros activos | 3B (A3B), top_k=8 expertos activos |
| Longitud de contexto | No especificada en la model card; el script de ejemplo usa -c 16384 |
| Tipos de cuantizacion | Mixta: Q4_0 (capas medias, alineada con QAT), Q4_K (capas frontera), Q6_K y Q8_0 (atencion, SSM, routers, expertos compartidos); mmproj en F16; tabla PLE/Engram en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros separados para backbone, mmproj y tabla PLE/Engram |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal. La version Edge-VL aplica poda estructurada de expertos: retiene 96 de los 256 expertos enrutados (37,5%) y mantiene top_k=8 expertos activos, resultando en 14,8B parametros totales y aproximadamente 3B activos. Tras la poda, se aplica destilacion con divergencia KL para recuperar la calidad del modelo original. La cuantizacion es mixta: Q4_0 en capas medias (alineada con QAT), Q4_K en capas frontera, y Q6_K/Q8_0 en atencion, SSM, routers y expertos compartidos. Se conserva la vision nativa mediante un proyector multimodal (mmproj) en F16 de 0,84 GiB.

Una innovacion destacable es la tabla externa de Per-Layer Embedding (PLE/Engram) de 20,27 GiB en Q4_0, que se carga mediante mmap perezoso desde SSD, permitiendo ejecutar el modelo en dispositivos con 16 GB de RAM. Ademas, se incluye un encoder de vision precompilado para la NPU de 3 nucleos del RK3588 (qwen4_vit_512_fp16.rknn, 0,88 GiB, 512x512 a 256 tokens de vision, cosine 0,998974 frente a FP32), con scripts de exportacion ONNX/RKNN y un parche minimo para llama.cpp/tools/mtmd. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes y OCR, con soporte de vision nativa mediante mmproj.
- Tool calling estructurado en JSON (81,2% de exactitud estricta en la evaluacion del autor).
- Seguimiento de instrucciones (IFEval 70,4% en modo estricto).
- Generacion de codigo en Python (HumanEval Pass@1 60,0% en subconjunto de 40 tareas).
- Razonamiento matematico (GSM8K 86,0% en subconjunto de 50 tareas).
- Capacidades multilingues: no disponibles en la informacion proporcionada; se reporta C-Eval (subconjunto STEM/CS en chino) con 46,7%.
- Soporte de contexto largo mediante flag -c 16384 en llama-server y cuantizacion de cache KV (q8_0).
- Aceleracion opcional de vision por NPU RK3588 (encoder ViT en 3,51s, 11x-60x mas rapido que CPU).
- Modo texto solo disponible omitiendo --mmproj (ahorra 0,84 GiB de RAM).

## Casos de uso

- OCR en dashboards y consolas edge: el modelo puede leer paneles de control, capturas de consola y documentos escaneados con una puntuacion de 100% en el subconjunto de vision OCR de consola/dashboard del autor, y 86,7% en OCRBench (30 imagenes reales). Adecuado para dispositivos ARM64 con 16 GB de RAM donde no cabe un modelo multimodal de mayor tamano.
- Agentes de vision en tiempo real: combinado con el encoder ViT en NPU RK3588 (3,51s por imagen, 9,05x de aceleracion end-to-end), permite procesar flujos de camara o video en dispositivos edge para tareas de deteccion y descripcion, como demuestra el ejemplo de agente YOLO11n + LLM del repositorio companion.
- Asistente de consola con tool calling: con 81,2% de exactitud estricta en JSON tool-calling, el modelo puede integrarse en scripts de automatizacion Linux para invocar herramientas, parsear salidas estructuradas y ejecutar acciones multi-paso en entornos de servidor sin GPU.
- Generacion de codigo en pipelines CI/CD: con HumanEval Pass@1 del 60,0% en subconjunto de 40 tareas, es util para autocompletado, generacion de tests y correccion de codigo Python en entornos de integracion continua con recursos limitados.
- Razonamiento matematico en aplicaciones educativas o de calculo: GSM8K del 86,0% en subconjunto de 50 tareas lo hace adecuado para asistentes de resolucion de problemas aritmeticos en dispositivos sin conexion.
- Procesamiento de documentos con contexto largo: la ventana de 16384 tokens configurada en el script de ejemplo permite resumir y extraer informacion de documentos extensos, con cache KV cuantizada a q8_0 para reducir el consumo de memoria.
- Despliegue en dispositivos con RAM limitada mediante mmap: la tabla PLE/Engram externa de 20,27 GiB cargada de forma perezosa desde SSD permite ejecutar el modelo en equipos de 16 GB, habilitando asistentes multimodales en hardware de bajo coste.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados en llama.cpp con --ple y --mmproj --image-min-tokens 1024:

| Benchmark | Resultado |
|---|---|
| WikiText-2 PPL (32 chunks, menor es mejor) | 11,37 |
| Structured JSON Tool-Calling (Strict Exact) | 81,2% |
| IFEval (Instruction Strict) | 70,4% |
| HumanEval (Python Pass@1, subconjunto de 40 tareas) | 60,0% |
| GSM8K (subconjunto de 50 tareas) | 86,0% |
| C-Eval (subconjunto STEM/CS en chino) | 46,7% |
| OCRBench (subconjunto de 30 imagenes reales) | 86,7% |
| Edge Console / Dashboard Vision OCR | 100,0% |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica un objetivo de 16 GB de RAM para dispositivos edge, con aproximadamente 5,5 GiB de margen para contexto largo y cache de paginas NVMe. El backbone GGUF ocupa 8,48 GiB, el mmproj 0,84 GiB y la tabla PLE/Engram externa 20,27 GiB (cargada por mmap desde SSD).
- GPU recomendadas: no se especifican modelos concretos; el script de ejemplo usa -ngl 0 (CPU) y menciona configurar -ngl 99 para CUDA, Metal o Vulkan.
- Cabe en GPU consumer: no disponible como dato explicito; el modelo esta disenado para CPU/ARM64, aunque puede descargarse a GPU con -ngl 99.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de PLE y multimodal; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el encoder ViT en NPU RK3588 tarda 3,51s (frente a aproximadamente 38s-210s en CPU de 4x Cortex-A76, 11x-60x mas rapido), con 9,05x de aceleracion end-to-end multimodal. No se proporcionan cifras de tokens por segundo para generacion de texto.

## Comparativa con modelos similares

Variantes de la misma familia publicadas por el mismo autor:

| Variante | Expertos / top_k | Tamano GGUF | WikiText-2 PPL (menor es mejor) | Categoria |
|---|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 128 / 8 | 10,60 GiB | 9,88 | Flagship recomendado |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 96 / 8 | 8,48 GiB | 11,37 | Balanced recomendado |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 64 / 6 | 6,67 GiB | 17,86 | Ultra-compacto (experimental) |
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF | 48 / 6 | 5,61 GiB | 23,93 | Extremo-compacto (experimental) |

Modelo base de referencia: Qwen/Qwen4-35B-A3B (35B parametros totales, 3B activos). No se dispone de datos comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La poda agresiva de expertos (37,5% retenidos) y la cuantizacion Q4_0 implican una perdida de calidad respecto al modelo base Qwen4-35B-A3B; el PPL de WikiText-2 de 11,37 es superior al de la variante 18.9B (9,88) y al del modelo original.
- El rendimiento en chino (C-Eval 46,7%) es notablemente inferior al de otras tareas, lo que sugiere limitaciones en capacidades multilingues o en el subconjunto evaluado.
- Los benchmarks de HumanEval (40 tareas) y GSM8K (50 tareas) se evaluaron sobre subconjuntos reducidos, por lo que los resultados pueden no ser representativos del rendimiento completo.
- La tabla PLE/Engram externa de 20,27 GiB requiere almacenamiento SSD y carga por mmap; sin ella el modelo no funciona correctamente, y el rendimiento depende de la velocidad del almacenamiento.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo generativo de 14,8B con poda, se recomienda validacion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen4-35B-A3B y esta sujeto a las condiciones de la licencia del modelo base.
- El soporte de vision en NPU RK3588 requiere aplicar un parche a llama.cpp (mtmd-rknn.h) y compilar con soporte especifico; no es un despliegue estandar.
- No se especifican sesgos conocidos ni limitaciones de contexto mas alla de los 16384 tokens del ejemplo; se recomienda verificar en la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio companion en GitHub: https://github.com/Wither033/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Variante 18.9B: https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Variante 10.8B: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Variante 8.8B: https://huggingface.co/pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
- Instrucciones de parche NPU RK3588: npu_rk3588/README.md (incluido en el repositorio de Hugging Face)
