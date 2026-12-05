# sappho192/anyder-e4b-v0.1

## Resumen

Anyder E4B v0.1 es un modelo de traducción multilingüe desarrollado por sappho192, distribuido en formato GGUF y afinado a partir de `google/gemma-4-E4B` (la variante de texto, con las torres de audio y visión podadas). Cubre 20 direcciones de traducción entre cinco idiomas (japonés, coreano, inglés, alemán y francés) y está orientado específicamente a la traducción de jerga coloquial y de videojuegos, en particular del MMORPG Final Fantasy XIV, para su integración en la herramienta IronworksTranslator.

Se trata de la variante de mayor calidad de la familia Anyder v0.1, que incluye tres niveles: Light (1B, 1,00 GiB en Q8_0), Balanced (E2B, 2,80 GiB en imatrix Q5_K_M) y Quality (este E4B, 5,07 GiB en imatrix Q6_K con PLE en Q4_0). El modelo base tiene 7.463.013.674 parámetros según los pesos en safetensors, aunque el artefacto publicado es una cuantización GGUF de 5,07 GiB.

Su relevancia radica en el enfoque: no es un traductor generalista, sino un modelo afinado con recetas específicas (LoRA de 9 módulos, destilación top-16, CPO-SimPO) para resolver problemas concretos de la traducción coloquial japonés-coreano-inglés, como la polisemia de la jerga, los registros de habla coreanos y la fidelidad de glosarios en textos largos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, variante E4B con PLE, torres de audio y vision podadas) |
| Parametros totales | 7.463.013.674 (pesos safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 2048`) |
| Tipos de cuantizacion | imatrix Q6_K (transformer) + Q4_0 (PLE, embeddings por capa) |
| Idiomas soportados | japones (ja), coreano (ko), ingles (en), aleman (de), frances (fr); 20 direcciones de traduccion |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo `anyder-e4b-v0.1.Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B` en su variante solo texto. La receta de entrenamiento descrita en la model card combina varias fases: un backbone puro en BF16 sin NF4, PLE (embeddings por capa) cuantizados en CPU a Q4_0 de forma bit-exacta, un LoRA de 9 modulos que incluye `per_layer_input_gate` y `per_layer_projection`, destilacion top-16 dispersa (Sparse Top-16 KD) y replay de entropia cruzada CJK↔EU bajo un scheduler WSD (`wsd_sqrt`). Posteriormente se aplica un WSD Decay Soup con mezcla al 50 %, 75 % y 100 %, seguido de un ajuste on-policy CPO-SimPO en BF16 puro con PLE Q4_0 en CPU (configuracion `a50`, con 0,0 % de TIM on-policy en el paso 0).

La cuantizacion final es imatrix Q6_K calibrada con el formato exacto `gemma4-pt`, con una mezcla del 75 % FFXIV y 25 % general y coloquial, y los embeddings por capa (`per_layer_token_embd.weight`) en Q4_0. El modelo usa un prompt de completacion plano, sin plantilla de chat, y requiere una build de `llama.cpp` con soporte para el PLE de Gemma 4.

## Capacidades

- Traduccion en 20 direcciones entre ja, ko, en, de y fr, con enfasis en fidelidad de jerga coloquial y de videojuegos.
- Manejo de jerga japonesa, inglesa y coreana de chat (`のーべん`, `草`, `どんまい`, `no salt`, `바닥 장판`, `힐미숙`) sin falsos positivos en prosa ordinaria.
- Control de estilo mediante la etiqueta `Style:` con soporte para los 8 registros de habla coreanos (`하십시오체`, `해요체`, `애교 존댓말`, `반말`, `해라체`, `하게체`, `하오체`, `고어체`).
- Restricciones de glosario mediante la etiqueta `Glossary:` (pares termino => traduccion).
- Desambiguacion por contexto conversacional mediante la etiqueta `Context:`.
- Preservacion de estructuras largas, incluidas clausulas parenteticas de NPC.
- Decodificacion greedy recomendada (temperatura 0,0, top_k 1) para maxima estabilidad.
- No soporta vision ni audio (torres podadas); es un modelo exclusivamente de texto.

## Casos de uso

- Traduccion en tiempo real de chat de Final Fantasy XIV: el modelo esta afinado con un 75 % de datos FFXIV y se integra en IronworksTranslator para traducir mensajes de jugadores entre japones, coreano e ingles, manejando jerga de raid y abreviaturas.
- Localizacion de videojuegos con glosario fijo: mediante la etiqueta `Glossary:` se pueden imponer terminos canonicos (por ejemplo, nombres de lugares o NPC) y mantener consistencia en todo el texto.
- Traduccion de dialogos con registro formal o arcaico: la etiqueta `Style:` permite generar coreano en `고어체` o `하십시오체`, util para narrativa historica o guiones.
- Atencion al cliente multilingue en comunidades de gaming: el modelo mantiene coherencia en conversaciones multi-turno usando `Context:` para resolver referencias ambiguas.
- Traduccion de documentacion tecnica entre aleman, frances e ingles: aunque el foco es coloquial, cubre las 20 direcciones y puede usarse para textos generales con COMET-22 de 88,21.
- Despliegue local en estaciones de trabajo sin GPU dedicada: el GGUF de 5,07 GiB corre en `llama.cpp` con aproximadamente 4,3 GB de VRAM o 5,9 GB de RAM, lo que permite traduccion offline en portatiles.
- Moderacion y analisis de chat multilingue: la deteccion de jerga y la estabilidad (0 fallos en 310 pruebas de comportamiento) lo hacen apto para preprocesar mensajes antes de otros sistemas.

## Benchmarks y rendimiento

Resultados publicados sobre el GGUF de envio con decodificacion greedy en el paso 0:

| Benchmark | Anyder 1B (Q8_0) | Anyder E2B (Q5_K_M) | Anyder E4B (Q6_K) |
|---|---:|---:|---:|
| Tamano | 1,00 GiB | 2,80 GiB | 5,07 GiB |
| FLORES+ spBLEU (20 dir.) | 30,78 | 31,42 | 33,22 |
| FLORES+ spBLEU (no-EN, 12 dir.) | 25,71 | 26,86 | 28,72 |
| FLORES+ COMET-22 | 87,24 | 87,60 | 88,21 |
| FLORES+ COMETKiwi-XL | 75,97 | 76,90 | 77,96 |
| Gate 7 spBLEU / COMET-22 | 23,26 / 79,85 | 30,13 / 83,62 | 32,25 / 83,69 |
| Estilo 8 vias | 72/80 | 76/80 | 74/80 (todos >= 8/10) |
| Glosario + estructura (S+G) | 24/24 | 24/24 | 24/24 |
| Contexto | 10/16 | 13/16 | 13/16 |

Pruebas de estabilidad del E4B: 0/310 fallos en la suite de comportamiento y coloquial de 7 puertas, 0/18 falsos disparos de polisemia, 0/94 trampas literales de jerga y 2/4.000 fallos en FLORES+ 20 direcciones (0,050 %).

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,3 GB para el GGUF Q6_K con PLE Q4_0.
- RAM estimada en CPU: aproximadamente 5,9 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para descarga completa en GPU; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, con 6 GB o mas de VRAM; tambien funciona en CPU pura.
- Opciones de despliegue: `llama.cpp` con soporte `gemma4` PLE (obligatorio), `llama-server`, y cualquier frontend compatible con GGUF y endpoints compatibles.
- Parametros recomendados: `temperature=0.0`, `top_k=1`, `top_p=1.0`, `repeat_penalty=1.0`, `frequency_penalty=0.30`, `repeat_last_n=16`, stop `["<end_of_turn>", "<eos>", "</s>"]`.
- Ejemplo de arranque: `llama-server -m anyder-e4b-v0.1.Q6_K.gguf -c 2048 -ngl 99 --host 127.0.0.1 --port 8080`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anyder E4B v0.1 | 7,46 B (base) | no disponible | Traduccion coloquial ja/ko/en/de/fr | Apache 2.0 | GGUF en HF |
| Anyder E2B v0.1 | no disponible | no disponible | Traduccion coloquial (variante equilibrada) | Apache 2.0 | GGUF en HF |
| Anyder 1B v0.1 | no disponible | no disponible | Traduccion coloquial (variante ligera) | Apache 2.0 | GGUF en HF |
| google/gemma-4-E4B | 7,46 B | no disponible | Modelo base multimodal (texto, audio, vision) | Gemma (terminos propios) | HF |

Las alternativas comparables dentro de la informacion disponible son las otras dos variantes de la misma familia Anyder y el modelo base Gemma 4 E4B. No se dispone de datos de benchmarks de otros traductores especializados para una comparacion directa.

## Limitaciones y advertencias

- Modelo especializado en traduccion: no es un modelo de proposito general ni un asistente conversacional; el prompt debe seguir el formato de completacion plano.
- Requiere una build de `llama.cpp` con soporte PLE de Gemma 4; versiones estandar pueden fallar al cargar los embeddings por capa.
- El contexto maximo no se especifica; el ejemplo de despliegue usa 2048 tokens, por lo que textos muy largos pueden truncarse.
- El ajuste esta dominado por datos de FFXIV (75 % de la calibracion de cuantizacion), lo que puede introducir sesgo hacia vocabulario y estilo de videojuego en dominios ajenos.
- Riesgo de alucinacion en terminos fuera del glosario o en idiomas no cubiertos (no soporta, por ejemplo, espanol, italiano o portugues).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos de uso que deben respetarse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- No dispone de vision ni audio pese a derivar de un modelo multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/sappho192/anyder-e4b-v0.1
- Variante ligera: https://huggingface.co/sappho192/anyder-1b-v0.1
- Variante equilibrada: https://huggingface.co/sappho192/anyder-e2b-v0.1
- Repositorio IronworksTranslator: https://github.com/sappho192/IronworksTranslator
- Modelo base: https://huggingface.co/google/gemma-4-E4B
