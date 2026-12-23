# SangeetaU/data-quality-judge

## Resumen

Data Quality Judge es un adaptador LoRA publicado por SangeetaU sobre el modelo base togethercomputer/Qwen3.5-4B, orientado a la evaluacion automatica de ejemplos de entrenamiento de IA (pipeline de tipo LLM-as-judge). El modelo recibe como entrada una pregunta y una respuesta candidata, y devuelve un veredicto estructurado (Keep / Fix / Reject), una puntuacion de 1 a 5, el principal defecto detectado, una justificacion de una linea y, cuando el veredicto es Fix, una respuesta mejorada.

El repositorio contiene unicamente el adaptador LoRA (0,4 GB en formato safetensors, libreria PEFT), por lo que su uso requiere cargarlo sobre el modelo base Qwen3.5-4B. Se distribuye bajo licencia Apache 2.0 y su relevancia radica en automatizar tareas de curación y filtrado de datasets sinteticos, un paso critico en pipelines de fine-tuning y RLHF.

La model card reporta una tasa de victoria del 54 % frente al 46 % del modelo base en el conjunto de datos del autor (metrica AutoScientist), una mejora modesta que conviene interpretar con cautela dado el caracter sintetico de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante instruction tuning sobre el modelo base togethercomputer/Qwen3.5-4B con la herramienta AutoScientist. Segun la model card, los datos de entrenamiento se generaron de forma sintetica con "Adaption Adaptive Data" y se aumentaron con Adaption. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no reside en la arquitectura, sino en la tarea: el adaptador produce una salida estructurada con multiples campos (veredicto, score, defecto principal, razon y respuesta mejorada condicional). La model card no detalla hiperparametros del LoRA (rango, alpha, modulos objetivo) ni la longitud de contexto efectiva del modelo base.

## Capacidades

- Evaluacion de calidad de pares pregunta-respuesta mediante un veredicto categorico en tres clases: Keep, Fix y Reject.
- Asignacion de una puntuacion numerica de 1 a 5 sobre la calidad del ejemplo.
- Identificacion del principal defecto de una respuesta candidata.
- Generacion de una justificacion breve (una linea) del veredicto.
- Reescritura de la respuesta cuando el veredicto es Fix, produciendo una version mejorada.
- Tarea de tipo LLM-as-judge, adecuada para filtrado y curación de datasets.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Filtrado de datasets sinteticos: aplicar el adaptador sobre lotes de pares pregunta-respuesta para descartar ejemplos con veredicto Reject antes de incluirlos en un corpus de fine-tuning, reduciendo ruido en el entrenamiento.
- Control de calidad en pipelines de RLHF: usar la puntuacion 1-5 como señal auxiliar para priorizar o reordenar preferencias generadas por anotadores o modelos.
- Deteccion de respuestas defectuosas en produccion: pasar por el juez las salidas de un modelo generativo para marcar casos con defectos identificables y derivarlos a revision humana.
- Generacion automatica de respuestas corregidas: cuando el veredicto es Fix, el campo de respuesta mejorada puede servir como punto de partida para reentrenar o corregir el dataset sin intervencion manual completa.
- Auditoria de conjuntos de evaluacion: revisar benchmarks internos para detectar preguntas ambiguas o respuestas de referencia de baja calidad antes de usarlos para medir modelos.
- Preetiquetado asistido para anotadores humanos: el modelo propone veredicto, score y defecto, y el anotador solo valida o corrige, acelerando el etiquetado de grandes volumenes.
- Monitorizacion de deriva en bases de conocimiento: evaluar periodicamente pares pregunta-respuesta de un sistema RAG para detectar respuestas degradadas tras cambios en la base documental.

## Benchmarks y rendimiento

| Metrica | Adaptador | Modelo base |
|---|---|---|
| Tasa de victoria AutoScientist (dataset del autor) | 54 % | 46 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la tasa de victoria interna del autor, que no permite comparacion directa con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, el requisito dominante es el del modelo base. En cuantizacion de 16 bits el modelo base ronda los 8 GB de pesos, por lo que se estima un consumo de 10-12 GB con overhead de contexto; en cuantizacion de 4 bits, aproximadamente 3-4 GB mas overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090 o RTX 3090 para uso local en 16 bits; GPUs consumer con 8-12 GB para cuantizacion de 4-8 bits.
- Cabe en GPU consumer: si, siempre que se cuantice el modelo base a 4 u 8 bits (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: vLLM y TGI para servir el modelo base fusionado con el adaptador; llama.cpp u Ollama si se fusiona y cuantiza a GGUF; PEFT para cargar el adaptador en Python.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Data Quality Judge (este) | Adaptador LoRA sobre 4B | No disponible | Juez de calidad de datos | Apache 2.0 | Hugging Face, 19 descargas |
| Modelo base Qwen3.5-4B | 4B | No disponible | LLM generalista | No disponible en la informacion | Hugging Face (togethercomputer) |
| Jueces genericos tipo Prometheus o JudgeLM | No disponible en la informacion | No disponible | LLM-as-judge general | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable con alternativas concretas. La unica comparacion documentada es frente al propio modelo base, con una diferencia de 8 puntos porcentuales en la metrica interna del autor.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos, lo que puede introducir sesgos y patrones artificiales poco representativos de datos reales.
- La model card reconoce que algunas etiquetas y puntuaciones son inconsistentes.
- Los ejemplos con veredicto Reject son raros (aproximadamente el 8 % del dataset original), por lo que la clase Reject puede estar infrarepresentada y su deteccion ser menos fiable.
- La puntuacion 1-5 es menos fiable que el veredicto categorico.
- El modelo puede equivocarse; el autor recomienda revision humana de sus salidas antes de tomar decisiones automatizadas.
- No se documentan idiomas soportados, por lo que no hay garantia de rendimiento multilingue.
- No se especifica la longitud de contexto efectiva, lo que limita saber si puede procesar pares pregunta-respuesta extensos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse por separado antes de desplegar.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo.
- El numero de descargas (19) y likes (0) indica un modelo muy poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SangeetaU/data-quality-judge
- Modelo base: https://huggingface.co/togethercomputer/Qwen3.5-4B
