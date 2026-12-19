# pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF

## Resumen

Qwen4-18.9B-A3B-Edge-VL-GGUF es un paquete GGUF multimodal derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario pocis. Aplica una poda estructurada del 50 % de los expertos enrutados (de 256 a 128), recuperacion mediante destilacion por divergencia KL, cuantizacion mixta alineada con Q4_0 (optimizada para ARMv8.2-A `dotprod` y CPU/GPU generica) y conserva la proyeccion visual nativa (`mmproj`). El resultado es un modelo MoE de 18.920.993.920 parametros totales con 3B activos (`top_k=8`), pensado para dispositivos edge de 16 GB de RAM.

La innovacion principal es el uso de una tabla externa de Per-Layer Embedding (PLE / Engram) de 20,27 GiB que se carga de forma perezosa mediante `mmap` desde SSD, lo que permite mantener el peso residente en ~12,6 GiB (incluyendo vision y cache KV) en equipos Linux ARM64 de 16 GB. El repositorio ocupa 34,0 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que demuestra una via practica para ejecutar un MoE multimodal de la familia Qwen4 en hardware de consumo ARM64 sin GPU dedicada, con soporte nativo en `llama.cpp` para PLE, vision y servidor compatible con API de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atencion, SSM y routers; expertos enrutados con poda estructurada) |
| Parametros totales | 18.920.993.920 |
| Parametros activos | 3B (A3B, `top_k=8`) |
| Longitud de contexto | 16.384 tokens (configurado en el script de arranque con `-c 16384`) |
| Tipos de cuantizacion | Mixta: Q4_0 (capas intermedias, alineada con QAT), Q4_K (capas frontera), Q6_K y Q8_0 (atencion, SSM, routers, expertos compartidos); mmproj en F16; PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen4-18.9B-A3B-Edge-VL-Q40Mix.gguf`, `mmproj-Qwen4-Edge-VL-F16.gguf`, `engram-Qwen4-Edge-VL-Q4_0.gguf_file`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con 256 expertos enrutados. La version Edge aplica una poda estructurada que retiene 128 de los 256 expertos (50 %) y mantiene `top_k=8` expertos activos por token, lo que da lugar a un modelo de 18,9B parametros totales con 3B activos. La recuperacion de calidad tras la poda se realiza mediante destilacion con divergencia KL contra el modelo base.

La cuantizacion es mixta y esta orientada a ARMv8.2-A con instrucciones `dotprod`: Q4_0 en capas intermedias alineadas con QAT, Q4_K en capas frontera, y Q6_K/Q8_0 en atencion, SSM, routers y expertos compartidos. La proyeccion visual se conserva en F16 (`mmproj-Qwen4-Edge-VL-F16.gguf`, 0,84 GiB) y la tabla PLE/Engram se externaliza a un fichero Q4_0 de 20,27 GiB que se carga con `--ple --load-mode mmap --lazy-mode on`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Comprension de imagenes y OCR, con proyeccion visual nativa (`mmproj`) y soporte de `--image-min-tokens 1024`.
- Razonamiento, codigo y matematicas (ver benchmarks: HumanEval 90,0 %, GSM8K 94,0 %).
- Tool calling y function calling estructurado en JSON (100 % JSON valido, 93,8 % tool correcto, 87,5 % exacto estricto).
- Seguimiento de instrucciones (IFEval estricto 74,6 %).
- Soporte de agentes y razonamiento multi-paso mediante `llama-server` con plantilla de chat oficial de Qwen4.
- Capacidades multilingues: no disponible (el modelo base se evalua en un subconjunto C-Eval STEM/CS en chino con 50,0 %).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en dispositivos edge: el modelo gestiona conversaciones multi-turno con 16.384 tokens de contexto y tool calling JSON fiable (100 % JSON valido), adecuado para integraciones con CRM o sistemas de tickets en hardware ARM64 de 16 GB.
- Procesamiento de documentos con OCR en local: con OCRBench al 90,0 % y OCR de consolas/dashboards al 100,0 %, es apto para digitalizar facturas, paneles de control o capturas de pantalla sin enviar datos a la nube.
- Asistente de codigo en entornos de desarrollo sin GPU: HumanEval 90,0 % en Python permite autocompletado, generacion de tests y refactorizacion en estaciones de trabajo ARM64 con `llama-server`.
- Automatizacion de agentes con function calling: el 87,5 % de exactitud estricta en tool calling lo hace viable para pipelines que invocan APIs REST o herramientas internas en entornos con requisitos de privacidad.
- Analisis de imagenes de dashboards y consolas edge: el 100,0 % en OCR de consolas/dashboards permite monitorizar paneles de control industriales o de infraestructura mediante capturas periodicas.
- Resolucion de problemas matematicos y razonamiento cuantitativo: GSM8K 94,0 % en subconjunto de 50 tareas lo hace util para tutoria o validacion de calculos en aplicaciones educativas offline.
- Despliegue en servidor local compatible con API OpenAI: `llama-server` con `--host 0.0.0.0 --port 8080` y plantilla de chat oficial permite sustituir endpoints en prototipos sin conexion a internet.

## Benchmarks y rendimiento

Evaluado nativamente en `llama.cpp` con `--ple` y `--mmproj --image-min-tokens 1024` activados:

| Benchmark | Resultado |
|---|---|
| WikiText-2 PPL (32 chunks, menor es mejor) | 9,88 |
| Structured JSON Tool-Calling (JSON valido / Tool / Exacto estricto) | 100,0 % / 93,8 % / 87,5 % |
| IFEval (Instruction Strict) | 74,6 % |
| HumanEval (Python Pass@1, subconjunto de 40 tareas) | 90,0 % |
| GSM8K (subconjunto de 50 tareas) | 94,0 % |
| C-Eval (subconjunto STEM/CS en chino) | 50,0 % |
| OCRBench (subconjunto de 30 imagenes reales) | 90,0 % |
| Edge Console / Dashboard Vision OCR | 100,0 % |

No se han publicado resultados de benchmarks comparativos con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~12,6 GiB en residente con vision y cache KV, mas 20,27 GiB de tabla PLE/Engram cargada por `mmap` desde SSD (no residente).
- Objetivo declarado: dispositivos edge con 16 GB de RAM (Linux ARM64).
- GPU recomendadas: no especificadas; el script usa `-ngl 0` para CPU y sugiere `-ngl 99` en CUDA, Metal o Vulkan.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos ~13 GiB de VRAM para el backbone y vision, mas almacenamiento SSD para la tabla PLE.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con soporte de PLE y multimodal; requiere una build reciente con soporte Qwen4 PLE.
- Latencia y throughput: no disponibles; el autor recomienda fijar `-t <N>` y `taskset` en SoCs ARM64 big.LITTLE para ajustar a nucleos de rendimiento.
- Flags relevantes del script: `-c 16384 -fa on -ctk q8_0 -ctv q8_0 --no-mlock`, `--image-min-tokens 1024`.

## Comparativa con modelos similares

Variantes de la misma familia Edge-VL:

| Variante | Expertos / `top_k` | Tamano GGUF | WikiText-2 PPL | Nivel |
|---|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 128 / 8 | 10,60 GiB | 9,88 | Flagship recomendado |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 96 / 8 | 8,48 GiB | 11,37 | Equilibrado recomendado |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 64 / 6 | 6,67 GiB | 17,86 | Ultra-compacto (experimental) |
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF | 48 / 6 | 5,61 GiB | 23,93 | Extremo-compacto (experimental) |

Comparativa con modelos externos de la misma categoria (MoE multimodal edge): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado mediante poda del 50 % de expertos: la calidad puede degradarse en tareas fuera de los benchmarks reportados (subconjuntos pequenos: 40 tareas en HumanEval, 50 en GSM8K, 30 imagenes en OCRBench).
- C-Eval STEM/CS en chino con 50,0 % sugiere un rendimiento limitado en ese dominio; los idiomas soportados no estan declarados.
- Requiere una build reciente de `llama.cpp` con soporte de PLE y multimodal; no funciona en versiones antiguas.
- La tabla PLE/Engram de 20,27 GiB debe residir en SSD y cargarse por `mmap`; sin SSD rapido o con `--no-mlock`, el rendimiento puede degradarse por I/O.
- El uso de `--no-mlock` en el script implica que la memoria puede paginarse; en entornos con presion de memoria el throughput puede caer.
- Riesgo de aluhinacion no cuantificado en la informacion disponible; los benchmarks no incluyen evaluaciones de factualidad.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado en cuanto a terminos adicionales, ya que la informacion solo indica "Derived from Qwen/Qwen4-35B-A3B under the Apache-2.0 license".
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- El modo thinking y el soporte multilingue no estan documentados; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 14.8B: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Variante 10.8B: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Variante 8.8B: https://huggingface.co/pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
