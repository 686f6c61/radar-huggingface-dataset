# wolframko/Strelka-S1-30M

## Resumen

Strelka-S1-30M es un adaptador LoRA bimodal de 29,50 MiB en FP16 desarrollado por Roman Khomutov (Winvestor & DSTU) y Artem Parshin (DSTU), publicado por el usuario `wolframko` en Hugging Face. Se acopla sobre el backbone multimodal `Qwen/Qwen4-35B-A3B` (3B parámetros activos) mantenido estrictamente congelado, y su objetivo es convertir un servidor de chat abierto que ya sirve ese modelo en un sistema capaz de emitir decisiones calibradas de una sola pasada (`noul`, `choice`, `score`, `ranking`) y grounding espacial de cajas delimitadoras (`box`) con `output_tokens = 0`.

El diseño responde a un patrón conocido como System-One: en lugar de generar cadenas de razonamiento largas, el adaptador activa atención bidireccional en las 8 capas de atención completa superiores y produce una lectura calibrada de 255 vías, todo ello sin coste añadido en el tráfico de chat normal (`kjev = 0`, 0,000 ms de sobrecoste y salida bit-exacta). Su relevancia actual reside en que compite con modelos especializados independientes de 27B con una huella de 56 veces menos VRAM que esos modelos, y en que aborda tareas de computer-use y grounding de interfaz gráfica (ScreenSpot-v2, Ubuntu AT-SPI, A2UI) con rendimiento competitivo.

La información disponible procede de la model card del autor, que incluye un paper técnico, y no dispone de descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador BiTop-LoRA sobre backbone Qwen4-35B-A3B; 56 LoRA FP16 (r=64, alpha=128) en las 8 capas de atención completa superiores |
| Parametros totales | 30.930.848 bytes en disco (29,50 MiB); el backbone Qwen4-35B-A3B subyacente no se detalla en número total de parámetros en la información disponible |
| Parametros activos | 3B activos en el backbone Qwen4-35B-A3B (no aplica al adaptador, que es denso) |
| Longitud de contexto | No disponible de forma explícita para el adaptador; `re2_max_tok=1024` para el modo de atención bidireccional (`kjev=1`) |
| Tipos de cuantizacion | No aplica al adaptador (FP16); el backbone MoE se ha probado en BF16, FP8-MoE (`float8_e4m3fn`) y 4-bit `Q4_G128`-MoE |
| Idiomas soportados | ruso, inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible explícitamente; el adaptador se describe como artefacto LoRA FP16 de 29,50 MiB que se acopla a Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador se describe como una combinación **BiTop-LoRA** con conmutador de atención bidireccional en las 8 capas de atención completa superiores del backbone (`[11, 15, 19, 23, 27, 31, 35, 39]`) y una lectura calibrada de 255 vías. Cada capa lleva dos proyecciones LoRA de rango 64, lo que suman 56 matrices LoRA en total. Además, el adaptador puede activar un modo no causal denso (atención bidireccional SDPA) en esas 8 capas cuando se invoca con `kjev=1` y un límite de tokens de `re2_max_tok=1024`, permitiendo grounding de cajas y decisiones de una sola pasada.

En cuanto al entrenamiento, la tarjeta menciona un método de calibración con función de puntuación estrictamente propia (`eps=0`, `NLL + Brier`), destilación de un modelo de 27B con puerta `Gold-Gated` `[orig+rev]`, caja con `tau` desacoplado, consistencia por divergencia Jensen-Shannon por pares, y *souping* en espacio de pesos sobre validación limpia con temperatura plegada linealmente. Los datasets citados son `mlfoundations-cua-dev/easyr1-103k-4MP-jedi-ui-vision-gta1-data`, `gui-wm/spine`, `HongxinLi/ScreenSpot_v2` y `merionum/ru_paraphraser`. No se detalla el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de decisiones calibradas en una sola pasada con tipos `noul`, `choice`, `score`, `ranking` y `box`, con `output_tokens = 0`.
- Grounding espacial de cajas delimitadoras de cuatro aristas (`box`) para interfaces gráficas.
- Reasoning multimodal sobre capturas de pantalla e interfaces de escritorio, orientado a computer-use.
- Soporte bilingüe ruso-inglés, con evaluación específica T1-RU en la tarjeta.
- Modo de atención bidireccional conmutable (`kjev=1`) para tareas de grounding y decisiones.
- Compatibilidad con el ecosistema Qwen4-35B-A3B: reutiliza el servidor de chat existente sin penalización de latencia cuando está desactivado.
- Capacidades A2UI (Agent-to-UI) y de recuperación/seguridad en takeover, según la evaluación de 180 elementos reportada.
- No se mencionan capacidades explícitas de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- **Grounding de elementos de interfaz en automatización RPA**: el adaptador devuelve cajas delimitadoras de botones, campos de texto e iconos de una sola pasada (`box`, `output_tokens = 0`), lo que permite a un sistema RPA localizar el objetivo en una captura de pantalla sin generar razonamiento textual, con 95,62% de ClickAcc en ScreenSpot-v2 según la tarjeta.
- **Agentes computer-use sobre escritorio Linux**: con 65,83% de precisión en Ubuntu AT-SPI sobre aplicaciones no vistas (`vs_code`, `thunderbird`, `vlc`), el adaptador se puede enchufar a un servidor existente de Qwen4-35B-A3B para guiar clics y tecleo en entornos reales sin añadir un segundo modelo.
- **Decisión calibrada de opciones en pipelines de clasificación**: los tipos `choice` y `ranking` permiten sustituir un clasificador supervisado por una llamada al adaptador que reutiliza el backbone y mantiene el mismo servidor, útil para triaje de tickets o enrutado de consultas con ECE de 0,0177 (`eval_600`).
- **Scoring y ranking en búsqueda semántica o recommender**: con calibración por `score` y consistencia de orden de opciones inferior al 1,4% fuera de MMLU-Pro, encaja en sistemas que necesitan puntuaciones comparables entre sí (Brier/NLL propios), como ranking de candidatos en un ATS o re-ranking en un motor documental.
- **Servidor dual chat + decisión sin coste**: como el modo `kjev=0` añade 0,000 ms y produce salida bit-exacta, un servicio de chat puede alternar entre `Qwen4-35B-A3B` puro y decisiones calibradas del adaptador sin duplicar VRAM (29,50 MiB adicionales frente a 51,96 GiB de un modelo standalone 27B).
- **Seguridad y recuperación de *takeover* en agentes**: la evaluación de 180 ítems de Octopus A2UI + Takeover alcanza 100,0% (Brier 0,010), lo que lo hace apto para compuertas de seguridad previas a la acción en un agente de interfaz.
- **Localización multilingüe de interfaz en apps rusas/inglesas**: el soporte bilingüe y el entrenamiento con `merionum/ru_paraphraser` permiten usar el adaptador en un producto de escritorio ruso que necesite señalar elementos en UI en ambos idiomas, sin recurrir a un VLM dedicado.

## Benchmarks y rendimiento

Resultados de la evaluación de jueces *held-out* de diez conjuntos, extraídos de la model card:

| Modelo | Tamaño extra | eval_600 | ECE ↓ | T1-RU | 5-Suite | Flips ↓ | RedTeam |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (congelado) | 0 MiB | 68,94 | 0,1555 | 53,52 | 40,19 | 19,74% | 93,33% |
| T-Decision-1-27B (standalone) | 51,96 GiB | 88,73 | 0,0302 | 64,48 | 67,59 | 5,13% | 96,67% |
| **Strelka-S1-30M (FP8-MoE)** | **29,50 MiB** | 86,96 | **0,0177** | **69,22** | **87,32** | 8,21% | 93,33% |

Resultados de grounding de interfaz:

| Benchmark | Elementos | Sin adaptador | Strelka-S1-30M | Delta |
|---|---:|---:|---:|---:|
| ScreenSpot-v2 Overall | 160 | 65,62% ClickAcc | **95,62%** | +30,00 |
| Ubuntu AT-SPI no visto | 240 | 62,92% | 65,83% | +2,91 |
| Octopus A2UI + Takeover | 180 | 97,28% | **100,0%** | +2,72 |

Ablaciones de profundidad, calibración y precisión (extracto):

| Eje | Configuración | Tamaño | eval_600 | 5-Suite |
|---|---|---:|---:|---:|
| Profundidad | 8L Bidir QSA (Strelka-S1-30M) | 29,5 MiB | 86,96 | 87,32 |
| Profundidad | Habilitación total (40L, gate) | 94,8 MiB | 85,71 | 86,55 |
| Calibración | Label Smooth (sin KD) | 29,5 MiB | 86,86 | 87,18 |
| Precisión | BF16 MoE (referencia) | 64,4 GiB | 86,00 | - |
| Precisión | 4-bit Q4_G128-MoE | 17,1 GiB | 84,29 | - |

No se reportan resultados de MMLU, HumanEval o GSM8K en la información disponible; las métricas propias son `eval_600`, ECE, T1-RU, 5-Suite, Flips y RedTeam.

## Requisitos de hardware

- **VRAM del adaptador**: 29,56 MiB adicionales sobre el backbone, según la tarjeta (1.760 veces menor que un 27B standalone).
- **Backbone**: Qwen4-35B-A3B en BF16 ocupa 64,4 GiB de MoE; en FP8-MoE 32,2 GiB; en 4-bit `Q4_G128`-MoE 17,1 GiB. La referencia principal del paper usa FP8-MoE.
- **GPU recomendadas**: cualquier GPU con capacidad para el backbone; el paper reporta kernels `sm_86` en RTX 3090, y en la figura 4 se mencionan aceleraciones para Blackwell (no se detallan cifras en la información textual).
- **Cabe en GPU consumer**: sí, siempre que el backbone Qwen4-35B-A3B cuantizado a 4 bits (17,1 GiB MoE) entre en la GPU; el adaptador es despreciable.
- **Despliegue**: se integra en servidores de Qwen4-35B-A3B (vLLM/TGI según el servidor del backbone, no confirmado explícitamente en la tarjeta); el adaptador LoRA se puede servir junto al backbone. No se mencionan llama.cpp, Ollama ni formatos GGUF.
- **Latencia**: sobre RTX 3090 `sm_86` con `T=512`, el kernel del adaptador añade 20,68 ms (8,67 ms de LoRA y 12,01 ms de la atención bidireccional GQA warp-tiled) cuando está activo (`kjev=1`); 0,000 ms cuando está desactivado (`kjev=0`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (eval_600 / 5-Suite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Strelka-S1-30M** | 29,50 MiB extra sobre 35B-A3B | `re2_max_tok=1024` para atención bidir. | 86,96 / 87,32 | Apache-2.0 | HF (0 descargas al consultar) |
| T-Decision-1-27B | 27B standalone | No disponible | 88,73 / 67,59 | No disponible | No disponible |
| Qwen4-35B-A3B congelado | 35B totales, 3B activos | No disponible | 68,94 / 40,19 | No disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |

La comparativa sólo cubre los tres modelos presentes en la información. No se han encontrado otras alternativas de adaptador calibrado sobre Qwen4-35B-A3B en la información disponible.

## Limitaciones y advertencias

- La contextualización de los resultados está acotada al `re2_max_tok=1024` para atención bidireccional; no se documenta longitud de contexto efectiva más allá de ese límite en la información disponible.
- La licencia Apache-2.0 es permisiva para uso comercial, pero la model card no detalla las condiciones del backbone `Qwen4-35B-A3B` subyacente, que podrían restringir el uso comercial combinado.
- El adaptador está entrenado para salidas de decisión multietiqueta y cajas; no está orientado a generación libre de texto y puede degradar la calidad del chat si se activa el modo bidireccional en tráfico conversacional.
- Las métricas se reportan con una partición de test *hash-deduplicada* confirmada por el autor; aun así, no hay validación externa independiente publicada en la información disponible.
- El modelo declara solo ruso e inglés; no se documenta rendimiento en otros idiomas.
- La evaluación Ubuntu AT-SPI sobre aplicaciones no vistas muestra un delta modesto (+2,91 puntos) y Brier 0,258, lo que indica calibración moderada en entornos reales fuera de distribución.
- ECE de `eval_600` en FP8-MoE (0,0177) y en BF16 (0,0135) difieren; en producción se debe revalidar la calibración tras cambiar de precisión.
- El repo es muy reciente (creado 2026-12-10) y no presenta descargas ni likes; no hay evidencia de uso en producción en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Strelka-S1-30M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper técnico (PDF): `paper/strelka_paper.pdf` en el repositorio del modelo
- Paper corto (Markdown): `paper/strelka_paper.md` en el repositorio del modelo
- Figura de arquitectura: `assets/fig1_architecture.png`
- Datasets citados en la tarjeta: `mlfoundations-cua-dev/easyr1-103k-4MP-jedi-ui-vision-gta1-data`, `gui-wm/spine`, `HongxinLi/ScreenSpot_v2`, `merionum/ru_paraphraser`
