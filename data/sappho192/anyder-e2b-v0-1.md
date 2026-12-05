# sappho192/anyder-e2b-v0.1

## Resumen

Anyder E2B v0.1 es un modelo de traducción multilingüe especializado, desarrollado por sappho192, que cubre 20 direcciones de traducción entre japones, coreano, ingles, aleman y frances. Se construye sobre `google/gemma-4-E2B` en version solo texto (con las torres de audio y vision podadas) y se distribuye exclusivamente como GGUF cuantizado (`imatrix Q5_K_M` para el transformer y `Q4_0` para los embeddings por capa PLE), con un tamano de 2,80 GiB.

El modelo forma parte de la familia Anyder v0.1, que incluye tres niveles: Light (1B, 1,00 GiB), Balanced (este E2B, 2,80 GiB, opcion por defecto) y Quality (E4B, 5,07 GiB). Su proposito principal es la traduccion de chat coloquial y jerga de MMO, en concreto para el traductor de partidas de Final Fantasy XIV llamado IronworksTranslator. Destaca por su control de registro del habla coreana en 8 estilos (76/80, 95,0%) y por su bajo consumo de VRAM (~2,2 GB en total, ~1,73 GiB de pesos activos en modo GameSafe).

Con 4.628.569.635 parametros totales y licencia Apache 2.0, es relevante ahora porque ofrece calidad cercana a un modelo de 4B en un artefacto que cabe en GPUs de consumo modestas, con decodificacion greedy estable (0 fallos en 310 pruebas de la suite de 7 puertas) y soporte de glosario y contexto en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (texto solo, torres de audio y vision podadas) con modulo PLE (per-layer embeddings) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (valor recomendado en el comando de ejemplo de llama-server) |
| Tipos de cuantizacion | `imatrix Q5_K_M` (transformer) + `Q4_0` (PLE); pesos BF16 en el backbone de entrenamiento |
| Idiomas soportados | ja, ko, en, de, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero `anyder-e2b-v0.1.Q5_K_M.gguf`, 3.011.133.152 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B` en version solo texto, con las torres de audio y vision eliminadas. Sobre ese backbone se aplica una receta de destilacion y ajuste: backbone puro BF16 sin NF4, PLE cuantizado a `Q4_0` de forma bit-exacta en CPU, y un LoRA de 9 modulos que incluye `per_layer_input_gate` y `per_layer_projection`. El entrenamiento combina destilacion dispersa Top-16 con replay de entropia cruzada `CJK↔EU` bajo scheduler WSD (`wsd_sqrt`), seguido de un WSD Decay Soup (50%+75%+100%) y una fase final de alineacion on-policy CPO-SimPO (`a70`) sobre BF16 puro con PLE `Q4_0` en CPU.

La cuantizacion final es `BF16 -> imatrix Q5_K_M`, calibrada con el formato exacto `gemma4-pt` y una mezcla de 75% FFXIV y 25% general/coloquial, mas `Q4_0` en los embeddings por capa (`per_layer_token_embd.weight`). El prompt es de completacion plana, sin plantilla de chat, con etiquetas opcionales `Style:`, `Glossary:` y `Context:` y sin espacio final tras `{Target}:`. La decodificacion recomendada es greedy (temperature 0.0, top_k 1, top_p 1.0, repeat_penalty 1.0, frequency_penalty 0.30, repeat_last_n 16) con stops `<end_of_turn>`, `<eos>` y `</s>`.

## Capacidades

- Traduccion en 20 direcciones entre ja, ko, en, de y fr, con 31,42 spBLEU y 87,60 COMET-22 en FLORES+ (4.000 frases, sin solapamiento con devtest ni WMT24++).
- Control de registro del habla coreana en 8 estilos mediante `Style:`: 하십시오체, 해요체, 애교 존댓말, 반말, 해라체,하게체, 하오체 y 고어체 (76/80, 95,0%; 10/10 en 고어체 arcaico).
- Traduccion de jerga coloquial y de MMO (草, ノ, どんまい, no salt, stack on marker, 바닥 장판, etc.) con 30,13 spBLEU y cero falsos disparadores en prosa no jugona (0/18).
- Glosario en tiempo de ejecucion mediante `Glossary:` (24/24 en combinacion conjunta Style + Glossary; 8/8 en intercambios contrafactuales; 0/25 inserciones distractoras).
- Desambiguacion contextual mediante `Context:` (13/16, 5/8 pares).
- Estabilidad de decodificacion: 0/310 fallos en la suite de 7 puertas (sin bucles, sin fugas de etiquetas, sin fugas de script o palabra).
- No soporta tool calling, function calling, agentes, vision ni audio (torres podadas).
- Capacidades multilingues limitadas a los cinco idiomas indicados.

## Casos de uso

- Traduccion de chat de Final Fantasy XIV en tiempo real: integrado en IronworksTranslator, el modelo traduce lineas de chat japones, coreano, ingles, aleman y frances con jerga de MMO y bajo consumo de VRAM (~2,2 GB), adecuado para PCs de juego con GPU modesta.
- Traduccion con control de registro en coreano: en localizacion de dialogos o subtitulos, la etiqueta `Style:` permite generar la misma frase en 반말, 해요체 o 고어체 segun el personaje o la escena, con 76/80 de acierto.
- Localizacion de videojuegos con glosario de terminos propios: la etiqueta `Glossary:` fija traducciones de nombres de lugares y objetos (por ejemplo, Limsa Lominsa => 림사 로민사) y garantiza consistencia terminologica en lotes grandes.
- Traduccion de conversaciones multi-turno con contexto: la etiqueta `Context:` permite resolver pronombres y referencias en dialogos encadenados, util en herramientas de mensajeria o soporte con historial.
- Traduccion de prosa general entre pares CJK y europeos: con 31,42 spBLEU en FLORES+ y 0,100% de fallos de estabilidad, sirve para pipelines de traduccion de documentacion o articulos entre los cinco idiomas.
- Despliegue en CPU o GPU de gama baja mediante llama.cpp: el fichero GGUF de 2,80 GiB requiere ~3,4 GB de RAM en CPU y ~2,2 GB de VRAM en GPU, lo que permite ejecutarlo en portatiles y equipos sin acelerador dedicado.
- Traduccion de mensajeria de jugadores con jerga: cubre abreviaturas y slang (草, ノ, no salt, stack on marker) con cero falsos positivos en texto no jugon, adecuado para moderacion o assistencia en comunidades de gaming.

## Benchmarks y rendimiento

Resultados sobre el GGUF de distribucion con decodificacion greedy (Step 0):

| Benchmark | Anyder 1B v0.1 (Q8_0) | Anyder E2B v0.1 (Q5_K_M) | Anyder E4B v0.1 (Q6_K) |
|---|---:|---:|---:|
| Tamano | 1,00 GiB | 2,80 GiB | 5,07 GiB |
| FLORES+ spBLEU (todas 20 / no-EN-12) | 30,78 (25,71) | 31,42 (26,86) | 33,22 (28,72) |
| FLORES+ COMET-22 / Kiwi-XL | 87,24 / 75,97 | 87,60 / 76,90 | 88,21 / 77,96 |
| Gate 7 spBLEU / COMET-22 | 23,26 / 79,85 | 30,13 / 83,62 | 32,25 / 83,69 |
| 8-Way Style / S+G / Context | 72/80 / 24/24 / 10/16 | 76/80 / 24/24 / 13/16 | 74/80 / 24/24 / 13/16 |

Estabilidad y seguridad (modelo de distribucion):

| Benchmark | Fallos / Total | Notas |
|---|---:|---|
| Suite de 7 puertas conductual y coloquial | 0 / 310 | 0 bucles, 0 fugas de etiquetas, 0 fugas de script o palabra |
| Gate 7 guardia de falsos disparadores de polisemia | 0 / 18 | Cero sobreactivacion de slang en prosa ordinaria |
| Gate 7 trampas literales de slang | 1 / 94 | Reducido desde 6/94 en la linea base inicial |
| FLORES+ 20 direcciones (4.000 frases) | 4 / 4.000 (0,100%) | 2 bucles, 2 LID |

## Requisitos de hardware

- VRAM estimada: ~2,2 GB en total; ~1,73 GiB de pesos activos en modo GameSafe.
- RAM estimada en CPU: ~3,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2,5 GB de VRAM libre; se ejecuta con `-ngl 99` en llama.cpp. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y similares con 4 GB o mas.
- Opciones de despliegue: llama.cpp / llama-server (requiere build con soporte Gemma 4 `gemma4` PLE) y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., siempre que soporte gemma4 PLE). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES+ spBLEU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anyder 1B v0.1 | no disponible | no disponible | 30,78 | Apache 2.0 | GGUF `Q8_0`, 1,00 GiB |
| Anyder E2B v0.1 | 4.628.569.635 | 2048 | 31,42 | Apache 2.0 | GGUF `Q5_K_M`, 2,80 GiB |
| Anyder E4B v0.1 | no disponible | no disponible | 33,22 | Apache 2.0 | GGUF `Q6_K`, 5,07 GiB |

Las tres variantes comparten familia, licencia y esquema de prompt. El E2B equilibra calidad y tamano; el E4B mejora spBLEU (33,22 frente a 31,42) a costa de casi duplicar el tamano; el 1B reduce el artefacto a 1,00 GiB con perdida de calidad en jerga (Gate 7 spBLEU 23,26 frente a 30,13). No se dispone de comparacion con modelos de traduccion externos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en traduccion: no es un modelo de chat general ni soporta tool calling, agentes, vision ni audio.
- Ventana de contexto corta: el ejemplo de despliegue usa 2048 tokens; los dialogos o documentos largos deben trocearse.
- Idiomas limitados a ja, ko, en, de y fr; no cubre otras lenguas.
- Prompt de completacion plana sin plantilla de chat: un uso con formato conversacional puede degradar la calidad.
- Requiere una build de llama.cpp con soporte Gemma 4 PLE; runtimes sin ese soporte no cargaran el modelo.
- Riesgo de alucinacion y de traduccion literal en jerga no vista: la propia model card reporta 1/94 trampas literales y 4/4.000 fallos de estabilidad (2 bucles, 2 LID) en FLORES+.
- Sesgos no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B` (Gemma suele tener terminos propios de uso); no se detalla en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sappho192/anyder-e2b-v0.1
- Variante Light: https://huggingface.co/sappho192/anyder-1b-v0.1
- Variante Quality: https://huggingface.co/sappho192/anyder-e4b-v0.1
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- IronworksTranslator: https://github.com/sappho192/IronworksTranslator
