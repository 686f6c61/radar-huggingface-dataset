# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base Qwen3-4B-Base (4.000 millones de parámetros, contexto de 32.768 tokens) realizada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. El modelo original, desarrollado por Alibaba Qwen, es un transformer causal denso de 36 capas con atención GQA (32 cabezas de consulta y 8 de clave/valor) entrenado sobre 36 billones de tokens en 119 idiomas.

La particularidad de esta ficha es que los pesos no están en formatos convencionales como GGUF o safetensors BF16 estándar, sino en *tiles* Tensix con formatos de bloque de coma flotante `bfloat4_b` y `bfloat8_b` (block floating point), empaquetados en dos carpetas separadas (`bfp4-packed/` y `bfp8-packed/`). Esto permite desplegar el modelo en hardware Tenstorrent Blackhole (por ejemplo, TT-QuietBox 2) con hasta 4 chips, con una degradación de calidad medida en KL frente a BF16 de 0,04765 (bfp4) y 0,00126 (bfp8) sobre 8.184 posiciones de texto en inglés y coreano.

Es relevante ahora porque demuestra una vía práctica de cuantización a 4 bits específica para la arquitectura Tensix, con verificación de coincidencia greedy 32/32 frente a Transformers y métricas de rendimiento y consumo energético (J/token) publicadas para configuraciones de 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32Q/8KV, qk layernorm |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block floating point `bfloat4_b` y `bfloat8_b` en tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | 119 idiomas en el modelo base (la evaluación KL de esta cuantización cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); no safetensors estándar ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer causal denso con 36 capas, 32 cabezas de atención de consulta y 8 de clave/valor (GQA), con qk layernorm para estabilidad. Se entrenó en tres fases: la fase 1 cubre modelado de lenguaje general y conocimiento, la fase 2 refuerza razonamiento (STEM, código, lógica) y la fase 3 extiende la longitud de secuencia hasta 32k tokens para comprensión de contexto largo. El corpus de preentrenamiento alcanza 36 billones de tokens en 119 idiomas, con mezcla de código, STEM, razonamiento, libros, multilingüe y datos sintéticos. Es un modelo *base* (solo preentrenamiento), sin etapa de RLHF/DPO documentada en la información disponible.

La cuantización de Xylolabs aplica block floating point a las matrices de atención y MLP (`bfloat4_b` o `bfloat8_b` según la carpeta) y mantiene el resto de tensores en BF16, todo almacenado como tiles Tensix. El repo ocupa 7,5 GB en total; las carpetas empaquetadas pesan 3,607 GB (bfp4) y 5,424 GB (bfp8). La ejecución se realiza con `tensix-runner` (commit `ce67aea` o posterior) sobre tt-metal/ttnn 0.83.0, con decodificación trazada y MTP desactivado en las mediciones. También se puede desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

## Capacidades

- Generación de texto autoregresiva en modo base (sin ajuste instructivo).
- Razonamiento y conocimiento general heredados de Qwen3-4B-Base (preentrenado en STEM y código).
- Comprensión de contexto largo hasta 32.768 tokens.
- Capacidades multilingües del modelo base (119 idiomas).
- Ejecución en aceleradores Tenstorrent Tensix (Blackhole p300c) con paralelismo de tensor de 1, 2 y 4 chips.
- Coincidencia greedy 32/32 frente a Transformers en 1, 2 y 4 chips, con PCC mínimo por capa >= 0,999965.
- No se documenta soporte de tool calling, modo agente, visión, audio ni modo de razonamiento explícito (es un modelo base).

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: usar `bfp4-packed/` en TT-QuietBox 2 con 1 o 2 chips para obtener 113,83–154,94 tokens/s en generación (tg128) con 77,1–128,9 W, adecuado para entornos con restricciones energéticas.
- Evaluación de cuantización block floating point: comparar `bfp4-packed/` (KL 0,04765) y `bfp8-packed/` (KL 0,00126) frente a BF16 para decidir el compromiso calidad/tamaño en una aplicación concreta.
- Investigación en eficiencia energética: las métricas J/token publicadas (0,616 en bfp4 a 1 chip frente a 0,913 en bfp8) permiten estudiar el coste energético por token en cargas de prefill y decode.
- Generación de texto en inglés y coreano: la validación KL se realizó sobre 8.184 posiciones de texto plano en ambos idiomas, por lo que es un caso directamente verificado.
- Integración en pipelines de inferencia con tt-metal/ttnn: desplegar el modelo como servicio de text-generation usando `tensix-runner` y el Model Zoo de Xylolabs.
- Fine-tuning posterior: desempaquetar los tiles a BF16 con `tensix_bfp.packed unpack` y continuar el entrenamiento o ajuste con transformers >= 4.51.0.
- Prototipado de aplicaciones de contexto largo (hasta 32k tokens) sobre hardware Tenstorrent, aprovechando la fase 3 de preentrenamiento del modelo base.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| `bfp4-packed/` | 2 | 8.107,77 | 154,94 | 129,04 | 170,69 | 128,9 | 0,755 |
| `bfp4-packed/` | 4 | 7.824,92 | 146,73 | 124,72 | 160,68 | 204,1 | 1,270 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |
| `bfp8-packed/` | 2 | 6.530,79 | 121,69 | 104,40 | 130,29 | 135,6 | 1,041 |
| `bfp8-packed/` | 4 | 7.692,98 | 131,67 | 113,68 | 143,78 | 225,5 | 1,568 |

Calidad de cuantización (KL medio frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano): 0,04765 para `bfp4-packed/` y 0,00126 para `bfp8-packed/`. La decodificación greedy coincide 32/32 con Transformers en configuraciones de 1, 2 y 4 chips, con PCC mínimo por capa >= 0,999965.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización; el modelo base remite a su blog para evaluaciones detalladas.

## Requisitos de hardware

- VRAM/almacenamiento: 3,607 GB empaquetados en `bfp4-packed/` y 5,424 GB en `bfp8-packed/`; el repo completo ocupa 7,5 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones validadas de 1, 2 y 4 chips (TP2/TP4 con `FABRIC_1D_RING`).
- No está pensado para GPU NVIDIA/AMD consumer; no se documenta ejecución en RTX 4090 ni similares.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) y tt-metal/ttnn 0.83.0; el repo `tensix-bfp-gptq` permite desempaquetar tiles a BF16 para usar con transformers >= 4.51.0.
- Consumo medido: 77,1 W (bfp4, 1 chip) hasta 225,5 W (bfp8, 4 chips).
- Throughput: pp512 entre 4.116 y 8.108 tokens/s según carpeta y número de chips; tg128 entre 84,53 y 154,94 tokens/s; d4096 entre 64,85 y 129,04 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3-4B-Base (original) | 4.0B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face, transformers |
| Esta cuantización (bfp4-packed) | 4.0B | 32.768 | Tiles Tensix bfloat4_b | Apache 2.0 | Hugging Face, tensix-runner |
| Esta cuantización (bfp8-packed) | 4.0B | 32.768 | Tiles Tensix bfloat8_b | Apache 2.0 | Hugging Face, tensix-runner |

No se dispone de datos de rendimiento de otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo base en la información proporcionada, por lo que la comparación de rendimiento entre formatos no está disponible más allá de las métricas KL y throughput interno de esta ficha.

## Limitaciones y advertencias

- Es un modelo *base*: no está ajustado para instrucciones ni conversación; para uso interactivo requeriría fine-tuning o un modelo instructivo derivado.
- La cuantización bfp4 introduce una degradación medible (KL 0,04765 frente a 0,00126 en bfp8); en tareas sensibles a precisión conviene evaluar bfp8 o BF16.
- La evaluación de calidad KL solo cubre inglés y coreano (8.184 posiciones); el comportamiento en otros de los 119 idiomas del modelo base no está verificado para esta cuantización.
- Los pesos no son compatibles con llama.cpp, vLLM, Ollama ni TGI en su forma empaquetada; requieren `tensix-runner` o desempaquetado previo a BF16.
- Dependencia de versiones concretas: tt-metal/ttnn 0.83.0 y `tensix-runner` commit `ce67aea` o posterior; cambios de versión pueden afectar la reproducibilidad.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; se deben respetar las obligaciones de atribución y el archivo NOTICE.
- Riesgo de alucinación propio de un modelo de 4B en modo base, sin datos específicos de mitigación documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-base-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado: arxiv:2505.09388
