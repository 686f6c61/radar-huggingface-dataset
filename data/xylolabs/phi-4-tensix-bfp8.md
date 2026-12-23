# Xylolabs/phi-4-Tensix-BFP8

## Resumen

Xylolabs/phi-4-Tensix-BFP8 es una cuantización en formato block floating point (BFP) de microsoft/phi-4, empaquetada específicamente para los aceleradores NPU Tensix de Tenstorrent (familias Wormhole y Blackhole). El modelo no es un entrenamiento nuevo: parte de los pesos de phi-4 y los recodifica en los formatos nativos `bfloat8_b` (y opcionalmente `bfloat4_b`) que consumen los núcleos Tensix a través de la pila de software tt-metal, TT-NN y tt-forge, evitando la conversión en tiempo de ejecución.

La relevancia de esta ficha radica en que ofrece una vía para ejecutar un transformer de nivel phi-4 sobre hardware NPU alternativo a GPU, con métricas de fidelidad (KL media de 0,00071 para la variante BFP8 frente al modelo original) y de rendimiento (hasta 65,97 tokens/s en generación con 4 chips Blackhole). El repositorio incluye dos carpetas empaquetadas (`bfp8-packed/`, de 16,544 GB, y `bfp4-packed/`, de 11,563 GB) y herramientas para desempaquetar a BF16.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., publicada bajo licencia MIT y orientada a un público muy específico: desarrolladores que trabajan con NPU Tenstorrent y quieren desplegar modelos de lenguaje de forma local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: microsoft/phi-4) |
| Parametros totales | No disponible en la información proporcionada (el recuento del repo no está verificado y no debe inferirse) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (atención y MLP) y `bfloat4_b` (atención y gate/up del MLP) con el resto en `bf16` |
| Idiomas soportados | Inglés (etiqueta `en`); los benchmarks de KL incluyen también coreano |
| Licencia | MIT |
| Formato de pesos | Pesos empaquetados para Tensix (`bfp8-packed/`, `bfp4-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/phi-4, un transformer decoder-only. Esta publicación no entrena pesos nuevos: aplica una cuantización post-entrenamiento en block floating point (BFP) mediante la herramienta `tensix-bfp-gptq` de Xylolabs, que recodifica las matrices de atención y MLP en los formatos `bfloat8_b` y `bfloat4_b` que los núcleos Tensix procesan de forma nativa. En la variante BFP8, atención y MLP usan `bfloat8_b` y el resto de capas permanece en `bf16`; en la variante BFP4, atención y gate/up del MLP usan `bfloat4_b`, la proyección down del MLP usa `bfloat8_b` y el resto queda en `bf16`.

La fidelidad de la cuantización se mide con divergencia KL sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana, en formato plano y con plantilla de chat): 0,00071 de KL media para BFP8 y 0,02224 para BFP4. El empaquetado está pensado para Eliminar la conversión en tiempo de ejecución en la NPU; el flujo de ejecución usa `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0.

## Capacidades

- Generación de texto en inglés con la calidad del modelo base phi-4.
- Razonamiento y matemáticas heredados de phi-4 (no se documentan capacidades adicionales específicas en esta ficha).
- Ejecución nativa en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Decodificación trazada en modo greedy; la salida greedy-32 coincide con transformers (31+1/32 o 32/32, PCC mínimo por capa >= 0,999992).
- Desempaquetado a BF16 para inspección o reutilización con `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información proporcionada.
- Capacidad multilingüe: la etiqueta oficial es solo inglés; los benchmarks de KL incluyen coreano, pero no se declara soporte multilingüe.

## Casos de uso

- Inferencia local en NPU Tenstorrent: desplegar phi-4 en un TT-QuietBox 2 (Blackhole) usando `bfp8-packed/` para obtener la máxima fidelidad (KL 0,00071) o `bfp4-packed/` para reducir huella (11,563 GB frente a 16,544 GB).
- Evaluación de cuantización BFP: usar las métricas de KL y los scripts de `tensix-bfp-gptq` para comparar el impacto de `bfloat8_b` frente a `bfloat4_b` en tareas de generación en inglés.
- Servicio de generación de texto de baja potencia: con 1 chip Blackhole p300c (180 W TDP) la variante BFP8 alcanza 30,12 tokens/s en tg128 y 3,007 J/tok, adecuado para entornos con restricciones energéticas.
- Escalado multi-chip: con 2 o 4 chips Blackhole la variante BFP8 llega a 51,14 y 65,97 tokens/s en tg128, útil para servir cargas concurrentes en un nodo TT-QuietBox 2.
- Investigación en formatos block floating point: el repositorio permite inspeccionar cómo se comporta phi-4 bajo BFP y validar kernels Tensix con salidas greedy idénticas a transformers.
- Integración en pipelines de evaluación reproducibles: el comando `tensix-runner run` con kernels fijados por fecha (2026-12-13 a 2026-12-17) permite reproducir resultados de pp512, tg128 y d4096.
- Conversión a BF16 para reutilización: desempaquetar `bfp8-packed/` a BF16 con `tensix-bfp-gptq` para usar los pesos en otros runtimes o para análisis offline.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W TDP, relojes de fábrica, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| `bfp4-packed/` | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| `bfp4-packed/` | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |
| `bfp8-packed/` | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| `bfp8-packed/` | 2 | 3.185,27 | 51,14 | 47,16 | 52,57 | 162,2 | 3,086 |
| `bfp8-packed/` | 4 | 4.063,34 | 65,97 | 56,17 | 69,77 | 271,0 | 3,884 |

Fidelidad de la cuantización (KL media sobre 16.280 posiciones, inglés y coreano):

| Carpeta | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 11,563 | 0,02224 |
| `bfp8-packed/` | 16,544 | 0,00071 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; los benchmarks se han medido en Blackhole p300c (180 W TDP) dentro de un TT-QuietBox 2.
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU Tensix, no en GPU. El tamaño empaquetado es de 16,544 GB (BFP8) y 11,563 GB (BFP4).
- GPU recomendadas: no disponible; este repositorio está empaquetado para Tensix y no está pensado para GPU. Para GPU habría que usar el modelo base microsoft/phi-4 o desempaquetar a BF16.
- Consumer GPU: no procede para los pesos empaquetados; no se documenta compatibilidad con GPU de consumo.
- Opciones de despliegue: `tensix-runner` (con `tensix-kernels`) sobre TT-NN 0.83.0; desempaquetado a BF16 con `tensix-bfp-gptq` para otros runtimes.
- Latencia y throughput: ver tabla de benchmarks (por ejemplo, 30,12 tokens/s en tg128 con 1 chip Blackhole en BFP8 y 65,97 tokens/s con 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tensix-BFP8 | No disponible (base phi-4) | No disponible | KL 0,00071 (BFP8); 30-66 tok/s en Blackhole | MIT | Hugging Face, empaquetado Tensix |
| microsoft/phi-4 (base) | No disponible en esta ficha | No disponible | Referencia de fidelidad (KL 0) | MIT | Hugging Face, pesos BF16 |
| Xylolabs/phi-4-Tensix-BFP4 | No disponible (base phi-4) | No disponible | KL 0,02224 (BFP4); 40-65 tok/s en Blackhole | MIT | Hugging Face, empaquetado Tensix |

No se dispone de datos de benchmarks estándar de phi-4 en la información proporcionada para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo inglés declarado; aunque los benchmarks de KL incluyen coreano, no hay garantía de calidad multilingüe.
- La cuantización BFP4 introduce una divergencia KL media de 0,02224, muy superior a la de BFP8 (0,00071); para tareas sensibles a la fidelidad conviene usar BFP8.
- Los pesos están empaquetados para Tensix; no son directamente cargables en transformers ni en runtimes de GPU sin desempaquetar a BF16.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se documentan sesgos, riesgos de alucinación ni restricciones de uso comercial más allá de la licencia MIT; se recomienda revisar la model card de microsoft/phi-4 para esos aspectos.
- Los benchmarks se midieron con versiones concretas de software (tensix-runner de 2026-12-13 a 2026-12-17, tensix-kernels de 2026-12-14 a 2026-12-17, TT-NN 0.83.0); los resultados pueden variar con otras versiones.
- El modelo se distribuye con decodificación trazada sin MTP; no se documenta el rendimiento con MTP activado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/phi-4-Tensix-BFP8/blob/main/BENCHMARKS.md
