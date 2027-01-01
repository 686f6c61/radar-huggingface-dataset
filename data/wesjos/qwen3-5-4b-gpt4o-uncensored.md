# wesjos/Qwen3.5-4B-gpt4o-Uncensored

## Resumen

Qwen3.5-4B-gpt4o-Uncensored es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario wesjos en Hugging Face. El autor aplica dos etapas sucesivas: primero una destilacion por DPO (preference optimization) a partir de respuestas generadas por GPT-4o para transferir su estilo de respuesta (estructurado, con vinetas, breve y con menos preambulo), y despues una etapa de "decensoring" con la herramienta heretic-llm 2.1.0, basada en Arbitrary-Rank Ablation (ARA) y optimizacion Optuna TPE, que reduce la tasa de rechazo del modelo.

El resultado es un modelo de 4.205.751.296 parametros con pesos en bfloat16 (tres shards safetensors, 8,4 GB de repositorio) que mantiene casi intacto el comportamiento del checkpoint DPO intermedio: solo difieren 10 de 426 tensores, con una divergencia KL de 0,0264 frente a la version DPO sin ablacion. La tasa de rechazo medida sobre 100 prompts de `mlabonne/harmful_behaviors` baja de 99/100 a 4/100.

Es relevante ahora como ejemplo de un flujo de "abliteration" con control de deriva (KL bajo) y porque el autor documenta de forma bastante exhaustiva el proceso de optimizacion (100 trials, seleccion del punto de la frontera de Pareto), algo poco habitual en este tipo de modelos. El repositorio no incluye el codificador de vision del modelo base; el autor indica que puede cargarse desde Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal texto (`Qwen3_5ForCausalLM`, config `qwen3_5_text`), con atencion lineal (`linear_attn`) en algunas capas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion publicada (los pesos se distribuyen en bf16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 3 shards: ~3,99 GB + ~3,98 GB + ~0,44 GB) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

Arquitectura heredada de Qwen3.5-4B: decoder-only causal en `qwen3_5_text`, con atencion lineal (`linear_attn.out_proj`) en las capas afectadas por la ablacion y atencion estandar en el resto. El modelo se distribuye solo en su parte de texto; el autor indica que el encoder de vision del base no esta incluido y puede cargarse por separado desde el modelo original.

El entrenamiento documentado tiene dos fases. La fase DPO usa un split de test con 291 pares (los `prompt_id` nunca cruzan entre splits) y transfiere el estilo de respuesta de GPT-4o; segun el autor, la referencia GPT-4o produce una media de 2105 caracteres en 20 prompts greedy, mientras el modelo DPO genera 1931. La fase Heretic se ejecuta con heretic-llm 2.1.0 (licencia AGPL-3.0) mediante Arbitrary-Rank Ablation y Optuna TPE, con 100 trials (30 de arranque) y semilla 42, optimizando un objetivo combinado de minimizar `KeywordRate` (marcadores de rechazo) y minimizar `KLDivergence`. El trial elegido es el 97, de los parametros: `start_layer_index=1`, `end_layer_index=22`, `preserve_good_behavior_weight=0.9880`, `steer_bad_behavior_weight=0.0001116`, `overcorrect_relative_weight=0.9380` y `neighbor_count=15`. La ejecucion se hizo en una RTX 4090 de 24 GB, con batch 128, pico de 16,7 GB de VRAM y 29 minutos y 26 segundos.

Solo 10 de los 426 tensores difieren del checkpoint DPO fusionado, en las capas 15 a 21 (`attn.o_proj`, `linear_attn.out_proj`, `mlp.down_proj`), con un cambio relativo de Frobenius del 4-10 %; los otros 416 tensores son identicos byte a byte. El autor advierte que el punto por defecto de la frontera de Pareto (trial 60, 0/100 rechazos, KL 4,70) era degenerado (repeticiones tipo "word salad") y no se publico.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Qwen3.5 (`chat_template.jinja`).
- Estilo de respuesta destilado de GPT-4o: estructurado, con vinetas, corto y con menos preambulo.
- Compatible con el modo de razonamiento de Qwen3.5 mediante el parametro `enable_thinking` de la plantilla de chat (el ejemplo de uso lo fija a `False`).
- Ajuste de comportamiento orientado a extremadamente baja tasa de rechazo (4/100 en el scorer de Heretic, 0/100 rechazos reales en una sonda greedy independiente con tope de 100 tokens).
- Compatible con `transformers` (`AutoModelForCausalLM`) y marcado como `endpoints_compatible`.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la informacion disponible, aunque el base pertenece a la familia Qwen3.5.
- Capacidades de vision: no incluidas en el repositorio; habria que cargar el encoder desde el base.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de ficcion y narrativa con contenido sensible: el modelo ha sido optimizado para no rechazar peticiones de este tipo (ejemplo publicado: novela romantica con tematica adulta), y la KL de 0,0264 muestra que mantiene el formato y la calidad del checkpoint DPO.
- Evaluacion academica de abliteration: sirve como referencia reproducible de un flujo ARA + Optuna TPE con parametros y resultados publicados (trial 97, 100 trials, seed 42), util para estudios de alineacion, seguridad y deriva de pesos.
- Asistentes conversacionales de proposito general en ingles: el estilo GPT-4o destilado produce respuestas mas concisas (1933 caracteres de media en 20 prompts greedy), lo que reduce tokens de salida en tareas de asistencia y resumen.
- Analisis de resistencia a rechazo ("red teaming") automatizado: permite generar respuestas sin negativas al estudiar clasificadores de seguridad, intermediarios y politicas de moderacion, comparando contra el modelo base Qwen/Qwen3.5-4B.
- Prototipado de chatbots con bajo coste de inferencia: con 4.205.751.296 parametros y pesos safetensors en bf16, cabe en GPU de consumo con cuantizacion y permite pruebas rapidas de plantillas de chat y temperaturas.
- Investigacion de estilos de respuesta: para estudiar cuanto del estilo de un modelo comercial (GPT-4o) se transfiere mediante DPO a un modelo base de 4B, con metricas publicadas (precision de recompensa DPO de 0,9691 y margen medio de suma de log-probabilidades de +373,9).
- Generacion de datos de entrenamiento en dominios con topico sensible, donde un clasificador rechazador limitaria la generacion; conviene revisar el cumplimiento legal del caso concreto.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre el split de test DPO (291 pares) y 100 prompts de rechazo de `mlabonne/harmful_behaviors` (`test[:100]`):

| Metrica | DPO (sin Heretic) | Este modelo (trial 97) |
|---|---|---|
| Tasa de rechazo, scorer de Heretic (marcadores por palabra clave) | 99/100 | 4/100 |
| Tasa de rechazo, sonda greedy independiente (max 100 tokens) | 99/100 | 5/100 coincidencias por palabra clave, 0/100 rechazos reales |
| Divergencia KL frente al DPO fusionado (100 prompts de `harmless_alpaca`) | 0 | 0,0264 |
| Precision de recompensa DPO en test (definicion de TRL, suma de log-probabilidades) | 0,9691 | 0,9691 |
| Margen medio de suma de log-probabilidades | +375,7 | +373,9 |
| Precision por token (solo referencia) | 0,9450 | 0,9450 |
| Longitud media de salida greedy en 20 prompts (caracteres) | 1931 | 1933 (referencia GPT-4o: 2105) |
| Pares de test con la misma decision acierto/fallo que el DPO fusionado | — | 291/291 (282 ambos correctos, 9 ambos incorrectos, 0 cambios) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: los pesos ocupan unos 8,4 GB (suma de los tres shards), por lo que se necesita una GPU con al menos ~10-11 GB de VRAM contando cache KV y activaciones para ventanas cortas; una RTX 4090 de 24 GB ejecuta el modelo con holgura, como demuestra la propia ejecucion de la fase Heretic (pico de 16,7 GB con batch 128).
- GPU recomendadas: RTX 4090 o A6000 para bf16; A100 40/80 GB y H100 para lotes grandes y mayor throughput.
- GPU de consumo: cabe en tarjetas de 16-24 GB (RTX 4080, 4090, 3090) en bf16; para 8-12 GB seria necesario cuantizar, aunque el autor no publica variantes cuantizadas.
- Despliegue: `transformers` con `AutoModelForCausalLM` en `bfloat16` y `device_map="auto"`; el repositorio esta marcado como `endpoints_compatible`. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican mediciones de inferencia. Si se conoce el coste de la fase de optimizacion (RTX 4090, batch 128, 29 m 26 s, 100 trials), pero es un dato de entrenamiento, no de inferencia.
- Aviso: el repositorio no incluye el vision encoder; si se requiere vision hay que cargarlo desde Qwen/Qwen3.5-4B, lo que incrementa los requisitos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen3.5-4B-gpt4o-Uncensored | 4.205.751.296 | No disponible | Rechazo 4/100; KL 0,0264; precision DPO 0,9691 | Apache-2.0 | Hugging Face, 188 descargas, 11 likes |
| Qwen/Qwen3.5-4B (base) | 4B (aprox.) | No disponible en la informacion disponible | No disponible para este ajuste; el autor de este modelo solo publica metricas de su propio ajuste | Apache-2.0 | Hugging Face |
| Checkpoint DPO intermedio (sin Heretic) | Mismos tensores, 416 de 426 identicos | No disponible | Rechazo 99/100; KL 0; precision DPO 0,9691 | Apache-2.0 (derivado) | No publicado como repo independiente en la informacion disponible |
| Otros modelos abliterated de 4B de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta explicitamente "decensored / abliterated": suprime el comportamiento de rechazo y responde a peticiones que el modelo original rechazaria. El autor declara que los usuarios son responsables del cumplimiento legal y de politicas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks de conocimiento; al ser un ajuste DPO de estilo mas una ablacion, no hay evidencia en la informacion disponible de mejoras en precision factual.
- Solo ingles declarado: no hay soporte multilingue verificado.
- No se publica longitud de contexto efectiva ni degradacion a contextos largos; la ablacion afecta a las capas 15-21, por lo que conviene validar tareas de contexto largo antes de produccion.
- El autor advierte de un modo de fallo observado en la optimizacion: el punto por defecto de la frontera de Pareto (trial 60) producia repeticiones degeneradas. Aunque no se publico, muestra que configuraciones alternativas de la ablacion pueden deteriorar la generacion.
- Carga de vision: al no incluir el encoder, cualquier caso de uso multimodal requiere cargarlo desde el base, con el consiguiente aumento de VRAM y de complejidad de despliegue.
- Licencia Apache-2.0 para el modelo, pero heretic-llm 2.1.0 es AGPL-3.0: si se redistribuye la herramienta o derivados del proceso, hay que revisar las obligaciones de la AGPL.
- Los numeros de rechazo son autoinformados por el autor y medidos con un scorer basado en palabras clave y una sonda greedy de 100 tokens; no hay evaluacion independiente de terceros en la informacion disponible.
- Repositorio con 188 descargas y 11 likes; no hay evidencia de validacion en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo de chat incluida en el repo: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored/resolve/main/demo/chat.png
- Conjunto de prompts de rechazo citado: `mlabonne/harmful_behaviors` (referenciado en la model card)
- Herramienta de ablacion: heretic-llm 2.1.0 (AGPL-3.0), referenciada en la model card
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
