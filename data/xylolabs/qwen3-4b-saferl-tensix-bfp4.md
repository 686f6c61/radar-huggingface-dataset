# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una cuantizacion en bloque de punto flotante (block floating point) del modelo Qwen3-4B-SafeRL, publicada por Xylolabs para ejecutarse sobre los aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo original es una variante alineada en seguridad de Qwen3-4B, entrenada con aprendizaje por refuerzo usando Qwen3Guard-Gen como senal de recompensa, con el objetivo de reducir respuestas daninas sin caer en rechazos sistematicos.

La relevancia de esta publicacion es de infraestructura: no es un modelo nuevo, sino una conversion de pesos a los formatos nativos de tile `bfloat4_b` y `bfloat8_b` de Tenstorrent, empaquetados en dos carpetas separadas (`bfp4-packed/` y `bfp8-packed/`). Esto permite ejecutar el modelo en hardware Tensix mediante la herramienta `tensix-runner`, algo que hasta ahora requeria convertir pesos desde formatos estandar como safetensors/BF16.

El resultado son ficheros de 3,612 GB (bfp4) y 5,428 GB (bfp8) que se cargan directamente en el stack `tt-metal`/`ttnn`, con metricas de divergencia (KL media frente a BF16) y rendimiento medidas por el autor en Blackhole p300c, tanto en una como en dos y cuatro chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, familia Qwen3) |
| Parametros totales | 4B (heredados del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point, 4 bits) y `bfloat8_b` (block floating point, 8 bits), como tiles Tensix empaquetados |
| Idiomas soportados | ingles y coreano (segun la metadata del repo) |
| Licencia | Apache 2.0 (declarada por el modelo base; cambios documentados en NOTICE) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`); decoder en `bfloat4_b` o `bfloat8_b`, resto de tensores en BF16 |
| Tamano del repo | 7,5 GB |
| Pipeline | text-generation |
| Libreria | transformers (metadata), ejecucion via `tensix-runner` y `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer decoder-only de 4.000 millones de parametros. La parte especifica de esta publicacion es el proceso de cuantizacion: los pesos del decoder se convierten a formatos block-floating-point propietarios del hardware Tensix (`bfloat4_b` con bloques de 4 bits y `bfloat8_b` con 8 bits), mientras que el resto de tensores permanecen en BF16. Cada formato se distribuye en su propia carpeta y puede desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq`.

En cuanto al entrenamiento del modelo base, Qwen3-4B-SafeRL aplica aprendizaje por refuerzo con una recompensa hibrida que optimiza tres objetivos simultaneamente: maximizacion de seguridad (penalizacion de contenido peligroso detectado por Qwen3Guard-Gen-4B), maximizacion de ayuda (evaluada por WorldPM-HelpSteer2) y minimizacion de rechazos innecesarios (tambien detectada por Qwen3Guard-Gen-4B). El objetivo declarado es evitar que el modelo adopte un comportamiento evasivo por defecto. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la longitud de contexto de Qwen3-4B.

## Capacidades

- Generacion de texto y conversacion multilingue (ingles y coreano declarados).
- Razonamiento en dos modos: el modelo base Qwen3-4B-SafeRL distingue entre modo Non-Think y modo Think; la model card solo reporta resultados detallados para Non-Think.
- Resolucion de problemas matematicos de competicion (AIME25).
- Generacion de codigo y problemas de programacion competitiva (LCB-v6).
- Razonamiento cientifico de nivel posgrado (GPQA).
- Alineacion de seguridad reforzada frente a prompts daninos o adversariales, con menor tasa de rechazo que el Qwen3-4B original.
- Ejecucion en hardware Tensix (Blackhole p300c) mediante `tensix-runner` v0.2.0 o superior, con soporte de decodificacion trazada y tensor parallelism (TP2/TP4 con `FABRIC_1D_RING`).
- No se documenta soporte de tool calling, agentes ni vision en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado en tiles Tensix nativos, por lo que se carga directamente en `tensix-runner` sobre Blackhole o Wormhole sin conversion previa. Es el caso de uso principal y el unico documentado con metricas de rendimiento.
- Asistentes conversacionales con requisitos de seguridad: al estar alineado con RL usando Qwen3Guard-Gen, es adecuado para entornos donde se requiere reducir respuestas daninas manteniendo una tasa de rechazo baja (5,3% en WildGuard frente al 12,9% del Qwen3-4B sin SafeRL).
- Evaluacion de eficiencia energetica en inferencia: la model card reporta consumo por token (0,622 J/tok en bfp4 con un chip, 0,816 J/tok en bfp8 con un chip), lo que permite comparar coste energetico en despliegues locales.
- Procesamiento de texto en ingles y coreano: el modelo declara ambos idiomas y las metricas KL se calcularon sobre 16.240 posiciones en ingles y coreano, lo que respalda su uso en aplicaciones bilingues.
- Razonamiento matematico y cientifico en entornos con recursos limitados: con 4B de parametros y cuantizacion a 4 bits, cabe en un unico chip Blackhole con 74,5 W de consumo en el caso bfp4.
- Generacion de codigo asistida en entornos on-premise sobre hardware Tenstorrent, aunque el rendimiento de generacion en bfp4 con un chip es de 114,62 tokens/s en tg128, adecuado para carga interactiva moderada.
- Investigacion en cuantizacion block-floating-point: los pares bfp4/bfp8 con KL media documentada (0,067216 y 0,001148) sirven como referencia para estudiar el impacto de la precision en modelos de 4B.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-SafeRL (heredados de la model card upstream), en modo Non-Think:

| Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |

Metricas de la cuantizacion (divergencia frente al modelo en BF16):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Decoder `bfloat4_b`, resto BF16 | 3,612 | 0,067216 |
| `bfp8-packed/` | Decoder `bfloat8_b`, resto BF16 | 5,428 | 0,001148 |

Fidelidad de la decodificacion greedy frente a Transformers: 32/32 coincidencias en `bfp8-packed` (1, 2 y 4 chips, con PCC minimo por capa >= 0,999975) y 31+1/32 en `bfp4-packed`.

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, frecuencias de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn` 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp4-packed/` | 2 | 7.742,77 | 154,38 | 128,83 | 170,65 | 125,4 | 0,735 |
| `bfp4-packed/` | 4 | 7.578,70 | 146,30 | 123,58 | 155,64 | 201,1 | 1,292 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |
| `bfp8-packed/` | 2 | 6.507,80 | 120,92 | 98,28 | 134,66 | 137,1 | 1,018 |
| `bfp8-packed/` | 4 | 7.259,44 | 131,29 | 113,51 | 142,89 | 222,2 | 1,555 |

## Requisitos de hardware

- El modelo esta pensado para hardware Tenstorrent Tensix (Blackhole y Wormhole) y se ejecuta con `tensix-runner` v0.2.0 o superior sobre `tt-metal`/`ttnn`.
- Un unico chip Blackhole p300c (180 W TDP) es suficiente para el modelo completo en bfp4 (74,5 W medidos) y en bfp8 (71,5 W medidos).
- Configuraciones soportadas y medidas: 1, 2 y 4 chips; con 2 chips se obtiene el mejor throughput en tg128 (154,38 tokens/s en bfp4, 120,92 en bfp8) y con 4 chips empeora el consumo por token.
- No se proporcionan datos de VRAM ni de ejecucion en GPU convencional (RTX, A100, H100). No hay informacion sobre despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: los valores de la tabla de benchmarks anteriores (pp512, tg128, d4096 y Steady) son las unicas medidas disponibles.
- El repositorio ocupa 7,5 GB, de los cuales 3,612 GB corresponden a `bfp4-packed/` y 5,428 GB a `bfp8-packed/`.
- Los pesos pueden desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`, aunque no se documenta el requisito de memoria resultante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Alineacion de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tensix-BFP4 (este) | 4B | no disponible | SafeRL con Qwen3Guard-Gen | Apache 2.0 | Hugging Face, ejecucion en Tensix |
| Qwen3-4B-SafeRL | 4B | no disponible | SafeRL con Qwen3Guard-Gen | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4B | no disponible | no | Apache 2.0 | Hugging Face |

No se dispone de datos de comparativas con otros modelos cuantizados para hardware Tenstorrent ni con cuantizaciones GGUF/AWQ equivalentes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion bfp4 introduce una divergencia notable: KL media de 0,067216 frente a 0,001148 en bfp8, y una coincidencia greedy de 31+1/32 frente a 32/32 en bfp8. Para aplicaciones sensibles a la fidelidad, bfp8 es la opcion recomendada.
- El modelo hereda los sesgos del Qwen3-4B original; la alineacion RL no elimina sesgos de genero, raza u otros, solo reduce la probabilidad de contenido danino.
- Riesgo de alucinacion presente, como en cualquier modelo de 4B; los benchmark disponibles no incluyen evaluaciones especificas de fidelidad factual en los formatos cuantizados.
- La model card solo detalla resultados en modo Non-Think; no hay datos del modo Think.
- Los idiomas declarados son ingles y coreano; el rendimiento en castellano u otros idiomas no esta evaluado.
- La licencia Apache 2.0 proviene del modelo base; la model card indica cambios documentados en NOTICE, que deben revisarse antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El soporte de ejecucion depende de `tensix-runner` v0.2.0 o superior y de `ttnn` 0.83.0 o compatibles; las versiones anteriores pueden no cargar los tiles empaquetados.
- El rendimiento con 4 chips es inferior en tg128 al de 2 chips (146,30 frente a 154,38 en bfp4), con un consumo por token casi el doble (1,292 frente a 0,735 J/tok); conviene dimensionar el despliegue en 1 o 2 chips.
- Las metricas de benchmarks del modelo base corresponden a una version de la model card upstream y pueden variar con el modelo concreto descargado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-tenstorrent-tensix/
- Repositorio de ejecucion `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL/blob/1b95ccb88cabaf284ffb6968719c40ae6cd4085b/README.md
- Informe tecnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Detector de seguridad Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Modelo de recompensa de ayuda WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Referencia arXiv: https://arxiv.org/abs/2510.14276
