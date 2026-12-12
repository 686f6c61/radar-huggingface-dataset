# roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a

## Resumen

Halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a es un adaptador LoRA de tipo SFT (supervised fine-tuning) entrenado sobre el modelo base openai/gpt-oss-20b. Lo desarrolla el usuario roger33303 en el contexto de la competicion White Circle Halo (pista `ft-gpt-oss`), y su proposito es especializar al modelo en la evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689, el Reglamento de Inteligencia Artificial de la Union Europea. El modelo lee la documentacion de un sistema de IA, razona sobre la normativa en su canal de analisis y devuelve un informe JSON estricto con un estado por requisito.

Tecnicamente es un adaptador PEFT (LoRA) de rango 64 y alpha 128 aplicado unicamente a las capas de atencion del modelo base, con el router congelado. El metodo sigue la etapa SFT de Deliberative Alignment: aprender a razonar sobre las reglas antes de responder. El entrenamiento se realizo con el framework Halo 1.3.0 sobre 2x H200 y se selecciono el checkpoint 620 por tener la menor perdida de evaluacion (0.6478).

Es relevante ahora porque aborda un nicho regulatorio concreto y de actualidad (clasificacion de riesgo y evaluacion de requisitos del AI Act) mediante un formato de salida estructurado y verificable. Conviene senalar que la propia model card lo describe como un experimento superado: el modelo presentado a la competicion es la variante v5 Charlie, y esta v5a se conservo como registro de una de las diez ejecuciones SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre openai/gpt-oss-20b; LoRA en capas de atencion, router congelado |
| Parametros totales | no disponible (adaptador LoRA sobre un modelo base de 20B; el tamano del repo es de 43,9 GB) |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es de tipo MoE, pero no se detalla el reparto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion, pero no se especifica) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 aplicado exclusivamente a las capas de atencion del modelo base openai/gpt-oss-20b, manteniendo el router congelado. El entrenamiento se realizo con el framework Halo 1.3.0 en un trabajo de HF Jobs sobre 2x H200, con una tasa de aprendizaje de 5e-5. Se uso el dataset charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5 (etiqueta v1.0.0), que mezcla aproximadamente 900 filas generales para proteger el rendimiento en MMLU junto con los datos especificos de evaluacion de brechas del AI Act. El checkpoint elegido fue el 620, por presentar la menor perdida de evaluacion (0.6478).

El enfoque metodologico sigue la etapa SFT de Deliberative Alignment (arxiv 2412.16339): el modelo aprende a razonar sobre las reglas normativas en su canal de analisis antes de emitir la respuesta final. La tarea consiste en leer la documentacion de un sistema de IA, determinar si es de alto riesgo segun el articulo 6 y que requisitos le aplican, y devolver un informe JSON estricto con un estado por requisito entre `met`, `gap`, `insufficient_information`, `not_applicable` o `not_assessable`. Segun la model card, esta ejecucion conservo mejor MMLU pero perdio habilidad en la tarea especifica, por lo que no se llevo mas alla.

## Capacidades

- Generacion de texto y razonamiento deliberativo sobre normativa en el canal de analisis antes de responder.
- Evaluacion de brechas de cumplimiento del Reglamento (UE) 2024/1689: clasificacion de riesgo (articulo 6) y determinacion de requisitos aplicables.
- Emision de informes JSON estrictos con un estado por requisito (`met`, `gap`, `insufficient_information`, `not_applicable`, `not_assessable`).
- Razonamiento juridico y de compliance orientado a casos concretos.
- Capacidad general de modelo base conservada parcialmente: 0.848 de accuracy en MMLU (validacion) segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada mas alla del razonamiento deliberativo descrito.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria interna de sistemas de IA frente al AI Act: el modelo recibe la documentacion tecnica de un sistema y devuelve un informe estructurado con el estado de cada requisito, lo que permite a los equipos de compliance priorizar brechas.
- Clasificacion de riesgo regulatorio: determinar si un sistema es de alto riesgo segun el articulo 6 a partir de su descripcion funcional, como paso previo a evaluaciones mas profundas.
- Generacion automatizada de borradores de evaluacion de conformidad: producir un primer borrador JSON que un jurista revisa y completa, reduciendo el trabajo manual repetitivo.
- Integracion en pipelines de gobernanza de IA: consumir la salida JSON estructurada en herramientas internas de seguimiento de cumplimiento y paneles de estado.
- Formacion y simulacion: usar el modelo para generar casos de evaluacion y respuestas de referencia en programas de formacion sobre el AI Act.
- Prototipado de asistentes de compliance: construir un asistente conversacional especializado en normativa europea de IA sobre el modelo base, con el adaptador como capa de especializacion.
- Investigacion sobre Deliberative Alignment: servir como punto de comparacion en estudios sobre SFT con razonamiento previo a la respuesta en dominios normativos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| EU AI Act Gap Cases (eval split) | Task score | 0.758 |
| MMLU (Halo exam_qa, validacion) | Accuracy | 0.848 |

Datos adicionales de la tabla de ejecuciones de la model card:

| Modelo | Checkpoint | Eval split | MMLU val | AIReg-Bench kappa |
|---|---|---|---|---|
| gpt-oss-20b (base) | - | no ejecutado | 0.896 | 0.744 |
| v5 Alpha (este modelo) | 620 | 0.758 | 0.848 | no ejecutado |
| v5 Charlie (modelo presentado) | 300 | 0.875 | 0.847 | 0.761 |

El task score es una puntuacion determinista del Examiner del autor (JSON valido, estado correcto por requisito, reglas de informe), de 0 a 1, sin juez LLM. Los splits de evaluacion y test tienen 102 casos cada uno del dataset charlie-halo/halo-eu-ai-act-gap-cases. El autor advierte que el split de test se vio durante la seleccion, por lo que las puntuaciones de test son algo optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; al cargarse sobre el modelo base gpt-oss-20b, los requisitos dependen de la cuantizacion del base (no detallada en la informacion).
- GPU recomendadas: el autor uso 2x H200 para el entrenamiento SFT y 1x H200 para la inferencia de evaluacion con vLLM.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (usado por el autor con temperature 0.3, reasoning_effort low, max_tokens 16000 y `--recount_summary`); el adaptador es PEFT y puede cargarse sobre el modelo base con las librerias estandar de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Task score (eval) | MMLU val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| halo-gpt-oss-20b-...-v5a (este) | LoRA sobre 20B | no disponible | 0.758 | 0.848 | apache-2.0 | Hugging Face |
| halo-gpt-oss-20b-...-v5c (v5 Charlie) | LoRA sobre 20B | no disponible | 0.875 | 0.847 | apache-2.0 | Hugging Face |
| gpt-oss-20b (base) | 20B | no disponible | no ejecutado | 0.896 | no disponible en la informacion | Hugging Face |
| halo-gpt-oss-20b-...-v7 | LoRA sobre 20B | no disponible | 0.872 | 0.835 | apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo proyecto recogidas en la model card; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Experimento superado: la propia model card indica que v5a no se llevo mas alla porque conservo MMLU pero perdio habilidad en la tarea; el modelo presentado es v5 Charlie.
- Rendimiento en la tarea especifica inferior al de otras variantes del proyecto (0.758 frente a 0.875 de v5 Charlie).
- Riesgo de alucinacion juridica: al ser un modelo de lenguaje especializado en normativa, puede generar estados o interpretaciones incorrectas de requisitos del AI Act.
- Idiomas: soporte limitado al ingles segun la model card, lo que restringe su uso directo en castellano u otras lenguas.
- Resultados no verificados de forma independiente: las metricas son declaradas por el autor y el task score es una evaluacion determinista propia, no un benchmark estandar.
- Posible optimismo en las puntuaciones de test: el autor advierte que el split de test se vio durante la seleccion.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base openai/gpt-oss-20b, no detallada en la informacion.
- Caveat para produccion: no debe usarse como sustituto de asesoramiento juridico; requiere revision humana de las salidas.
- No hay informacion sobre sesgos conocidos ni sobre el comportamiento en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5a
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo presentado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Dataset SFT: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-dataset-sft-mix-v5
- Dataset de casos: https://huggingface.co/datasets/charlie-halo/halo-eu-ai-act-gap-cases
- Space de writeup: https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Framework Halo: https://github.com/whitecircle/halo
- Paper Deliberative Alignment: https://arxiv.org/abs/2412.16339
