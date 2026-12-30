# Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen4-35B-A3B-Tenstorrent-Tensix es una cuantización en block floating point del modelo Qwen4-35B-A3B de Qwen, empaquetada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El repositorio contiene todos los pesos necesarios para una inferencia completa en hardware Tenstorrent: el modelo de lenguaje, el codificador de visión (`model.visual.*`) y el módulo MTP base (`mtp.*`), empaquetados en el formato `bfp4-packed/` con un fichero `tensix_pack.json` que describe el particionado por tiles.

El modelo base es un MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activos por token, con arquitectura híbrida de atención lineal y atención dispersa que le permite soportar una ventana de contexto nativa de 1.000.000 de tokens. La aportación de Xylolabs es la adaptación de esos pesos a la representación numérica nativa de Tenstorrent (`bfloat4_b` y `bfloat8_b`) y su empaquetado por tiles, lo que hace viable la ejecución en Blackhole p300c con throughput de decodificación de entre 70 y 84 tokens por segundo y una latencia de prefill de 1.4 a 1.8k tokens por segundo.

Es relevante porque demuestra que un modelo fronterizo MoE de 35B puede ejecutarse íntegramente en hardware no-GPU de bajo TDP (180 W por TT-QuietBox 2), con una degradación de calidad medible (KL de 0.101 sobre WikiText-2 frente a BF16) y sin dependencias de CUDA. El proyecto es independiente de Tenstorrent Inc. y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), con embeddings n-gram y módulo MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.000.000 tokens (nativa); en esta cuantización, prompt y respuesta hasta 2.048 tokens |
| Tipos de cuantizacion | Block floating point: `ttnn.bfloat4_b` y `ttnn.bfloat8_b` (formato BFP de Tenstorrent). Expertos enrutados y PLE en `bfloat4_b`; atención densa, GDN, expertos compartidos, `lm_head` y ViT en `bfloat8_b`; resto en `bf16`. Tabla n-gram configurable a 2 o 4 bits (`TENSIX_PLE_BITS`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados por tiles (`bfp4-packed/` + `tensix_pack.json`); conversión a BF16 para `transformers` con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseño MoE de tipo mixto: un total de 35.000 millones de parámetros de los que solo 3.000 millones se activan por token. La arquitectura es un híbrido de atención lineal (GDN, gated delta network) y atención dispersa, que reduce drásticamente el footprint de caché y el coste computacional en secuencias largas. El modelo incorpora además embeddings n-gram, que mejoran la calidad sin incrementar el coste de cómputo ni la memoria del acelerador, y un módulo MTP (multi-token prediction) base, presente en el repositorio cuantizado.

La cuantización de Xylolabs aplica formatos block floating point nativos del silicio Tenstorrent. `bfloat4_b` se usa para los expertos enrutados (que dominan el tamaño del modelo) y para el PLE, mientras que `bfloat8_b` se reserva para las partes sensibles (atención densa, GDN, expertos compartidos, `lm_head`) y la visión, dejando el resto en `bf16`. El empaquetado por tiles (`tensix_pack.json`) organiza los pesos según la disposición de memoria de Tensix y requiere un primer arranque de unos diez minutos para construir la tabla n-gram (11,5 GB), que queda almacenada en `bfp4-packed/`; los arranques posteriores tardan unos dos minutos. La información sobre datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no está disponible en la documentación proporcionada.

## Capacidades

- Generación de texto autoregresiva con hasta 2.048 tokens de prompt y respuesta en esta cuantización específica.
- Capacidades multimodales: el repositorio incluye el codificador de visión (`model.visual.*`) en `bfloat8_b`, con una fidelidad de reconstrucción de PCC medio 0.997678 y error L2 relativo medio de 0.05672 frente a BF16. El runner acepta imágenes con la opción `--image`.
- Decodificación con trazado (traced decode) sin MTP en los benchmarks publicados; el módulo MTP está presente en el repositorio.
- Soporte de inferencia de secuencias largas gracias a la arquitectura híbrida del modelo base (ventana nativa de 1.000.000 de tokens), aunque limitada a 2.048 tokens en la configuración publicada.
- Capacidades de agentes y multi-turno delegadas en el modelo base Qwen4, entrenado para aplicaciones agénticas de largo horizonte.
- Soporte multi-chip: TP2 y TP4 con `tensix-runner`, lo que permite escalar el throughput y la tabla n-gram a 4 bits sobre dos chips.

## Casos de uso

- **Inferencia local en mesa de trabajo con TT-QuietBox 2**: el modelo se ejecuta en una o dos tarjetas Blackhole p300c con un consumo de 55,8 W (un chip) a 98,8 W (dos chips, TP2) y 83,58 tokens/s sostenidos, adecuado para estaciones de desarrollo que no pueden albergar GPUs de gama alta.
- **Asistentes de código autohospedados en entornos sin CUDA**: el modelo base Qwen4 está orientado a tareas agénticas; la cuantización permite desplegarlo en hardware Tenstorrent dentro de redes aisladas, sin depender de la pila CUDA de NVIDIA.
- **Análisis de capturas de pantalla y documentación visual**: la integración del codificador de visión con `--image` permite extraer descripciones o respuestas sobre imágenes en pipelines de extracción de información, con una pérdida de calidad mínima (KL medio de la visión no reportado, pero PCC de 0.997678 frente a BF16).
- **Pipelines de atención al cliente multirronda**: con 2.048 tokens de ventana en esta configuración, puede gestionar conversaciones acotadas de soporte o clasificación de tickets desplegado on-premise, manteniendo los datos dentro de la infraestructura del cliente.
- **Prototipado de arquitecturas de inferencia de bajo consumo**: la tabla de benchmarks de Blackhole p300c (potencia, J/tok, pp512, tg128) lo convierte en candidato para proyectos de eficiencia energética, con 0,756 J/tok en una sola tarjeta.
- **Evaluación de cuantización block floating point en investigación**: sirve como caso de estudio reproducible para medir el impacto de `bfloat4_b` y `bfloat8_b` en modelos MoE, con métricas de KL y Top-1 sobre WikiText-2 y un conjunto held-out disponibles en `BENCHMARKS.md`.
- **Despliegue en arquitecturas multi-chip (TP2/TP4)**: para servicios que requieren mayor throughput de prefill (1.802 tok/s con TP4 en pp512) o necesitan la tabla n-gram a 4 bits, el runner soporta particionado de tensor en 2 y 4 chips.

## Benchmarks y rendimiento

Calidad de cuantización (comparadas frente a BF16, tabla publicada por Xylolabs):

| Configuración | Tabla n-gram | Tamaño empaquetado | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---|---|---|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 4 bits, dos chips | 59,80 GiB | 0,100983 | 88,16 % | 0,108900 | 84,80 % |
| Misma carpeta | 2 bits, un chip | 59,80 GiB | 0,151740 | 85,95 % | 0,182976 | 81,07 % |

Encoder de visión (`bfloat8_b`): PCC medio 0,997678; error L2 relativo medio 0,05672.

Rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, trazado sin MTP, `ttnn 0.83.0`; la fila TP2 es la de fecha más reciente con tabla n-gram de 4 bits y las demás usan 2 bits):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| pre-pack grid (`bfp4`) | 1 | 1.453 | 74,38 | 73,88 | 55,8 | 0,756 |
| `bfp4-packed/` | 2 (TP2) | 1.718 | 76,58 | 83,58 | 98,8 | 1,182 |
| `bfp4-packed/` | 4 (TP4) | 1.802 | 70,86 | 78,29 | 188,2 | 2,403 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Aceleradores**: exclusivamente Tenstorrent Blackhole p300c (probado sobre TT-QuietBox 2). No se documenta compatibilidad con Wormhole ni con GPUs NVIDIA, AMD o Apple Silicon: los pesos están empaquetados en formato BFP de Tensix y no son cargables directamente en vLLM, SGLang o llama.cpp.
- **Número de chips**: 1 (tabla n-gram a 2 bits, menor calidad), 2 (TP2, configuración recomendada con tabla n-gram a 4 bits) o 4 (TP4, máximo throughput de prefill).
- **VRAM/DRAM**: 59,80 GiB de pesos empaquetados más la tabla n-gram de 11,5 GB (almacenada en `bfp4-packed/`). El repositorio ocupa 64,2 GB en disco.
- **Consumo**: 55,8 W con un chip, 98,8 W con dos y 188,2 W con cuatro; TDP del chasis TT-QuietBox 2 de 180 W.
- **Tiempo de arranque**: ~10 minutos la primera vez (empaquetado de la tabla n-gram); ~2 minutos a partir de la segunda. Con `tensix-runner` v0.5.1, arranques posteriores en 115 s (frente a 558 s en versiones anteriores).
- **Software**: `ttnn 0.83.0`, `tensix-runner` >= v0.5.0, repositorio `XylolabsInc/tensix-kernels` rama v0.5.2.
- **Despliegue alternativo**: descomprimir a BF16 con `python -m tensix_bfp.packed unpack` para usar con `transformers` (y por extensión vLLM/SGLang del modelo base), pero pierde la ventaja de memoria del formato BFP.
- **Latencia y throughput**: ver tabla de benchmarks. Mejor caso sostenido: 83,58 tok/s (2 chips); mejor eficiencia energética: 0,756 J/tok (1 chip).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Destino de hardware | Calidad/rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tenstorrent-Tensix | 35B totales / 3B activos | 2.048 tok en esta configuración (base: 1M) | Apache 2.0 | Tenstorrent Blackhole (Tensix) | KL 0,101 sobre WikiText-2 vs BF16; 83,58 tok/s sostenidos en TP2 |
| Qwen4-35B-A3B (base, BF16) | 35B / 3B activos | 1M nativos | Apache 2.0 | GPU CUDA, vLLM, SGLang, TokenSpeed | Referencia de calidad sin pérdida de cuantización; no ejecutable en Tensix |
| Versión cuantizada a GGUF/Q4 (no publicada por el autor) | 35B / 3B activos | Hasta el contexto completo del modelo | Apache 2.0 | CPU/GPU con llama.cpp | No disponible en la información proporcionada |
| Otras cuantizaciones de Qwen4 en formatos BFP o FP8 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables publicados para Tenstorrent Tensix.

## Limitaciones y advertencias

- La ventana efectiva está limitada a 2.048 tokens (prompt + respuesta) en el flujo publicado, muy por debajo de los 1.000.000 de tokens nativos del modelo base. Cualquier caso de uso de contexto largo requiere validar si la configuración permite ampliarla o usar la versión BF16.
- El formato de pesos es específico de Tenstorrent (`tensix_pack.json` + `bfloat4_b`/`bfloat8_b`); no es portable a GPU sin descomprimir a BF16, lo que elimina la ventaja de tamaño (59,80 GiB empaquetados frente a unos 70 GB en BF16 para 35B).
- La tabla n-gram ocupa 11,5 GB y es configurable a 2 o 4 bits: con 2 bits (defecto en un chip) el KL sube a 0,152 y el Top-1 baja a 85,95 % en WikiText-2, frente a 0,101 y 88,16 % con 4 bits.
- Los benchmarks de rendimiento se tomaron con batch 1, sin MTP y con trazado; el throughput real con batching o con MTP no está documentado.
- No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por lo que no se puede evaluar la calidad en dominios específicos más allá de la divergencia KL y el Top-1 frente a BF16.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de tenstorrent Inc.
- Los idiomas soportados no están documentados en la ficha: se heredan los del modelo base Qwen4, no verificados aquí.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del NOTICE, sin restricciones adicionales conocidas.
- Riesgo de alucinación y sesgos: inherentes al modelo base y a la cuantización a 4 bits en los expertos enrutados; la degradación medida es un KL de ~0,1 sobre WikiText-2, más notable que en cuantizaciones FP8/Q8 pero no evaluada en tareas de razonamiento ni código.

## Enlaces

- [Hugging Face: Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-tenstorrent-tensix/)
- [Repositorio XylolabsInc/tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio XylolabsInc/tensix-kernels (rama v0.5.2)](https://github.com/XylolabsInc/tensix-kernels)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Qwen4 Max blog](https://qwen.ai/blog?id=qwen4-max)
