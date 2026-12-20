# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una version cuantizada para hardware Tenstorrent Tensix del modelo Qwen3-4B-SafeRL, un Qwen3-4B ajustado con aprendizaje por refuerzo para mejorar su robustez frente a prompts daninos o adversariales. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y redistribuye los pesos del modelo base en formato de tiles Tensix con cuantizacion en bloque de punto flotante (`bfloat4_b` y `bfloat8_b`).

El modelo resuelve un problema concreto: ejecutar un LLM de 4.000 millones de parametros sobre aceleradores Tenstorrent (arquitectura Blackhole, por ejemplo TT-QuietBox 2) con pesos ya empaquetados en el formato nativo de la matriz Tensix, evitando conversion en tiempo de carga. Se ofrecen dos variantes en carpetas separadas: `bfp4-packed` (decoder en 4 bits, 3,612 GB empaquetados, KL media de 0,067216 frente a BF16) y `bfp8-packed` (decoder en 8 bits, 5,428 GB, KL media de 0,001148). La cuantizacion solo afecta al decoder; el resto de tensores permanece en BF16.

Es relevante ahora porque el ecosistema de inferencia sobre silicio no-GPU de Tenstorrent esta creciendo y este tipo de artefactos pre-cuantizados reduce la friccion de despliegue. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B), pesos en tiles Tensix con cuantizacion en bloque de punto flotante |
| Parametros totales | No disponible (el recuento de parametros de la ficha no esta verificado; no se debe inferir el tamano de pesos a partir de el) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (decoder) y `bfloat8_b` (decoder); resto de tensores en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desmpaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only denso de la familia Qwen3. Sobre esa base, Qwen3-4B-SafeRL aplica aprendizaje por refuerzo con una funcion de recompensa hibrida que optimiza tres objetivos simultaneos: maximizacion de seguridad (penaliza contenido inseguro detectado por Qwen3Guard-Gen-4B), maximizacion de utilidad (recompensa respuestas genuinamente utiles evaluadas por WorldPM-HelpSteer2) y minimizacion de rechazos (penaliza negativas innecesarias tambien identificadas por Qwen3Guard-Gen-4B). El objetivo declarado es evitar que el modelo caiga en rechazos genericos y evasivos como estrategia de seguridad.

La capa especifica de este repositorio es la cuantizacion para Tenstorrent Tensix. Xylolabs aplica cuantizacion en bloque de punto flotante (block floating point) mediante su herramienta `tensix-bfp-gptq`, generando tiles `bfloat4_b` y `bfloat8_b` para el decoder y manteniendo el resto de tensores en BF16. Los pesos se almacenan empaquetados y pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack`. La fidelidad se mide con KL divergence frente a BF16 sobre 16.240 posiciones en ingles y coreano (texto plano y plantilla de chat).

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento con modo de pensamiento (think) y modo sin pensamiento (non-think), heredado de Qwen3.
- Generacion de codigo y resolucion de problemas matematicos (se reportan resultados en AIME25, LCB-v6 y GPQA para el modelo base).
- Alineacion de seguridad reforzada frente a prompts daninos o adversariales, con menor tasa de rechazos que el modelo base.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).
- Ejecucion nativa sobre aceleradores Tenstorrent Tensix (Blackhole) mediante `tensix-runner`, con soporte de decodificacion greedy, decodificacion trazada (traced decode) y paralelismo tensor (TP2/TP4 con `FABRIC_1D_RING`).
- No se documenta soporte de tool calling, function calling ni capacidades multimodales en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: cargar directamente `bfp4-packed/` o `bfp8-packed/` con `tensix-runner` para servir generacion de texto en TT-QuietBox 2 sin conversion previa de pesos, aprovechando que los tiles ya estan en el formato nativo de la matriz Tensix.
- Asistentes conversacionales con requisitos de seguridad: el ajuste SafeRL reduce la tasa de respuestas inseguras (86,5 frente a 47,5 en Safety Rate Qwen3-235B en modo non-think) manteniendo utilidad, adecuado para chatbots orientados al publico.
- Inferencia de bajo consumo energetico: en modo `bfp4-packed` con un solo chip se miden 74,5 W y 0,622 J/token en decodificacion, lo que permite despliegues con restricciones termicas o de energia.
- Evaluacion comparativa de cuantizacion: usar las dos carpetas (`bfp4` y `bfp8`) para medir el compromiso entre tamano (3,612 GB frente a 5,428 GB) y fidelidad (KL 0,067 frente a 0,001) en tareas propias.
- Prototipado de pipelines de inferencia en entornos sin GPU: sustituir GPUs por aceleradores Tensix en pruebas de concepto de generacion de texto en ingles y coreano.
- Escalado con paralelismo tensor: desplegar en configuraciones de 2 o 4 chips (TP2/TP4) para aumentar throughput (170,65 tokens/s en `bfp4-packed` con 2 chips frente a 119,87 con 1 chip en regimen estable).
- Validacion de seguridad en produccion: emplear el modelo como componente de un sistema con filtros de seguridad, aprovechando su comportamiento de rechazo reducido (5,3 en Refusal WildGuard en non-think) para no degradar la experiencia del usuario.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (datos de la model card del modelo base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (Winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento de la version cuantizada en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp4-packed/` | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| `bfp4-packed/` | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| `bfp8-packed/` | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| `bfp8-packed/` | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

La decodificacion greedy coincide con Transformers en 32/32 casos con `bfp8-packed` (1, 2 y 4 chips, PCC minimo por capa >= 0,999975) y en 31+1/32 casos con `bfp4-packed`.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (por ejemplo TT-QuietBox 2 con p300c de 180 W TDP). No se documenta soporte para GPU convencionales.
- Tamano de pesos empaquetados: 3,612 GB (`bfp4-packed/`) y 5,428 GB (`bfp8-packed/`), segun la model card.
- VRAM estimada: no disponible (el despliegue es sobre memoria de Tensix, no sobre VRAM de GPU).
- GPU recomendadas: no disponible; el repositorio esta orientado a silicio Tenstorrent.
- Cabe en consumer GPU: no disponible; no se documenta ejecucion en GPU de consumo.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq` para desempaquetar a BF16; descarga con `hf download`.
- Latencia y throughput: ver tabla de benchmarks anterior. En regimen estable, `bfp4-packed` alcanza 119,87 tokens/s con 1 chip y 170,65 tokens/s con 2 chips; `bfp8-packed` alcanza 87,60 tokens/s con 1 chip y 134,66 tokens/s con 2 chips. El consumo por token oscila entre 0,622 J/tok (bfp4, 1 chip) y 1,555 J/tok (bfp8, 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | `bfloat4_b` / `bfloat8_b` en tiles Tensix | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3-4B-SafeRL | No disponible | No disponible | BF16 (original) | Apache 2.0 | GPU / CPU genericos |
| Qwen/Qwen3-4B | No disponible | No disponible | BF16 (original) | Apache 2.0 | GPU / CPU genericos |

La diferencia clave frente a Qwen3-4B-SafeRL original es el formato de pesos (tiles Tensix cuantizados frente a BF16 estandar) y el hardware objetivo (Tensix frente a GPU/CPU). Frente a Qwen3-4B, el ajuste SafeRL mejora la seguridad (86,5 frente a 47,5 en Safety Rate Qwen3-235B en non-think) con una ligera perdida en algunas tareas de razonamiento (AIME25 18,2 frente a 19,1 en non-think).

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce una divergencia medible frente a BF16 (KL media de 0,067216 sobre 16.240 posiciones), mayor que la de `bfloat8_b` (0,001148); en `bfp4-packed` la coincidencia greedy con Transformers es 31+1/32 frente a 32/32 en `bfp8-packed`.
- La cuantizacion solo cubre el decoder; el resto de tensores permanece en BF16, por lo que el ahorro de memoria es parcial.
- Idiomas soportados limitados a ingles y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- No se dispone de datos de benchmarks del modo Think para Qwen3-4B-SafeRL en la informacion proporcionada.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Requiere hardware Tenstorrent Blackhole y la herramienta `tensix-runner` (commit `ce67aea` o posterior); no hay soporte documentado para GPU convencionales, lo que limita su portabilidad.
- Riesgo de alucinacion inherente a modelos de 4.000 millones de parametros; el ajuste de seguridad reduce respuestas daninas pero no elimina el riesgo.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las obligaciones de atribucion y el archivo `NOTICE` del repositorio.
- El modelo base Qwen3-4B-SafeRL puede presentar sesgos heredados del entrenamiento de Qwen3-4B; no se documentan analisis de sesgo especificos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Qwen3Guard Technical Report: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Paper referenciado (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
