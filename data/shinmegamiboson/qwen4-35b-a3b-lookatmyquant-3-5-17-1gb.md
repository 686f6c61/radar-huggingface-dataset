# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB

## Resumen
Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB es una cuantización de tipo "disk-streaming split checkpoint" del modelo MoE Qwen4-35B-A3B de Qwen, empaquetada por el usuario shinmegamiboson con la herramienta LookAtMyQuant (formato packed-1-split). El objetivo es permitir la inferencia de un modelo MoE de 35B parámetros totales (3B activos) en dispositivos con un presupuesto de memoria muy reducido: 3,5 GB de RAM pico más 17,1 GB de almacenamiento flash, con un total en disco de 19,93 GB.

La relevancia de esta ficha radica en que demuestra una técnica agresiva de offloading selectivo de expertos: las capas densas, la cabeza de salida, los routers conmutables y 644 expertos enrutados "calientes" permanecen residentes (2,79 GB), mientras que 9.596 expertos "fríos" se leen desde disco en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes. Incorpora tres modos de router (`stock`, `balanced`, `fast`) y soporte opcional de decodificación especulativa (MTP) y visión multimodal mediante repositorios complementarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible (la evaluación usa un límite de 128K en el benchmark `xhigh`) |
| Tipos de cuantizacion | LookAtMyQuant packed-1-split (tabla comprimida de 6,88 GB; opción de tabla completa de 40,96 GB en 16 bits); cuantización de visión en 2.5bpw/4.0bpw/5.5bpw/bf16; MTP en 3 bits |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors + ficheros `layer_XX_cold.bin` (checkpoint packed-1-split de LookAtMyQuant) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. Esta publicación no entrena desde cero: es una cuantización y reorganización de pesos del modelo base Qwen/Qwen4-35B-A3B, construida a partir de los pesos LookAtMyQuant v3 de 11,8 GB. La innovación técnica principal es el particionado en "hot" y "cold": las capas densas, la cabeza de salida, los routers y los 644 expertos más utilizados quedan residentes en memoria, mientras que los 9.596 expertos restantes se almacenan en disco y se leen mediante `os.pread`. También se externalizan el embedding de entrada BF16 (1,02 GB) y la tabla n-gram de capa 1 (6,88 GB), que se transmiten desde disco con 0 MB de RAM.

Incluye tres modos de router conmutables en `steering.safetensors` (`stock`, `balanced`, `fast`) que ajustan el equilibrio entre precisión y lectura de disco. Soporta decodificación especulativa nativa mediante un compañero MTP de 3 bits (373,6 MB, 3,054 tokens por paso de verificación) y visión multimodal mediante un repositorio complementario. No se proporcionan datos sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento de cadena larga (modo de pensamiento evaluado en el benchmark `xhigh`).
- Razonamiento matemático y de nivel avanzado (AIME 2025, GPQA Diamond).
- Generación de código (LiveCodeBench v6).
- Capacidad multimodal de visión opcional mediante el repositorio `Qwen4-35B-A3B-LookAtMyQuant-vision` con `--image`.
- Decodificación especulativa nativa (MTP) opcional con `--mtp` (requiere `lookatmyquant >= 0.7.0`).
- Tres modos de router conmutables para ajustar velocidad frente a precisión.
- Soporte de ejecución en Apple Silicon (MLX) y NVIDIA CUDA.
- Capacidades de tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso
- Inferencia en móvil de gama alta: el checkpoint cabe en un presupuesto de 8 GB de RAM de smartphone (3,5 GB de RAM pico), permitiendo ejecutar un MoE de 35B en dispositivo sin conexión a la nube.
- Portátiles con poca memoria: ejecución en equipos de 8 GB de RAM mediante streaming desde flash, útil para prototipado local de razonamiento matemático y código.
- Evaluación de técnicas de offloading de expertos: referencia práctica para investigadores que estudian el equilibrio entre hit rate de caché LRU y precisión en modelos MoE.
- Razonamiento matemático offline: con el modo `stock` alcanza 95,33% en AIME 2025, adecuado para asistentes de resolución de problemas sin acceso a red.
- Generación de código en entornos con restricciones de memoria: modo `fast` con 13,2 tokens/s en Apple M5 Max para autocompletado o generación de fragmentos.
- Análisis de imágenes en dispositivo: con `--image` y la cuantización de visión de 2.5bpw (139,6 MB), permite descripción y análisis visual en hardware limitado.
- Despliegue en servidores con GPU NVIDIA: en H100 consume 3,28 GB de VRAM, permitiendo múltiples instancias concurrentes por GPU para tareas de razonamiento por lotes.

## Benchmarks y rendimiento

Evaluación `GSQ-RCO-eval` en modo `xhigh` (1.419 completaciones, límite de 128K):

| Modo de router | Hit rate RAM+LRU (%) | Lectura flash fría por token (MB) | KL de pensamiento (nats/tok) | AIME 2025 (%) | GPQA Diamond (%) | LiveCodeBench v6 (%) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` (por defecto) | 38,9 | 195,4 | 0,0176 | 95,33 | 86,03 | 69,14 | 83,50 |
| `balanced` | 60,5 | 128,0 | 0,0400 | — | — | — | — |
| `fast` | 76,4 | 78,1 | 0,0470 | 85,00 | 70,20 | 60,76 | 71,99 |

Memoria y velocidad medidas:

| Hardware | Modo | Memoria activa (GB) | Memoria pico (GB) | Carga en caliente (s) | Velocidad de decodificación (tokens/s) |
|---|---|---:|---:|---:|---:|
| Apple M5 Max (MLX) | `stock` | 2,39 | 3,08 Metal (3,25 RSS) | 1,48 | 9,8 |
| Apple M5 Max (MLX) | `balanced` | 2,39 | 3,13 Metal (3,34 RSS) | 1,09 | 11,1 |
| Apple M5 Max (MLX) | `fast` | 2,39 | 3,10 Metal (3,34 RSS) | 1,00 | 13,2 |
| NVIDIA H100 (CUDA) | `stock` | — | 3,28 VRAM | 3,31 | 2,4 |
| NVIDIA H100 (CUDA) | `balanced` | — | 3,28 VRAM | — | 2,8 |
| NVIDIA H100 (CUDA) | `fast` | — | 3,28 VRAM | — | 3,4 |

El modo `stock` supera, según el autor, a ISTA-DASLab IQ2_S (11,88 GB) y a Unsloth UD-Q2_K_XL (16,16 GB) en 3,5 GB de RAM en el benchmark `xhigh`.

## Requisitos de hardware
- VRAM/RAM pico para inferencia: 3,50 GB de RAM pico en el modo `stock` (2,79 GB de pesos calientes + 256 MB de caché LRU de expertos fríos + ~0,45 GB de KV cache y sobrecarga); 3,28 GB de VRAM en H100.
- GPU recomendadas: Apple M5 Max (medido), NVIDIA H100 (medido); soporte CUDA y MLX genérico mediante `lookatmyquant`.
- Cabe en consumer GPU: no hay datos explícitos, pero el consumo de 3,28 GB de VRAM permitiría GPUs consumer con 8 GB o más.
- Opciones de despliegue: `lookatmyquant >= 0.6.2` (MLX y CUDA); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,8 tokens/s (`stock`), 11,1 (`balanced`) y 13,2 (`fast`) en Apple M5 Max; 2,4/2,8/3,4 tokens/s en H100.
- Almacenamiento: 19,93 GB en disco (el nombre "17,1 GB" solo cubre la parte flash del split).

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB | 19,93 GB en disco; 3,5 GB RAM pico | no disponible (evaluado a 128K) | 83,50% media 3 tareas (`stock`) | no disponible | Hugging Face |
| Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB | 18,56 GB en disco | no disponible | 78,92% aprox. (`stock`, +4,58 pp menos que la versión 17.1 GB) | no disponible | Hugging Face |
| ISTA-DASLab IQ2_S | 11,88 GB | no disponible | inferior a `stock` según el autor | no disponible | no disponible |
| Unsloth UD-Q2_K_XL | 16,16 GB | no disponible | inferior a `stock` según el autor | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el modelo base Qwen/Qwen4-35B-A3B.
- Solo idioma inglés declarado (`en`); el rendimiento multilingüe no está documentado.
- El rendimiento depende críticamente del modo de router: `fast` pierde 11,51 puntos porcentuales de media frente a `stock` (71,99% frente a 83,50%).
- La lectura desde flash introduce latencia: en H100 la velocidad cae a 2,4-3,4 tokens/s, muy inferior a la de una GPU con pesos residentes.
- El checkpoint requiere `lookatmyquant >= 0.6.2`; MTP requiere `>= 0.7.0`. No es compatible con runtimes estándar como vLLM o llama.cpp según la información disponible.
- El tamaño "17,1 GB" del nombre no refleja el total en disco (19,93 GB).
- La decodificación especulativa (MTP) está desactivada por defecto para respetar el límite de RAM pico.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- El benchmark `xhigh` es una evaluación propia del autor; no hay validación independiente publicada.

## Enlaces
- Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build anterior 3.5 + 10.6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Build con tabla completa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Pesos v3 11.8 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB
- Compañero MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Repositorio de visión: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Comparativa de builds: https://lookatmyquant.com/qwen4/
- Repositorio de la herramienta: https://github.com/ShinMegamiBoson/lookatmyquant
