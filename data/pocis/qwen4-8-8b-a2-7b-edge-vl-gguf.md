# pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF

## Resumen

Qwen4-8.8B-A2.7B-Edge-VL-GGUF es una variante experimental de extrema compresion derivada de Qwen/Qwen4-35B-A3B, publicada por el usuario pocis. Se trata de un paquete GGUF autonomo orientado a dispositivos edge (ARM64, Linux con 16 GB de RAM) que combina poda estructurada de expertos MoE, destilacion por divergencia KL, cuantizacion mixta alineada con Q4_0 y vision multimodal nativa mediante proyector `mmproj`.

El modelo conserva unicamente 48 de los 256 expertos enrutados del modelo base (18.75 %) con `top_k=6`, lo que reduce los parametros totales a 8.848.110.720 y los activos a aproximadamente 2.7B. El autor advierte explicitamente que esta variante causa una degradacion significativa del conocimiento general y que se publica principalmente para investigacion en compresion y pruebas de memoria ultra-restringida; para produccion recomienda las variantes 18.9B-A3B o 14.8B-A3B de la misma familia.

Su relevancia radica en demostrar hasta donde se puede comprimir un MoE multimodal de 35B manteniendo capacidad de vision y ejecucion en CPU/ARM64 con `llama.cpp`, usando una tabla PLE/Engram externa cargada por `mmap` desde SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (derivada de Qwen4-35B-A3B) con expertos enrutados podados |
| Parametros totales | 8.848.110.720 (~8.8B) |
| Parametros activos | ~2.7B (A2.7B, `top_k=6`) |
| Longitud de contexto | 16384 tokens (configuracion de ejemplo en `llama-server`) |
| Tipos de cuantizacion | Mixta: Q4_0 (capas medias, alineada con QAT), Q4_K (capas frontera), Q6_K y Q8_0 (backbone); proyector de vision en F16; PLE/Engram en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + `mmproj` F16 + tabla PLE/Engram externa en `.gguf_file` |
| Expertos enrutados | 48 / 256 (18.75 % retenidos) |
| Tamano del backbone | 5.61 GiB |
| Tamano del proyector de vision | 0.84 GiB |
| Tamano de la tabla PLE/Engram | 20.27 GiB (carga perezosa via `mmap`) |
| Tamano total del repo | 28.7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal. La variante Edge aplica poda progresiva de expertos enrutados (de 256 a 48, es decir, un 81.25 % eliminado) manteniendo `top_k=6`, seguida de una fase de recuperacion mediante destilacion por divergencia KL respecto al modelo original. El resultado se cuantiza con un esquema mixto: Q4_0 en las capas intermedias (alineado con QAT), Q4_K en las capas frontera y Q6_K/Q8_0 en el backbone, con el objetivo de ser eficiente en ARMv8.2-A con instrucciones `dotprod` y en CPU/GPU generica.

Una innovacion destacable es la separacion de la tabla Per-Layer Embedding (PLE / Engram) en un fichero externo de 20.27 GiB que se carga de forma perezosa mediante `mmap` desde SSD (`--ple --load-mode mmap --lazy-mode on`). Esto permite operar en dispositivos con ~16 GB de RAM sin residentear toda la tabla. La capacidad de vision se conserva mediante el proyector `mmproj-Qwen4-Edge-VL-F16.gguf` (0.84 GiB), con `--image-min-tokens 1024`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato chat (incluye `chat_template.jinja` oficial de Qwen4).
- Comprension de imagenes (image-text-to-text) y OCR mediante el proyector `mmproj`.
- Razonamiento y conocimiento general, aunque degradados por la poda agresiva segun el propio autor.
- Ejecucion en CPU/ARM64 y en GPU (CUDA, Metal, Vulkan via `llama.cpp`).
- Soporte de contexto largo configurable (ejemplo con `-c 16384` y atencion flash `-fa on`).
- Carga perezosa de la tabla PLE/Engram para reducir huella de memoria residente.
- No se documenta soporte explicito de tool calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en compresion de MoE: permite medir el impacto de retener solo el 18.75 % de expertos frente a variantes con 64, 96 o 128 expertos, usando WikiText-2 PPL como metrica de referencia (23.93 en esta variante frente a 9.88 en la 18.9B-A3B).
- Pruebas de memoria en dispositivos ARM64 con 16 GB de RAM: combinando el backbone de 5.61 GiB, el proyector de 0.84 GiB y la tabla PLE cargada por `mmap` desde SSD, se puede validar el comportamiento de `llama.cpp` en hardware restringido.
- Prototipado de asistentes visuales en edge: interpretacion basica de imagenes y OCR en entornos sin GPU dedicada, aceptando la perdida de calidad respecto a las variantes recomendadas.
- Validacion de despliegue `llama-server`: el repositorio incluye `run_edge_server.sh` para levantar un endpoint HTTP compatible con la API de llama.cpp en Linux/ARM64.
- Benchmarking de cuantizacion mixta Q4_0/Q4_K/Q6_K/Q8_0: sirve para comparar throughput y PPL frente a cuantizaciones homogeneas en el mismo hardware.
- Demostracion de carga perezosa de embeddings: util para estudiar tecnicas de `mmap` y `--lazy-mode` en modelos con tablas de embeddings de gran tamano.
- Referencia negativa de calidad: documenta el suelo practico de la poda de expertos antes de que el conocimiento general se degrade de forma inaceptable para produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (8-chunk check, menor es mejor) | 23.93 |

Evaluado en `llama.cpp` con `--ple` y `--mmproj --image-min-tokens 1024` activados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

Comparativa interna de la familia (segun la model card):

| Variante | Expertos / `top_k` | Tamano GGUF | WikiText-2 PPL |
|---|---|---|---|
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 128 / 8 | 10.60 GiB | 9.88 |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 96 / 8 | 8.48 GiB | 11.37 |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 64 / 6 | 6.67 GiB | 17.86 |
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF (esta) | 48 / 6 | 5.61 GiB | 23.93 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~6.5 GiB con vision (5.61 GiB backbone + 0.84 GiB proyector), mas la tabla PLE/Engram de 20.27 GiB cargada por `mmap` desde SSD.
- GPU recomendadas: no especificadas; el autor indica usar `-ngl 99` en CUDA, Metal o Vulkan y `-ngl 0` para CPU pura.
- Cabe en GPU consumer: si, siempre que se disponga de ~7 GB de VRAM para backbone y proyector, mas espacio en disco para la tabla PLE. No se detallan modelos concretos como RTX 4090.
- Despliegue: `llama.cpp` (rama con soporte Qwen4 PLE y multimodal), `llama-server` con `--ple --load-mode mmap --lazy-mode on --mmproj ... --image-min-tokens 1024 -c 16384 -fa on -ctk q8_0 -ctv q8_0 --no-mlock`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-8.8B-A2.7B-Edge-VL-GGUF (esta) | 8.8B totales, ~2.7B activos | 16384 (config ejemplo) | WikiText-2 PPL 23.93 | Apache-2.0 | Hugging Face (pocis) |
| Qwen4-10.8B-A2.7B-Edge-VL-GGUF | 10.8B totales, ~2.7B activos | no disponible | WikiText-2 PPL 17.86 | Apache-2.0 | Hugging Face (pocis) |
| Qwen4-14.8B-A3B-Edge-VL-GGUF | 14.8B totales, ~3B activos | no disponible | WikiText-2 PPL 11.37 | Apache-2.0 | Hugging Face (pocis) |
| Qwen4-18.9B-A3B-Edge-VL-GGUF | 18.9B totales, ~3B activos | no disponible | WikiText-2 PPL 9.88 | Apache-2.0 | Hugging Face (pocis) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Degradacion significativa del conocimiento general por la poda del 81.25 % de expertos enrutados; el autor la califica de experimental y no apta para produccion.
- WikiText-2 PPL de 23.93, mas del doble que la variante 18.9B-A3B (9.88) y muy por encima de la 14.8B-A3B (11.37).
- Requiere una tabla PLE/Engram externa de 20.27 GiB en SSD; sin ella el modelo no funciona correctamente y el rendimiento dependera de la velocidad de lectura del almacenamiento.
- Depende de una version reciente de `llama.cpp` con soporte Qwen4 PLE y multimodal; versiones anteriores no cargaran el modelo.
- Idiomas soportados no documentados en la informacion disponible.
- Riesgo de alucinacion elevado por la perdida de conocimiento derivada de la poda; no se han publicado evaluaciones de fidelidad.
- Licencia Apache-2.0 heredada del modelo base, permite uso comercial, pero la calidad experimental desaconseja su uso en produccion.
- No se documenta soporte de tool calling, agentes ni modo thinking.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de una publicacion muy reciente (diciembre de 2026) sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/Qwen4-8.8B-A2.7B-Edge-VL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada flagship: https://huggingface.co/pocis/Qwen4-18.9B-A3B-Edge-VL-GGUF
- Variante recomendada balanced: https://huggingface.co/pocis/Qwen4-14.8B-A3B-Edge-VL-GGUF
- Variante ultra-compact: https://huggingface.co/pocis/Qwen4-10.8B-A2.7B-Edge-VL-GGUF
- Repositorio llama.cpp: no disponible en la informacion proporcionada
