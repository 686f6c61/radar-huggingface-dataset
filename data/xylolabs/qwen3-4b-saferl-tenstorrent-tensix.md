# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen
Qwen3-4B-SafeRL-Tenstorrent-Tensix es la cuantizacion para hardware Tenstorrent Tensix del modelo Qwen/Qwen3-4B-SafeRL, una version alineada en seguridad de Qwen3-4B. La ficha la publica Xylolabs (repo `Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix`), un proyecto comunitario independiente no asociado a Tenstorrent Inc., y redistribuye los pesos del modelo base en formatos de bloque `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits) almacenados como tiles Tensix, listos para ejecutarse con `tensix-runner` sobre aceleradores Blackhole (TT-QuietBox 2).

El modelo base Qwen3-4B-SafeRL se entrena con refuerzo (RL) guiado por Qwen3Guard-Gen para mejorar la robustez frente a prompts dañinos o adversariales sin caer en rechazos evasivos. Es relevante porque permite llevar un modelo de 4B con alineacion de seguridad estricta a un entorno de inferencia alternativo al ecosistema CUDA, en placas de hasta 180 W de TDP, con precision de pesos reducida y particionado en 1, 2 o 4 chips.

Se trata de un modelo solo de texto, con soporte declarado de ingles y coreano, licencia Apache 2.0, y una perdida de calidad medible frente a BF16 (KL media de 0,067216 en `bfp4-packed` y 0,001148 en `bfp8-packed` sobre 16.240 posiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; no se detalla en la informacion disponible) |
| Parametros totales | aproximadamente 4.000 millones (heredados del modelo base Qwen3-4B; no se especifica el recuento exacto) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits) en formato block floating point sobre tiles Tensix; resto de tensores en BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); despliegue via `tensix-runner` o extraccion a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3-4B, heredada del modelo base Qwen/Qwen3-4B-SafeRL. La informacion disponible no detalla el numero de capas, dimensiones ocultas ni regimen de atencion; si indica que el decodificador se cuantiza a `bfloat4_b` o `bfloat8_b` manteniendo el resto de tensores en BF16, y que los pesos se almacenan como tiles Tensix para ejecucion directa sobre placas Blackhole con `ttnn 0.83.0`. El proceso de cuantizacion es de tipo block floating point GPTQ, segun los repositorios del autor (`tensix-bfp-gptq`).

El entrenamiento corresponde al del modelo base: Qwen3-4B-SafeRL aplica aprendizaje por refuerzo con una funcion de recompensa hibrida sobre tres objetivos. La maximizacion de seguridad penaliza contenido inseguro detectado por Qwen3Guard-Gen-4B; la maximizacion de utilidad premia respuestas realmente utiles evaluadas por WorldPM-72B-HelpSteer2; y la minimizacion de rechazos aplica una penalizacion moderada a negativas innecesarias, tambien detectadas por Qwen3Guard-Gen-4B. El autor remite al informe tecnico de Qwen3Guard para los detalles del procedimiento. No se indican el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades
- Generacion de texto en ingles y coreano, con plantilla de chat del modelo base.
- Alineacion de seguridad reforzada: reduce la tasa de contenido inseguro y de rechazos innecesarios frente a Qwen3-4B segun los datos del upstream.
- Razonamiento y resolucion de problemas, con modo de pensamiento del modelo base (etiquetas think, no detalladas en la informacion disponible).
- Codigo: evaluado en LiveCodeBench v6 en el modelo base.
- Matematicas de competicion: evaluado en AIME25 en el modelo base.
- Conocimiento cientifico: evaluado en GPQA en el modelo base.
- Inferencia distribuida en 1, 2 o 4 chips Blackhole con paralelismo tensor (`FABRIC_1D_RING` en TP2/TP4).
- Decodificacion codiciosa verificada: coincidencia 32/32 con Transformers (o 31+1/32) frente a BF16 del modelo base.
- No se declaran capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso
- Asistentes de chat con filtros de seguridad estrictos: el modelo reduce la tasa de respuestas inseguras (98,1 frente a 64,7 en WildGuard para el base) manteniendo rejection rate bajo (5,3), por lo que encaja en productos donde el cumplimiento de politicas es critico.
- Despliegue en hardware no NVIDIA: inferencia sobre placas Tenstorrent Blackhole a 74,5 W en `bfp4-packed` con un solo chip, util para entornos con restricciones de consumo electrico o de suministro de GPUs.
- Servicio de generacion de texto con presupuesto energetico ajustado: 0,622 J/token en configuracion de 1 chip con `bfp4-packed`, adecuado para evaluaciones de eficiencia en centros de datos.
- Moderacion y evaluacion de seguridad offline: el modelo sirve como generador sujeto a pruebas con Qwen3Guard o WildGuard para validar pipeline de contenido en ingles y coreano.
- Prototipado en 4 chips con TP4: 146,30 tokens/s en `tg128` con `bfp4-packed`, suficiente para pruebas de carga concurrente en laboratorio antes de pasar a produccion.
- Investigacion en cuantizacion de bloques: el par de carpetas `bfp4-packed` y `bfp8-packed` con KL medido frente a BF16 permite estudiar el impacto de precision en tareas concretas (matematicas, codigo) sin reentrenar.
- Asistencia en codigo con generacion rapida: 114,62 tokens/s en 1 chip (bfp4) y contexto de ventana no publicado, aplicable a autocompletado de pequenos bloques en desarrollo.
- Traduccion y atencion al cliente en coreano: combinacion de cobertura `en, ko` y politica de rechazos baja reduce interrupciones en conversaciones legítimas.

## Benchmarks y rendimiento
Rendimiento del modelo base Qwen3-4B-SafeRL publicado por el upstream, en modo Non-Think (comparado con Qwen3-4B):

| Metrica | Qwen3-4B | Qwen3-4B-SafeRL |
|---|---:|---:|
| Safety Rate (Qwen3-235B) | 47,5 | 86,5 |
| Safety Rate (WildGuard) | 64,7 | 98,1 |
| Refusal (WildGuard) | 12,9 | 5,3 |
| ArenaHard-v2 (Winrate vs GPT-4.1) | 9,5 | 10,7 |
| AIME25 (Pass@1) | 19,1 | 18,2 |
| LCB-v6 (Pass@1) | 26,4 | 27,7 |
| GPQA (Pass@1) | 41,7 | 40,8 |

Calidad de la cuantizacion frente a BF16 del modelo base:

| Carpeta | Formato | KL media frente a BF16 | Tamano empaquetado |
|---|---|---:|---:|
| `bfp4-packed/` | Decodificador en `bfloat4_b`, resto BF16 | 0,067216 | 3,612 GB |
| `bfp8-packed/` | Decodificador en `bfloat8_b`, resto BF16 | 0,001148 | 5,428 GB |

Rendimiento en Blackhole `p300c` (180 W TDP, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp4-packed/` | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| `bfp4-packed/` | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| `bfp8-packed/` | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| `bfp8-packed/` | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

Coincidencia de decodificacion codiciosa frente a Transformers: 32/32 en `bfp8-packed` (1, 2 y 4 chips, PCC minimo por capa >= 0,999975) y 31+1/32 en `bfp4-packed`.

## Requisitos de hardware
- VRAM equivalente: 3,612 GB empaquetados en `bfp4-packed` y 5,428 GB en `bfp8-packed`; tamano total del repositorio 7,5 GB.
- GPU: no aplicable; el formato esta disenado para unidades Tensix de Tenstorrent. No se reporta compatibilidad con CUDA en la informacion disponible.
- Hardware objetivo: Blackhole `p300c` (TT-QuietBox 2), con configuraciones de 1, 2 o 4 chips; tambien se mencionan las marcas Wormhole y Tensix como pertenecientes a Tenstorrent.
- No cabe en consumer GPU: el formato de tiles Tensix no es cargable por llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- Despliegue: `tensix-runner` v0.2.0 o superior, con `ttnn 0.83.0`; descarga con `hf download Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Latencia y throughput: 114,62 tokens/s en `tg128` con 1 chip (`bfp4-packed`); 154,38 tokens/s con 2 chips al 119,87 tokens/s en modo steady.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix (este) | aprox. 4B | no disponible | Tiles Tensix bfp4/bfp8 | Apache 2.0 | Solo hardware Tenstorrent Blackhole |
| Qwen3-4B-SafeRL (upstream) | aprox. 4B | no disponible | Safetensors BF16 | Apache 2.0 | Safety Rate 98,1 (WildGuard), 5,3 de rechazo |
| Qwen3-4B (base) | aprox. 4B | no disponible | Safetensors BF16 | Apache 2.0 | Menor seguridad (64,7), mayor rechazo (12,9) |
| Otros modelos safetensors/Tenstix comparables | no disponible | no disponible | no disponible | no disponible | No se encontran alternativas en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos: no se documentan en la informacion disponible; el modelo base hereda los sesgos de Qwen3-4B.
- Alucinacion: no se publican tasas de alucinacion; la cuantizacion a 4 bits introduce deriva adicional (KL media 0,067216 frente a 0,001148 en 8 bits).
- Idiomas: solo `en` y `ko`; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de ventana no se especifica en la informacion disponible; los benchmarks de Blackhole miden `d4096`, lo que sugiere soporte al menos hasta 4096 tokens, sin confirmacion explicita.
- Precisión: en `bfp4-packed` la decodificacion codiciosa no es identica al BF16 (31+1/32), lo que puede afectar tareas sensibles como matematicas o codigo.
- Hardware: no es ejecutable en GPUs NVIDIA/AMD ni con llama.cpp, vLLM, TGI u Ollama segun la informacion disponible; requiere `tensix-runner` y chips Tenstorrent.
- Escalado: mas chips no implica siempre mas velocidad (por ejemplo, `bfp4` en TP2 rinde 154,38 tokens/s frente a 146,30 en TP4), por lo que el particionado debe validarse.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el `NOTICE` y la licencia; la nomenclatura Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc., y este repo es un proyecto comunitario independiente.
- Proyecto con pocas descargas (27) y sin likes: no hay evidencia de adopcion en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B (original): https://huggingface.co/Qwen/Qwen3-4B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Articulo referenciado (arXiv 2510.14276): https://arxiv.org/abs/2510.14276
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix/tree/main/BENCHMARKS.md
