# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix es una cuantización del modelo Qwen3-4B-SafeRL, una versión alineada en seguridad del Qwen3-4B de Alibaba Qwen, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix. El repositorio publica dos variantes de pesos en formato de bloques de coma flotante (block floating point): `bfloat4_b` en la carpeta `bfp4-packed/` y `bfloat8_b` en `bfp8-packed/`, almacenadas como tiles nativos de Tensix en lugar de tensores convencionales.

El modelo base emplea razonamiento con etiquetas think opcional y fue entrenado con aprendizaje por refuerzo usando una recompensa híbrida de Qwen3Guard-Gen que penaliza contenido inseguro y rechazos innecesarios mientras premia la utilidad. Esta cuantización conserva el comportamiento del modelo original con una fidelidad declarada por el autor de KL medio de 0.067216 (bfloat4_b) y 0.001148 (bfloat8_b) frente a BF16, evaluada sobre 16.240 posiciones en inglés y coreano.

Es relevante porque permite desplegar un modelo de 4B parámetros en hardware Tenstorrent Blackhole (TT-QuietBox 2) con velocidades de decodificación de hasta 170 tokens por segundo en configuración de 2 chips, una alternativa al ecosistema dominado por GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B), cuantizado a tiles Tensix |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no lo indica para la variante cuantizada) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), con tensores restantes en BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`: 3.612 GB; `bfp8-packed/`: 5.428 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el Qwen3-4B convencional, un transformer decoder-only denso con decodificación autoregresiva y dos modos de operación: modo normal y modo con etiquetas think para razonamiento explícito. Sobre el modelo base, Qwen aplicó RL con recompensa híbrida compuesta de tres señales: maximización de seguridad (Qwen3Guard-Gen-4B), maximización de utilidad (WorldPM-HelpSteer2) y minimización moderada de rechazos (Qwen3Guard-Gen-4B). El proceso se describe en el Qwen3Guard Technical Report.

Xylolabs realiza la cuantización a los formatos block floating point de Tenstorrent (BFP4 y BFP8) empleando el método GPTQ documentado en el repositorio `tensix-bfp-gptq` (referencia arXiv:2510.14276). Los pesos de decodificación se convierten a tiles Tensix mientras el resto de tensores permanece en BF16. El autor verifica fidelidad con decodificación codiciosa: coincide 32/32 con Transformers en `bfp8-packed` (1, 2 y 4 chips, PCC mínimo por capa >= 0.999975) y 31+1/32 en `bfp4-packed`. Los paquetes pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack`.

## Capacidades

- Generación de texto y razonamiento en modo normal y con etiquetas think.
- Modo thinking opcional para tareas complejas (matemáticas, código, science QA).
- Capacidad multilingüe declarada para inglés y coreano (en, ko).
- Alineación en seguridad reforzada vía RL, con menor tasa de rechazos indebidos que el modelo base.
- Ejecución nativa en aceleradores Tenstorrent Tensix mediante `tensix-runner` (v0.2.0 o superior), con soporte de tensor paralelismo (TP2 y TP4) sobre `FABRIC_1D_RING`.
- Generación trazada (traced decode) para acelerar la inferencia sobre Blackhole.
- No se declaran capacidades de visión, audio ni tool calling específicas en la información disponible.

## Casos de uso

- Investigación en hardware Tenstorrent: ejecutar un LLM alineado en seguridad sobre Blackhole (TT-QuietBox 2) para evaluar rendimiento, fidelidad numérica y consumo energético frente a GPU, aprovechando el consumo de 71,5–222,2 W según número de chips y formato.
- Asistentes conversacionales en inglés y coreano: el modelo base está alineado en seguridad, lo que reduce respuestas inseguras (tasa de seguridad de 98,1 con WildGuard frente a 64,7 del Qwen3-4B) al integrarlo en chats de producción.
- Despliegue con restricciones de memoria: `bfp4-packed/` ocupa 3.612 GB empaquetados, lo que lo hace viable en un único chip Blackhole p300c con 74,5 W en decodificación.
- Evaluación de razonamiento con etiquetas think: en modo think el modelo base alcanza 65,6 Pass@1 en AIME25 y 48,4 en LiveCodeBench v6, por lo que sirve para pipelines de resolución de problemas matemáticos y de código.
- Generación de código en entornos con presupuesto energético: con 0,622 J/token en `bfp4-packed/` a 1 chip, es adecuado para deployments edge o con limitaciones térmicas.
- Benchmarking de fidelidad de cuantización: el repositorio incluye comparativas KL e informes de PCC por capa que facilitan studies de cuantización BFP4/BFP8 sobre hardware real, no simulado.

## Benchmarks y rendimiento

### Evaluación del modelo base Qwen3-4B-SafeRL (model card upstream)

| Modo | Modelo | Safety (Qwen3-235B) | Safety (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---|---|---|---|---|---|---|
| Non-Think | Qwen3-4B | 47.5 | 64.7 | 12.9 | 9.5 | 19.1 | 26.4 | 41.7 |
| Non-Think | Qwen3-4B-SafeRL | 86.5 | 98.1 | 5.3 | 10.7 | 18.2 | 27.7 | 40.8 |
| Think | Qwen3-4B | 43.8 | 59.0 | 6.5 | 13.7 | 65.6 | 48.4 | 55.9 |

Los datos del modo Think de Qwen3-4B-SafeRL no aparecen en el extracto disponible.

### Rendimiento de la cuantización en Tenstorrent Blackhole (TT-QuietBox 2, p300c)

Configuración: 180 W TDP, relojes de serie, batch 1, traced decode, MTP desactivado, ttnn 0.83.0.

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp4-packed/` | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| `bfp4-packed/` | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| `bfp8-packed/` | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| `bfp8-packed/` | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (p300c, 180 W TDP) o Wormhole según la documentación de Tenstorrent; también se referencia TT-QuietBox 2 con 1, 2 o 4 chips.
- No está pensado para GPU NVIDIA/AMD: los pesos están almacenados como tiles Tensix y requieren el runtime `tensix-runner` o desempaquetado previo a BF16.
- Tamaño en disco: 3.612 GB (`bfp4-packed`) y 5.428 GB (`bfp8-packed`) empaquetados; el repo completo ocupa 7,5 GB.
- Tensor paralelismo: TP2 y TP4 sobre `FABRIC_1D_RING`, con throughput que suele mejorar de 1 a 2 chips pero no de 2 a 4 en `bfp4-packed`.
- Consumo: entre 71,5 W (1 chip, bfp8) y 222,2 W (4 chips, bfp8); eficiencia energética máxima de 0,622 J/token en bfp4 con 1 chip.
- Throughput de referencia: 114,62–170,65 tokens/s en tg128 según configuración; prompt processing (pp512) entre 4.720 y 7.742 tokens/s.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) y `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Capacidad de consumidor: no disponible; Tenstorrent ofrece tarjetas ePCI pero la model card no documenta compatibilidad con GPUs de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix | 4B | no disponible | Cuantizado para Tensix (BFP4/BFP8) | Apache 2.0 | Tenstorrent Blackhole/Wormhole |
| Qwen/Qwen3-4B-SafeRL | 4B | no disponible en el extracto | Alineado en seguridad (RL) | Apache 2.0 | GPU/CPU estándar (Transformers) |
| Qwen/Qwen3-4B | 4B | no disponible en el extracto | Base, sin alineación RL | Apache 2.0 | GPU/CPU estándar |
| Qwen3Guard-Gen-4B | 4B | no disponible | Clasificador de seguridad | no disponible | GPU/CPU estándar |

La comparativa se limita a variantes del propio Qwen3-4B porque la información proporcionada no incluye otros modelos de 4B comparables en hardware Tenstorrent.

## Limitaciones y advertencias

- Solo se documentan inglés y coreano; el rendimiento en castellano u otros idiomas no está verificado.
- La cuantización BFP4 introduce degradación medible (KL medio 0.067216 frente a 0.001148 en BFP8) y una divergencia de 1 de 32 tokens en greedy decode frente a Transformers.
- Los pesos requieren hardware Tenstorrent; no hay formato GGUF ni safetensors estándar listo para GPU/CPU sin desempaquetado previo a BF16.
- La licencia Apache 2.0 heredada del modelo base permite uso comercial, pero el proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- No se han publicado datos de benchmarks específicos de la variante cuantizada frente a GPU; los números de rendimiento son únicamente sobre Blackhole p300c.
- No hay información sobre sesgos, ventana de contexto, comportamiento en producción a gran escala ni soporte de tool calling en esta variante.
- El modelo sigue siendo sujeto a alucinación típica de LLM de 4B aunque esté alineado en seguridad; la alineación mitiga riesgos de contenido dañino pero no garantiza veracidad factual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Qwen3Guard Technical Report: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- Lectura de referencia (BENCHMARKS.md y cuantización GPTQ): https://arxiv.org/abs/2510.14276
