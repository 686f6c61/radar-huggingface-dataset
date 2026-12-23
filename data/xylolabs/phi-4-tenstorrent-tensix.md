# Xylolabs/phi-4-Tenstorrent-Tensix

## Resumen

`Xylolabs/phi-4-Tenstorrent-Tensix` es un empaquetado de pesos cuantizados de `microsoft/phi-4` preparado específicamente para aceleradores Tenstorrent Wormhole y Blackhole (arquitectura Tensix). Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es ofrecer una ruta de ejecución optimizada del modelo Phi-4 sobre NPUs de Tenstorrent mediante el formato de bloque en coma flotante (BFP) y el stack `tt-metal`/`ttnn`.

El repositorio no contiene un modelo nuevo, sino el modelo base Phi-4 (14.700 millones de parámetros, transformer denso, contexto de 16K tokens) con los pesos reorganizados y cuantizados en dos variantes: `bfp4-packed` (11,563 GB empaquetados) y `bfp8-packed` (16,544 GB empaquetados). La variante BFP4 usa `bfloat4_b` en atención y en las proyecciones gate/up del MLP, `bfloat8_b` en la proyección down y `bf16` en el resto; la variante BFP8 usa `bfloat8_b` en atención y MLP, y `bf16` en el resto.

Su relevancia radica en que permite ejecutar Phi-4 en hardware NPU alternativo a GPU con métricas de degradación publicadas (KL media de 0,02224 para BFP4 y 0,00071 para BFP8 sobre 16.280 posiciones) y cifras de rendimiento medidas en Blackhole p300c. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `microsoft/phi-4`), pesos empaquetados para Tensix con cuantización de bloque en coma flotante (BFP) |
| Parametros totales | 14.700 millones (heredados de `microsoft/phi-4`; no se indica recuento propio en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada de `microsoft/phi-4`) |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` y `bf16` (variantes `bfp4-packed` y `bfp8-packed`) |
| Idiomas soportados | Inglés (`en`); la evaluación de KL incluye también texto en coreano |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente es `microsoft/phi-4`, un transformer denso de 14.700 millones de parámetros. Esta publicación no entrena ni ajusta el modelo: redistribuye sus pesos en formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) compatibles con las unidades Tensix de Wormhole y Blackhole, y los empaqueta para su carga directa con `tensix-runner` sobre `tt-metal`/`ttnn` (versión TT-NN 0.83.0 según la model card).

La cuantización se describe como GPTQ sobre formatos BFP de bloque, con dos configuraciones: en `bfp4-packed`, atención y gate/up del MLP usan `bfloat4_b`, la proyección down del MLP usa `bfloat8_b` y el resto queda en `bf16`; en `bfp8-packed`, atención y MLP usan `bfloat8_b` y el resto `bf16`. La model card reporta que la decodificación greedy de 32 tokens coincide con `transformers` (31+1/32 o 32/32) con un PCC mínimo por capa de 0,999992. No se detallan en la información disponible los datos de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés, heredada de `microsoft/phi-4`.
- Razonamiento y matemáticas: capacidades del modelo base Phi-4, no verificadas de forma independiente en esta publicación.
- Generación de código: capacidad del modelo base, no evaluada en la model card.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y el stack `tt-metal`/`ttnn`.
- Desempaquetado a BF16 para inspección o conversión mediante `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia de Phi-4 en infraestructura Tenstorrent: despliegue del modelo sobre Wormhole o Blackhole usando `tensix-runner` y los pesos empaquetados, evitando depender de GPU NVIDIA o AMD.
- Servicio de generación de texto en inglés con requisitos de eficiencia energética: la model card reporta 2,115 J/token en Blackhole p300c con `bfp4-packed` a 1 chip, útil en entornos con restricciones de consumo.
- Escalado horizontal en TT-QuietBox 2: con 2 y 4 chips Blackhole se alcanzan 61,64 y 65,25 tokens/s en `tg128` con BFP4, lo que permite ajustar el número de chips al throughput objetivo.
- Evaluación comparativa de cuantización: usar las dos variantes (`bfp4-packed` y `bfp8-packed`) para medir el compromiso entre tamaño (11,563 GB frente a 16,544 GB), fidelidad (KL media 0,02224 frente a 0,00071) y velocidad.
- Investigación en formatos BFP: el repositorio y las herramientas asociadas (`tensix-bfp-gptq`, `tensix-kernels`) sirven como base para estudiar cuantización de bloque en coma flotante sobre aceleradores Tensix.
- Conversión y portabilidad de pesos: desempaquetar a BF16 con `tensix-bfp-gptq` para reutilizar los pesos en otros pipelines o verificar la fidelidad frente al modelo original.
- Prototipado de asistentes conversacionales en inglés: la model card indica que la evaluación de KL cubre texto plano y con plantilla de chat, por lo que el modelo es apto para probar flujos conversacionales, aunque sin garantías documentadas de tool calling.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad (KL media sobre 16.280 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat) y de rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W TDP, relojes de fábrica, batch 1, decodificación trazada sin MTP):

| Variante | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 11,563 | 0,02224 |
| `bfp8-packed/` | 16,544 | 0,00071 |

Rendimiento en Blackhole:

| Variante | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| `bfp4-packed/` | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| `bfp4-packed/` | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |
| `bfp8-packed/` | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| `bfp8-packed/` | 2 | 3.185,27 | 51,14 | 47,16 | 52,57 | 162,2 | 3,086 |
| `bfp8-packed/` | 4 | 4.063,34 | 65,97 | 56,17 | 69,77 | 271,0 | 3,884 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (la model card detalla mediciones en Blackhole p300c, 180 W TDP, y en TT-QuietBox 2 con 1, 2 y 4 chips).
- Memoria necesaria aproximada: 11,563 GB de pesos empaquetados para `bfp4-packed` y 16,544 GB para `bfp8-packed`, más el espacio de trabajo del runtime `tt-metal`/`ttnn`.
- No se documenta ejecución en GPU de consumo (RTX 4090, etc.) ni en CPU; el formato Tensix no es compatible con `llama.cpp`, Ollama, vLLM o TGI según la información disponible.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) con los kernels de `XylolabsInc/tensix-kernels`, sobre TT-NN 0.83.0.
- Throughput medido: entre 30,12 y 65,97 tokens/s en `tg128` según variante y número de chips; `pp512` entre 1.916,99 y 4.381,77.
- Eficiencia energética: 2,115 J/token (BFP4, 1 chip) hasta 3,884 J/token (BFP8, 4 chips).
- Latencia: no disponible de forma explícita; las métricas publicadas son de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/phi-4-Tenstorrent-Tensix` (BFP4) | 14,7B (base Phi-4) | No disponible en la model card | BFP empaquetado para Tensix (Wormhole/Blackhole) | MIT | Hugging Face, 33 descargas |
| `Xylolabs/phi-4-Tenstorrent-Tensix` (BFP8) | 14,7B (base Phi-4) | No disponible en la model card | BFP empaquetado para Tensix (Wormhole/Blackhole) | MIT | Hugging Face, 33 descargas |
| `microsoft/phi-4` | 14,7B | 16K (según el modelo base) | Safetensors BF16, orientado a GPU/CPU | MIT | Hugging Face (modelo base) |

No se dispone en la información proporcionada de comparativas con otras publicaciones de terceros para NPUs Tenstorrent ni de resultados de benchmarks de calidad que permitan comparar frente a otros modelos de 14B.

## Limitaciones y advertencias

- Es un empaquetado de pesos, no un modelo nuevo: cualquier limitación de `microsoft/phi-4` (sesgos, alucinaciones, cobertura lingüística) se hereda.
- La model card declara únicamente inglés como idioma; la evaluación de KL incluye coreano, pero no se documenta soporte multilingüe en producción.
- La cuantización BFP4 introduce una degradación medible (KL media 0,02224 frente a 0,00071 en BFP8); para tareas sensibles a la fidelidad conviene evaluar BFP8 o el modelo base en BF16.
- Compatibilidad restringida a Tenstorrent Wormhole y Blackhole con `tt-metal`/`ttnn`; no hay soporte documentado para GPU, CPU ni runtimes estándar como vLLM, llama.cpp, Ollama o TGI.
- Las mediciones se han realizado con versiones concretas del software (`tensix-runner` de 2026-12-13 a 2026-12-17, `tensix-kernels` de 2026-12-14 a 2026-12-17, TT-NN 0.83.0); cambios de versión pueden alterar el rendimiento y la corrección.
- Las cifras de rendimiento corresponden a batch 1 y decodificación trazada sin MTP; no se documenta comportamiento con batching mayor ni con decodificación especulativa.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido; no asumirlas en producción sin verificación.
- El repositorio tiene un volumen de descargas muy bajo (33) y cero likes, lo que reduce la evidencia comunitaria sobre su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
