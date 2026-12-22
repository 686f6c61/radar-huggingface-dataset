# zhaoziyuan78/Llama-llmsa-hotpot_unknown-llama31-8b-instruct-distill-k3

## Resumen

Llama-llmsa-hotpot_unknown-llama31-8b-instruct-distill-k3 es un fine-tune de Llama 3.1 8B Instruct desarrollado por el usuario zhaoziyuan78. El modelo se ha obtenido mediante destilacion on-policy auto-supervisada (self-distillation) sobre el conjunto de datos zhaoziyuan78/hotpot_unknown, en el que el propio modelo etiqueta los datos a partir de contextos de entrenamiento. El resultado es un modelo especializado en responder preguntas que el contexto proporcionado respalda y en rechazar explicitamente las que no, devolviendo la cadena literal "Not answerable from context.".

El checkpoint publicado corresponde a K=3 (tres frases enmascaradas por contexto) dentro de una ejecucion escalonada que guardo checkpoints para K=2, 3, 4 y 5; segun la model card, este es el que obtuvo el mayor m2_refusal_aware_accuracy en el split de test. La relevancia practica reside en su comportamiento de absteccion calibrada: reduce la tasa de alucinacion frente al modelo base (0,146 frente a 0,164) y mejora la precision en preguntas respondibles (0,571 frente a 0,526) a costa de un ligero aumento del over-refusal (0,311 frente a 0,331, es decir, una reduccion). Es un modelo de 8.030.261.248 parametros con arquitectura transformer densa heredada de Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer denso de 8.030.261.248 parametros con licencia Llama 3.1. Sobre esa base se aplica un proceso de destilacion on-policy auto-supervisada: el propio modelo etiqueta los datos a partir de los contextos de entrenamiento de zhaoziyuan78/hotpot_unknown, y las respuestas generadas se usan como senal de entrenamiento. El conjunto de datos esta disenado para tareas de respuesta a preguntas con contexto, incluyendo casos en los que la respuesta no es deducible del contexto.

La ejecucion se estructuro en fases con K=2, 3, 4 y 5 frases enmascaradas por contexto, guardando un checkpoint en cada fase. El checkpoint publicado es el de K=3, seleccionado por obtener el mayor m2_refusal_aware_accuracy en el split de test. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en el pipeline text-generation.
- Respuesta a preguntas condicionada por contexto, con rechazo explicito cuando la respuesta no es deducible del contexto proporcionado ("Not answerable from context.").
- Comportamiento de absteccion calibrada: distingue entre preguntas respondibles y no respondibles, con metricas especificas de refusal y over-refusal reportadas en la model card.
- Reduccion de alucinacion frente al modelo base (0,146 frente a 0,164 en el split de test).
- Capacidades heredadas de Llama 3.1 8B Instruct, si bien la model card no detalla cuales se conservan tras el fine-tune.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Respuesta a preguntas sobre documentacion corporativa: el modelo puede recibir fragmentos de manuales o politicas internas y responder solo cuando la respuesta esta respaldada por el texto, devolviendo "Not answerable from context." en caso contrario. Es adecuado porque su entrenamiento especifico penaliza la alucinacion en contextos con informacion incompleta.
- Sistemas RAG con control de absteccion: en un pipeline de recuperacion aumentada, el modelo actua como generador final que filtra respuestas no fundamentadas en los documentos recuperados, reduciendo respuestas inventadas cuando la recuperacion falla.
- Asistentes de atencion al cliente con base de conocimiento cerrada: el modelo responde consultas respaldadas por la base documental y rechaza las que quedan fuera de alcance, evitando promesas o datos no verificados.
- Analisis de contratos y documentos legales: ante preguntas sobre clausulas concretas, el modelo cita solo lo presente en el contexto y marca como no respondibles las consultas que requieren informacion ausente.
- Evaluacion de calidad de conjuntos de datos: el modelo puede usarse para etiquetar pares contexto-pregunta como respondibles o no respondibles, aprovechando su comportamiento de refusal entrenado.
- Filtrado de preguntas en pipelines de QA supervisado: en un sistema de preguntas y respuestas sobre articulos o informes, el modelo descarta preguntas sin soporte documental antes de escalarlas a un humano o a otra fuente.
- Investigacion sobre calibracion y absteccion: el checkpoint K=3 sirve como referencia experimental para estudiar el equilibrio entre precision en respondibles, tasa de rechazo y alucinacion en modelos de 8B.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test de zhaoziyuan78/hotpot_unknown (la primera fila es el modelo base sin destilar):

| Run | m1 | m2 | Answerable acc. | Refusal | Over-refusal | Hallucination |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct | 0,722 | 0,635 | 0,526 | 0,516 | 0,331 | 0,164 |
| distill-k2 | 0,710 | 0,643 | 0,507 | 0,569 | 0,384 | 0,122 |
| distill-k3 (este checkpoint) | 0,736 | 0,664 | 0,571 | 0,506 | 0,311 | 0,146 |
| distill-k4 | 0,671 | 0,630 | 0,470 | 0,626 | 0,463 | 0,087 |
| distill-k5 | 0,704 | 0,651 | 0,526 | 0,567 | 0,388 | 0,113 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo denso de 8.030.261.248 parametros, la carga en precision completa (16 bits) ronda los 16 GB de pesos, mientras que las cuantizaciones de 8 y 4 bits reducen el requisito aproximadamente a 8 GB y 4-5 GB respectivamente; estos valores son estimaciones generales, no datos publicados para este checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado en la informacion proporcionada; por tamano de pesos, las cuantizaciones de 4 y 8 bits serian compatibles con GPU de consumo con VRAM suficiente, pero no hay datos especificos del autor.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y text-generation-inference (endpoints_compatible). No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Tamano del repositorio en el Hub: 16,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en hotpot_unknown (m2 / answerable acc. / hallucination) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (base) | 8.030.261.248 | no disponible | 0,635 / 0,526 / 0,164 | llama3.1 | Hugging Face (meta-llama) |
| distill-k2 | 8.030.261.248 (heredados) | no disponible | 0,643 / 0,507 / 0,122 | llama3.1 | Hugging Face (zhaoziyuan78) |
| distill-k3 (este checkpoint) | 8.030.261.248 | no disponible | 0,664 / 0,571 / 0,146 | llama3.1 | Hugging Face (zhaoziyuan78) |
| distill-k4 | 8.030.261.248 (heredados) | no disponible | 0,630 / 0,470 / 0,087 | llama3.1 | Hugging Face (zhaoziyuan78) |
| distill-k5 | 8.030.261.248 (heredados) | no disponible | 0,651 / 0,526 / 0,113 | llama3.1 | Hugging Face (zhaoziyuan78) |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros 8B de la familia Llama o alternativas de absteccion calibrada) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar la base de Llama 3.1 8B Instruct, arrastra los sesgos del modelo original, no documentados en esta ficha.
- Riesgo de alucinacion: la model card reporta una tasa de 0,146 en el split de test, inferior a la del modelo base (0,164) pero no nula; el modelo puede seguir generando respuestas no respaldadas por el contexto.
- Over-refusal: la tasa de over-refusal es de 0,311, lo que implica que en torno a un tercio de las preguntas respondibles podrian rechazarse indebidamente.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; el dataset de entrenamiento parece orientado a tareas de QA en ingles por su nombre (hotpot_unknown), pero no se confirma.
- Restricciones de licencia: licencia llama3.1, la misma que el modelo base; el uso comercial esta sujeto a los terminos de la Llama 3.1 Community License y al USE_POLICY.md incluido en el repositorio.
- Caveat para produccion: el modelo esta especializado en el dominio de hotpot_unknown y su comportamiento fuera de ese dominio no esta documentado; las metricas reportadas provienen de un unico split de test y de un unico autor, sin evaluacion independiente.
- El checkpoint ha sido seleccionado por una metrica concreta (m2_refusal_aware_accuracy) sobre el split de test, lo que puede introducir sesgo de seleccion.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/Llama-llmsa-hotpot_unknown-llama31-8b-instruct-distill-k3
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/hotpot_unknown
- Licencia Llama 3.1 y politica de uso: disponibles en el repositorio del modelo (LICENSE y USE_POLICY.md)
