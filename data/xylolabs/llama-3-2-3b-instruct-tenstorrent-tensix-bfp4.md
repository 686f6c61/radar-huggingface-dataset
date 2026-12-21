# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una versión cuantizada en block floating point (BFP) del modelo meta-llama/Llama-3.2-3B-Instruct, empaquetada específicamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole) mediante el stack tt-metal/ttnn. El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y se distribuye en dos variantes empaquetadas: `bfp4-packed` (atención y MLP en `bfloat4_b`, resto en BF16) y `bfp8-packed` (atención y MLP en `bfloat8_b`, resto en BF16).

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: permite ejecutar un Llama 3.2 de 3B parámetros sobre hardware Tenstorrent con pesos de 4 y 8 bits en formato block floating point, reduciendo el tamaño empaquetado a 2,383 GB (bfp4) y 3,792 GB (bfp8) frente a los ~6,4 GB en BF16 del modelo original. La cuantización se genera con la herramienta tensix-bfp-gptq y se ejecuta con tensix-runner.

El modelo hereda las capacidades del Llama 3.2 3B Instruct original (generación de texto, instrucciones, tool calling básico, contexto de 128k tokens en el modelo base) y añade como valor diferencial el rendimiento medido en Blackhole p300c: hasta 11.668 tok/s de prefill (pp512) y 221 tok/s de decodificación en régimen estable con 2 chips en bfp4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos en block floating point Tensix (`bfloat4_b` / `bfloat8_b`) en atención y MLP, resto BF16 |
| Parametros totales | 3B (heredados de meta-llama/Llama-3.2-3B-Instruct; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B soporta 128k tokens) |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (bfp4-packed) y `bfloat8_b` (bfp8-packed); capas no cuantizadas en BF16 |
| Idiomas soportados | Inglés (en) y coreano (ko) según los tags del repo |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; requieren desempaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del Llama-3.2-3B-Instruct de Meta, no un entrenamiento desde cero. La arquitectura subyacente es la de Llama 3.2 3B: transformer decoder-only con atención por grupos (GQA), RoPE y SwiGLU en el MLP. Sobre esa base, Xylolabs aplica cuantización en block floating point con la herramienta tensix-bfp-gptq, convirtiendo las matrices de atención y MLP a formatos `bfloat4_b` o `bfloat8_b` propios del acelerador Tensix, mientras que el resto de tensores permanecen en BF16.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base de Meta y no se reproducen en la model card de esta cuantización. La innovación técnica destacable es el propio formato BFP empaquetado para Tensix: los pesos se almacenan comprimidos y se desempaquetan en tiempo de carga, con una pérdida de calidad medida como KL medio de 0,0442 para bfp4 y 0,0008 para bfp8 frente al modelo BF16 de referencia. La model card reporta además que las capas 0, 14 y 27 alcanzan un PCC >= 0,999962 y que la decodificación greedy coincide con Transformers en 31/32 casos más un empate (bfp4, 1 y 2 chips) y en 32/32 casos (bfp4 con 4 chips y bfp8 en 1, 2 y 4 chips).

## Capacidades

- Generación de texto e instrucciones en inglés y coreano, heredadas del Llama 3.2 3B Instruct.
- Razonamiento y respuesta a preguntas de propósito general, con calidad degradada de forma controlada por la cuantización (KL 0,0442 en bfp4, 0,0008 en bfp8).
- Soporte de tool calling y function calling básico, según las capacidades del modelo base.
- Capacidades multilingües limitadas a los idiomas declarados (en, ko); no se declara soporte para español ni otros idiomas.
- Ejecución optimizada en hardware Tenstorrent Blackhole mediante tensix-runner, con decodificación trazada (traced decode) y soporte de multi-chip (1, 2 y 4 chips).
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode) en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: el modelo está pensado para ejecutarse en Blackhole p300c (180 W TDP) con 77,5 W medidos en bfp4 a 1 chip, lo que lo hace adecuado para despliegues en edge o en servidores con eficiencia energética como requisito (0,493 J/tok en bfp4 1 chip).
- Prototipado y evaluación de hardware Tensix: permite a desarrolladores validar pipelines tt-metal/ttnn con un modelo conocido y comparar fidelidad numérica (PCC, KL) frente a Transformers antes de portar modelos propios.
- Asistentes conversacionales en inglés o coreano con presupuesto de memoria reducido: la variante bfp4 ocupa 2,383 GB empaquetados, lo que facilita el despliegue en dispositivos con memoria limitada.
- Generación de código y texto técnico en entornos con restricciones de VRAM, aprovechando las capacidades del Llama 3.2 3B Instruct con una pérdida de calidad acotada (KL 0,0442).
- Escalado multi-chip para throughput: con 4 chips en bfp4 se alcanzan 11.668 tok/s de prefill y 202,56 tok/s en régimen estable, útil para servir cargas por lotes en un TT-QuietBox 2.
- Investigación en cuantización block floating point: el repo sirve como referencia reproducible para estudiar el impacto de bfp4 frente a bfp8 en un transformer de 3B, con métricas de KL y coincidencia greedy documentadas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Estable (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| bfp4-packed | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| bfp4-packed | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| bfp8-packed | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |
| bfp8-packed | 2 | 8.398,73 | 159,79 | 136,20 | 169,50 | 135,0 | 0,797 |
| bfp8-packed | 4 | 10.168,01 | 165,14 | 142,95 | 179,82 | 221,5 | 1,232 |

Métricas de fidelidad de la cuantización:

| Carpeta | Tamaño empaquetado (GB) | KL medio |
|---|---:|---:|
| bfp4-packed | 2,383 | 0,0442 |
| bfp8-packed | 3,792 | 0,0008 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (probado en p300c, 180 W TDP) con 1, 2 o 4 chips; también se mencionan Wormhole y Tensix en los tags, aunque no hay mediciones para Wormhole.
- VRAM/memoria: no aplica VRAM de GPU; el modelo se ejecuta sobre memoria del chip Tenstorrent. Tamaño empaquetado: 2,383 GB (bfp4) y 3,792 GB (bfp8); el desempaquetado a BF16 requiere aproximadamente el tamaño del modelo base (~6,4 GB).
- GPU consumer: no es compatible con GPU NVIDIA/AMD de forma nativa; el formato `bfloat4_b`/`bfloat8_b` es específico de Tensix y requiere desempaquetar a BF16 para otros backends.
- Despliegue: tensix-runner (>= ce67aea) sobre tt-metal/ttnn 0.83.0; descarga con `hf download` y ejecución con `tensix-runner run`.
- Latencia y throughput: ver tabla de benchmarks; en bfp4 con 2 chips se alcanza el mejor equilibrio (221,31 tok/s estables, 0,581 J/tok).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 (este) | 3B | No disponible (base: 128k) | BFP4/BFP8 Tensix, Blackhole | Llama 3.2 Community | Hugging Face, 54 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | BF16, GPU/CPU | Llama 3.2 Community | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct cuantizado GGUF (Q4_K_M, Q8_0) | 3B | 128k | GGUF, llama.cpp | Llama 3.2 Community | Hugging Face / Ollama |
| Llama-3.2-3B-Instruct AWQ/GPTQ (4-bit) | 3B | 128k | safetensors, vLLM/TGI | Llama 3.2 Community | Hugging Face |

La diferencia clave frente a las alternativas es el backend: este modelo solo es útil en hardware Tenstorrent, mientras que GGUF, AWQ y GPTQ cubren GPU y CPU convencionales. En calidad, el bfp8 (KL 0,0008) es prácticamente indistinguible del BF16, y el bfp4 (KL 0,0442) es comparable a cuantizaciones de 4 bits estándar.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent: los pesos en `bfloat4_b`/`bfloat8_b` no son cargables directamente por transformers, vLLM, llama.cpp ni Ollama; requieren tensix-runner y, para otros backends, desempaquetado previo a BF16.
- La cuantización bfp4 introduce una pérdida de calidad medible (KL 0,0442) y un empate en la decodificación greedy frente a Transformers en 1 de 32 casos; para tareas sensibles a la fidelidad exacta se recomienda bfp8.
- Idiomas limitados a inglés y coreano según los tags; no se declara soporte de español, lo que restringe su uso en producción en castellano.
- Riesgo de alucinación heredado del Llama 3.2 3B Instruct base, agravado potencialmente por la cuantización a 4 bits.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: hay restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar `LICENSE` y `USE_POLICY.md` antes de desplegar.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; el soporte y la continuidad dependen de Xylolabs.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o memoria.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización; solo hay métricas de fidelidad (KL, PCC) y rendimiento en Blackhole.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
