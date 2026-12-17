# Xylolabs/DaisyRose-27B-Tenstorrent-Tensix

## Resumen

DaisyRose-27B-Tenstorrent-Tensix es una cuantización de los pesos de RadixArk/DaisyRose-27B empaquetada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La publica Xylolabs y su propósito no es ofrecer un modelo nuevo, sino distribuir el modelo base de 27.000 millones de parámetros en un formato de tiles Tensix preempaquetados que pueda ejecutarse directamente sobre NPUs de Tenstorrent mediante el stack tt-metal/ttnn.

La cuantización emplea block floating point (BFP): los pesos de las capas MLP se almacenan en `bfloat4_b`, los de atención en `bfloat8_b`, y las normas y embeddings permanecen en `bf16`. El repositorio ocupa 22,452 GB empaquetados y reporta una divergencia media KL de 0,03091 frente a BF16 y un top-1 del 92,92 % en la evaluación del autor.

Su relevancia radica en que permite desplegar un modelo de 27B en una única NPU Blackhole p300c con un consumo sostenido de 83,7 W y 4,431 J/token, lo que abre la inferencia de modelos grandes en hardware alternativo a GPU con restricciones térmicas y energéticas estrictas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RadixArk/DaisyRose-27B) |
| Parámetros totales | 27B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Block floating point: MLP `bfloat4_b`, atención `bfloat8_b`, normas y embeddings `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados en `bfp4-packed/` (safetensors); conversión a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base: no se indica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. Toda esa información corresponde a RadixArk/DaisyRose-27B y no está incluida en este repositorio.

La innovación técnica de esta publicación es el pipeline de cuantización y empaquetado: los pesos se convierten a block floating point con precisión diferenciada por tipo de capa (4 bits para MLP, 8 bits para atención) y se organizan como tiles nativos de Tensix. El autor reporta que la decodificación greedy de 32 tokens coincide con la implementación de referencia en transformers (32/32) y que la correlación de Pearson por capa es igual o superior a 0,999994. También se menciona el uso de MTP (multi-token prediction) en el modelo base, aunque la medición de rendimiento se realizó con MTP desactivado.

## Capacidades

- Generación de texto autoregresiva, pipeline `text-generation`.
- Inferencia cuantizada en NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal y ttnn.
- Empaquetado y desempaquetado de pesos entre formato Tensix y BF16 con la herramienta tensix-bfp-gptq.
- Ejecución con tensix-runner sobre kernels tensix-kernels.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo de razonamiento o visión: no disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: desplegar el modelo en una TT-QuietBox 2 con una sola NPU, aprovechando los 973,32 tok/s de prefill (pp512) y 18,08 tok/s de decodificación (tg128) medidos por el autor.
- Despliegue con presupuesto energético restringido: el consumo sostenido de 83,7 W y 4,431 J/token lo hace adecuado para entornos con límite de potencia de placa (180 W en el p300c) o refrigeración limitada.
- Evaluación de hardware alternativo a GPU: usar este checkpoint como referencia para medir rendimiento de kernels Tensix frente a implementaciones en GPU con el mismo modelo base.
- Prototipado de pipelines de cuantización BFP: el repositorio sirve como ejemplo reproducible de cuantización con precisión diferenciada por capa y validación mediante KL y top-1.
- Investigación en formatos de pesos para NPU: comparar el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 usando la métrica KL reportada (0,03091) como línea base.
- Integración en flujos de CI de kernels: la coincidencia greedy 32/32 con transformers y el PCC por capa ≥ 0,999994 permiten usar el modelo como test de regresión numérica de kernels tt-metal.

## Benchmarks y rendimiento

Métricas de cuantización reportadas por el autor:

| Formato | Tamaño empaquetado (GB) | KL media vs BF16 | Top-1 (%) |
|---|---:|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 22,452 | 0,03091 | 92,92 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 973,32 | 18,08 | 17,47 | 18,88 | 83,7 | 4,431 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole.
- Tamaño de pesos empaquetados: 22,452 GB en `bfp4-packed/`.
- Configuración medida: 1 chip Blackhole p300c (TT-QuietBox 2), límite de placa de 180 W.
- Software: tt-metal/TT-NN 0.83.0, tensix-runner (commit `ce67aea`) y tensix-kernels (commit `02d7470`).
- GPU consumer: no aplica; el formato empaquetado está pensado para Tensix y requiere desempaquetado a BF16 para otros backends.
- Desempaquetado a BF16: disponible con `python -m tensix_bfp.packed unpack`, lo que permite usar el modelo en backends que acepten BF16 estándar (requisitos de VRAM no disponibles).
- Opciones de despliegue: tensix-runner sobre tt-metal; vLLM, llama.cpp, Ollama o TGI no están documentados para este formato.
- Latencia y throughput: 973,32 tok/s en prefill pp512, 18,08 tok/s en decodificación tg128 y 18,88 tok/s sostenidos en un solo chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/DaisyRose-27B-Tenstorrent-Tensix | 27B | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Cuantización para NPU Tenstorrent |
| RadixArk/DaisyRose-27B | 27B | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Alternativas de 27B en GGUF/AWQ/GPTQ | no disponible | no disponible | GGUF, AWQ, GPTQ | variable | No se dispone de datos comparativos en la información proporcionada |

No hay datos suficientes para comparar rendimiento frente a cuantizaciones equivalentes en GPU.

## Limitaciones y advertencias

- El repositorio no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; deben consultarse en la ficha de RadixArk/DaisyRose-27B.
- La cuantización introduce pérdida numérica: KL media de 0,03091 y top-1 del 92,92 % frente a BF16, lo que implica degradación medible respecto al modelo original.
- El formato empaquetado es específico de Tensix; no es directamente cargable en vLLM, llama.cpp, Ollama o TGI sin desempaquetar a BF16.
- Los rendimientos reportados corresponden a una configuración concreta (batch 1, MTP desactivado, commits específicos de tensix-runner y tensix-kernels); variaciones de versión pueden alterar los resultados.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; las modificaciones se detallan en el archivo NOTICE.
- Sin descargas ni valoraciones registradas en Hugging Face en el momento de la consulta, lo que reduce la evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
