# pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF

## Resumen

Qwen4-14.8B-A3B-Edge-VL-GGUF es un paquete GGUF derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario pocis, orientado a dispositivos edge con unos 16 GB de RAM. El modelo aplica una poda progresiva del 62,5 % de los expertos enrutados del MoE original (de 256 a 96 expertos, manteniendo `top_k=8`) junto con destilacion por divergencia KL para recuperar calidad, y una cuantizacion mixta alineada con Q4_0 pensada para ARMv8.2-A con `dotprod` y para inferencia general en CPU/GPU.

La propuesta tecnica combina tres piezas: un backbone MoE podado y cuantizado de 8,48 GiB, un proyector de vision multimodal `mmproj` en F16 de 0,84 GiB y una tabla PLE/Engram externa de 20,27 GiB que se carga de forma perezosa mediante `mmap` desde NVMe. El resultado es un modelo multimodal image-text-to-text que puede ejecutarse en Linux ARM64 de gama edge con `llama.cpp`, manteniendo la ventana de contexto configurable (el script de ejemplo usa 16.384 tokens con cache KV cuantizada a q8_0).

Su relevancia actual radica en que demuestra una via practica para llevar un MoE multimodal de 35B de parametros totales a un dispositivo de 16 GB sin perder la capacidad de vision, a costa de una degradacion medible en perplejidad (WikiText-2 PPL de 11,37 frente a 9,88 de la variante de 18,9B del mismo autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (backbone con componentes SSM segun la model card; proyector de vision `mmproj` + tabla PLE/Engram externa) |
| Parametros totales | 14.891.840.640 (14,8B segun metadatos del Hub) |
| Parametros activos | A3B (top_k = 8 expertos enrutados activos) |
| Longitud de contexto | No fijada en la model card; el script de ejemplo usa `-c 16384` |
| Tipos de cuantizacion | Mixta: Q4_0 (capas medias, alineada con QAT), Q4_K (capas de frontera), Q6_K y Q8_0 (atencion, SSM, routers y expertos compartidos); proyector de vision en F16; PLE/Engram en Q4_0 |
| Idiomas soportados | No disponibles (la model card incluye evaluacion en chino, C-Eval STEM/CS) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas `chat_template.jinja` y `run_edge_server.sh`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE con 256 expertos enrutados y 3B parametros activos. Sobre esa base se aplica una poda estructurada progresiva que retiene 96 expertos (37,5 % del total) y mantiene `top_k=8`, acompanada de destilacion por divergencia KL para recuperar la distribucion de salida del modelo original. La cuantizacion es mixta y no uniforme: Q4_0 en las capas medias (alineada con un esquema QAT), Q4_K en las capas de frontera y Q6_K/Q8_0 en atencion, modulos SSM, routers y expertos compartidos, lo que sugiere una arquitectura hibrida con componentes SSM ademas de atencion.

La innovacion principal es la separacion de la tabla PLE/Engram como fichero externo de 20,27 GiB que se mapea en memoria (`--ple --load-mode mmap --lazy-mode on`) desde SSD NVMe, de modo que solo las paginas efectivamente accedidas ocupan RAM. El paquete conserva el proyector de vision en F16 (`mmproj-Qwen4-Edge-VL-F16.gguf`) y se ejecuta en `llama.cpp` con `--mmproj --image-min-tokens 1024`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat oficial de Qwen4.
- Razonamiento y matematicas: GSM8K con 86,0 % en un subconjunto de 50 tareas.
- Generacion de codigo: HumanEval Python Pass@1 de 60,0 % en un subconjunto de 40 tareas.
- Vision multimodal: comprension de imagenes y OCR mediante el proyector `mmproj` (OCRBench 86,7 % en 30 imagenes reales; 100,0 % en capturas de consola/dashboard).
- Tool calling estructurado en JSON: 81,2 % de coincidencia estricta exacta.
- Seguimiento de instrucciones: IFEval estricto de 70,4 %.
- Capacidad multilingue parcial: evaluacion en chino (C-Eval STEM/CS 46,7 %); el resto de idiomas no esta documentado.
- Soporte de contexto largo mediante cache KV cuantizada (q8_0) y `-fa on` en llama.cpp.
- Ejecucion en CPU/ARM64 y en GPU (CUDA, Metal, Vulkan) cambiando `-ngl`.

## Casos de uso

- Asistente de consola en dispositivos edge ARM64: el modelo cabe en unos 16 GB de RAM gracias al `mmap` perezoso de la tabla PLE, y permite un asistente local sin conexion con contexto de 16K tokens.
- Digitalizacion y OCR de documentos en campo: con `mmproj` y `--image-min-tokens 1024` se pueden procesar capturas de pantalla, tickets o formularios en un dispositivo portatil, con un OCRBench del 86,7 % en el subconjunto evaluado.
- Automatizacion de tool calling en agentes locales: el 81,2 % de coincidencia estricta en JSON estructurado lo hace adecuado para pipelines de function calling en entornos sin acceso a API en la nube.
- Soporte tecnico en dispositivos de bajo consumo: conversaciones multi-turno con contexto de 16K y cuantizacion Q4_0 optimizada para ARMv8.2-A con `dotprod`, reduciendo el coste energetico frente a un modelo denso equivalente.
- Analisis de paneles y dashboards industriales: la evaluacion de vision OCR sobre consolas/dashboards alcanza el 100 % en el conjunto de prueba del autor, lo que encaja con monitorizacion visual en planta.
- Prototipado de agentes con razonamiento matematico: GSM8K del 86,0 % en 50 tareas permite resolver problemas aritmeticos de varios pasos en local antes de escalar a un modelo mayor.
- Evaluacion comparativa de tecnicas de poda MoE: el paquete sirve como referencia reproducible para investigar el compromiso entre expertos retenidos, perplejidad y tamano en disco dentro de la familia Edge-VL del mismo autor.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en `llama.cpp` con `--ple` y `--mmproj --image-min-tokens 1024`:

| Benchmark | Resultado |
|---|---|
| WikiText-2 PPL (32 chunks, menor es mejor) | 11,37 |
| Structured JSON Tool-Calling (strict exact) | 81,2 % |
| IFEval (instruction strict) | 70,4 % |
| HumanEval (Python Pass@1, subconjunto de 40 tareas) | 60,0 % |
| GSM8K (subconjunto de 50 tareas) | 86,0 % |
| C-Eval (subconjunto STEM/CS en chino) | 46,7 % |
| OCRBench (subconjunto de 30 imagenes reales) | 86,7 % |
| Edge Console / Dashboard Vision OCR | 100,0 % |

Comparativa dentro de la familia Edge-VL del mismo autor:

| Variante | Expertos / top_k | Tamano GGUF | WikiText-2 PPL |
|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 128 / 8 | 10,60 GiB | 9,88 |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 96 / 8 | 8,48 GiB | 11,37 |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 64 / 6 | 6,67 GiB | 17,86 |
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF | 48 / 6 | 5,61 GiB | 23,93 |

## Requisitos de hardware

- VRAM/RAM estimada: unos 16 GB de RAM en clase edge; el backbone ocupa 8,48 GiB, el proyector de vision 0,84 GiB y la tabla PLE/Engram 20,27 GiB se mapea de forma perezosa desde SSD, con unos 5,5 GiB de margen para contexto largo y cache de paginas NVMe.
- GPU recomendadas: el autor indica que con `-ngl 99` funciona en CUDA, Metal y Vulkan; no se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no hay datos especificos; con `-ngl 99` en una GPU con al menos ~10 GB de VRAM el backbone y el proyector caben, pero el PLE externo sigue dependiendo de `mmap` sobre almacenamiento.
- Opciones de despliegue: `llama.cpp` (se recomienda compilar la version mas reciente con soporte de PLE de Qwen4 y multimodal), `llama-server` con el script `run_edge_server.sh`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el script de ejemplo usa `-t 4` y `--no-mlock`, y recomienda `taskset` en SoCs ARM64 big.LITTLE para fijar nucleos de rendimiento.
- Cache KV: el ejemplo usa `-ctk q8_0 -ctv q8_0` con `-fa on` y `-c 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL / benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-14.8B-A3B-Edge-VL (este) | 14,8B totales, A3B activos | 16K en el ejemplo | PPL 11,37; GSM8K 86,0 %; HumanEval 60,0 %; OCRBench 86,7 % | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-18.9B-A3B-Edge-VL | 18,9B totales, A3B activos | No disponible | PPL 9,88 | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-10.8B-A2.7B-Edge-VL | 10,8B totales, A2.7B activos | No disponible | PPL 17,86 | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, A3B activos | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La poda del 62,5 % de expertos degrada la perplejidad de forma apreciable: 11,37 frente a 9,88 de la variante de 18,9B, lo que se traduce en menor calidad en tareas abiertas.
- Los benchmarks publicados usan subconjuntos pequenos (40 tareas de HumanEval, 50 de GSM8K, 30 imagenes de OCRBench), por lo que la varianza es alta y las cifras no son directamente comparables con evaluaciones completas.
- C-Eval STEM/CS en chino se queda en 46,7 %, lo que indica un rendimiento limitado en ese dominio y posiblemente en idiomas distintos del ingles.
- Riesgo de alucinacion no cuantificado; no hay datos de calibracion ni de tasas de error factual.
- La tabla PLE/Engram de 20,27 GiB depende de `mmap` sobre NVMe; en almacenamiento lento o sin soporte de `mmap` perezoso el rendimiento caera de forma significativa.
- Requiere una version reciente de `llama.cpp` con soporte de PLE de Qwen4 y multimodal; versiones antiguas no cargaran el modelo.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni el proceso de destilacion KL mas alla de la descripcion general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Variante flagship 18.9B: https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Variante 10.8B: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Variante 8.8B: https://huggingface.co/pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
