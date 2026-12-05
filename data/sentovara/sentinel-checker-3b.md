# Sentovara/Sentinel-Checker-3B

## Resumen

Sentinel Checker 3B es un adaptador LoRA construido sobre SmolLM3-3B de Hugging Face, desarrollado por Sentovara. Su funcion es actuar como verificador externo de respuestas generadas por otros modelos: recibe una pregunta y una respuesta escrita por cualquier IA y emite un veredicto binario (`LIKELY RIGHT` o `LIKELY WRONG`) junto con una probabilidad calibrada `p_right` entre 0 y 1. Resuelve el problema de la confianza en produccion con LLMs: en lugar de confiar ciegamente en la salida de un modelo, el Checker permite derivar a revision humana o a una segunda pasada solo las respuestas dudosas.

El modelo se apoya en SmolLM3-3B (arquitectura transformer densa de 3B parametros) mediante un adaptador LoRA de rango 16 sobre todas las proyecciones. El entrenamiento fue notablemente economico: 20.000 ejemplos, una sola pasada y un coste de computo de aproximadamente 11 dolares en una instancia AWS ml.g7e.12xlarge. La relevancia actual reside en que ofrece un mecanismo de calibracion ligero y barato para pipelines de agentes y sistemas RAG, donde el coste de un error factual es alto.

La innovacion principal no esta en la arquitectura sino en el enfoque: un modelo pequeno que juzga la correccion de respuestas de modelos mucho mayores (Qwen4-35B-A3B, Mistral-Small-24B) sin haberlos visto en entrenamiento, con AUROC de 0,890 y 0,880 respectivamente. Es un adaptador, no un modelo completo, por lo que requiere cargar SmolLM3-3B como base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32, dropout 0.05) sobre SmolLM3-3B (transformer denso) |
| Parametros totales | 3B (modelo base) + adaptador LoRA (no se especifica el numero exacto de parametros del adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de SmolLM3-3B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base SmolLM3-3B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B (revision `a07cc9a04f16550a088caea529712d1d335b0ac1`), un transformer denso de 3B parametros. El LoRA usa rango 16, alpha 32, dropout 0.05 sobre todas las proyecciones, con tasa de aprendizaje 1e-4, 16 ejemplos por paso, una sola pasada (1.250 pasos) y calculo de perdida unicamente sobre el veredicto. El entrenamiento se ejecuto en una sola instancia AWS ml.g7e.12xlarge en Londres, con un coste de computo de aproximadamente 11 dolares para el entrenamiento y ambas pruebas.

El dataset de entrenamiento consta de 20.000 ejemplos de preguntas con respuestas de IA ya marcadas como correctas o incorrectas por script, con reparto equitativo entre tres modelos generadores (Olmo 3 7B Instruct, Olmo 3.1 32B Instruct y Qwen3.5-122B-A10B), mitad correctas y mitad incorrectas. Las preguntas de entrenamiento no se solapan con las de test. El Checker lee un prompt fijo con la pregunta y la respuesta y compara la probabilidad de `RIGHT` frente a `WRONG` tras la palabra `LIKELY`, usando la plantilla de chat de SmolLM3 con `enable_thinking=False`.

## Capacidades

- Verificacion binaria de respuestas: emite `LIKELY RIGHT` o `LIKELY WRONG` para una respuesta dada a una pregunta.
- Puntuacion de confianza calibrada: expone `p_right` como numero entre 0 y 1, permitiendo umbrales ajustables (estricto a 0,5 o permisivo a 0,2).
- Verificacion cruzada de modelos no vistos: funciona sobre respuestas de modelos que no aparecen en el entrenamiento (Qwen4-35B-A3B, Mistral-Small-24B).
- Deteccion de respuestas incorrectas: en el umbral estricto captura el 98,5% de las respuestas erroneas en los tests publicados.
- Ambito de un solo turno: evalua pares pregunta-respuesta, no conversaciones multi-turno.
- Sin tool calling, sin function calling, sin capacidades de agente y sin vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Verificacion en pipelines RAG: tras recuperar contexto y generar una respuesta, el Checker puntua la salida; las respuestas con `p_right` por debajo del umbral se derivan a busqueda adicional o a un modelo mayor, reduciendo el coste de revisiones innecesarias.
- Ahorro en cascada de modelos: en lugar de escalar cada consulta a un modelo de 35B o 122B, se usa un modelo pequeno y solo se reencamina al grande cuando el Checker marca la respuesta como dudosa; el umbral estricto deja pasar solo el 16,4% de respuestas como fiables.
- Moderacion de contenido factual en atencion al cliente: las respuestas automaticas sobre datos de producto o politicas se validan antes de enviarse; las que no superan el umbral se enrutan a un agente humano.
- Control de calidad en generacion de datos sinteticos: al crear datasets de entrenamiento con modelos grandes, el Checker filtra respuestas dudosas y conserva solo las que superan el umbral estricto, mejorando la precision del corpus.
- Evaluacion de asistentes de matematicas: para respuestas de problemas GSM8K, el Checker confia en la mayoria de respuestas correctas (96,6% de precision sobre las que acepta en el umbral estricto), util para triaje previo a revision.
- Guardrail en agentes autonomos: cada paso intermedio que produzca una respuesta factual puede validarse antes de que el agente continue, evitando propagar errores en cadenas de razonamiento multi-paso.
- Investigacion sobre calibracion: con solo 11 dolares de coste de entrenamiento, sirve como referencia reproducible para estudiar verificadores externos de bajo coste frente a modelos de recompensa mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre 9.255 preguntas (GSM8K test, Natural Questions validation, SimpleQA) respondidas por dos modelos no vistos en entrenamiento:

| Metrica | Qwen4-35B-A3B | Mistral-Small-24B |
|---|---|---|
| Respuestas correctas globales | 29,6% | 29,0% |
| Estricto (0,5): acierto entre las que confia | 93,4% | 93,7% |
| Estricto: proporcion de respuestas en las que confia | 16,4% | 16,4% |
| Estricto: respuestas erroneas detectadas | 98,5% | 98,5% |
| Opcion 20% (0,2): acierto entre las que confia | 78,0% | 76,3% |
| Opcion 20%: correctas en las que confia | 72,1% | 69,8% |
| Opcion 20%: erroneas detectadas | 91,2% | 91,1% |
| AUROC | 0,890 | 0,880 |

Comparacion con el modelo base sin adaptador: SmolLM3-3B sin ajuste confia en el 72% de las respuestas y solo el 37,5% de esas son correctas (AUROC 0,821).

Desglose por tipo de pregunta (estricto, respuestas de Mistral): matematicas (GSM8K) 1.280 confiadas, 96,6% correctas; hechos generales (NQ) 220 confiadas, 81,8% correctas; hechos dificiles (SimpleQA) 17 confiadas, 23,5% correctas.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 0,1 GB; el modelo base SmolLM3-3B requiere aproximadamente 6-7 GB en FP16 y unos 2-3 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o mas para FP16; RTX 3060/4060 (8-12 GB), RTX 4090, A100, H100 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; en 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `transformers` + `peft` sobre el modelo base; para servir en produccion puede fusionarse con el base y exportarse a vLLM o TGI. No se menciona soporte nativo de llama.cpp u Ollama para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 3B, se espera una latencia baja por consulta, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel Checker 3B | 3B (base) + LoRA | no disponible | Verificador externo de respuestas | Apache-2.0 | Hugging Face |
| SmolLM3-3B (base, sin adaptador) | 3B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Modelos de recompensa tipo ArmoRM / Skywork-Reward | 7B-8B tipicamente | variable | Puntuacion de respuestas para RLHF | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros verificadores en la informacion proporcionada. La comparacion mas directa disponible es con el propio SmolLM3-3B sin adaptador, donde el Checker mejora el AUROC de 0,821 a 0,890 y eleva la precision entre las respuestas aceptadas del 37,5% al 93,4% en el umbral estricto.

## Limitaciones y advertencias

- Solo probado con respuestas cortas (hechos de una linea y desarrollos matematicos); no se ha evaluado con respuestas largas como ensayos o consejos.
- Unicamente en ingles; no soporta otros idiomas.
- En matematicas la mayoria de respuestas ya son correctas, por lo que el Checker confia en casi todas y solo detecta en torno al 40% de las respuestas erroneas en el umbral estricto.
- En preguntas factuales muy dificiles (SimpleQA) confia en muy pocas respuestas; aunque es la direccion segura, las pocas que acepta suelen ser erroneas (23,5% de acierto), por lo que los hechos oscuros requieren verificacion adicional independientemente de la puntuacion.
- El veredicto es un juicio, no una comprobacion factual: no consulta fuentes ni realiza busquedas.
- Riesgo de sesgo heredado del modelo base y de los datos de entrenamiento (respuestas de Olmo, Qwen y Mistral); no se documentan analisis de sesgo.
- Riesgo de alucinacion en el propio veredicto: puede marcar como correcta una respuesta incorrecta o viceversa, especialmente fuera de la distribucion de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base SmolLM3-3B, cuya licencia tambien es Apache-2.0; conviene verificar los terminos del base en cada version.
- El adaptador no incluye el modelo base: es necesario descargar SmolLM3-3B en la revision indicada para su uso.
- No soporta tool calling, agentes ni multi-turno de forma nativa; su uso es como componente de un pipeline mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-Checker-3B
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Organizacion Sentovara: https://huggingface.co/Sentovara
- Script de ejemplo: https://huggingface.co/Sentovara/Sentinel-Checker-3B/blob/main/example.py
- Resultados completos: https://huggingface.co/Sentovara/Sentinel-Checker-3B/tree/main/results
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Natural Questions: https://huggingface.co/datasets/google-research-datasets/natural_questions
- Dataset SimpleQA: https://huggingface.co/datasets/basicv8vc/SimpleQA
