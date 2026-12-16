# Zesearch/Zevo-Instruction-Tuning-L2

## Resumen

Zevo-Instruction-Tuning-L2 es un modelo de lenguaje de 32.233.522.176 parametros (aproximadamente 32,2 mil millones) desarrollado por Zesearch, obtenido mediante ajuste fino por instrucciones (SFT) sobre el modelo base allenai/Olmo-3-1125-32B. Forma parte de la linea Zevo de "evolucion autonoma de modelos" en nivel de autonomia L2: el sistema Zevo elige los datos de entrenamiento y los detalles de ejecucion, mientras que el metodo de entrenamiento y el modelo base los especifica el usuario.

El checkpoint publicado corresponde a la iteracion 7 de la ejecucion `48631e2c-c855-49a7-bf2f-84fcce4306fd`, seleccionada por validacion (no es necesariamente la ultima iteracion entrenada). Se distribuye en formato completo de pesos (safetensors) bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional en ingles.

Su relevancia actual es doble: por un lado, ofrece una alternativa de instruccion afinada sobre la familia Olmo 3 de AllenAI; por otro, documenta de forma publica el proceso de evolucion autonoma (journal de ejecucion, historial de entrenamiento y metadatos de evaluacion), lo que lo convierte en un caso de estudio reproducible para investigacion en automatizacion de pipelines de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Olmo 3, segun el campo `olmo3` de los tags del Hub) |
| Parametros totales | 32.233.522.176 (~32,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos completos en safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (sujeta ademas a la licencia y terminos del modelo base) |
| Formato de pesos | safetensors (transformers); tamano del repo 64,5 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por instrucciones (SFT) de allenai/Olmo-3-1125-32B, un transformer causal de la familia Olmo 3 con unos 32,2 mil millones de parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones, atencion, uso de GQA, etc.), por lo que esos datos no estan disponibles en la informacion proporcionada.

El entrenamiento se realizo dentro del sistema Zevo en nivel de autonomia L2: el usuario fija el modelo base y el metodo (SFT), y Zevo selecciona los datos y los detalles de ejecucion. El checkpoint publicado es el seleccionado por validacion tras 7 iteraciones. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales. La evaluacion de test se realizo de forma independiente y no se uso para seleccionar el checkpoint.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento y resolucion de problemas: resultados altos en GSM8K (93,93 % en validacion) y ARC Challenge (91,97 %), y moderados en BigBenchHard (74,63 %) y AGIEval English (73,27 %).
- Generacion de codigo: HumanEval+ 73,78 %, MBPP+ 61,11 %, MBPP 62,05 %; rendimiento bajo en CodeContests (7,50 %) y moderado en LiveCodeBench v3 (33,66 %).
- Seguimiento de instrucciones: IFEval 83,92 %, Verifiable IF estricto 74,60 %, Length & Structure estricto 64,67 %; IFBench 28,00 %.
- Conocimiento general: MMLU 79,50 % (test) y 80,07 % (validacion), OpenBookQA 89,56 %, GPQA Main 42,63 %.
- Matematicas: MATH 74,53 %, MATH-Hard 50,14 %; bajo en competicion (AIME 2024 13,33 %, AIME 2025 6,67 %).
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; hay una metrica de chat multi-turno (49,60 % de win rate frente a referencia).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional en ingles: el modelo esta afinado con SFT para chat y ofrece una plantilla de chat incluida en el repositorio; es adecuado para prototipos de atencion al cliente o asistentes internos en ingles, con la cautela de que no se documenta la longitud de contexto.
- Generacion de codigo asistida en entornos de desarrollo: con HumanEval+ de 73,78 % y MBPP+ de 61,11 %, puede usarse para autocompletado y generacion de funciones en pipelines de revision, aunque su bajo resultado en CodeContests y LiveCodeBench v3 lo desaconseja para problemas algoritmicos complejos.
- Resolucion de problemas matematicos de nivel escolar: GSM8K de 93,93 % lo hace util para tutoria o generacion de ejercicios resueltos; para matematicas de competicion (AIME) el rendimiento es bajo.
- Evaluacion de tecnicas de ajuste autonomo: el modelo se publica junto a su journal de ejecucion e historial de entrenamiento, por lo que sirve como referencia reproducible para investigar seleccion de datos y checkpoints en pipelines SFT automatizados.
- Clasificacion y respuesta a preguntas sobre conocimiento general: MMLU cercano al 80 % permite usarlo en tareas de QA de dominio general en ingles, con verificacion humana por el riesgo de alucinacion.
- Generacion estructurada con instrucciones estrictas: IFEval de 83,92 % y Verifiable IF de 74,60 % lo hacen apto para tareas de extraccion o formateo de salida cuando las instrucciones son verificables, aunque IFBench (28,00 %) indica poca robustez ante instrucciones novedosas.
- Base para ajuste adicional: al ser Apache 2.0 y distribuir pesos completos en safetensors, puede servir como punto de partida para fine-tuning especifico en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son intercambiables):

| Benchmark | Validacion (%) | Test (%) |
|---|---:|---:|
| MATH / MATH-Hard | 50,14 (MATH-Hard) | 74,53 (MATH) |
| GSM8K | 93,93 | no disponible |
| AIME 2024 / 2025 | no disponible | 13,33 / 6,67 |
| OMEGA | no disponible | 18,14 |
| ARC Challenge | 91,97 | no disponible |
| FOLIO | 66,67 | no disponible |
| BigBenchHard | no disponible | 74,63 |
| ZebraLogic | no disponible | 25,20 |
| AGIEval English | no disponible | 73,27 |
| CodeContests | 7,50 | no disponible |
| MBPP / MBPP+ | 62,05 (MBPP) | 61,11 (MBPP+) |
| HumanEval+ | no disponible | 73,78 |
| LiveCodeBench v3 | no disponible | 33,66 |
| Verifiable IF (strict) | 74,60 | no disponible |
| Length & Structure (strict) | 64,67 | no disponible |
| IFEval | no disponible | 83,92 |
| IFBench | no disponible | 28,00 |
| OpenBookQA | 89,56 | no disponible |
| MMLU (validacion / test) | 80,07 | 79,50 |
| PopQA (alias substring) | no disponible | 28,67 |
| GPQA Main | no disponible | 42,63 |
| Dolly (win rate vs referencia) | 67,94 | no disponible |
| Multi-turn Context (win rate vs referencia) | 49,60 | no disponible |
| AlpacaEval LC (GPT-4.1) | no disponible | 34,97 |

Agregados: media de la suite de validacion 66,56 %; media de la suite de test 47,00 %. Comparaciones del paper: baseline inicial en test 27,17 % y referencia humana (Human Ref.) en test 48,37 %. La model card advierte que la comparacion con Human Ref. puede implicar modelos base distintos y que Human Ref. es un checkpoint de referencia disenado por humanos, no precision humana.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,2 B de parametros, en fp16/bf16 se requieren aproximadamente 64-70 GB de VRAM (pesos ~64,5 GB mas overhead de activaciones y KV cache). En cuantizacion de 8 bits, del orden de 32-36 GB; en 4 bits, del orden de 18-22 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para fp16 sin cuantizar; A100 40 GB o H100 40 GB con cuantizacion 8 bits; GPUs de 24 GB (RTX 4090, RTX 3090) solo con cuantizacion de 4 bits y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion de 4 bits, con limitaciones de contexto y throughput.
- Opciones de despliegue: transformers con `device_map="auto"` (ejemplo oficial de la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zevo-Instruction-Tuning-L2 | 32,2 B | no disponible | Apache 2.0 | SFT autonomo sobre Olmo-3-1125-32B; solo ingles; test suite 47,00 % |
| allenai/Olmo-3-1125-32B (base) | ~32 B | no disponible | no disponible en la informacion proporcionada | Modelo base sin ajuste por instrucciones; baseline inicial del paper 27,17 % en test |
| Alternativas de ~30 B (p. ej. Qwen, Llama de tamano similar) | ~30-34 B | no disponible | no disponible en la informacion proporcionada | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado en la informacion disponible resultados de benchmarks frente a modelos externos concretos; las unicas comparaciones son el baseline inicial (27,17 %) y la referencia humana (48,37 %) del paper.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: la model card advierte explicitamente de que las salidas pueden ser incorrectas o sesgadas y de que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- Los resultados de validacion (66,56 % de media) y test (47,00 %) difieren notablemente y usan conjuntos distintos; no deben compararse como equivalentes.
- Rendimiento bajo en tareas de competicion: CodeContests 7,50 %, AIME 2024 13,33 %, AIME 2025 6,67 %, ZebraLogic 25,20 % y PopQA 28,67 %.
- IFBench de 28,00 % indica poca robustez ante instrucciones novedosas o no verificables.
- El win rate en chat multi-turno (49,60 %) es practicamente paritario frente a la referencia, lo que sugiere margen de mejora en conversaciones largas.
- Licencia Apache 2.0, pero el uso esta sujeto ademas a la licencia y terminos del modelo base allenai/Olmo-3-1125-32B, que deben revisarse antes de uso comercial.
- Uso previsto declarado: investigacion sobre evolucion autonoma de modelos; no se garantiza su idoneidad para produccion sin evaluacion propia.
- El checkpoint publicado es el seleccionado por validacion en la iteracion 7, no necesariamente el ultimo iterado.
- No se documentan soporte de tool calling, agentes, vision ni cuantizaciones oficiales; el despliegue en produccion requeriria cuantizar y validar por cuenta propia.
- La longitud de contexto no esta publicada, lo que dificulta dimensionar el KV cache y planificar cargas de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Instruction-Tuning-L2
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Paper: https://arxiv.org/pdf/2612.22933 (referencia arXiv:2612.22933)
- Ejecucion publica: https://console.zevoai.dev/runs/48631e2c-c855-49a7-bf2f-84fcce4306fd?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Instruction Tuning: https://huggingface.co/collections/Zesearch/zevo-instruction-tuning-6b14ab4ee43bb49d959e0f39
