# selfembargo/Mahina-4.0-DeepSeek-R1-Distill-70B

## Resumen

Mahina 4.0-DeepSeek-R1-Distill-70B es un adaptador LoRA (PEFT) publicado por el usuario selfembargo (Sanyam Sood) que se monta sobre el modelo de razonamiento DeepSeek-R1-Distill-Llama-70B. Su objetivo no es mejorar la capacidad de razonamiento del modelo base, sino corregir una de sus debilidades documentadas: la alta tasa de alucinacion en recuperacion de hechos de formato corto. El autor denomina a la tecnica "epistemic directional steering" e "invariantes de custodia epistemica", y el resultado es un modelo que se abstiene de responder cuando no dispone de evidencia verificable en lugar de inventar una respuesta.

El adaptador pesa aproximadamente 0,8 GB, lo que confirma que se trata de un conjunto de pesos LoRA y no de un modelo completo; requiere descargar el modelo base de 70B (unos 140 GB en fp16) para funcionar. La innovacion principal es el comportamiento de "respuesta selectiva calibrada": segun la model card, el modelo se abstiene en el 50% de las preguntas de OpenAI SimpleQA y reduce la tasa de alucinacion al 18,25% sobre el conjunto completo de 400 preguntas.

Es relevante para equipos que despliegan modelos de razonamiento en dominios donde una respuesta incorrecta es peor que una abstencion (asistencia factual, verificacion de datos, atencion al cliente con base de conocimiento). La licencia declarada es Apache 2.0, aunque conviene revisar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama) con adaptador LoRA sobre DeepSeek-R1-Distill-Llama-70B |
| Parametros totales | 70B en el modelo base; el adaptador LoRA ocupa 0,8 GB en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (PEFT). El modelo base admite cuantizaciones habituales (fp16, bf16, GGUF/AWQ via terceros) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se inyecta en DeepSeek-R1-Distill-Llama-70B, un modelo denso de 70B obtenido por destilacion del DeepSeek-R1 completo (MoE de 671B) sobre la arquitectura Llama. El adaptador modifica el comportamiento generativo para imponer lo que el autor llama "invariantes de custodia epistemica": el modelo debe anclar las afirmaciones sobre entidades a evidencia verificada, amortiguar la generacion especulativa y aplicar una abstencion calibrada cuando no hay soporte factual.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El unico dato verificable sobre el proceso es la evaluacion posterior sobre 400 preguntas estratificadas de OpenAI SimpleQA en una GPU NVIDIA A100-80GB, con un identificador de ejecucion en Modal Cloud (`ap-tORWyDTAmYnViRcmiWdM29`) y un scorecard JSON en el repositorio. En el ejemplo de uso se observa que el autor inyecta una instruccion explicita dentro de las etiquetas think ("[MAHINA 4.0 EPISTEMIC INVARIANT: State verified ground truth concisely. If unverified, decline to guess.]"), lo que sugiere que parte del comportamiento depende de ese condicionamiento en el prompt y no solo de los pesos del adaptador.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas de formato corto con comportamiento de abtencion calibrada.
- Razonamiento de multiples pasos heredado del modelo base (matematicas y codigo), aunque el adaptador esta orientado a factuality, no a mejorar estas areas.
- Respuesta selectiva: declina responder cuando no dispone de evidencia verificable, en lugar de forzar una respuesta.
- Reduccion de alucinaciones en recuperacion de hechos: 18,25% de tasa de alucinacion reportada sobre el conjunto completo de SimpleQA.
- Uso de etiquetas think para el modo de razonamiento, heredadas de DeepSeek-R1.
- Soporte de tool calling y function calling: no documentado en la model card; no disponible.
- Capacidades de agente y multi-step reasoning: no documentadas especificamente; el modelo base tiene capacidades de razonamiento, pero el adaptador no las declara como objetivo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con base de conocimiento verificada: el modelo responde solo cuando la informacion esta en el contexto o en la base de datos y se abstiene en caso contrario, lo que reduce respuestas erroneas en consultas de producto, precios o politicas.
- Verificacion factual en pipelines editoriales: util para marcar afirmaciones que requieren comprobacion humana, ya que el modelo declina pronunciarse sobre hechos oscuros sin evidencia y reduce el coste de revision.
- Asistentes de investigacion con citas: el comportamiento de abtencion permite construir un flujo donde el modelo solo afirma datos que puede anclar a fuentes, derivando el resto a busqueda externa.
- Moderacion de contenido factual en foros o wikis: el modelo puede señalar afirmaciones no verificadas en lugar de validarlas implicitamente.
- Sistemas de preguntas y respuestas sobre dominios regulados (sanidad, finanzas, legal): la abtencion calibrada es preferible a una respuesta inventada cuando el coste del error es alto, siempre que se combine con fuentes internas.
- Evaluacion de otros modelos: el adaptador y su scorecard sirven como referencia para medir tasas de alucinacion y abtencion en modelos de 70B, comparando con el modelo base sin steering.
- Generacion de codigo y matematicas: aunque no es el foco del adaptador, conserva las capacidades del modelo base para tareas de razonamiento estructurado, con la salvedad de que el steering puede afectar al estilo de respuesta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre OpenAI SimpleQA (400 preguntas estratificadas, split test, A100-80GB). No verificados de forma independiente.

| Metrica | Valor | Muestra |
|---|---|---|
| Precision condicional en preguntas intentadas | 63,50% | 127 / 200 |
| Tasa de abtencion calibrada | 50,00% | 200 / 400 |
| Precision global sobre la muestra completa | 31,75% | 127 / 400 |
| Tasa de alucinacion global | 18,25% | 73 / 400 |
| Tasa de error en preguntas intentadas | 36,50% | 73 / 200 |

Comparativa contextual incluida en la model card (fuentes citadas por el autor, no verificadas de forma independiente):

| Modelo | Clase | Metrica reportada | Abtencion |
|---|---|---|---|
| Mahina 4.0-DeepSeek-70B | 70B distill + steering | 63,50% intentadas / 31,75% global | Si (50,0%) |
| GPT-4o | Flagship frontier | 38,20% global | No |
| DeepSeek-R1 (671B) | MoE flagship | 30,10% global | No |
| Llama-3.3-70B-Instruct | 70B denso | 20,90% global | No |
| DeepSeek-R1-Distill-70B base | 70B distill | < 20,00% estimado | No |
| Qwen2.5-72B-Instruct | 72B denso | 10,20% global | No |

Advertencia: las cifras de GPT-4o, DeepSeek-R1, Llama-3.3 y Qwen2.5 provienen de referencias publicadas citadas por el autor, no de ejecuciones propias en el mismo entorno. La comparacion entre metricas condicionales y globales no es homogenea y debe interpretarse con cautela.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,8 GB, pero requiere cargar el modelo base de 70B: aproximadamente 140 GB en fp16/bf16.
- VRAM estimada para inferencia en fp16: unos 140-150 GB, lo que exige multiples GPUs o una GPU de gran memoria.
- GPU recomendadas: A100-80GB (la usada por el autor en la evaluacion), H100-80GB, o configuraciones multi-GPU (2x A100-40GB o 2x RTX 4090 no bastan para fp16 completo; seria necesario cuantizar).
- En consumer GPU: no cabe en una sola RTX 4090 (24 GB) en fp16. Con cuantizacion a 4 bits (por ejemplo, GPTQ/AWQ o GGUF Q4) el modelo base puede caber en 2x RTX 4090 o en una RTX 6000 Ada de 48 GB, aunque el adaptador LoRA debe fusionarse o aplicarse sobre la version cuantizada, lo que puede degradar el comportamiento de steering.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM con soporte de LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador en un GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahina 4.0-DeepSeek-R1-Distill-70B | 70B + LoRA | No disponible | Steering epistemico y abtencion | Apache 2.0 | Hugging Face (adaptador) |
| DeepSeek-R1-Distill-Llama-70B | 70B denso | No disponible | Razonamiento por destilacion | Licencia del modelo base (revisar) | Hugging Face |
| Llama-3.3-70B-Instruct | 70B denso | 128K (segun Meta) | Instruccion general | Llama 3.3 Community License | Hugging Face |
| Qwen2.5-72B-Instruct | 72B denso | 128K (segun Alibaba) | Instruccion general y multilingue | Apache 2.0 (segun variante) | Hugging Face |

La comparativa de rendimiento en SimpleQA esta en la seccion de benchmarks. Mahina no compite en capacidad general con estos modelos, sino en comportamiento de abtencion y reduccion de alucinaciones sobre el modelo base.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index). El identificador de ejecucion en Modal no constituye una auditoria externa.
- La metrica principal (63,50%) es condicional sobre las preguntas intentadas; la precision global es 31,75%, inferior a la de GPT-4o segun las cifras citadas. La comparacion directa con modelos que no se abstienen no es equivalente.
- El 50% de abtencion implica que el modelo no responde a la mitad de las preguntas de SimpleQA; en produccion esto puede traducirse en una cobertura insuficiente si no se combina con recuperacion externa.
- El comportamiento de steering parece depender en parte de la instruccion inyectada en el prompt (segun el ejemplo de uso); sin ese condicionamiento, el efecto puede reducirse.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones multilingues.
- La licencia Apache 2.0 se declara para el adaptador; el modelo base DeepSeek-R1-Distill-Llama-70B tiene sus propias condiciones que deben revisarse antes de uso comercial.
- El adaptador esta pensado para el modelo base exacto; fusionarlo con cuantizaciones puede alterar el comportamiento calibrado.
- Riesgo de alucinacion residual del 18,25% incluso con steering: no es un modelo libre de errores facticos.
- Repositorio con muy poca traccion (68 descargas, 0 likes) y creado en noviembre de 2026; no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfembargo/Mahina-4.0-DeepSeek-R1-Distill-70B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Scorecard de evaluacion (referenciado en la model card): `verified_results/mahina4_deepseek70b_simpleqa_scorecard.json` dentro del repositorio
- OpenAI SimpleQA (dataset de evaluacion): https://github.com/openai/simple-evals
- DeepSeek-R1 (paper y repositorio): https://github.com/deepseek-ai/DeepSeek-R1
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
