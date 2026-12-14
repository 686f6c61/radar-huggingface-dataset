# TheFireHacker/bubblspace-moe0.9b-a0.2b

## Resumen

BubblSpace MoE-0.9B-A0.2B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por TheFireHacker, un desarrollador individual. Cuenta con aproximadamente 915 millones de parametros totales y unos 211 millones activos por token, y esta disenado especificamente para tareas de codigo y uso agentico de herramientas. El proyecto se presenta como un ejercicio de transparencia total: pesos, checkpoints intermedios con estado del optimizador, codigo de entrenamiento y pipeline de datos estan publicados.

El modelo se entreno integramente en una unica GPU H100 con un presupuesto declarado de unos 1000 dolares y aproximadamente 40.000 millones de tokens de entrenamiento acumulados. El pipeline cubre preentrenamiento en ingles, entrenamiento continuo con codigo y datos de tool calling, una fase de conocimiento con Wikipedia completa, extension de contexto de 2k a 16k tokens mediante ajuste de la base RoPE, SFT con perdida solo en turnos del asistente y una ronda de RL con GRPO y recompensas verificables.

Es relevante ahora porque documenta de forma publica y reproducible el ciclo completo de entrenamiento de un MoE pequeno, incluyendo decisiones de datos, curvas de benchmark por fase y artefactos intermedios. No obstante, el propio autor advierte que es un modelo para aprender y que sus salidas no son fiables para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) entrenado desde cero |
| Parametros totales | 915.573.760 (≈915M) |
| Parametros activos | ≈211M por token |
| Longitud de contexto | 16.384 tokens (16k), extendido desde 2k en la fase 2.5b |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible (el preentrenamiento base es en ingles, segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con codigo de modelo y tokenizer con chat template |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos, con 915M parametros totales y 211M activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El entrenamiento se estructura en fases acumulativas: la fase 1 (10B tokens, FineWeb-Edu) construye la base en ingles; la fase 2 (hasta 22B tokens) anade codigo, tool calls y datos sinteticos de binding; la fase 2.5a (hasta 37,6B tokens) incorpora la Wikipedia completa, preguntas y respuestas factuales y datos de relaciones, con decaimiento temprano del learning rate; la fase 2.5b (hasta 39,1B tokens) extiende el contexto de 2k a 16k ajustando la base RoPE a 1e6.

Sobre esa base se aplica un SFT de 1.500 pasos (unos 0,8B tokens adicionales) con perdida calculada solo en los turnos del asistente y ventana de 16k, seguido de una ronda de RL con GRPO de 500 pasos y recompensas verificables en matematicas, problemas de tiempo, restricciones de instrucciones, codigo ejecutado en sandbox, tool calls, binding y equilibrio de rechazos. El entrenamiento completo se realizo en una sola H100, con estados intermedios publicados en un repositorio aparte de training states.

## Capacidades

- Generacion de texto conversacional en formato chat, con chat template incluido en el tokenizer.
- Razonamiento paso a paso en matematicas, reforzado mediante SFT y GRPO con recompensas verificables (GSM8K mejora de 9,6% a 12,4% tras RL).
- Generacion de codigo, con resultados medidos en HumanEval (14,6%) y MBPP (18,2%) en la fase 2.
- Tool calling: seleccion de la herramienta correcta, llamadas en paralelo y uso de los resultados devueltos por las herramientas (BFCL parallel sube de 24% a 40% tras RL).
- Seguimiento de instrucciones con restricciones, medido en IFEval (23% a 30% tras RL).
- Capacidad de agente multi-paso, entrenada con trazas de agente en la fase de SFT.
- Recuperacion de informacion en contexto largo: passkey retrieval del 70% a 4k tokens y 48% a 16k tokens.
- Conocimiento factual limitado, con TriviaQA del 15,8% en la fase 2.5a.
- No se documentan capacidades de vision, audio ni modo thinking explicito con etiquetas think.

## Casos de uso

- Prototipado de agentes con tool calling: el modelo puede seleccionar herramientas y encadenar llamadas en paralelo, lo que permite construir demos de asistentes con funciones externas antes de migrar a un modelo mayor.
- Educacion e investigacion sobre entrenamiento de LLM: al publicarse todos los checkpoints con estado del optimizador, sirve para estudiar el efecto de cada fase (datos de codigo, Wikipedia, extension de contexto) sobre las metricas.
- Generacion de codigo en entornos controlados: con HumanEval del 14,6% y MBPP del 18,2%, es util para tareas de autocompletado simple o para evaluar pipelines de sandbox de ejecucion, no para produccion.
- Experimentos de RL con recompensas verificables: el codigo y los planes de GRPO publicados permiten reproducir el bucle de RL sobre un modelo pequeno que cabe en una sola GPU.
- Evaluacion de recuperacion en contexto largo: su comportamiento medido en passkey retrieval a 4k y 16k lo hace util para probar estrategias de chunking y prompting en ventanas largas.
- Fine-tuning academico: con 915M parametros totales y licencia Apache 2.0, es un candidato para experimentos de ajuste supervisado en una unica GPU consumer o de gama profesional.
- Demostraciones de chat multi-turno: el chat template y el SFT con perdida solo en turnos del asistente permiten montar demos conversacionales ligeras, siempre con aviso de que las salidas no son fiables.

## Benchmarks y rendimiento

Datos publicados en la model card por fase (los porcentajes son los reportados por el autor):

| Benchmark | Fase 2 (22B) | Fase 2.5a (37,6B) | Tras RL v1 (40B) |
|---|---|---|---|
| HumanEval | 14,6% | no disponible | no disponible |
| MBPP | 18,2% | no disponible | no disponible |
| TriviaQA | no disponible | 15,8% | no disponible |
| BFCL multiple | no disponible | 26% | no disponible |
| BFCL parallel | no disponible | no disponible | 24% → 40% |
| IFEval | no disponible | no disponible | 23% → 30% |
| GSM8K | no disponible | no disponible | 9,6% → 12,4% |
| Media inglesa (6 tareas) | 47,2 (fase 1) | 47,9 | no disponible |
| Passkey retrieval | no disponible | no disponible | 70% a 4k / 48% a 16k |

El autor afirma que el modelo supera a OLMo-2 1B y Pythia en pares gemelos de WinoGrande con el mismo numero de tokens, pero no se aportan las cifras concretas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 915M parametros en fp16, unos 1,8 GB de pesos; en fp32, unos 3,7 GB. El repositorio ocupa 54,9 GB por incluir multiples checkpoints, no por el tamano del modelo final.
- GPU recomendadas: el entrenamiento se realizo en una H100, pero la inferencia del modelo final cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores.
- Cabe en GPU consumer: si, con amplio margen en fp16 y en cuantizaciones de 8 o 4 bits (aunque no se publican pesos GGUF oficiales).
- Opciones de despliegue: al publicarse codigo de modelo y `generate.py`, la via natural es transformers con `trust_remote_code`; no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| BubblSpace MoE-0.9B-A0.2B | ≈915M | ≈211M | 16k | Apache 2.0 | Entrenado desde cero en 1 H100, foco en codigo y tool calling |
| OLMo-2 1B | ≈1B | denso | no disponible en esta ficha | Apache 2.0 | Referencia citada por el autor en WinoGrande; sin cifras publicadas aqui |
| Pythia 1B | ≈1B | denso | 2k (serie Pythia) | Apache 2.0 | Referencia citada por el autor en WinoGrande; sin cifras publicadas aqui |

La comparacion cuantitativa con OLMo-2 1B y Pythia no esta disponible en la informacion proporcionada; solo se afirma una ventaja en pares gemelos de WinoGrande sin detallar los numeros.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno para aprender y que sus salidas no son fiables; no debe usarse en produccion.
- Riesgo alto de alucinacion: el conocimiento factual es limitado (TriviaQA 15,8%) y el rendimiento en tareas de razonamiento es bajo (GSM8K 12,4% tras RL).
- Rendimiento en codigo modesto (HumanEval 14,6%, MBPP 18,2%), insuficiente para generacion de codigo fiable.
- Contexto efectivo limitado: aunque la ventana es de 16k, el passkey retrieval cae al 48% a esa longitud.
- Idiomas: la model card solo describe preentrenamiento en ingles; no se declaran idiomas soportados y el rendimiento en castellano no esta medido.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas hacen desaconsejable ese uso.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni integracion con frameworks de servido de alto rendimiento, lo que complica el despliegue estandar.
- Proyecto de un unico desarrollador con pocas descargas y likes; soporte y mantenimiento inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheFireHacker/bubblspace-moe0.9b-a0.2b
- Pagina del proyecto: https://bubblspace.com
- Repositorio GitHub: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B
- Training states (checkpoints con estado del optimizador): https://huggingface.co/TheFireHacker/bubblspace-moe0.9b-a0.2b-training-states
- Panel de W&B: https://forge.coreweave.com/wandb/firehacker/moe0-9b-a0-2b
- Plan de la fase 2: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/doc/plan-02-phase-2-continual-training.md
- Plan de la fase 2.5: https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/doc/plan-03-phase-2.5-knowledge-context.md
- Plan de la fase 3 (SFT): https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/doc/plan-04-phase-3-sft.md
- Plan de la fase 4 (RL): https://github.com/thefirehacker/bubblspace-MoE-0.9B-A0.2B/blob/main/doc/plan-06-phase-4-rl.md
