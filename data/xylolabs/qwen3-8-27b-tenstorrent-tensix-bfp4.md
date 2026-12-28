# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix-BFP4 es un paquete de pesos cuantizados de Qwen/Qwen3.8-27B, publicado por Xylolabs, empaquetados específicamente para su ejecución en NPUs Tenstorrent (Tensix) de las generaciones Wormhole y Blackhole. No es un modelo nuevo: es una distribución derivada del modelo base Qwen3.8-27B, con capas cuantizadas en formatos bloque-flotante propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`) orientados a reducir la huella de memoria y a encajar el modelo en uno o varios chips Blackhole.

El valor práctico de esta variante radica en el despliegue sobre hardware Tenstorrent, no en GPU convencionales. Con la variante BFP4 (19,4 GB empaquetados) el modelo ocupa 21,6 GB con caché de 32K y cabe en un único chip Blackhole de 32 GB; la variante BFP8 (32,8 GB) requiere al menos dos chips. El modelo base es un VLM nativo (image-text-to-text) con modo de razonamiento controlable.

La relevancia actual es limitada y muy de nicho: 32 descargas y 0 likes en el momento de la ficha, licencia Apache 2.0 heredada del base y dependencia de una cadena de herramientas externa (tensix-runner, tensix-kernels, tt-metal/TT-NN) que en la información disponible no ofrece resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con componentes DeltaNet según la model card; modelo base Qwen3.8-27B |
| Parametros totales | 27B nominales según el nombre y el modelo base; recuento sin verificar |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K (caché de 32K = 2,1 GB en el empaquetado); el base soporta 1M en la API alojada, no verificado en este formato |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atención, DeltaNet y MLP; LM head en `bfloat8_b`; resto `bf16`), BFP8 (`bfloat8_b`; resto `bf16`), más unpack a BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | safetensors empaquetado Tenstix (`bfp4-packed/`, `bfp8-packed/`); librería transformers declarada |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo causal denso de tipo transformer con bloques DeltaNet (mencionado en la model card junto a atención y MLP como zonas cuantizadas) y capacidades nativas de visión y vídeo. La model card upstream describe mejoras en codificación, trabajo profesional, investigación y tareas agénticas de largo horizonte frente a Qwen3.5 y Qwen3.6, así como control flexible del razonamiento (modo think activado por defecto, desactivable por petición, ajuste vía `reasoning_effort` y retención de contexto de razonamiento con `preserve_thinking`).

El entrenamiento de este repositorio no se documenta: es una cuantización GPTQ aplicada por Xylolabs sobre los pesos del base, con el toolkit `tensix-bfp-gptq`. La cuantización afecta a atención, DeltaNet y MLP (en BFP4 o BFP8 según variante); el LM head se mantiene en `bfloat8_b` y el resto en `bf16`. La model card reporta una divergencia KL media de 0,02894 para BFP4 y 0,00074 para BFP8 frente al modelo de referencia, lo que cuantifica el coste de compresión. No se indica el número de tokens, la composición de datos ni las etapas de RLHF/DPO del base en la información disponible.

## Capacidades

- Generación de texto en modo conversacional causal.
- Razonamiento controlable: modo think por defecto, desactivación por petición y ajuste de profundidad con `reasoning_effort`.
- Retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Comprensión nativa de imagen y vídeo (pipeline image-text-to-text), con soporte declarado para diagramas STEM, documentos y vívideos de larga duración según el base.
- Capacidades de codificación, trabajo profesional y tareas agénticas de largo horizonte heredadas del base.
- Planificación autónoma y manejo de retroalimentación del entorno para ejecución end-to-end (según modelo base).
- Tool calling / function calling: no se detalla en la información disponible; el base menciona herramientas integradas en la versión alojada.
- Multilingüismo: no disponible.
- Ejecución en NPU Tenstorrent Blackhole y Wormhole mediante `tensix-runner`; soporte de imagen (`--image`) a partir de `v0.2.0`.
- Desempaquetado a BF16 para uso en el ecosistema transformers.

## Casos de uso

- Inferencia soberana en hardware Tenstorrent: despliegue de un VLM de 27B en un único chip Blackhole (BFP4, 21,6 GB con caché de 32K) para entornos con NPUs propietarias y sin acceso a GPU NVIDIA. Es el caso para el que está diseñado el repositorio.
- Documentos y diagramas STEM: el pipeline image-text-to-text permite extraer información de figuras y planos técnicos, tarea declarada del base, con el coste de cuantización medido (KL ~0,03 en BFP4).
- Análisis de vídeo de larga duración: el modelo base soporta vídeo de hasta horas según su model card; útil en revisión de grabaciones o inspección visual, aunque limitado a 32K de contexto en este empaquetado frente al 1M de la API alojada.
- Evaluación de cuantización bloque-flotante: el par BFP4/BFP8 con KL publicado sirve como caso de estudio reproducible de compresión agresiva (BFP4) con recuperación de BF16 mediante `tensix-bfp.packed unpack`.
- Inferencia de baja potencia: la model card reporta 3,55 J/token en un chip Blackhole (77,8 W; 21,26 tok/s tg128), útil en escenarios donde la eficiencia energética prima sobre el throughput.
- Servicio batch-1 interactivo: 1.007 tok/s de prefill y 21 tok/s de decodificación en 1 chip (3.000 en 4 chips) permiten prototipos conversacionales multiusuario limitados, no producción a gran escala.
- Integración en pipelines agenticos con razonamiento ajustable: `reasoning_effort` y `preserve_thinking` permiten recortar el gasto de tokens en tareas repetitivas del agente, aunque el tool calling no está detallado en esta distribución.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval, GSM8K ni benchmarks estándar de capacidades. Publica rendimiento de inferencia en NPU y divergencia KL de cuantización:

| Metrica | Valor |
|---|---|
| BFP4: Tamaño empaquetado | 19,414 GB |
| BFP8: Tamaño empaquetado | 32,770 GB |
| BFP4: KL media vs referencia | 0,02894 |
| BFP8: KL media vs referencia | 0,00074 |
| BFP4: Memoria con caché 32K | 21,6 GB |
| BFP8: Memoria con caché 32K | 34,9 GB |
| BFP4 1 chip: pp512 / tg128 / d4096 / steady | 1.007,73 / 21,26 / 18,08 / 21,93 tok/s |
| BFP4 2 chips: pp512 / tg128 / d4096 / steady | 1.600,89 / 31,92 / 31,42 / 33,60 tok/s |
| BFP4 4 chips: pp512 / tg128 / d4096 / steady | 2.231,02 / 51,56 / 48,89 / 48,45 tok/s |
| BFP8 4 chips: pp512 / tg128 / d4096 / steady | 2.054,60 / 38,72 / 38,07 / 38,53 tok/s |
| Consumo y eficiencia (BFP4, 1 chip / 4 chips) | 77,8 W → 3,550 J/tok / 231,6 W → 4,781 J/tok |

Las pruebas se hicieron en Blackhole p300c con el límite de placa a 180 W, batch 1 y decodificación trazada sin MTP. En 1 y 2 chips la decodificación greedy de 32 tokens coincide con transformers (32/32, PCC por capa ≥ 0,999978).

## Requisitos de hardware

- GPU convencionales: no es el objetivo; el repositorio está empaquetado para NPUs Tenstorrent y no se ofrecen datos de ejecución en CUDA. La necesidad de GPU no está documentada.
- NVIDIA de referencia para el modelo base (BF16, ~54 GB de pesos a 27B): no disponible en la información proporcionada; no se infiere VRAM a partir del recuento sin verificar.
- Blackhole (32 GB/chip): BFP4 cabe en 1 chip (21,6 GB con caché 32K); BFP8 requiere al menos 2 chips (34,9 GB) y la model card reporta medidas en 4.
- Wormhole: soportado según la model card, sin datos de memoria ni throughput.
- Despliegue en NPU: `tensix-runner` (v0.2.0 o posterior para imagen), `tensix-kernels` (rama v0.3.0), tt-metal / TT-NN 0.83.0, toolkit `tensix-bfp-gptq` para empaquetar y desempaquetar a BF16.
- Despliegue en otros backends: el base es compatible con transformers, vLLM, SGLang y TokenSpeed, según la model card upstream; no verificado para este empaquetado.
- Latencia y throughput: tg128 de 21,26 a 51,56 tok/s en BFP4 según 1, 2 o 4 chips; hasta 2.231 tok/s de prefill en 4 chips; consumo de 77,8 a 231,6 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento cuantizacion / inferencia |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B denso | 1M en API alojada; configurábles | Apache 2.0 | GPU (transformers, vLLM, SGLang) | Referencia; KL 0 por definición |
| Qwen3.8-27B Tenstix BFP8 | 27B | 32K en el empaquetado | Apache 2.0 | Blackhole (≥2 chips) | KL 0,00074; 38,72 tok/s tg128 en 4 chips |
| Qwen3.8-27B Tenstix BFP4 | 27B | 32K en el empaquetado | Apache 2.0 | Blackhole (1 chip) | KL 0,02894; 21,26 tok/s en 1 chip |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos de 27B o con VLM de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (27B) proviene del nombre del modelo base y no está verificado; la propia ficha advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- La cuantización BFP4 introdujo KL media de 0,02894, dos órdenes de magnitud superior a BFP8 (0,00074); en tareas sensibles al detalle (código, matemáticas, extracción visual de texto) la degradación puede ser perceptible y no hay benchmarks de tareas que lo midan.
- Contexto efectivo de 32K en el empaquetado frente al 1M anunciado para la API alojada de Qwen: no adecuado para tareas de horizonte muy largo que motivan el uso del modelo base.
- Tool calling, agentes y uso comercial no están documentados en esta distribución más allá de lo heredado del base; Apache 2.0 permite uso comercial sin restricciones adicionales explícitas, pero las modificaciones se anotan en `NOTICE`.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe.
- Dependencia fuerte de una cadena de herramientas comunitaria (tensix-runner, tensix-kernels, tt-metal 0.83.0) con versiones fijas y recientes; el modelo solo funciona en NPUs Tenstorrent con esa infraestructura.
- Proyecto comunitario independiente, no afiliado ni avalado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación del modelo base: no se documenta evaluación de fidelidad en la información disponible.
- Adopción mínima (32 descargas, 0 likes): sin comunidad de soporte ni validación independiente de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- README upstream del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels (rama v0.3.0): https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
