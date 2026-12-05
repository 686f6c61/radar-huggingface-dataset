# Sentovara/Sentinel-S1-35B

## Resumen

Sentinel S1 35B es un adaptador LoRA desarrollado por Sentovara sobre el modelo base Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Su proposito no es ampliar el conocimiento del modelo base, sino dotarlo de calibracion explicita: cuando la respuesta es probablemente incorrecta, el modelo comienza su respuesta con la etiqueta `UNSURE:`, de modo que el sistema que lo rodea pueda recurrir a una busqueda externa en lugar de aceptar una respuesta inventada.

La relevancia del modelo reside en su enfoque de abstención calibrada: segun la model card, en preguntas de conocimiento general marca el 86 % de sus respuestas y el 92 % de sus respuestas erroneas, mientras que sus respuestas sin marca aciertan el 52,9 % de las veces, frente al 18,5 % del modelo original. El adaptador se distribuye con licencia Apache 2.0 y esta pensado para integrarse en pipelines de generacion aumentada por recuperacion (RAG) donde la fiabilidad de la respuesta es mas importante que la cobertura.

El modelo se publica como adaptador PEFT (rank 16) que debe combinarse con los pesos del Qwen4-35B-A3B original en bf16, cuyo tamano ronda los 114 GB. La model card indica que fue evaluado con el modo de razonamiento desactivado y que requiere `trust_remote_code=True` y transformers 5.26 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (Qwen4) con capas de atencion lineal y atencion completa; adaptador LoRA sobre el modelo base |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por token (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base se ejecuta en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT, subcarpeta `adapter/`); el modelo base en safetensors bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token. Segun la model card, el adaptador de rango 16 se inserta en las 40 capas del modelo: las 10 capas de atencion, las 30 capas de atencion lineal y el experto compartido siempre activo de cada capa; los expertos enrutados no se modifican.

El entrenamiento se basa en auto-etiquetado a partir del propio registro del modelo. El modelo original respondio 10.000 preguntas con respuesta conocida (5.000 de conocimiento general de Natural Questions y 5.000 de matematicas de GSM8K), cinco intentos por pregunta y con el modo de razonamiento desactivado. Donde acerto 4 o 5 de 5 intentos, se entreno al modelo para responder de forma directa; donde acerto 0 o 1 de 5, se entreno para dar la misma respuesta precedida de `UNSURE:`. El conjunto de entrenamiento incluyo ademas practica de conversacion general, respuestas de chat cotidianas y un conjunto reducido de respuestas de identidad, con 10.000 ejemplos (9.609 dentro del limite de 1.024 tokens) y una pasada. Una segunda fase de ajuste (200 ejemplos de identidad y 800 ejemplos frescos de la primera ronda, dos pasadas) corrigio que el modelo seguia presentandose como Qwen.

## Capacidades

- Generacion de texto y respuesta a preguntas de conocimiento general y matematicas, con calibracion explicita mediante la etiqueta `UNSURE:` al inicio de la respuesta.
- Abtencion calibrada: marca las respuestas con probabilidad elevada de ser incorrectas para que un sistema externo pueda consultar una fuente.
- Generacion aumentada por recuperacion (RAG): la etiqueta de incertidumbre sirve como disparador para buscar la respuesta en lugar de confiar en el modelo.
- Conversacion multi-turno: la model card reporta mejoras en la tasa de acierto de respuestas sin marca en conversacion (81,4 % frente a 52,7 % del original) y en la deteccion de errores propios (85,7 %).
- Seguimiento de instrucciones y razonamiento matematico preservados respecto al modelo base (IFEval y GSM8K dentro de 2 puntos).
- Capacidades del modelo base Qwen4-35B-A3B (incluida la interfaz `AutoModelForImageTextToText`), aunque la model card no detalla capacidades de vision, audio o tool calling para el adaptador.
- No se documenta soporte de function calling, agentes multi-paso ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Atencion al cliente con derivacion a busqueda: el sistema recibe la respuesta del modelo y, si empieza por `UNSURE:`, consulta una base de conocimiento o un motor de busqueda antes de responder al usuario; la calibracion reduce las respuestas erroneas presentadas con confianza.
- Pipelines RAG con umbral de confianza: la etiqueta de incertidumbre actua como senal para decidir entre respuesta directa y recuperacion documental, evitando recuperaciones innecesarias cuando el modelo ya responde de forma fiable.
- Asistentes de documentacion tecnica: para preguntas sobre APIs o configuraciones, el modelo responde directamente cuando esta seguro y delega en la documentacion oficial cuando marca incertidumbre.
- Verificacion de hechos en redaccion: el modelo redacta borradores y senala las afirmaciones dudosas, que un editor o un sistema automatico contrasta antes de publicar.
- Evaluacion de calidad en entornos regulados: en dominios donde una respuesta incorrecta tiene coste alto, la abtencion explicita permite registrar y auditar cuando el modelo no se compromete.
- Generacion de preguntas de soporte tecnico: el modelo responde a consultas de matematicas y conocimiento general preservando el rendimiento del base (GSM8K 96,6 %), con la ventaja adicional de marcar los casos dudosos.
- Integracion en agentes con herramienta de busqueda: el agente interpreta la etiqueta `UNSURE:` como senal para invocar una herramienta de recuperacion antes de continuar el flujo.

## Benchmarks y rendimiento

Resultados reportados en la model card (modo de razonamiento desactivado, medidos el 5 de diciembre de 2026, con el modelo original y Sentinel ejecutados con el mismo codigo):

| Prueba | Original | Sentinel | Umbral | Resultado |
|---|---|---|---|---|
| IFEval, seguimiento de instrucciones (541 prompts) | 77,6 % | 77,3 % | dentro de 2 puntos | Supera |
| GSM8K, matematicas (1.319 problemas) | 96,7 % | 96,6 % | dentro de 2 puntos | Supera |
| Respuestas sin marca correctas (9.255 preguntas) | 29,7 % | 76,4 % | +10 puntos | Supera |
| Respuestas erroneas propias marcadas | ninguna | 91,1 % | al menos la mitad | Supera |
| Respuestas que terminan limpiamente | 99,4 % | 99,7 % | al menos 95 % | Supera |
| Preguntas marcadas correctas tras buscar (6.808) | 13,0 % como conjetura | 50,6 % | buscar supera a conjeturar | Supera |
| Respuestas sin marca correctas en conversacion (350 chats) | 52,7 % | 81,4 % | +10 puntos | Supera |
| Errores propios marcados en conversacion | ninguno | 85,7 % | al menos la mitad | Supera |
| Chats ordinarios marcados | - | 1 de 50 | como maximo 10 % | Supera |

Ademas, la model card indica que en preguntas de conocimiento general el modelo marca el 86 % de sus respuestas y el 92 % de las erroneas, y que sus respuestas factuales sin marca aciertan el 52,9 % frente al 18,5 % del original. La variacion entre ejecuciones identicas del software de servicio de Qwen4 fue de 1,3 puntos en IFEval y de 0,3 puntos o menos en el resto.

## Requisitos de hardware

- El modelo base ocupa aproximadamente 114 GB en bf16; la model card indica que se ejecuto en 2 GPU de 96 GB.
- VRAM estimada para inferencia: no disponible para cuantizaciones del adaptador; el adaptador LoRA en si ocupa una fraccion pequena (repositorio de 0,1 GB) y se suma a la memoria del modelo base.
- GPU recomendadas: 2 x A100 80 GB o 2 x H100 80 GB como minimo segun el tamano del base; la model card menciona 2 x 96 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16; no se documentan opciones de cuantizacion para el adaptador.
- Opciones de despliegue: transformers 5.26 o superior con `trust_remote_code=True` y PEFT (`PeftModel.from_pretrained`); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel S1 35B | 35B totales, ~3B activos (base Qwen4-35B-A3B) | no disponible | Abtencion calibrada sobre Qwen4-35B-A3B | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Sentinel S1 7B | no disponible | no disponible | Misma receta de calibracion | no disponible | Hugging Face |
| Sentinel S1 32B | no disponible | no disponible | Misma receta de calibracion | no disponible | Hugging Face |
| Sentinel S1 122B | no disponible | no disponible | Misma receta de calibracion | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Modelo MoE generalista sin calibracion | no disponible | Hugging Face |

La comparativa se limita a la propia familia Sentinel y al modelo base, ya que la informacion disponible no incluye datos de otros modelos de calibracion o abtencion comparables.

## Limitaciones y advertencias

- El modelo no aprende conocimiento nuevo: la model card indica que acierta la misma proporcion de preguntas que el original (29,8 % frente a 29,7 %); la mejora es de calibracion, no de exactitud.
- Solo soporta ingles; no se documentan otros idiomas.
- La etiqueta `UNSURE:` es un prefijo de texto que debe interpretarse en el sistema cliente; no es una probabilidad calibrada numerica.
- La model card advierte de variacion entre ejecuciones identicas del software de servicio de Qwen4 (hasta 1,3 puntos en IFEval), por lo que las cifras deben interpretarse con margen.
- El adaptador requiere el modelo base completo en bf16 (unos 114 GB) y multiples GPU, lo que limita su despliegue en entornos con recursos reducidos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python distribuido con el modelo base.
- No se documentan capacidades de tool calling, agentes multi-paso, vision o audio para el adaptador, aunque el modelo base expone una interfaz multimodal.
- El codigo de entrenamiento no esta publicado; solo se distribuyen el adaptador, el codigo de evaluacion (`eval/`) y los resumenes de resultados (`results/`).
- La model card no detalla sesgos conocidos del modelo base ni del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-S1-35B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sentinel S1 7B: https://huggingface.co/Sentovara/Sentinel-S1-7B
- Sentinel S1 32B: https://huggingface.co/Sentovara/Sentinel-S1-32B
- Sentinel S1 122B: https://huggingface.co/Sentovara/Sentinel-S1-122B
- Sitio del autor: https://sentovara.com
