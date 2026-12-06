# Zesearch/Zevo-General-L2

## Resumen

Zevo-General-L2 es un modelo de lenguaje de tipo instruccion desarrollado por Zesearch mediante un proceso que el autor denomina "evolucion autonoma de modelos" en nivel de autonomia L2. En este esquema, el sistema Zevo decide de forma automatica los datos de entrenamiento y los detalles de ejecucion, mientras que el metodo de entrenamiento (SFT) y el modelo base los especifica el usuario. El resultado es un ajuste fino supervisado sobre allenai/Olmo-3-1125-32B, un transformer denso de 32.000 millones de parametros de la familia OLMo 3 de AI2.

El modelo se publica con pesos completos en formato safetensors (64,5 GB en el repositorio), licencia Apache 2.0 y soporte unicamente para ingles. Su relevancia es doble: por un lado, ofrece un punto de comparacion reproducible para investigar la evolucion autonoma de modelos (se publica el journal del run y el historial de entrenamiento); por otro, demuestra que un pipeline SFT seleccionado automaticamente puede alcanzar resultados competitivos en tareas de matematicas, razonamiento e instrucciones sobre un base solido.

La ficha se centra en el checkpoint retenido de la iteracion 7 (seleccionado por validacion, no necesariamente el ultimo entrenado). Las metricas de test se evaluaron de forma independiente y no se usaron para elegir el checkpoint, lo que refuerza la validez de las cifras reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de allenai/Olmo-3-1125-32B) |
| Parametros totales | 32.000 millones (aprox., segun modelo base; el campo safetensors del repo indica 1.053.696, probablemente recuento parcial o erroneo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos completos; compatible con cuantizacion estandar via transformers/bitsandbytes, no confirmado por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base allenai/Olmo-3-1125-32B: un transformer denso de aproximadamente 32.000 millones de parametros. Zevo-General-L2 no introduce cambios arquitectonicos; es un ajuste fino supervisado (SFT) sobre dicho base. El proceso de entrenamiento lo orquesto el sistema Zevo en autonomia L2: el sistema eligio los datos y los hiperparametros de ejecucion, mientras que el metodo (SFT) y el base los fijo el usuario. Se retuvo la iteracion 7 como checkpoint seleccionado por validacion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. El interes tecnico reside en el propio protocolo de evolucion autonoma y en la trazabilidad del run (journal publico e historial de entrenamiento), mas que en novedades de arquitectura.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (chat template incluido en el repositorio).
- Razonamiento matematico: buenos resultados en GSM8K (93,93 % en validacion) y MATH (74,53 % en test).
- Razonamiento logico y de sentido comun: ARC Challenge (91,97 % en validacion), BigBenchHard (74,63 % en test).
- Generacion de codigo: HumanEval+ (73,78 %), MBPP+ (61,11 %), aunque flojo en CodeContests (7,50 %).
- Seguimiento de instrucciones: IFEval (83,92 %) e instrucciones verificables estrictas (74,60 %).
- Conocimiento general: MMLU (79,50 % en test), OpenBookQA (89,56 % en validacion), GPQA Main (42,63 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el benchmark de chat multi-turno (49,60 % de win rate) sugiere capacidad conversacional limitada en contextos largos.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion de pipelines de evolucion autonoma: el modelo sirve como referencia reproducible para investigadores que estudian como la seleccion automatica de datos e hiperparametros afecta al rendimiento final, gracias al journal publico del run y a las metricas separadas de validacion y test.
- Asistente conversacional en ingles para prototipos: con un chat template incluido y buen rendimiento en Dolly (67,94 % de win rate), es adecuado para demos de atencion al cliente o asistentes internos en entornos de habla inglesa.
- Resolucion de problemas matematicos de nivel escolar y competicion moderada: GSM8K al 93,93 % lo hace util para tutoria automatizada o generacion de ejercicios resueltos, aunque AIME 2024/2025 (13,33 % y 6,67 %) marca el techo en matematicas de elite.
- Generacion y revision de codigo en pipelines de CI: HumanEval+ al 73,78 % permite integrarlo como asistente de parcheo o generacion de tests, con la cautela de su bajo rendimiento en CodeContests para problemas algoritmicos complejos.
- Extraccion de conocimiento y respuesta a preguntas: MMLU al 79,50 % y OpenBookQA al 89,56 % lo hacen viable para sistemas de QA sobre dominios generales en ingles.
- Fine-tuning posterior como base de investigacion: al ser Apache 2.0 y publicar pesos completos, se puede reentrenar o adaptar con LoRA para dominios especificos sin restricciones de licencia comercial.
- Benchmarking comparativo de checkpoints SFT: util para medir el efecto de distintas estrategias de seleccion de datos sobre un mismo base (OLMo 3 32B).

## Benchmarks y rendimiento

Resultados reportados por el autor (porcentajes). Validacion y test usan conjuntos distintos y no son intercambiables.

| Benchmark | Split | Score (%) |
|---|---|---:|
| MATH-Hard | Validacion | 50,14 |
| GSM8K | Validacion | 93,93 |
| ARC Challenge | Validacion | 91,97 |
| FOLIO | Validacion | 66,67 |
| CodeContests | Validacion | 7,50 |
| MBPP | Validacion | 62,05 |
| Verifiable IF (strict) | Validacion | 74,60 |
| Length & Structure (strict) | Validacion | 64,67 |
| OpenBookQA | Validacion | 89,56 |
| MMLU Validation | Validacion | 80,07 |
| Dolly (win rate) | Validacion | 67,94 |
| Multi-turn Context (win rate) | Validacion | 49,60 |
| MATH | Test | 74,53 |
| AIME 2024 | Test | 13,33 |
| AIME 2025 | Test | 6,67 |
| OMEGA | Test | 18,14 |
| BigBenchHard | Test | 74,63 |
| ZebraLogic | Test | 25,20 |
| AGIEval English | Test | 73,27 |
| HumanEval+ | Test | 73,78 |
| MBPP+ | Test | 61,11 |
| IFEval | Test | 83,92 |
| IFBench | Test | 28,00 |
| MMLU | Test | 79,50 |
| PopQA (alias substring) | Test | 28,67 |
| GPQA Main | Test | 42,63 |
| AlpacaEval LC (GPT-4.1) | Test | 34,97 |
| LiveCodeBench v3 | Test | 33,66 |

Promedios de suite: validacion 66,56 %; test 47,00 %. Baseline inicial de test (comparacion del paper) 27,17 %; referencia humana de test 48,37 %. El modelo supera claramente el baseline inicial y se acerca a la referencia humana disenada, aunque con la cautela de que las comparaciones pueden involucrar bases distintos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 64 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se requieren 2x A100 80 GB, 2x H100 80 GB o configuraciones equivalentes con tensor parallelism.
- Cuantizacion a 8 bits: alrededor de 32 GB, viable en una A100 40 GB o H100 40 GB; a 4 bits: unos 16-18 GB, potencialmente en una RTX 4090 de 24 GB, aunque no confirmado por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers con accelerate (soporte oficial), vLLM o TGI para serving de alto throughput, llama.cpp/Ollama para GGUF si se generan conversiones (no publicadas por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zevo-General-L2 | ~32B (denso) | no disponible | Apache 2.0 | SFT sobre OLMo 3 32B, solo ingles |
| allenai/Olmo-3-1125-32B (base) | ~32B | no disponible | Apache 2.0 | Modelo base sin ajuste de instrucciones |
| Qwen2.5-32B-Instruct | 32,5B | 128K (segun ficha oficial) | Apache 2.0 | Multilingue, ampliamente usado en produccion |
| Gemma 2 27B IT | 27B | 8K | Gemma license | Multilingue, requiere aceptacion de terminos |

La comparacion directa de rendimiento con Qwen o Gemma no esta disponible en la informacion proporcionada; las cifras de Zevo-General-L2 solo son comparables con su propio baseline y referencia humana del paper de Zevo.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinacion: el autor advierte explicitamente que las salidas pueden ser incorrectas o sesgadas y que las puntuaciones no garantizan fiabilidad en entradas arbitrarias.
- Rendimiento debil en tareas de razonamiento de elite: AIME 2024/2025 (13,33 % / 6,67 %), OMEGA (18,14 %), ZebraLogic (25,20 %) e IFBench (28,00 %) indican limitaciones serias en matematicas de competicion, logica compleja y seguimiento de instrucciones no vistas.
- Contexto multi-turno limitado: el win rate de 49,60 % en Multi-turn Context sugiere dificultades para mantener coherencia en conversaciones largas.
- Codigo: excelente en HumanEval+ pero muy flojo en CodeContests (7,50 %) y moderado en LiveCodeBench v3 (33,66 %); no apto para problemas algoritmicos complejos sin supervision.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con entradas largas.
- Uso previsto declarado: investigacion sobre evolucion autonoma de modelos; no hay garantias de soporte ni de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero esta sujeto a la licencia del modelo base (OLMo 3, tambien Apache 2.0); conviene verificar terminos del base.
- El recuento de parametros del campo safetensors del repo (1.053.696) es inconsistente con el tamano del repositorio (64,5 GB) y con el base de 32B; probablemente sea un dato parcial o erroneo, por lo que se recomienda verificar al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-General-L2
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Run publico (journal e historial): https://console.zevoai.dev/runs/48631e2c-c855-49a7-bf2f-84fcce4306fd?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion General: https://huggingface.co/collections/Zesearch/zevo-general-6b14ab4ee43bb49d959e0f39
