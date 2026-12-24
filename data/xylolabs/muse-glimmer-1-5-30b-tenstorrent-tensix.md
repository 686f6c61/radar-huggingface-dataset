# Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix

## Resumen
Muse-Glimmer-1.5-30B-Tenstorrent-Tensix es una exportación cuantizada y empaquetada en "tiles" del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, preparada por Xylolabs para ejecutarse en NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante su stack tt-metal/ttnn. El modelo conserva el pipeline image-text-to-text de su base (visión + texto) y aplica cuantización de bloque en coma flotante (block-floating-point, bfloat4_b y bfloat8_b) a las capas de atención y MLP, mientras mantiene en BF16 el encoder de visión, embeddings, normalizaciones y cabeza de LM. Se distribuye en tres carpetas (`bfp4-packed`, `bfp4-mlp-packed` y `bfp8-packed`) con compromisos distintos de tamaño, fidelidad respecto a BF16 y rendimiento. La relevancia práctica es doble: ofrece una vía de despliegue en hardware alternativo que no sea GPU y publica métricas verificables de degradación (KL y top-1) y de throughput en TT-QuietBox 2. El repo pesa 66,5 GB y su licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalle de arquitectura interna no disponible |
| Parametros totales | 30B (según nombre del modelo; desglose por componente no disponible) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block-floating-point `bfloat4_b` y `bfloat8_b` (atención/MLP); BF16 para encoder de visión, embeddings, norms y LM head |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | Safetensors empaquetados en tiles para tt-metal/ttnn; unpack a BF16 safetensors con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
El modelo base es meta-models/Muse-Glimmer-1.5-30B (revisión `4bc2b4050e6e`), un modelo multimodal image-text-to-text de 30.000 millones de parámetros. Esta versión de Xylolabs no reentrena el modelo: cuantiza las matrices de atención y MLP en formato block-floating-point específico de Tensix (`bfloat4_b` y `bfloat8_b`), empaqueta los tensores en tiles compatibles con tt-metal/ttnn y mantiene en BF16 los módulos sensibles delencoder de visión, los embeddings, las normalizaciones y la cabeza de salida. El procedimiento de cuantización se documenta en `tensix-bfp-gptq`, junto con la utilidad de *unpack* a safetensors BF16. No se detallan en la información disponible los datos de entrenamiento del base (tokens, composición del dataset, RLHF/DPO) ni innovaciones de arquitectura como atención lineal o decodificación especulativa; las referencias a "MTP" en las pruebas aparecen solo como opción desactivada durante la medición de decode.

## Capacidades
- Generación de texto e inferencia multimodal image-text-to-text, según el pipeline declarado (`image-text-to-text`).
- Razonamiento y generación de contenido de propósito general heredados del modelo base de 30B (capacidades concretas no detalladas en la info disponible).
- Ejecución en NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante ttnn/tt-metal.
- Paralelismo de tensor: soporte de TP2 y TP4 (Tensor Parallel) en Blackhole, con escalado medido en TT-QuietBox 2.
- Carga en familia `transformers` (library_name: transformers) y compatibilidad con el flujo de unpack a BF16 safetensors para entornos GPU/CPU.
- Decodificación greedy/traced: se reporta coincidencia 32/32 entre eager y traced greedy-32 en todas las configuraciones medidas.
- Capacidades específicas como thinking mode, tool calling, agentes, audio o generación de código no están documentadas en la información disponible.

## Casos de uso
- Despliegue en hardware Tenstorrent: usar `tensix-runner` con `--chips 1/2/4` para servir el modelo en TT-QuietBox 2; es el caso principal, con throughput y consumo medidos (hasta 55 tok/s sostenidos en TP4).
- Inferencia multimodal en borde o planta industrial: el modelo mantiene el pipeline image-text-to-text y consume ~82–282 W por configuración en Blackhole p300c, lo que permite integrarlo en líneas de inspección visual con presupuesto térmico y energético controlado.
- Evaluación de cuantización por pérdida de fidelidad: usar `bfp4-packed`, `bfp4-mlp-packed` y `bfp8-packed` junto con sus KL (0,09073 / 0,07303 / 0,00464) y top-1 (89,82 % / 91,07 % / 98,60 %) para decidir el punto de operación exactitud-coste.
- Servicio de chat de bajo consumo en TT-QuietBox 2: la variante `bfp4-packed` a TP4 ofrece hasta ~55 tok/s sostenidos con 277,3 W; útil para asistentes conversacionales con tráfico moderado y latencia objetivo de 128 tokens de decodificación (~39–41 s en la medida tg128 d0 a TP4, implica ~40 tok/s reales antes del sostenido).
- Recuperación de calidad vía unpack: cuando se necesite la calidad BF16, descomprimir con `tensix_bfp.packed unpack` y servir en infraestructura GPU, usando este repo como distribuidor cuantizado compacto (23,4–36,0 GB vs 66,5 GB del repo completo).
- Investigación en cuantización BFP: reproducir la comparación de atencion/MLP en bfloat4_b vs bfloat8_b para estudiar el impacto por módulo (atención vs MLP) con las métricas por split en `BENCHMARKS.md`.
- Prototipado de pipelines multimodal en entornos sin GPU: usar el repo como fuente reproducida (`tensix-runner` + kernel fijado al 2026-12-17) para validar prompts e imágenes antes de invertir en GPU.

## Benchmarks y rendimiento

Fidelidad respecto a BF16 (15.112 posiciones, WikiText-2 test y Wikipedia coreana, plantillas plain y chat):

| Carpeta | Formato | Tamano (GB packed) | Mean KL a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 23,409 | 0,09073 | 89,82 |
| `bfp4-mlp-packed/` | MLP `bfloat4_b`, atención `bfloat8_b`; resto BF16 | 25,624 | 0,07303 | 91,07 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 35,991 | 0,00464 | 98,60 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), lote 1, decodificación de texto traced (MTP off), p300c a 180 W por board:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.227,93 | 24,84 | 23,98 | 25,15 | 82,3 | 3,273 |
| `bfp4-packed/` | 2 (TP2) | 1.790,81 | 40,79 | 40,03 | 42,67 | 164,5 | 3,855 |
| `bfp4-packed/` | 4 (TP4) | 2.164,01 | 50,99 | 49,87 | 55,04 | 277,3 | 5,038 |
| `bfp4-mlp-packed/` | 4 (TP4) | 2.061,44 | 48,34 | 47,30 | 52,00 | 271,8 | 5,226 |
| `bfp8-packed/` | 4 (TP4) | 1.678,72 | 39,20 | 38,61 | 41,46 | 282,4 | 6,812 |

Software de referencia: `tensix-runner` del 2026-12-19 y `tensix-kernels` del 2026-12-17 sobre TT-NN 0.83.0 (`FABRIC_1D` en 2 chips, `FABRIC_1D_RING` en 4). PCC por capa ≥ 0,999985 en `bfp4-packed/`. No hay benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- NPU requerida: Tenstorrent Tensix (Blackhole y Wormhole) con TT-NN 0.83.0 y `tensix-runner`; no es ejecutable en GPU/CPU sin antes hacer unpack.
- Huella de pesos mixta: 23,409 GB (`bfp4-packed`), 25,624 GB (`bfp4-mlp-packed`) y 35,991 GB (`bfp8-packed`) empaquetados; el repo completo ocupa 66,5 GB. A esto se añade el sobrecoste de los tensores en BF16 (encoder de visión, embeddings, norms, LM head), no cuantificado en la documentación.
- Configuraciones medidas en TT-QuietBox 2 (Blackhole p300c, límite 180 W por board): 1 chip, 2 chips (TP2) y 4 chips (TP4). TP4 es la configuración de mayor rendimiento (55,04 tok/s sostenidos).
- Consumo y energía: de 82,3 W y 3,273 J/tok (1 chip) a 282,4 W y 6,812 J/tok (`bfp8-packed`, 4 chips). El coste energético por token crece con el número de chips y se reduce con la cuantización más agresiva.
- Latencia de prefilling: pp512 de 1.227,93 tok/s (1 chip) a 2.164,01 tok/s (TP4, `bfp4-packed`). Decodificación a contexto 4.096: 23,98 tok/s (1 chip) frente a 49,87 tok/s (TP4).
- Frameworks de despliegue: `tensix-runner` (CLI/runner de referencia) y las librerías `tt-metal`/`ttnn`; también está el flujo de `transformers`/safetensors tras el unpack con `tensix-bfp-gptq`.
- GPU de consumo: no disponible en esta distribución; para uso en RTX 4090, A100, H100, vLLM o llama.cpp habría que partir del modelo base BF16, no de estos pesos empaquetados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix (esta variante) | 30B | no disponible | 55,04 tok/s sostenidos en TT-QuietBox 2 TP4 (`bfp4-packed`) | Apache 2.0 | HF + `tensix-runner`, solo NPUs Tensix sin unpack |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B | no disponible | no disponible | Apache 2.0 | HF; ejecutable en GPU/CPU con frameworks estándar |
| Otras cuantizaciones comunitarias del mismo base (p. ej. GGUF/AWQ) | 30B | no disponible | no disponible en la información | depende del autor | no disponible |

## Limitaciones y advertencias
- El repo está diseñado para NPUs Tenstorrent; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin el paso de unpack a BF16 safetensors.
- `bfp4-packed` pierde 10,18 puntos de top-1 respecto a `bfp8-packed` (89,82 % frente a 98,60 %) y multiplica por ~19,5 la KL media (0,09073 vs 0,00464); las métricas cubren solo WikiText-2 test y Wikipedia coreana, sin evaluación de tareas multilingües ni de visión.
- `bfp8-packed` no garantiza mejor eficiencia que `bfp4-packed`: consume más (282,4 W frente a 277,3 W en TP4) y aporta menos throughput (41,46 vs 55,04 tok/s sostenidos).
- El coste energético por token escala con TP (3,273 → 3,855 → 5,038 J/tok de 1 a 4 chips): el escalado en consumo se parece a lineal mientras el throughput satisface menos.
- Las mediciones dependen de versiones concretas de software (`tensix-runner` del 2026-12-19, `tensix-kernels` del 2026-12-17, TT-NN 0.83.0) y de la topología `FABRIC_1D`/`FABRIC_1D_RING`; cualquier cambio de versión puede alterar los resultados.
- Sin métricas de visión ni de evaluaciones estándar (MMLU, HumanEval, GSM8K): no se puede validar el comportamiento multimodal ni de código con los datos publicados.
- Idiomas soportados no declarados; solo hay resultados sobre inglés y coreano.
- El repo declara ser proyecto comunitario independiente, sin respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen al fabricante.
- Licencia Apache 2.0 con `USAGE_POLICY.md` adicional: conviene revisar ese documento antes de un despliegue comercial.
- Riesgo de alucinación habitual en modelos causales; no hay datos específicos de evaluación de factibilidad o sesgos en la información disponible.
- El repo tiene 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción ni validación independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización y unpack: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
