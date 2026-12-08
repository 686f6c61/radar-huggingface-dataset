# zroe1/qwen3.5-9b-ultradata-if-gate-grpo-lora-step250

## Resumen

El modelo `zroe1/qwen3.5-9b-ultradata-if-gate-grpo-lora-step250` es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla el usuario zroe1 y su objetivo es mejorar simultáneamente el cumplimiento de instrucciones (instruction following) y el rendimiento en tareas de razonamiento, matematicas, codigo y contexto largo, sin sacrificar la calidad real de las respuestas.

La innovacion principal es una recompensa de instruction following con puerta (gate): una respuesta solo recibe la recompensa del verificador de formato si un juez externo (Qwen3-32B con thinking activado) determina que la respuesta realmente intenta resolver la tarea. Esto corrige un problema observado en un entrenamiento previo sin puerta, donde el modelo aprendia a escribir respuestas mas cortas que cumplian las reglas de formato sin abordar la tarea.

Se trata de un adaptador de investigacion con 0 descargas y 0 likes en el momento de la consulta, publicado el 8 de diciembre de 2026, con licencia Apache 2.0 y un tamano de repositorio de 0.1 GB. Es relevante como ejemplo metodologico de como el diseno de recompensas en RL afecta al comportamiento de un modelo de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-9B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B con rango LoRA 16, alpha 32, sin dropout, sobre las proyecciones q/k/v/o y gate/up/down. El entrenamiento usa Dr. GRPO: ventaja calculada como recompensa menos la media del grupo (sin normalizacion por desviacion tipica), perdida a nivel de token dividida por una constante fija y sin penalizacion KL. Se entreno durante 250 pasos de los 300 previstos, con tasa de aprendizaje constante de 2e-5, 16 prompts por paso con 8 muestras cada uno, temperatura 1.0 y hasta 16.384 tokens de completado. El framework utilizado es prime-rl.

Cada lote mezcla tres tipos de prompts: un 40% de UltraData-RL (matematicas, codigo, conocimiento y contexto largo), un 35% de filas estilo IFEval de Dolci-Instruct-RL y un 25% de filas de chat de Dolci-Instruct-RL evaluadas por un juez Qwen3-32B. Las recompensas combinan verificadores estilo IFEval multiplicados por la puerta de tarea, math-verify para matematicas, tests de entrada/salida estandar para codigo, un juez de equivalencia LLM para conocimiento y contexto largo, y un juez de rubrica Qwen3-32B para chat. El thinking se desactiva (`enable_thinking=False`) tanto en entrenamiento como en evaluacion. Antes del entrenamiento, la puerta coincidio con gpt-6-luna en el 81% de 400 respuestas IF reservadas (kappa 0.59).

## Capacidades

- Generacion de texto e instruction following con enfasis en que la respuesta aborde realmente la tarea, no solo el formato.
- Razonamiento matematico, con recompensa basada en math-verify.
- Generacion de codigo validada mediante tests de entrada/salida estandar.
- Conocimiento y manejo de contexto largo, evaluados con un juez de equivalencia LLM.
- Conversacion multi-turno estilo chat, puntuada por un juez de rubrica.
- Entrenado con thinking desactivado; no se documenta soporte de modo thinking en este checkpoint.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de metodologias de RL: el adaptador sirve como referencia para estudiar como una recompensa con puerta cambia el comportamiento frente a una recompensa de formato sin puerta, comparando las metricas de "does the task" y de reglas cumplidas.
- Investigacion sobre reward hacking: util para reproducir el fenomeno de respuestas cortas que cumplen reglas sin resolver la tarea y analizar la correccion introducida por el gate.
- Generacion de respuestas que cumplen instrucciones complejas en produccion experimental: el modelo prioriza abordar la tarea antes que el formato, adecuado para tareas donde el contenido importa mas que la forma.
- Razonamiento matematico asistido: puede integrarse en pipelines que verifiquen resultados con math-verify para tareas de resolucion de problemas.
- Generacion de codigo con validacion automatica: util en entornos donde las soluciones se comprueban con tests de entrada/salida antes de aceptarse.
- Procesamiento de documentos largos: el modelo base aporta ventana de contexto amplia y el adaptador ha sido entrenado con ejemplos de contexto largo evaluados por un juez de equivalencia.
- Fine-tuning adicional: al ser un adaptador LoRA sobre Qwen3.5-9B, puede combinarse con otros adaptadores o servir de punto de partida para experimentos posteriores.

## Benchmarks y rendimiento

Resultados en conjuntos reservados (200 prompts por conjunto, 4 muestras cada uno, temperatura 1.0, thinking desactivado; error estandar entre prompts):

| Metrica | Paso 0 (base) | Paso 100 | Paso 200 | Paso 250 (este checkpoint) | Run sin puerta, paso 200 |
|---|---|---|---|---|---|
| Puntuacion UltraData | 0.476 ± 0.030 | 0.497 | 0.535 | 0.542 ± 0.029 | 0.534 |
| Puntuacion del verificador IF | 0.437 ± 0.018 | 0.423 | 0.420 | 0.414 ± 0.019 | 0.478 |
| IF: todas las reglas cumplidas | 0.098 | 0.086 | 0.096 | 0.096 | 0.141 |
| IF: hace la tarea | 0.411 ± 0.028 | 0.464 | 0.561 | 0.608 ± 0.028 | 0.343 |
| IF: reglas cumplidas x hace la tarea | 0.174 ± 0.016 | 0.200 | 0.241 | 0.257 ± 0.019 | 0.172 |
| IF: todas las reglas y hace la tarea | 0.046 | 0.052 | 0.064 | 0.072 ± 0.015 | 0.070 |
| IF: mediana de palabras por respuesta | 90 | 108 | 134 | 154 | 62 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica que IFEval no se ha ejecutado sobre este checkpoint.

## Requisitos de hardware

- El adaptador ocupa 0.1 GB; el modelo base Qwen3.5-9B requiere memoria adicional segun cuantizacion.
- VRAM estimada para el modelo base en bfloat16: aproximadamente 18-20 GB, mas overhead de activaciones y cache KV; con cuantizacion de 4 bits puede reducirse a unos 6-8 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) puede alojar el modelo base en bfloat16 de forma ajustada o en cuantizaciones menores.
- Cabe en GPU de consumo como RTX 4090 en cuantizacion; en GPUs de 16 GB probablemente solo con cuantizacion agresiva.
- Despliegue documentado con vLLM (`--enable-lora --max-lora-rank 16`) y con PEFT/Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (adaptadores LoRA de instruction following sobre Qwen3.5-9B) en la informacion disponible.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Entrenado solo 250 de los 300 pasos previstos; puede estar infraentrenado respecto al plan original.
- El entrenamiento y la evaluacion se realizan con thinking desactivado; el comportamiento con thinking activado no esta documentado.
- La puntuacion del verificador IF baja respecto al modelo base (0.437 a 0.414) y la tasa de todas las reglas cumplidas se mantiene en 0.096; el modelo prioriza hacer la tarea sobre el formato.
- La puerta de recompensa se valido contra gpt-6-luna con un acuerdo del 81% (kappa 0.59), lo que implica un margen de desacuerdo no despreciable.
- IFEval no se ha ejecutado sobre este checkpoint.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3.5-9B, cuyos terminos deben respetarse.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas capacidades sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/zroe1/qwen3.5-9b-ultradata-if-gate-grpo-lora-step250
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de referencia IFDecorator: arXiv 2508.04632
- Framework prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
