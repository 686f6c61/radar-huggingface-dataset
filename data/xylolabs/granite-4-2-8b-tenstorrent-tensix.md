# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` es una versión cuantizada del modelo `ibm-granite/granite-4.2-8b` de IBM, adaptada específicamente para su ejecución en las NPU Tensix de Tenstorrent (arquitectura Blackhole, chips `p300c`). El autor, Xylolabs, publica los pesos en dos carpetas con formatos de bloque de punto flotante propietarios del hardware (`bfloat4_b` y `bfloat8_b`), acompañados de un runner propio (`tensix-runner`) y de un pipeline de cuantización GPTQ (`tensix-bfp-gptq`).

El modelo resuelve el problema de desplegar un LLM de 8 mil millones de parámetros sobre aceleradores Tenstorrent sin pasar por GPUs convencionales, algo relevante para quienes trabajan con alternativas de hardware abiertas y buscan eficiencia energética. La cuantización se limita a las capas de atención y MLP, manteniendo el resto en BF16, con una degradación medida en KL de 0,00487 para `bfp8-packed` y 0,13995 para `bfp4-packed` sobre 16.216 posiciones de texto en inglés y coreano.

La licencia Apache 2.0 heredada del modelo base permite uso comercial. El proyecto es una iniciativa comunitaria independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-8b`); pesos en formatos de bloque de punto flotante propietarios de Tensix (`bfloat4_b`, `bfloat8_b`) |
| Parametros totales | 8B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP) con el resto en BF16; `bfloat8_b` (atención y MLP) con el resto en BF16; formatos empaquetados (`bfp4-packed`, `bfp8-packed`) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; unpack a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-4.2-8b` de IBM, un transformer de 8B parámetros. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la ficha del modelo original de IBM, no a esta versión cuantizada.

La innovación técnica de esta publicación es la cuantización en formatos de bloque de punto flotante (`bfloat4_b` y `bfloat8_b`) específicos para los Tensix NPU de Tenstorrent, aplicada únicamente a las capas de atención y MLP mientras el resto permanece en BF16. La cuantización se realiza mediante el pipeline GPTQ del autor (`tensix-bfp-gptq`) y los pesos se empaquetan para reducir el tamaño del repositorio (6,135 GB en `bfp4-packed` y 10,119 GB en `bfp8-packed`). La ejecución requiere `tensix-runner` (versión `2b70968` o posterior) y `ttnn 0.83.0`.

## Capacidades

- Generación de texto en 12 idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Razonamiento y generación de código y matemáticas (capacidades heredadas del modelo base `granite-4.2-8b`; la model card no las detalla específicamente).
- Ejecución en NPU Tenstorrent Tensix con soporte para tensor paralelo (TP4 en el benchmark de 4 chips, usando `FABRIC_1D_RING`).
- Modo de decodificación trazada (`traced decode`) con MTP desactivado en las mediciones publicadas.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un LLM de 8B en chips Blackhole `p300c` (TT-QuietBox 2) usando `tensix-runner`, con opción de 1, 2 o 4 chips según el formato y el throughput deseado.
- Servicio de generación de texto con bajo consumo energético: el formato `bfp4-packed` en 1 chip consume 67,1 W con 30,27 tok/s sostenidos (2,220 J/tok), adecuado para entornos con restricciones de potencia.
- Despliegue multilingüe en 12 idiomas: útil para aplicaciones de generación de texto en inglés, español, alemán, francés, japonés, coreano, árabe, checo, italiano, neerlandés, portugués y chino.
- Prototipado en hardware no-GPU: evaluación de alternativas a CUDA para equipos que investigan aceleradores abiertos o que quieren evitar dependencias de NVIDIA.
- Cuantización y benchmarking de formatos de bloque: uso de los pesos `bfp4-packed` y `bfp8-packed` como referencia para medir el trade-off entre tamaño (6,1 GB frente a 10,1 GB) y fidelidad (KL 0,13995 frente a 0,00487).
- Investigación en eficiencia energética de LLM: las métricas publicadas (J/tok, potencia sostenida, throughput con distintos números de chips) permiten comparar configuraciones de despliegue.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.176,00 | 31,80 | 29,20 | 30,27 | 67,1 | 2,220 |
| `bfp8-packed/` | 1 | 4.348,24 | 28,00 | 26,38 | 27,92 | 69,7 | 2,497 |
| `bfp8-packed/` | 2 | 5.411,88 | 30,92 | 28,82 | 30,63 | 101,4 | 3,309 |
| `bfp8-packed/` | 4 | 5.357,07 | 34,31 | 31,75 | 34,09 | 180,9 | 5,307 |

Fidelidad de la cuantización (KL sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, texto plano y en plantilla de chat):

| Carpeta | Tamaño empaquetado (GB) | Mean KL |
|---|---:|---:|
| `bfp4-packed/` | 6,135 | 0,13995 |
| `bfp8-packed/` | 10,119 | 0,00487 |

Notas de las mediciones: `bfp8-packed` a 180 W TDP con paridad greedy `30+2/32` y `min layer PCC 0,999865`; `bfp4-packed` en 1 chip a 125 W TDP con `32/32`. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, específicamente chips Blackhole `p300c` (TT-QuietBox 2).
- Tamaño en disco: 6,135 GB (`bfp4-packed`) o 10,119 GB (`bfp8-packed`); el repositorio completo ocupa 14,6 GB.
- Configuraciones validadas: 1 chip para ambos formatos; 2 y 4 chips para `bfp8-packed` con tensor paralelo (`FABRIC_1D_RING` en TP4).
- No está pensado para GPU consumer (RTX 4090) ni para ejecución en CUDA; no se ofrecen opciones de despliegue en vLLM, llama.cpp, Ollama o TGI.
- Despliegue mediante `tensix-runner` (versión `2b70968` o posterior) y `ttnn 0.83.0`; unpack a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput sostenido: 27,92 a 34,09 tok/s según formato y número de chips; potencia entre 67,1 W y 180,9 W; energía entre 2,220 y 5,307 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` | 8B | No disponible | Apache 2.0 | Tenstorrent Tensix (Blackhole `p300c`) | Hugging Face, 63 descargas |
| `ibm-granite/granite-4.2-8b` (modelo base) | 8B | No disponible | Apache 2.0 | GPU convencional (CUDA) | Hugging Face (IBM) |
| Otras cuantizaciones de `granite-4.2-8b` (GPTQ, AWQ, GGUF) | 8B | No disponible | Apache 2.0 | GPU consumer y servidores | No disponible en la información proporcionada |

La diferencia clave frente al modelo base y a cuantizaciones estándar es el formato de pesos (`bfloat4_b`/`bfloat8_b` empaquetados) y el runtime específico (`tensix-runner`), que lo hacen inutilizable fuera de hardware Tenstorrent. No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Tensix: los pesos no son ejecutables en GPU ni CPU sin un paso de unpack a BF16, y el runner requerido es específico del fabricante.
- La cuantización `bfp4-packed` degrada notablemente la fidelidad (KL 0,13995 frente a 0,00487 de `bfp8-packed`); para tareas sensibles a la precisión conviene usar `bfp8-packed`.
- La model card no documenta sesgos, tasas de alucinación ni limitaciones de contexto o idioma; esa información debe consultarse en la ficha del modelo base `ibm-granite/granite-4.2-8b`.
- Licencia Apache 2.0 heredada del modelo base, con cambios listados en `NOTICE`; el uso comercial está permitido siempre que se respeten las obligaciones de atribución de Apache 2.0.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Las mediciones publicadas corresponden a un entorno muy concreto (batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`); el rendimiento en producción con batching o configuraciones distintas puede variar.
- El repositorio tiene solo 63 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
