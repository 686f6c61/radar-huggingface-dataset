# Zesearch/Zevo-Math-L4

## Resumen

Zevo-Math-L4 es un adaptador LoRA de razonamiento matematico desarrollado por Zesearch mediante un proceso que el autor denomina "evolucion autonoma de modelos" en nivel de autonomia L4. En ese esquema, un sistema automatizado (Zevo) selecciona el modelo base, el metodo de entrenamiento, los datos y los detalles de ejecucion sin intervencion humana directa. El resultado es un adaptador sobre Qwen2.5-Math-7B-Instruct afinado con GRPO (Group Relative Policy Optimization), una variante de RL que optimiza directamente sobre recompensas verificables.

El modelo resuelve el problema de mejorar el rendimiento en tareas matematicas de competicion y aritmetica sobre un base ya especializado, con un enfasis en generalizacion medida en validacion. Su relevancia es doble: por un lado, ofrece un checkpoint matematico con resultados medidos en GSM8K (95,98 %), MATH500 (80,20 %) y AMC23 (57,50 %); por otro, sirve como caso de estudio de pipelines de entrenamiento autonomos, ya que la ejecucion publica expone el historial de entrenamiento y las decisiones tomadas por el agente.

El modelo tiene 7B parametros (heredados del base), se distribuye como adaptador PEFT de unos 0,3 GB, esta licenciado bajo Apache 2.0 y solo declara soporte para ingles. No es un modelo de proposito general: es un afinamiento matematico sobre un base matematico, pensado para investigacion en evolucion autonoma de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Math-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Math-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos del adaptador en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |
| Iteracion seleccionada | 15 |
| Metodo de entrenamiento | GRPO |
| Run ID | e0abbe99-8afd-4caa-b8bb-3d48f6a2ce78 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-Math-7B-Instruct, un transformer decoder-only de 7B parametros especializado en matematicas. El entrenamiento del adaptador emplea GRPO, un algoritmo de optimizacion por politica con recompensas relativas dentro de un grupo de muestras, habitual en el ajuste de modelos de razonamiento con recompensas verificables (respuesta final correcta). El autor indica que la iteracion 15 fue el checkpoint retenido tras seleccion por validacion, y que los resultados de test se evaluaron de forma independiente sin usarse para elegir el checkpoint.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni hiperparametros del adaptador (rango LoRA, alpha, modulos objetivo). Tampoco se especifica si hubo etapas previas de SFT ademas del GRPO. La innovacion destacable no es arquitectonica sino de proceso: el pipeline autonomo Zevo que selecciona base, metodo y datos, con journal de ejecucion publico.

## Capacidades

- Generacion de texto y razonamiento matematico: resolucion de problemas aritmeticos, de competicion y de nivel escolar (GSM8K, MATH500, AMC23, Olympiad, AIME).
- Razonamiento multi-paso en el dominio matematico, con cadenas de razonamiento antes de la respuesta final.
- Formato conversacional: la model card incluye plantilla de chat y ejemplo de generacion con `apply_chat_template`.
- Capacidad multilingue limitada: solo declara ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo "thinking" explicito ni etiquetas think en la model card.

## Casos de uso

- Evaluacion de pipelines de RL para matematicas: el adaptador sirve para reproducir y auditar el efecto de GRPO sobre un base matematico, comparando el checkpoint seleccionado (iteracion 15) con el baseline del paper.
- Investigacion en evolucion autonoma de modelos: el run publico permite estudiar como un agente elige base, datos y metodo, y contrastar sus decisiones con los resultados de validacion y test.
- Generacion de soluciones paso a paso para problemas de nivel escolar y competicion: util para construir datasets sinteticos de cadenas de razonamiento matematico que luego se filtran por respuesta final.
- Tutoria matematica en ingles: dado el rendimiento en GSM8K (95,98 %), puede emplearse en asistentes que expliquen problemas aritmeticos de primaria y secundaria, con supervision humana en produccion.
- Benchmarking interno de modelos matematicos: sirve como referencia de 7B afinado con GRPO frente a otros adaptadores y bases, usando los mismos conjuntos (MATH500, AMC23, AIME).
- Prototipado de evaluadores automaticos: sus salidas pueden usarse para entrenar o validar verificadores de respuestas matematicas en pipelines de RL.
- Fine-tuning posterior: al ser un adaptador PEFT sobre un base publico, se puede combinar o continuar entrenando para dominios especificos (fisica, ingenieria) partiendo de un checkpoint ya alineado con recompensas verificables.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validacion y test usan conjuntos distintos y no son intercambiables):

| Benchmark | Score (%) |
|---|---:|
| Validation suite average | 56,41 |
| Test suite average | 53,45 |
| Initial baseline Test (paper comparison) | 52,10 |
| Human Ref. Test (paper comparison) | 49,88 |
| val-omni | 23,94 |
| val-hendrycks | 88,89 |
| gsm8k | 95,98 |
| math500 | 80,20 |
| minerva | 33,46 |
| olympiad | 41,33 |
| aime2426 | 12,22 |
| amc23 | 57,50 |

El autor advierte que el baseline y la referencia humana siguen las tablas del paper, que los baselines se promedian entre evaluaciones de referencia y que las comparaciones pueden implicar modelos base distintos. No se aportan resultados de MMLU, HumanEval ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador sobre un base de 7B, la inferencia requiere cargar el base completo. En fp16/bf16, aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio en fp16 con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 de una sola peticion.
- Consumer GPU: si cabe en GPUs de 24 GB en fp16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits, siempre que se cargue el base cuantizado y se aplique el adaptador.
- Despliegue: al ser un adaptador PEFT, requiere `transformers` + `peft` + `accelerate`; para servicio de alto rendimiento puede fusionarse el adaptador en el base y servirse con vLLM o TGI. No se documenta soporte directo en llama.cpp/Ollama sin fusion y conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L4 | 7B (base) + LoRA | no disponible | GRPO sobre Qwen2.5-Math-7B-Instruct | Apache 2.0 | Adaptador en HF |
| Qwen2.5-Math-7B-Instruct | 7B | no disponible en esta ficha | SFT/RL matematico de Qwen | Apache 2.0 (segun base) | Pesos completos en HF |
| DeepSeek-Math-7B-Instruct | 7B | no disponible en esta ficha | RL matematico (GRPO) de DeepSeek | Licencia propia de DeepSeek | Pesos completos en HF |

La comparacion cuantitativa directa no esta disponible en la informacion proporcionada: el autor solo ofrece baseline y referencia humana agregadas del paper, sin desglose por modelo comparable.

## Limitaciones y advertencias

- Dominio estrecho: es un afinamiento matematico sobre un base matematico; no esta pensado para tareas generales de lenguaje, codigo o vision.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta evaluado y puede degradarse.
- Riesgo de alucinacion: la model card advierte explicitamente que las salidas pueden ser incorrectas o sesgadas; los scores no garantizan fiabilidad en entradas arbitrarias.
- Resultados de validacion bajos en algunos conjuntos: val-omni 23,94 % y aime2426 12,22 % indican dificultad en problemas de nivel olimpiada/AIME.
- Seleccion por validacion: el checkpoint retenido no es necesariamente el ultimo entrenado; quien reproduzca debe tener en cuenta la iteracion 15.
- Licencia: Apache 2.0 para el adaptador, pero el uso queda sujeto tambien a la licencia y terminos del modelo base Qwen2.5-Math-7B-Instruct.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- No se documentan sesgos especificos, limites de contexto ni presupuesto de generacion para benchmarks; el ejemplo de la model card usa `max_new_tokens=512` de forma ilustrativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
- Run publico de Zevo: https://console.zevoai.dev/runs/e0abbe99-8afd-4caa-b8bb-3d48f6a2ce78?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Zevo Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
