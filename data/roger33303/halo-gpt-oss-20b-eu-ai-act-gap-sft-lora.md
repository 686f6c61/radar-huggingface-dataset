# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora

## Resumen

Halo gpt-oss-20b eu-ai-act-gap-sft-lora es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario roger33303 en el marco de la White Circle Halo Competition (pista ft-gpt-oss). Su proposito es leer la documentacion de un sistema de IA, razonar sobre el Reglamento (UE) 2024/1689 (EU AI Act) y devolver un informe JSON estricto de brechas de cumplimiento, con un estado para cada requisito: met, gap, insufficient_information, not_applicable o not_assessable.

El modelo sigue la metodologia de la etapa SFT de Deliberative Alignment (arXiv:2412.16339): aprender a razonar sobre las reglas antes de responder, empleando el canal de analisis del modelo base. Se entrena sobre el dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft y se evalua con charlie-halo/halo-eu-ai-act-gap-cases.

Esta version (v1) es un experimento superado y no el modelo enviado a la competicion. Un fallo en la plantilla de chat enmascaro el canal de analisis, de modo que solo se entreno la respuesta final y el modelo nunca aprendio a razonar primero. El resultado en el split de test es 0.000 (0 % de informes validos), por lo que su utilidad practica es nula y debe considerarse material de referencia historico del proceso de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base gpt-oss-20b) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (heredados del base gpt-oss-20b) |
| Parametros activos | no disponible (heredados del base gpt-oss-20b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/gpt-oss-20b, un modelo de mezcla de expertos (MoE). El ajuste LoRA usa rango 64 y alpha 128 sobre las capas de atencion y los expertos, mientras que embed_tokens, lm_head y el router se entrenan completos. La tasa de aprendizaje es 1e-4 y el entrenamiento se ejecuto en HF Jobs (job 6b131b7a) sobre 2 GPU H200 con la imagen estandar Halo 1.3.0. El checkpoint elegido es el 75, con la menor perdida de evaluacion (0.2136), calculada unicamente sobre los tokens de respuesta final.

El dataset de entrenamiento es charlie-halo/halo-eu-ai-act-gap-dataset-sft (tag v1.0.0). El fallo clave de esta ejecucion fue un error en el marcador de la plantilla de chat que enmascaro el canal de analisis: el modelo solo aprendio la respuesta final y no el razonamiento previo sobre las reglas, lo que rompe el objetivo de Deliberative Alignment y explica el 0 % de informes validos en test.

## Capacidades

- Generacion de texto y razonamiento juridico orientado al EU AI Act (Reglamento UE 2024/1689).
- Clasificacion de sistemas de IA segun el articulo 6 (alto riesgo) y determinacion de requisitos aplicables.
- Emision de informes JSON estrictos de brechas con estados por requisito (met, gap, insufficient_information, not_applicable, not_assessable).
- Capacidad teorica de razonamiento deliberativo en canal de analisis (no adquirida en esta ejecucion por el fallo de enmascaramiento).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles como capacidad entrenada en esta version.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Referencia de investigacion en ajuste fino para cumplimiento normativo: util para estudiar como un fallo de plantilla de chat afecta al aprendizaje del canal de razonamiento en modelos MoE con LoRA.
- Auditoria interna del EU AI Act (con reservas): el modelo esta disenado para generar informes de brechas, pero en esta version no produce informes validos, por lo que solo serviria como linea base negativa.
- Comparacion de pipelines de SFT: sirve para contrastar configuraciones frente a las versiones v2 a v7 del mismo autor, que alcanzan puntuaciones de hasta 0.891 en test.
- Analisis de datos de entrenamiento: permite inspeccionar como el dataset halo-eu-ai-act-gap-dataset-sft se comporta cuando se entrena solo la respuesta final.
- Docencia sobre Deliberative Alignment: ejemplo practico de por que el enmascaramiento del canal de analisis degrada el rendimiento en tareas de razonamiento normativo.
- Evaluacion de metodologias de benchmark: util para validar el Examiner deterministico y el uso de splits de evaluacion y test en tareas de cumplimiento.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (model-index y tabla de ejecuciones):

| Modelo | Checkpoint | Eval split | Test split | MMLU val | MMLU test | AIReg-Bench kappa |
|---|---|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.411 | 0.896 | 0.840 | 0.744 |
| v1 (este modelo) | 75 | no ejecutado | 0.000 | no ejecutado | no ejecutado | no ejecutado |
| v2 | 75 | 0.871 | 0.857 | no fiable (bucles) | no ejecutado | -0.286 (3/120 parseados) |
| v3 | 150 | 0.860 | no ejecutado | no ejecutado | no ejecutado | 0.624 |
| v4 | 180 | 0.880 | 0.855 | 0.785 | 0.760 | 0.787 |
| v5 Alpha | 620 | 0.758 | no ejecutado | 0.848 | no ejecutado | no ejecutado |
| v5 Bravo | 380 | 0.828 | no ejecutado | 0.837 | no ejecutado | no ejecutado |
| v5 Charlie | 300 | 0.875 | 0.887 | 0.847 | 0.794 | 0.761 |
| v6 Alpha | 260 | 0.885 | 0.891 | 0.702 | 0.670 | 0.724 |
| v6 Bravo | 260 | 0.865 | 0.875 | 0.834 | 0.785 | 0.780 |
| v7 Alpha | 280 | 0.872 | 0.881 | 0.835 | 0.795 | 0.820 (111/120 parseados) |

Notas del autor: el task score es la puntuacion determinista del Examiner (JSON valido, estado correcto por requisito y reglas del informe), de 0 a 1, sin juez LLM. Los splits de evaluacion y test tienen 102 casos cada uno; el test nunca se entreno, pero si se uso durante la seleccion, por lo que las puntuaciones de test son algo optimistas. Las ejecuciones de tarea usan vLLM sobre 1 GPU H200, temperatura 0.3, reasoning_effort low, max_tokens 16000 y --recount_summary, salvo indicacion contraria. El test de base y v5 Charlie es la media de las semillas 0, 1 y 2. MMLU usa el examen de Halo con 1.531 preguntas de validacion y 14.042 de test. AIReg-Bench es el kappa ponderado contra valoraciones humanas sobre 120 items.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base gpt-oss-20b y de la cuantizacion elegida.
- GPU recomendadas segun el autor: 1 GPU H200 para ejecuciones de tarea con vLLM; 2 GPU H200 para el entrenamiento SFT.
- Cabe en GPU consumer: no disponible; no se especifica.
- Opciones de despliegue: vLLM (usado por el autor), y en general PEFT con el modelo base. Otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas en la informacion.
- Latencia y throughput: no disponibles; el autor reporta max_tokens 16000 y reasoning_effort low, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test split (EU AI Act gap) | MMLU test | Licencia | Estado |
|---|---|---|---|---|---|---|
| v1 (este modelo) | base gpt-oss-20b (no disponible) | no disponible | 0.000 | no ejecutado | apache-2.0 | Superado |
| v5 Charlie | base gpt-oss-20b (no disponible) | no disponible | 0.887 | 0.794 | apache-2.0 | Enviado a competicion |
| v7 Alpha | base gpt-oss-20b (no disponible) | no disponible | 0.881 | 0.795 | apache-2.0 | Variante posterior |
| gpt-oss-20b base | no disponible | no disponible | 0.411 | 0.840 | no disponible | Base sin ajuste |

## Limitaciones y advertencias

- Rendimiento nulo en la tarea objetivo: 0.000 en el split de test con 0 % de informes validos (temperatura 1.0).
- Fallo de configuracion documentado: el enmascaramiento del canal de analisis impidio aprender el razonamiento previo, rompiendo el enfoque de Deliberative Alignment.
- Version superada: el autor indica explicitamente que el modelo enviado es v5 Charlie, no esta version.
- Riesgo de alucinacion juridica: aunque no se evaluo en esta version, la tarea implica interpretacion normativa y cualquier salida debe verificarse por un experto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: solo ingles segun la model card.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo no es funcional para la tarea, por lo que su uso en produccion no es recomendable.
- Puntuaciones de test optimistas: el split de test se uso durante la seleccion, segun reconoce el autor.
- El repositorio ocupa 119.4 GB, lo que puede dificultar su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
- Modelo enviado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
