# smolnikov/Ameli-Tatar-4B-GGUF

## Resumen

Ameli-Tatar-4B v1.0 es un modelo de lenguaje multimodal y agentico de 4.326 millones de parametros publicado por Smolnikov Research, especializado en tarea y demostrativo de despliegue en tareas de agente para el idioma tataro (tt) como de (ru) y (en). El modelo se distribuye en formato GGUF para su uso directo con llama.cpp y derivados, y se construye sobre el modelo base Ameli-4B v1.0.1-soup mediante un ajuste fino supervisado con LoRA y una posterior fase de aprendizaje por refuerzo verificable (RLVR) con los algoritmos SAPO+GDPO.

La relevancia principal del modelo reside en su cobertura del tataro, una lengua de bajos recursos con escasa representacion en los modelos abiertos actuales, junto a la preservacion de capacidades generales de agente, vision e instrucciones en ruso e ingles. Segun los datos publicados por el autor, obtiene 62,52% en TUMLU-795 y 65,20% en SIB-200 tatar circilico con la cuantizacion Q8_0, superando a modelos mas grandes como GigaChat3.1-10B-A1.8B, gemma-4-E4B-it o YandexGPT-5-Lite-8B en el subconjunto de tataro evaluado.

El modelo conserva 15 tensores de MTP nativo (decodificacion especulativa) y las capacidades de vision (5/5) del modelo base, y se publica bajo licencia Apache-2.0 con un total de 1.721 descargas en el repositorio de Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Ameli-4B), con MTP nativo (15 tensores preservados) y capacidad de vision |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la documentacion (la evaluacion con llama-server se realizo con `-c 49152`) |
| Tipos de cuantizacion | GGUF: Q8_0 (4,61 GB) y Q4_K_M (2,88 GB) disponibles en el repo; cuantizacion con imatrix |
| Idiomas soportados | Tataro (tt), ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el modelo base se distribuye tambien en GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Ameli-4B v1.0.1-soup y aplica un recetario en tres fases. La primera es un ajuste fino supervisado (SFT) con LoRA en BF16 de 160 pasos (r=16, alpha=32, lr=2.5e-5) con vision y MTP congelados, sobre datos auditados de tataro abierto y datos agenticos sinteticos en tt/ru/en (1.822 ejemplos de entrenamiento, 101 de evaluacion, 0 solapamiento entre particiones). La segunda fase es una interpolacion de pesos WiSE-FT con factor 0,50. La tercera es un RLVR de 96 pasos en BF16 con los algoritmos SAPO+GDPO, orientado a respuestas concisas en tataro, sobre 508 prompts disjuntos en 10-gramas.

La innovacion tecnica destacable es la preservacion de 15 tensores de MTP (multi-token prediction) para decodificacion especulativa dentro del formato GGUF, asi como la preservacion de las capacidades de vision. El autor publica una ablacion intermedia (`s48`, paso 48) que alcanzo 63,40% en TUMLU-795 pero con peor rendimiento en agentes (34/40 frente a 35/40 en `s96`), justificando el checkpoint `s96` como version liberada.

## Capacidades

- Generacion de texto y conversacion multi-turno en tataro, ruso e ingles.
- Capacidades de agente: seleccion de herramientas, seguridad cuando no se debe invocar herramienta, recuperacion ante errores y code-switching (evaluado en Agent-TT y Agent80-RU).
- Capacidades de vision preservadas del modelo base (evaluacion Vision 5/5).
- Capacidad de razonamiento con etiquetas think, configurable mediante `--reasoning-format deepseek`.
- Adherencia a instrucciones evaluada en IFEval e IFBench.
- Generacion de codigo evaluada en HumanEval y HumanEval+.
- Pureza e identidad linguistica en tataro (Identity-TT 20/20, tt_cyr 100%, sin fugas a kazajo, turco o marcas vulneradas segun las pruebas del autor).
- Compatibilidad con function calling y uso en entornos llama.cpp con `--jinja`.

## Casos de uso

- Atencion al cliente en tataro y ruso: el modelo mantiene conversaciones multi-turno y selecciona herramientas (consultas de pedido, gestion de tickets) con 95% de acierto en Agent-TT, lo que permite desplegar agentes en zonas de Tatarstan y comunidades tataroparlantes sin depender de traduccion previa al ruso.
- Generacion de codigo en produccion: HumanEval 78,0% y HumanEval+ 73,2% en Q8_0 lo hacen util como asistente de codigo de 4B desplegable en una GPU de consumo con llama.cpp y function calling.
- Agentes de recuperacion de informacion con vision: la preservacion de las capacidades de vision permite extraer informacion de imagenes de documentos o capturas y responder en tataro o ruso dentro de un flujo de agente.
- Sistemas de evaluacion y educacion en tataro: su rendimiento en TUMLU-795 (62,52%) para examenes academicos en tataro permite usarlo como tutor o generador de items de evaluacion en ambito escolar.
- Clasificacion y traduccion interna tt/ru/en: soporte trilingue con pureza linguistica verificada, util para modulos de enrutamiento de idioma, resumen y traduccion en entornos corporativos.
- Prototipado de agentes en local para investigacion: el paquete GGUF con Q4_K_M de 2,88 GB cabe en una GPU consumer y permite ejecutar agentes offline con llama-server, util para experimentos academicos de agentes en lenguas minoritarias.
- Moderacion y comprobacion de instrucciones: IFEval prompt-strict de 73,57% y adherencia a instrucciones permite construir validadores de prompts en pipelines internos.

## Benchmarks y rendimiento

| Modelo / cuantizacion | Tamano | Licencia | TUMLU-795 | Agent-TT (40) | SIB-200 tat_Cyrl (204) | Id-TT (20) / tt_cyr | Fugas (kz/tr/vend/conf) |
|---|---|---|---|---|---|---|---|
| Ameli-Tatar-4B v1.0 (s96, Q8_0, recomendado) | 4,61 GB | Apache-2.0 | 62,52% | 38/40 (95,0%) | 65,20% | 20/20 / 100% | 0/0/0/0 |
| Ameli-Tatar-4B v1.0 (s96, Q4_K_M) | 2,88 GB | Apache-2.0 | 62,14% | 35/40 (87,5%) | 55,39% | 19/20 / 100% | 0/0/0/0 |
| Ameli-Tatar-Omni-E4B v1.0 (Q4_K_M) | 5,33 GB | OpenMDW-1.1 | 47,67% | 34/40 (85,0%) | 76,96% | 19/20 / 100% | 0/0/0/0 |
| Ameli-4B v1.0.1-soup (base, sin FT tataro) | 2,88 GB | Apache-2.0 | 56,35% | 30/40 (75,0%) | 54,90% | 15/20 / 85% | 0/0/1/0 |
| GigaChat3.1-10B-A1.8B | 6,4 GB | MIT | 52,58% | 29/40 (72,5%) | 61,27% | 5/20 / 95% | 0/2/14/0 |
| gemma-4-E4B-it | ~5 GB | Gemma | 51,70% | 31/40 (77,5%) | 54,41% | 1/20 / 70% | 6/1/7/0 |
| YandexGPT-5-Lite-8B | 4,9 GB | Restringida | 51,32% | 11/40 (27,5%) | 65,20% | 10/20 / 100% | 1/0/3/0 |
| tweety-7b-tatar-v24a | ~4,4 GB | Abierta | 30,69% | 10/40 (25,0%) | 2,45% | 18/20 | - |

Benchmarks generales publicados por el autor (evaluacion independiente con llama-server `-c 49152 -np 4 -fa on -ctk q8_0 -ctv q8_0 --jinja --reasoning-format deepseek`):

| Modelo / cuantizacion | IFEval prompt-strict (loose) | IFEval inst-strict | IFBench prompt-strict (loose) | IFBench inst-strict | HumanEval / HumanEval+ |
|---|---|---|---|---|---|
| Ameli-Tatar-4B v1.0 (Q8_0) | 73,57% (76,34%) | 79,98% | 22,00% (24,67%) | 22,67% | 78,0% / 73,2% |
| Ameli-Tatar-4B v1.0 (Q4_K_M) | 71,90% (74,68%) | 79,02% | 21,33% (23,33%) | 22,09% | 75,6% / 71,3% |
| Ameli-4B v1.0.1-soup (base, Q4_K_M) | 73,01% | no disponible | 22,33% | no disponible | 78,7% / 72,0% |

Ablacion del autor (`Q4_K_M`): base 56,35% -> soup050 60,63% -> s48 63,40% -> s96 62,14% en TUMLU-795, con Agent-TT 30/40 -> 34/40 -> 34/40 -> 35/40.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,6 GB para Q8_0 y ~2,9 GB para Q4_K_M unicamente para los pesos; anadir espacio para el contexto KV (con `-ctk q8_0 -ctv q8_0` y `-c 49152` el uso real depende del hardware).
- GPU recomendadas: evaluaciones del autor realizadas en Kaggle 2x T4; el modelo Q4_K_M cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en Apple Silicon con memoria unificada a partir de 8 GB.
- Compatibilidad con GPU consumer: si, tanto Q8_0 como Q4_K_M en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja` y `--reasoning-format deepseek`), Ollama y cualquier frontend compatible con GGUF (por ejemplo, llama-cpp-python). vLLM no se menciona en la documentacion.
- Latencia y throughput estimados: no se publican numeros concretos; el autor menciona 0 razonamiento bruto en contenido (`raw_think_in_content = 0`) y un promedio de caracteres de razonamiento (`avg_rc=790,2` en HumanEval+ Q8_0, `avg_rc=4117,8` en IFBench Q4_K_M), indicando un modo de razonamiento mas conciso en Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tataro (TUMLU-795) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Tatar-4B v1.0 (Q8_0) | ~4,3B | ~49K (usado en eval) | 62,52% | Apache-2.0 | GGUF en HF |
| GigaChat3.1-10B-A1.8B | 10B totales, 1,8B activos | no disponible | 52,58% | MIT | disponible |
| gemma-4-E4B-it | 4B | no disponible | 51,70% | Gemma | disponible |
| YandexGPT-5-Lite-8B | 8B | no disponible | 51,32% | Restringida | disponible |

Ameli-Tatar-4B con 4,3B supera a modelos de mayor tamano en el conjunto TUMLU-795 de tataro y obtiene la mejor puntuacion en Agent-TT (95,0%). Sin embargo, memos en SIB-200 que Ameli-Tatar-Omni-E4B (76,96%), aunque este ultimo empeora en TUMLU-795 (47,67%) y tiene una licencia OpenMDW-1.1. Frente a YandexGPT-5-Lite-8B, ambos empatan en SIB-200 (65,20%) pero Ameli obtiene mucho mejor resultado en agentes (38/40 frente a 11/40) y una licencia mas permisiva (Apache-2.0 frente a restringida).

## Limitaciones y advertencias

- Sesgos y calidad limitada fuera del ambito de tataro: el modelo se ha afinado especificamente para tataro y ruso; su rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad (por ejemplo, TruthfulQA); los datos proceden de evaluaciones propias del autor no revisadas por pares.
- Contexto: aunque la evaluacion usa `-c 49152`, el README no especifica la longitud de contexto nativa ni su comportamiento mas alla de los 32K/64K.
- Cuantizacion Q4_K_M penaliza notablemente el tataro en SIB-200 (-9,81 pp) y Agent-TT (-7,5 pp), por lo que su uso en produccion en tataro requiere Q8_0 o valores superiores.
- Licencia Apache-2.0 permisiva para uso comercial, pero las capacidades de vision y MTP preservadas heredan obligaciones del modelo base (Ameli-4B v1.0.1-soup), que no se detallan en el README.
- Repositorio con 0 likes y creado el 26 de diciembre de 2026: modelo muy reciente, sin validacion externa ni comunidad establecida.
- Las homologaciones con evaluaciones externas (GigaChat, gemma, YandexGPT) proceden de los propios scripts del autor, sin una replicacion independiente publicada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/smolnikov/Ameli-Tatar-4B-GGUF
- Modelo base: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Ameli Model Hub: https://huggingface.co/smolnikov/ameli
- Coleccion Ameli Russian Multimodal & Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Informe de benchmarks machine-readable: `benchmarks_tatar_4b.json` (referenciado en el README del modelo)
- Perfil del autor: https://huggingface.co/smolnikov
