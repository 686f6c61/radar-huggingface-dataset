# sanyamsood/Mahina-4.0-DeepSeek-R1-Distill-70B

## Resumen

Mahina 4.0-DeepSeek-R1-Distill-70B es un adaptador LoRA (PEFT) desarrollado por Sanyam Sood que se monta sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Llama-70B. Su objetivo es corregir una debilidad concreta de los modelos de razonamiento destilados: la alta tasa de alucinacion en recuperacion de hechos de formato corto. El autor denomina a la tecnica "epistemic directional steering" o "Fireweed Epistemic Custody Invariants", un mecanismo que empuja al modelo a abstenerse de responder cuando no dispone de evidencia verificable, en lugar de inventar una respuesta.

El adaptador no modifica la arquitectura del modelo base (un transformer denso de 70B derivado de Llama), sino que ajusta sus pesos mediante LoRA para inducir un comportamiento de "respuesta selectiva calibrada". Segun la model card, el modelo declina responder en aproximadamente la mitad de las preguntas del benchmark OpenAI SimpleQA cuando no tiene certeza, lo que reduce la tasa de alucinacion reportada al 18,25 % frente al 80 % o mas que el autor atribuye a modelos abiertos de 70B sin este ajuste.

Es relevante para desarrolladores que necesitan desplegar sistemas de respuesta factual donde un "no lo se" calibrado sea preferible a una respuesta incorrecta, como asistentes de atencion al cliente, verificacion de datos o pipelines de QA. El repositorio pesa 0,8 GB (solo los pesos del adaptador) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base DeepSeek-R1-Distill-Llama-70B) + adaptador LoRA (PEFT) |
| Parametros totales | 70B en el modelo base; tamano del adaptador no disponible (repo de 0,8 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No especificados por el autor; el ejemplo de uso emplea float16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Llama-70B, un modelo destilado de DeepSeek-R1 sobre la arquitectura Llama de 70B parametros. Mahina 4.0 no altera esa arquitectura: introduce un ajuste LoRA que el autor describe como "epistemic directional steering", orientado a modificar la distribucion de salida del modelo en tareas de recuperacion factual. La innovacion declarada consiste en anclar las afirmaciones sobre entidades a "recibos de verdad verificados" y amortiguar la generacion especulativa, forzando una abstencion calibrada cuando no existe "custodia factual".

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica el rango del adaptador LoRA ni los modulos objetivo. La evaluacion se realizo sobre 400 preguntas estratificadas del conjunto simple_qa_test_set.csv de OpenAI en una GPU NVIDIA A100-80GB. El prompt de ejemplo incluye una instruccion explicita de invariante epistemico dentro de etiquetas think, lo que sugiere que el comportamiento de abstencion se activa o refuerza mediante ese preambulo.

## Capacidades

- Generacion de texto conversacional y de formato corto, orientada a respuesta factual.
- Razonamiento de tipo test-time a traves del modelo base DeepSeek-R1-Distill.
- Respuesta selectiva calibrada: el modelo declina responder cuando no dispone de evidencia verificable.
- Reduccion de alucinaciones en recuperacion de hechos de formato corto (SimpleQA).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: el ejemplo de uso emplea etiquetas think en el prompt.
- Vision y audio: no soportados.

## Casos de uso

- Asistentes de QA factual con abstención calibrada: el modelo puede integrarse en sistemas donde responder "no lo se" sea preferible a inventar, gracias a su tasa de abstencion del 50 % en SimpleQA.
- Verificacion de datos en pipelines de investigacion: util para contrastar afirmaciones sobre entidades y descartar automaticamente aquellas sin evidencia suficiente.
- Atencion al cliente con control de alucinaciones: adecuado para dominios donde una respuesta incorrecta tiene coste alto y conviene derivar a un humano cuando el modelo no tiene certeza.
- Generacion de resumenes factuales con marcas de incertidumbre: el comportamiento de custodia epistemica permite anotar que afirmaciones estan verificadas y cuales no.
- Sistemas de moderacion de contenido factual: puede usarse como filtro que detecta cuando una consulta excede el conocimiento verificable del modelo.
- Evaluacion comparativa de robustez factual: sirve como referencia para medir la tasa de alucinacion de otros modelos de 70B en el mismo benchmark.
- Investigacion en steering y control de modelos: el adaptador es un ejemplo reproducible de direccionamiento epistemico sobre un modelo destilado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre OpenAI SimpleQA (400 preguntas estratificadas, split test). No verificados de forma independiente.

| Metrica | Valor | Muestras |
|---|---|---|
| Precision condicional en preguntas intentadas | 63,50 % | 127 / 200 |
| Tasa de abstencion calibrada | 50,00 % | 200 / 400 |
| Precision global sobre la muestra completa | 31,75 % | 127 / 400 |
| Tasa de alucinacion global | 18,25 % | 73 / 400 |
| Tasa de error en preguntas intentadas | 36,50 % | 73 / 200 |

Comparativa contextual publicada por el autor (fuentes citadas en la model card, no verificadas de forma independiente):

| Modelo | Clase | Metrica reportada | Abstencion |
|---|---|---|---|
| Mahina 4.0-DeepSeek-70B | 70B destilado + steering | 63,50 % (intentadas) / 31,75 % (global) | Si (50 %) |
| GPT-4o | Flagship frontier | 38,20 % (muestra completa) | No |
| DeepSeek-R1 (671B) | MoE flagship | 30,10 % (muestra completa) | No |
| Llama-3.3-70B-Instruct | 70B denso | 20,90 % (muestra completa) | No |
| DeepSeek-R1-Distill-70B (base) | 70B destilado sin steering | < 20,00 % (estimado) | No |
| Qwen2.5-72B-Instruct | 72B denso | 10,20 % (muestra completa) | No |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 70B en float16 requiere aproximadamente 140 GB; en cuantizacion de 8 bits unos 70 GB; en 4 bits unos 35-40 GB. El adaptador LoRA anade una huella minima (repo de 0,8 GB).
- GPU recomendadas: NVIDIA A100-80GB (la empleada en la evaluacion del autor), H100, o configuraciones multi-GPU para precision completa. Para cuantizacion de 4 bits, una RTX 4090 (24 GB) resulta insuficiente para el modelo completo; se requeriria offload a CPU o GPUs con mayor VRAM.
- Cabe en consumer GPU: solo con cuantizacion agresiva y offload parcial; no de forma holgada en GPUs de 24 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM con soporte LoRA, llama.cpp/Ollama si se fusionan o convierten los pesos, TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SimpleQA (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahina 4.0-DeepSeek-70B | 70B (base) + LoRA | No disponible | 31,75 % | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-70B | 70B | No disponible | < 20 % (estimado) | Licencia del modelo base | Hugging Face |
| Llama-3.3-70B-Instruct | 70B | 128K | 20,90 % | Llama 3.3 Community License | Hugging Face |
| Qwen2.5-72B-Instruct | 72B | 128K | 10,20 % | Apache 2.0 (segun variante) | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo "verified: false" en el model-index).
- La precision global del 31,75 % incluye las abstenciones como respuestas no correctas; el titular del 63,50 % solo aplica a las preguntas que el modelo decide intentar.
- La tasa de abstencion del 50 % implica que el modelo declina responder la mitad de las consultas, lo que puede ser inadecuado en aplicaciones donde se espera siempre una respuesta.
- El comportamiento de abstencion parece depender de un preambulo explicito con etiquetas think e instrucciones de invariante epistemico; sin ese prompt, el comportamiento puede degradarse.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones multilingues.
- Riesgo de alucinacion residual: 18,25 % en SimpleQA, no eliminado por completo.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso comercial esta sujeto tambien a la licencia del modelo base DeepSeek-R1-Distill-Llama-70B.
- El modelo esta especializado en QA factual de formato corto; su rendimiento en otras tareas (codigo, matematicas, dialogo largo) no se ha evaluado en la informacion disponible.
- Fecha de creacion del repositorio: 2026-11-18; con 69 descargas y 0 likes, la validacion por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanyamsood/Mahina-4.0-DeepSeek-R1-Distill-70B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Artefactos de evaluacion: https://huggingface.co/sanyamsood/Mahina-4.0-DeepSeek-R1-Distill-70B/tree/main/verified_results
- Paper de referencia de SimpleQA (OpenAI): no disponible como enlace directo en la informacion proporcionada
- Repositorio PEFT: https://github.com/huggingface/peft
