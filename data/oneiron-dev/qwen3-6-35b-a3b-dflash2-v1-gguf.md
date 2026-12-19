# oneiron-dev/Qwen3.6-35B-A3B-DFlash2-v1-GGUF

## Resumen

Qwen3.6-35B-A3B-DFlash2-v1-GGUF es un modelo borrador (drafter) para decodificacion especulativa, publicado por el usuario oneiron-dev, disenado para acelerar la inferencia del modelo base Qwen/Qwen3.6-35B-A3B en llama.cpp. No es un modelo generativo autonomo: se empareja con el modelo objetivo (target) y propone tokens candidatos que el target verifica, reduciendo el numero de pasos de decodificacion necesarios. Su arquitectura es de tipo DFlash2, un esquema de drafting especulativo compatible con llama.cpp a partir de la build b13171.

El modelo se distribuye en formato GGUF cuantizado (Q4_0_D2 para los pesos del drafter y Q4_0 para la cabeza de vocabulario truncada a 114K tokens, con vocabulario completo de 248K como control). Emplea una tecnica de cuantizacion denominada OPQSpec Q4_0_D2 combinada con un head VocaTrim centrado y balanceado, y un proceso de QAT (quantization-aware training) congelado por bloques (frozen-nibble block-scale) en su tercera ronda, entrenado sobre continuaciones sinteticas verificadas contra el target.

Su relevancia practica es medible: en pruebas emparejadas sobre RTX 4090 con llama.cpp, alcanza 296,42 tok/s en IFEval (80 prompts), lo que supone 1,536x respecto al modelo base sin drafting y 1,042x respecto al competidor publico mas rapido (aminya DFlash2 Q8_0). En dominios de codigo y matematicas el incremento es mayor (2,701x en HumanEval y 2,243x en GSM8K frente al baseline). El repo ocupa 1,2 GB y los metadatos del Hub reportan 526.251.520 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (drafter de decodificacion especulativa para llama.cpp, build b13171) |
| Parametros totales | 526.251.520 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE; es un drafter denso) |
| Longitud de contexto | no disponible en la model card (las pruebas se ejecutan con `-c 4096`) |
| Tipos de cuantizacion | Q4_0_D2 (pesos del drafter) + Q4_0 (head VocaTrim d2t-114K); control con vocabulario completo 248K en Q4_0_D2 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de tipo DFlash2, pensado para ejecutarse junto al target Qwen3.6-35B-A3B en llama.cpp mediante el tipo de especulacion `draft-dflash2`. La cabeza de vocabulario esta truncada a 114K tokens (VocaTrim d2t-114K) con normalizacion centrada y balanceada, lo que reduce el coste de la proyeccion final del drafter. Los pesos se cuantizan con el esquema OPQSpec Q4_0_D2, y la version publicada corresponde a una "soup" de tercera ronda (0,5 del checkpoint r5 + 0,5 del pilot-r3) con QAT de escala por bloque congelada (frozen-nibble block-scale QAT, 0 code flips).

El entrenamiento se realizo sobre continuaciones sinteticas verificadas contra el target, es decir, datos generados por el modelo base y filtrados por su coincidencia con la salida del target, lo que optimiza la tasa de aceptacion del drafter. No se menciona uso de RLHF ni DPO. El ajuste de hiperparametros de especulacion (`--spec-draft-n-max`, `--spec-draft-p-min`) se realizo por separado para cada familia sobre un conjunto de desarrollo sintetico de 8 dominios, disjunto del conjunto de evaluacion final (IFEval).

## Capacidades

- Generacion de texto como drafter especulativo: propone tokens candidatos que el modelo target Qwen3.6-35B-A3B verifica en paralelo.
- Aceleracion de inferencia en llama.cpp con `--spec-type draft-dflash2`, con profundidad de borrador configurable (`n_max=7`, `p_min=0` en la configuracion ganadora).
- Soporte de decodificacion greedy y muestreo no greedy (T=1, top_p=0.95, top_k=20); el modo probabilistico (`--spec-draft-sampling probabilistic`) tambien funciona pero con menor ganancia (1,184x frente a 1,539x).
- Compatibilidad con servidor llama.cpp (`llama-server`) y endpoints compatibles con la API de chat.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No es un modelo de proposito general: no genera respuestas finales por si mismo, no soporta tool calling ni agentes de forma autonoma; esas capacidades dependen del modelo target.

## Casos de uso

- Aceleracion de servidores de chat en produccion: desplegar el drafter junto a Qwen3.6-35B-A3B en `llama-server` permite pasar de ~193 tok/s a ~296 tok/s en IFEval sobre una RTX 4090, reduciendo latencia percibida en conversaciones multi-turno sin cambiar el modelo generativo.
- Generacion de codigo asistida: en HumanEval el emparejamiento alcanza 516,18 tok/s frente a 191,08 tok/s del baseline (2,701x), lo que lo hace adecuado para autocompletado de codigo en IDE o pipelines donde la latencia de token es critica.
- Resolucion de problemas matematicos por lotes: en GSM8K el modelo logra 439,03 tok/s (2,243x sobre el baseline), util para evaluaciones masivas de razonamiento aritmetico donde el coste por token domina.
- Evaluacion comparativa de drafters: el repo incluye datos emparejados A/B/B/A con intervalos de confianza al 95%, util como referencia metodologica para comparar esquemas de decodificacion especulativa (DFlash2 frente a DSpark y ngram-mod).
- Despliegue en estaciones de trabajo con una sola GPU consumer: con 18.668 MiB de VRAM pico en RTX 4090 (frente a 17.130 MiB del baseline), cabe en GPUs de 24 GB junto al target cuantizado IQ4_XS.
- Investigacion en cuantizacion QAT: el proceso de frozen-nibble block-scale QAT con 0 code flips es replicable y sirve como caso de estudio para entrenar drafters cuantizados sin perdida de aceptacion.
- Servicio de inferencia con muestreo estocastico: con T=1 y top_p=0.95 mantiene 1,539x frente al baseline, adecuado para aplicaciones que requieren diversidad de respuestas (generacion creativa, data augmentation).

## Benchmarks y rendimiento

Resultados medidos en RTX 4090 con llama.cpp upstream (run `NE-W3-qwen36-35b-soup-confirm-r4`), 80 prompts de `google/IFEval` con decodificacion greedy, `-c 4096`, KV cache `q8_0`, ejecucion emparejada A/B/B/A:

| Arm | Repo / tipo | tok/s ponderado | vs Plain [IC 95%] | vs mejor publico [IC 95%] | Long. acept. en vivo | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|---:|
| Plain target (dos runs frios) | `unsloth/Qwen3.6-35B-A3B-GGUF` | 193,00 | baseline | — | — | 17.130 |
| `ngram-mod` | llama.cpp upstream | 191,56 | 0,993x | — | — | 17.130 |
| Anbeeld RedHatAI DSpark Q4_K_M | `draft-dspark`, n=4, p=0 | 270,70 | 1,403x | — | 2,85 | 18.448 |
| merve RedHatAI DSpark Q8_0 | `draft-dspark`, n=4, p=0 | 267,74 | 1,387x | — | 2,88 | 18.636 |
| adriabama06 RedHatAI DSpark Q4_0 | `draft-dspark`, n=5, p=0 | 265,16 | 1,374x | — | 2,93 | 18.446 |
| williamliao Koopah DSpark Q4_K_M | `draft-dspark`, n=5, p=0 | 272,54 | 1,412x | — | 3,32 | 18.572 |
| williamliao Koopah DSpark IQ4_XS | `draft-dspark`, n=5, p=0 | 274,69 | 1,423x | — | 3,33 | 18.550 |
| aminya DFlash2 Q8_0 (mejor publico) | `draft-dflash2`, n=7, p=0 | 284,48 | 1,474x | baseline | 3,77 | 18.332 |
| **DFlash2 Round-3 Soup r5_halfPilot (este modelo)** | `draft-dflash2`, n=7, p=0 | **296,42** | **1,536x [1,467; 1,608]** | **1,042x [1,032; 1,053]** | **3,76** | **18.668** |
| DFlash2 Round-1 Incumbent NE-519c W | `draft-dflash2`, n=7, p=0 | 293,33 | 1,520x [1,455; 1,589] | 1,031x [1,021; 1,041] | 3,71 | 18.668 |
| DFlash2 OPQSpec Full-Vocab Control F | `draft-dflash2`, n=7, p=0 | 290,66 | 1,506x [1,443; 1,572] | 1,022x [1,014; 1,029] | 3,75 | 18.318 |

Paneles emparejados de codigo y matematicas (mismo run):

| Panel | Plain tok/s | Mejor publico tok/s | Ganador tok/s | Ganador vs Plain | Ganador vs mejor publico [IC 95%] | Long. acept. ganador |
|---|---:|---:|---:|---:|---:|---:|
| `humaneval_coding` (20 prompts) | 191,08 | 477,45 | 516,18 | 2,701x | 1,081x [1,055; 1,109] | 7,10 |
| `gsm8k_math` (20 prompts) | 195,74 | 425,26 | 439,03 | 2,243x | 1,032x [1,009; 1,057] | 5,67 |

Muestreo no greedy (T=1, top_p=0.95, top_k=20, 16 prompts):

| Configuracion | tok/s | vs Plain | vs mejor publico | Long. acept. |
|---|---:|---:|---:|---:|
| Plain target | 194,93 | baseline | — | — |
| aminya DFlash2 Q8_0 | 295,51 | 1,516x | baseline | 3,78 |
| Este modelo (greedy draft) | 299,93 | 1,539x | 1,015x | 3,77 |
| Este modelo (`--spec-draft-sampling probabilistic`) | 230,83 | 1,184x | — | 2,79 |

Nota: el repo `magnitudedev/Qwen3.6-35B-A3B-DFlash-GGUF` (sha256 70ae9123ab10...) falla al cargar en llama.cpp b13171 por un error de tipo (`dflash.attention.causal` array frente a bool) y queda excluido de la comparativa.

## Requisitos de hardware

- VRAM pico medida: 18.668 MiB en RTX 4090 con el target `Qwen3.6-35B-A3B-UD-IQ4_XS.gguf`, KV cache `q8_0` y contexto de 4096 tokens (el baseline sin drafter consume 17.130 MiB; el drafter anade ~1,5 GB).
- GPU recomendada: RTX 4090 (24 GB) es la plataforma de referencia de los benchmarks; cabe en cualquier GPU consumer de 24 GB o superior (RTX 3090, 4090, 5090). En GPUs de 16 GB no cabe el emparejamiento completo con el target IQ4_XS.
- GPUs de datacenter (A100 40/80 GB, H100): sobradas en VRAM; no hay mediciones publicadas en estas GPUs, pero el cuello de botella es memoria y ancho de banda, por lo que el throughput escalara con el ancho de banda efectivo.
- Despliegue: llama.cpp (build b13171 o superior, imprescindible para `--spec-type draft-dflash2`); `llama-server` con flags `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dflash2 --spec-draft-n-max 7 --spec-draft-p-min 0`. No es compatible con vLLM ni Ollama en el momento de la publicacion (el formato GGUF y el tipo de especulacion son especificos de llama.cpp).
- Latencia y throughput: ~296 tok/s en IFEval (80 prompts), ~516 tok/s en HumanEval y ~439 tok/s en GSM8K sobre RTX 4090; longitud media de aceptacion en vivo de 3,76 tokens por paso en IFEval, 7,10 en HumanEval y 5,67 en GSM8K.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Throughput (IFEval, RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **oneiron-dev DFlash2-v1 (este modelo)** | Drafter DFlash2 Q4_0_D2 + VocaTrim d2t-114K | 526 M | no disponible (pruebas a 4096) | 296,42 tok/s (1,536x) | Apache 2.0 | HF (GGUF) |
| aminya DFlash2 Q8_0 | Drafter DFlash2 Q8_0 | no disponible | no disponible | 284,48 tok/s (1,474x) | no disponible | HF (GGUF) |
| williamliao Koopah DSpark IQ4_XS | Drafter DSpark IQ4_XS | no disponible | no disponible | 274,69 tok/s (1,423x) | no disponible | HF (GGUF) |
| Anbeeld RedHatAI DSpark Q4_K_M | Drafter DSpark Q4_K_M | no disponible | no disponible | 270,70 tok/s (1,403x) | no disponible | HF (GGUF) |
| `ngram-mod` (llama.cpp) | Drafting basado en n-gramas | 0 | — | 191,56 tok/s (0,993x) | MIT (llama.cpp) | Integrado en llama.cpp |

Todos los comparables requieren el mismo target Qwen3.6-35B-A3B y llama.cpp b13171; las diferencias de rendimiento son de entre el 1% y el 8% entre los drafters DFlash2/DSpark, mientras que `ngram-mod` no aporta ganancia sobre el baseline en este conjunto.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target Qwen3.6-35B-A3B no produce respuestas utiles; su unico proposito es acelerar la decodificacion.
- Solo ingles: la model card declara `language: en`; el rendimiento en otros idiomas no esta evaluado y la tasa de aceptacion podria degradarse.
- Dependencia de version: requiere llama.cpp build b13171 o superior con soporte para `--spec-type draft-dflash2`; versiones anteriores fallan al cargar o no reconocen el tipo de especulacion.
- Riesgo de divergencia: el autor reporta 0 divergencias greedy de gran margen especificas del drafter, pero la decodificacion especulativa en general puede alterar la distribucion de salida con muestreo estocastico; el modo probabilistico reduce la ganancia a 1,184x.
- Sesgos y alucinaciones: heredados del modelo target Qwen3.6-35B-A3B; el drafter no introduce contenido propio mas alla de los tokens candidatos que el target verifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo base Qwen3.6-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Datos de evaluacion limitados: 80 prompts de IFEval, 20 de HumanEval y 20 de GSM8K; no hay evaluaciones en contextos superiores a 4096 tokens ni en tareas de vision, tool calling o agentes.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto experimental sin validacion comunitaria extensa.
- El nombre del archivo de pesos es largo y especifico (`qwen3.6-35b-a3b-dflash2-r3-soup-Q4_0_D2-d2t114k-Q4_0.gguf`); verificar el SHA-256 (`93166a92d781b11f33824459b86648a86c707440e4ad108aace6c06252380153`) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.6-35B-A3B-DFlash2-v1-GGUF
- Modelo base (target): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Target cuantizado usado en los benchmarks: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Repo de referencia del drafter original: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Competidor mas rapido (aminya DFlash2 Q8_0): https://huggingface.co/aminya/Qwen3.6-35B-A3B-DFlash2-GGUF
- Competidor DSpark (Anbeeld): https://huggingface.co/Anbeeld/Qwen3.6-35B-A3B-DSpark-GGUF
- Competidor DSpark (merve): https://huggingface.co/merve/Qwen3.6-35B-A3B-speculator.dspark-GGUF
- Competidor DSpark (adriabama06): https://huggingface.co/adriabama06/Qwen3.6-35B-A3B-speculator.dspark-GGUF
- Competidor DSpark (williamliao): https://huggingface.co/williamliao/Qwen3.6-35B-A3B-DSPARK-GGUF
