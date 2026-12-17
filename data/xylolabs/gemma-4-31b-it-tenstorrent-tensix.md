# Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` es una cuantización específica de `google/gemma-4-31B-it` preparada por Xylolabs (proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.) para ejecutarse sobre aceleradores Tenstorrent Tensix. El modelo base es un modelo multimodal de 31.000 millones de parámetros con pipeline `image-text-to-text`; esta variante redistribuye sus pesos en tiles Tensix con formatos de bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) para reducir el peso del repositorio a 27,5 GB empaquetados.

La cuantización aplica `bfloat4_b` a las capas MLP y `bfloat8_b` a las capas de atención, manteniendo en BF16 el LM head, los embeddings, las normalizaciones y el codificador de visión. Según el autor, la degradación media medible es de KL 0,05998 frente a BF16 y un top-1 del 92,25 % sobre 8.048 posiciones de plantilla de chat en inglés y coreano. El interés actual reside en que permite desplegar un modelo multimodal de 31B en hardware Blackhole (TT-QuietBox 2) con un consumo medido de 81,4 W en configuración de un chip, algo inusual para ese tamaño de modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-31B-it`; cuantización en tiles Tensix) |
| Parámetros totales | 31B (según el identificador del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat4_b` (MLP), `bfloat8_b` (atención), BF16 (LM head, embeddings, norms, visión); block floating point |
| Idiomas soportados | no disponible oficialmente; la evaluación de cuantización cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en tiles Tensix empaquetados (`bfp4-mlp-packed/`), 27,537 GB empaquetados |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base más allá de su naturaleza multimodal (`image-text-to-text`) y su tamaño de 31B. Esta ficha no documenta detalles de entrenamiento, composición del dataset ni si hubo RLHF o DPO, porque la model card no los incluye.

La innovación técnica de esta variante es el esquema de cuantización: los pesos se almacenan como tiles Tensix en formato de bloque de punto flotante, con precisión distinta por tipo de capa (4 bits para MLP, 8 bits para atención). El proceso se realiza con la herramienta `tensix-bfp-gptq`, que también permite desempaquetar los tiles a BF16 (`python -m tensix_bfp.packed unpack`). La inferencia se ejecuta con `tensix-runner`, que soporta decodificación trazada (traced decode) y, según la model card, coincide en greedy decode con Transformers en 32 de 32 filas evaluadas. Las capas 0, 30 y 59 alcanzan un PCC de al menos 0,999982.

## Capacidades

- Generación de texto y conversación con plantilla de chat (el modelo base es `-it`, instruction-tuned).
- Procesamiento multimodal de imagen y texto: el pipeline es `image-text-to-text` y la model card indica que la ejecución con imagen (`--image`) funciona en Blackhole con `tensix-runner` `75a66da` o posterior.
- Razonamiento y código: capacidades heredadas del modelo base, aunque no se documentan evaluaciones específicas en esta model card.
- Multilingüismo: la evaluación de cuantización cubre inglés y coreano; el resto de idiomas no está documentado.
- Ejecución en hardware Tenstorrent Tensix (Blackhole) con soporte de tensor paralelo TP2 y TP4.
- No se documenta soporte explícito de tool calling, function calling, modo thinking ni agentes multi-paso en esta variante.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo de 31B con entrada de imagen y texto en un TT-QuietBox 2 (Blackhole `p300c`), aprovechando el consumo medido de 81,4 W por chip en decodificación sostenida.
- Evaluación de cuantización block floating point: usar el repositorio como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 (KL 0,05998, top-1 92,25 %) en pipelines propios.
- Servicio de chat en inglés y coreano: el modelo está validado en esas dos lenguas con plantilla de chat, lo que lo hace adecuado para asistentes conversacionales en esos idiomas sobre aceleradores Tensix.
- Despliegue con paralelismo de tensor: escalar de 1 a 2 o 4 chips Blackhole para pasar de 18,12 a 37,54 tok/s en `tg128 d=0`, útil cuando la latencia por token es el cuello de botella.
- Prototipado de pipelines `tt-metal`/`ttnn`: integrar los tiles empaquetados en flujos de trabajo con `ttnn 0.83.0` y `tensix-runner` para validar kernels y precisión numérica.
- Investigación en eficiencia energética: comparar J/token entre configuraciones (4,541 J/tok con 1 chip frente a 6,209 J/tok con 4 chips) para estudios de coste energético en inferencia de modelos grandes.
- Desempaquetado a BF16 para reutilización: convertir los tiles a BF16 con `tensix_bfp.packed unpack` y reutilizar los pesos en otros entornos de inferencia.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización y de rendimiento en Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`).

| Métrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,05998 |
| Top-1 (%) | 92,25 |
| Posiciones evaluadas | 8.048 (inglés y coreano, plantilla de chat) |
| Greedy decode vs. Transformers | 32/32 coincidencias |
| PCC capas 0, 30, 59 | ≥ 0,999982 |

Rendimiento en Blackhole `p300c` con `bfp4-mlp-packed/`:

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 872,92 | 18,12 | 16,80 | 17,92 | 81,4 | 4,541 |
| 2 | 1.321,06 | 30,01 | 28,28 | 31,10 | 157,9 | 5,078 |
| 4 | 946,33 | 37,54 | 35,36 | 44,46 | 276,1 | 6,209 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (`p300c`), con configuraciones validadas de 1, 2 y 4 chips (TP2 y TP4).
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre memoria Tensix. El repositorio empaquetado ocupa 27,537 GB.
- No está diseñado para GPU consumer (RTX 4090, etc.) ni se documenta despliegue en CUDA.
- Opciones de despliegue: `tensix-runner` (`ce67aea` o posterior) para ejecución directa; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Software requerido: `ttnn 0.83.0`, `tt-metal`, `tt-forge` (según las etiquetas del repositorio).
- Throughput y latencia: ver tabla de benchmarks (17,92 tok/s sostenidos con 1 chip; 44,46 tok/s con 4 chips).
- Soporte de imagen: requiere `tensix-runner` `75a66da` o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix` | 31B | no disponible | Apache 2.0 | Tenstorrent Blackhole | Hugging Face, 0 descargas |
| `google/gemma-4-31B-it` | 31B | no disponible | Apache 2.0 | GPU/TPU genéricas | Hugging Face (modelo base) |
| Otras cuantizaciones de Gemma 4 31B (GGUF, AWQ, etc.) | 31B | no disponible | Apache 2.0 | GPU consumer y servidores | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a la naturaleza de la cuantización; no hay datos de benchmarks estándar para comparar rendimiento entre alternativas.

## Limitaciones y advertencias

- La cuantización introduce degradación numérica: KL medio de 0,05998 y top-1 del 92,25 % frente a BF16, lo que implica aproximadamente un 7,75 % de discrepancias en la métrica top-1 evaluada.
- El modelo está atado a hardware Tenstorrent Tensix; no es ejecutable en GPU o CPU sin desempaquetar los tiles a BF16.
- La evaluación de calidad de la cuantización solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente y sin validación comunitaria amplia.
- Es un proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el `NOTICE` por los cambios introducidos en la cuantización.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto del modelo base en esta model card.
- El soporte de imagen requiere una versión concreta de `tensix-runner` (`75a66da` o posterior); versiones anteriores no lo cubren.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Herramienta de ejecución `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face
