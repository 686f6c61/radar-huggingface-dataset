# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantización del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es permitir la ejecución de un modelo de generación de texto de la familia Cosmos 3 sobre hardware Tensix mediante el stack tt-metal, TT-NN y tt-forge.

La pieza central es un esquema de cuantización en bloque de tipo block floating point con formato `bfloat4_b` (BFP4) en las capas de atención y MLP, mientras que el resto de componentes permanecen en `bf16`. El paquete empaquetado ocupa 6,409 GB y presenta una divergencia media de 0,03028 en KL frente al modelo base, frente a 0,00078 del paquete BFP8 (9,881 GB).

Su relevancia actual es doble: por un lado, ofrece una vía de despliegue de modelos NVIDIA de nueva generación sobre silicio no NVIDIA; por otro, publica métricas de rendimiento reproducibles en Blackhole (TT-QuietBox 2) con configuraciones de 1, 2 y 4 chips, incluyendo throughput, latencia y eficiencia energética en julios por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del backbone de texto de nvidia/Cosmos3-Nano (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) en atención y MLP; `bfloat8_b` (BFP8) en la variante BFP8; resto en `bf16` |
| Idiomas soportados | no disponible (los benchmarks de KL incluyen inglés y coreano) |
| Licencia | OpenMDW-1.1, con términos Apache 2.0 heredados del upstream Qwen3-VL-8B |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`text-bfp4-packed/`); desempaquetado a `bf16` con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento nuevo, sino una cuantización post-entrenamiento del backbone de texto de nvidia/Cosmos3-Nano. La cuantización es de tipo block floating point (BFP), un esquema en el que cada bloque de pesos comparte un exponente y almacena mantisas en 4 u 8 bits; aquí se aplica `bfloat4_b` a las proyecciones de atención y MLP y se mantienen en `bf16` el resto de tensores. Los pesos resultantes se empaquetan en tiles Tensix para que TT-NN los consuma directamente sobre los núcleos Tensix de Wormhole y Blackhole, evitando conversiones en tiempo de ejecución.

El pipeline de cuantización y empaquetado se publica en el repositorio XylolabsInc/tensix-bfp-gptq, y la ejecución se realiza con XylolabsInc/tensix-runner. Según la model card, la decodificación voraz de 32 tokens coincide con la implementación de `transformers` (32/32 en BFP4 y BFP8 con TP4, 31+1/32 en BFP8 con 1 chip o TP2, con PCC mínimo >= 0,999987). El modelo base es propiedad de NVIDIA; la model card indica que NVIDIA identifica Qwen3-VL-8B (Apache 2.0) como fuente de inicialización en la Tabla 2 del artículo Cosmos 3.

## Capacidades

- Generación de texto autoregresiva mediante el pipeline `text-generation` y la librería `transformers`.
- Ejecución nativa en NPUs Tenstorrent Tensix (Wormhole y Blackhole) a través de tt-metal, TT-NN y tt-forge.
- Decodificación con caché KV y procesado de prompts largos: los benchmarks reportan métricas para pp512, tg128 y d4096.
- Soporte de plantillas de chat: las mediciones de KL cubren texto plano y formato chat-templated.
- Desempaquetado a `bf16` para inspección o ejecución fuera del hardware Tensix mediante `python -m tensix_bfp.packed`.
- Capacidades multilingües: no disponibles como lista oficial; la evaluación de KL incluye WikiText-2 (inglés) y Wikipedia en coreano.
- No se documentan tool calling, modo de razonamiento extendido, visión ni audio en esta ficha; el paquete cubre únicamente el backbone de texto.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: desplegar un modelo de la familia Cosmos 3 en Wormhole o Blackhole sin depender de GPUs NVIDIA, usando los tiles empaquetados directamente con `tensix-runner`.
- Servicios de generación de texto con restricción energética: el paquete BFP4 consume 0,981 J/token con un solo chip Blackhole p300c, lo que lo hace adecuado para entornos con presupuesto de potencia ajustado.
- Despliegue en clústeres multi-chip: con TP2 en Blackhole se alcanzan 118,33 token/s en tg128 y 126,35 token/s en estado estacionario, útil para servir cargas concurrentes de batch 1 con baja latencia.
- Evaluación comparativa de cuantizaciones: usar los paquetes BFP4 y BFP8 del mismo modelo para medir el compromiso entre tamaño (6,409 GB frente a 9,881 GB), calidad (KL 0,03028 frente a 0,00078) y velocidad.
- Investigación en formatos block floating point: el repositorio tensix-bfp-gptq permite reproducir el pipeline de cuantización y comparar esquemas sobre un backbone de texto real.
- Integración en pipelines de agentes de código: la model card propone un flujo en el que un agente ejecuta la descarga y el arranque mediante `tensix-runner`, suitable para entornos automatizados de pruebas de hardware.
- Validación de paridad numérica: comparar la salida greedy de 32 tokens contra `transformers` para verificar la fidelidad de la cuantización antes de pasar a producción.

## Benchmarks y rendimiento

Calidad de cuantización (KL sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, texto plano y chat):

| Paquete | Formatos | Tamano empaquetado (GB) | KL medio |
|---|---|---:|---:|
| text-BFP4 | Atención y MLP `bfloat4_b`; resto `bf16` | 6,409 | 0,03028 |
| text-BFP8 | Atención y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,00078 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c de 180 W TDP, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Paquete | Chips | pp512 | tg128 | d4096 | Estacionario | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole; los benchmarks se han medido en Blackhole p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- Tamaño en disco del paquete BFP4: 6,409 GB empaquetado; 9,881 GB para el paquete BFP8. El repositorio completo ocupa 13,8 GB.
- VRAM: no disponible; el modelo no está pensado para GPU convencional, sino para memoria y tiles Tensix.
- No hay datos publicados sobre ejecución en GPU de consumo (RTX 4090, etc.) ni sobre despliegue con vLLM, llama.cpp, Ollama o TGI.
- Opciones de despliegue documentadas: `tensix-runner` con kernels Tensix, descarga vía `hf download` y desempaquetado a `bf16` con `tensix_bfp.packed` para su uso con `transformers`.
- Throughput y latencia medidos (BFP4, 1 chip): 4.247,49 token/s en pp512, 80,96 token/s en tg128, 84,71 token/s en estado estacionario y 0,981 J/token. Con 2 chips: 118,33 token/s en tg128 y 126,35 token/s en estado estacionario.
- Con 4 chips el throughput en tg128 baja respecto a 2 chips (114,91 frente a 118,33 token/s en BFP4), por lo que escalar a partir de 2 chips no mejora la latencia de decodificación en estas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 | no disponible | no disponible | tg128 80,96 tok/s (1 chip Blackhole); KL 0,03028 | OpenMDW-1.1 + Apache 2.0 heredada | Hugging Face, 34 descargas |
| Cosmos3-Nano-Text-Tensix-BFP8 | no disponible | no disponible | tg128 51,16 tok/s (1 chip Blackhole); KL 0,00078 | OpenMDW-1.1 + Apache 2.0 heredada | Hugging Face |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | referencia de paridad (32/32 tokens greedy) | OpenMDW-1.1 | Hugging Face |
| Qwen3-VL-8B | 8B (según nombre del modelo) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de la misma categoría fuera del ecosistema Tenstorrent no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible: KL medio de 0,03028 frente a 0,00078 en BFP8, lo que puede afectar a tareas sensibles a la precisión numérica.
- En BFP8 con 1 chip o TP2 la paridad greedy con `transformers` es de 31+1/32 tokens, no completa; solo en TP4 se alcanza 32/32.
- El modelo solo cubre el backbone de texto de Cosmos3-Nano; no se documentan capacidades de visión, audio u otras modalidades del modelo base.
- No hay información sobre sesgos, idiomas soportados oficialmente ni riesgos de alucinación específicos de esta cuantización.
- La licencia OpenMDW-1.1 convive con términos Apache 2.0 heredados de Qwen3-VL-8B; es necesario revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de un uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los benchmarks se han medido con batch 1 y decodificación trazada sin MTP; el rendimiento con lotes mayores o con MTP activado no está documentado.
- El número de descargas (34) y de likes (0) indica una adopción muy limitada, con poca validación externa.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del paquete: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Artículo Cosmos 3: https://arxiv.org/html/2606.02800v2#S2.T2
- Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
