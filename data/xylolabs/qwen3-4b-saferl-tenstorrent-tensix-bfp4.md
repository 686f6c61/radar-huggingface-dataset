# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-4B-SafeRL de Qwen (Alibaba), adaptada específicamente para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y no se trata de un modelo nuevo sino de pesos cuantizados a formatos de bloque de punto flotante propietarios del hardware: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8).

El modelo base, Qwen3-4B-SafeRL, es una variante alineada en seguridad de Qwen3-4B, entrenada con aprendizaje por refuerzo usando una recompensa híbrida que combina maximización de seguridad (detectada por Qwen3Guard-Gen-4B), maximización de utilidad (evaluada por WorldPM-Helpsteer2) y minimización de rechazos innecesarios. El objetivo es reducir respuestas dañinas sin caer en el comportamiento evasivo típico de muchos modelos alineados.

Su relevancia radica en que permite desplegar un modelo de 4 mil millones de parámetros en hardware Tenstorrent con cuantización de 4 y 8 bits por bloque, manteniendo una divergencia KL muy baja respecto al modelo en BF16 (0,067 en BFP4 y 0,0011 en BFP8), con rendimientos de hasta 114,62 tokens/s en un solo chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B); pesos almacenados como tiles Tensix en formato block floating point |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en el decoder, resto en BF16) y BFP8 (`bfloat8_b` en el decoder, resto en BF16) |
| Idiomas soportados | en, ko (según la model card; el modelo base Qwen3 soporta más idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); unpackable a BF16 con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros. Sobre ese modelo, Qwen aplicó un proceso de alineación por RL con recompensa híbrida: penalización de contenido inseguro detectado por Qwen3Guard-Gen-4B, recompensa por utilidad evaluada por WorldPM-Helpsteer2 y penalización moderada por rechazos innecesarios. Este esquema busca evitar el sesgo de rechazo generalizado que suele aparecer al optimizar únicamente seguridad.

Xylolabs toma esos pesos y los cuantiza a los formatos de bloque de punto flotante nativos de Tenstorrent Tensix: `bfloat4_b` y `bfloat8_b`, almacenados como tiles. El proceso de cuantización se documenta en el repositorio `tensix-bfp-gptq` y la ejecución se realiza con `tensix-runner` (v0.4.0 o superior), que compila kernels al primer arranque. La cuantización BFP4 reduce el tamaño empaquetado a 3,612 GB frente a los 5,428 GB de BFP8, con una KL media de 0,067216 frente a 0,001148 en BFP8, medida sobre 16.240 posiciones en inglés y coreano.

## Capacidades

- Generación de texto en inglés y coreano (según la model card; el modelo base Qwen3 tiene cobertura multilingüe más amplia).
- Razonamiento y matemáticas (el modelo base reporta AIME25 y GPQA en modo non-think).
- Generación de código (el modelo base reporta LCB-v6).
- Alineación de seguridad reforzada: tasa de seguridad del 98,1 % en WildGuard y 86,5 % frente a Qwen3-235B, con solo un 5,3 % de rechazos en WildGuard.
- Ejecución en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `ttnn`.
- Soporte de decodificación trazada (traced decode) y modo MTP (desactivado en las mediciones publicadas).
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado en tiles Tensix y se ejecuta con `tensix-runner` sobre Wormhole o Blackhole, lo que permite aprovechar hardware alternativo a GPU en entornos de inferencia locales o de borde.
- Asistentes conversacionales con requisitos de seguridad: la alineación SafeRL reduce respuestas dañinas (98,1 % de tasa de seguridad en WildGuard) manteniendo un bajo porcentaje de rechazos (5,3 %), adecuado para atención al usuario donde los rechazos excesivos degradan la experiencia.
- Evaluación de cuantización en block floating point: los dos niveles (BFP4 y BFP8) permiten comparar el compromiso entre tamaño (3,612 GB frente a 5,428 GB) y fidelidad (KL de 0,067 frente a 0,0011) en el mismo hardware.
- Generación de texto en inglés y coreano: útil para aplicaciones bilingües en esos dos idiomas, con la cautela de que la cobertura multilingüe del modelo cuantizado se limita a lo declarado.
- Investigación en eficiencia energética: las mediciones publicadas incluyen vatios y julios por token (0,622 J/tok en BFP4 con un chip Blackhole), lo que permite estudiar el coste energético de la inferencia en hardware Tensix.
- Prototipado con agentes de código: la model card incluye un prompt para que un agente de código ejecute el modelo en `tensix-runner`, pensado para flujos de desarrollo automatizados.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp4-packed/` | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| `bfp4-packed/` | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| `bfp8-packed/` | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| `bfp8-packed/` | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

Fidelidad de la cuantización:

| Carpeta | Formato decoder | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` | 3,612 | 0,067216 |
| `bfp8-packed/` | `bfloat8_b` | 5,428 | 0,001148 |

La KL se mide sobre 16.240 posiciones en inglés y coreano (plantilla simple y de chat). La decodificación greedy coincide con Transformers 32/32 en `bfp8-packed` (1, 2 y 4 chips) y 31+1/32 en `bfp4-packed`.

Resultados del modelo base Qwen3-4B-SafeRL (modo non-think) según la model card:

| Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 | LCB-v6 | GPQA |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Las mediciones publicadas usan Blackhole p300c en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- VRAM equivalente: no aplica en el sentido habitual; el modelo se ejecuta en memoria de los chips Tensix. El tamaño empaquetado es de 3,612 GB (BFP4) y 5,428 GB (BFP8), y el repositorio completo ocupa 7,5 GB.
- No hay datos publicados de ejecución en GPU consumer (RTX 4090, etc.) ni en GPU de datacenter (A100, H100). El formato de pesos está empaquetado como tiles Tensix; para usarlo en GPU habría que desempaquetar a BF16 con `tensix_bfp.packed unpack`, pero no se documenta el procedimiento de ejecución en GPU.
- Despliegue: `tensix-runner` v0.4.0 o superior, con kernels de `tensix-kernels` (rama v0.4.0). El primer arranque compila kernels y tarda más.
- Throughput y latencia: ver la tabla de benchmarks (hasta 154,38 tokens/s en tg128 con 2 chips en BFP4; 114,62 tokens/s con 1 chip). Consumo entre 71,5 y 222,2 W según configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 (este) | 4B | no disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face, 19 descargas |
| Qwen/Qwen3-4B-SafeRL | 4B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |

El modelo cuantizado de Xylolabs se distingue de los dos anteriores por el formato de pesos específico para Tenstorrent Tensix y por la reducción de tamaño (3,612 GB en BFP4 frente a los pesos BF16 del modelo base). La diferencia de rendimiento en tareas de seguridad y razonamiento frente al modelo base no está medida de forma independiente en la información disponible; solo se reporta la KL frente a BF16.

## Limitaciones y advertencias

- Modelo comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La cuantización introduce divergencia respecto al modelo en BF16, especialmente en BFP4 (KL de 0,067 frente a 0,0011 en BFP8); en BFP4 la coincidencia greedy con Transformers es 31+1/32 frente a 32/32 en BFP8.
- Idiomas declarados: solo inglés y coreano. Aunque el modelo base Qwen3 soporta más idiomas, la model card del cuantizado no los garantiza.
- No se documenta longitud de contexto, soporte de tool calling ni capacidades de visión en la información disponible.
- El recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El formato de pesos está empaquetado como tiles Tensix; su uso fuera de hardware Tenstorrent requiere desempaquetado a BF16 y no está documentado para GPU.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para esta versión cuantizada.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial está permitido según la licencia declarada, con las obligaciones de atribución y aviso correspondientes.
- El primer arranque con `tensix-runner` compila kernels y presenta mayor latencia inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-Helpsteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe técnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- BENCHMARKS.md (en el repositorio del modelo): https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2510.14276
