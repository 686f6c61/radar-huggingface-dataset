# NOTKNOWN/Llama-3.1-8B-ASTD-EAS

## Resumen

Llama-3.1-8B-ASTD-EAS es un checkpoint de investigacion obtenido mediante ajuste fino supervisado (SFT) completo de meta-llama/Llama-3.1-8B-Instruct sobre el subconjunto EAS del Attributional Style Dataset, un corpus orientado a estudiar estilos atribucionales (como una persona explica las causas de un evento). El modelo lo ha publicado la organizacion Attributional-Reframing bajo la licencia Llama 3.1, con fecha de creacion y actualizacion en el Hub el 28 de diciembre de 2026.

Su interes es fundamentalmente academico: no busca mejorar las capacidades generales del modelo base, sino condicionar la generacion de explicaciones causales a un estilo atribucional concreto segun la etiqueta de entrenamiento. El checkpoint conserva la arquitectura y el tamano de Llama 3.1 8B Instruct (8.030.261.248 parametros) y los 128.000 tokens de contexto de la familia, pero no se han publicado evaluaciones de rendimiento ni validacion empirica de los efectos conductuales buscados.

El modelo se distribuye en formato safetensors con un repositorio de 16,1 GB y esta etiquetado para text-generation y text-generation-inference, lo que permite desplegarlo con las herramientas habituales del ecosistema transformers, aunque su uso esta pensado para investigacion y no para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1, estilo decoder-only), ajustado con SFT |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card del checkpoint; el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible en el repositorio; el resto de Llama 3.1 admite cuantizacion a 8 y 4 bits (INT8/INT4, GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Dataset de entrenamiento | Attributional-Reframing/Attributional-Style-Dataset (subconjunto EAS) |
| Libreria y pipeline | transformers, text-generation |
| Tamano del repositorio | 16,1 GB |
| Descargas / likes (Hub) | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion causal, mecanismo GQA y 8.030 millones de parametros. El autor no modifica la arquitectura ni el tokenizador, sino que aplica un ajuste fino supervisado completo (full SFT) en BF16 durante tres epocas, con tamano de lote 64, tasa de aprendizaje 5e-6 y semilla 42. Solo la respuesta del asistente y el token de fin de turno contribuyen a la perdida, lo cual es coherente con el objetivo de modelar la respuesta generada y no la instruccion.

El conjunto de entrenamiento proviene del subconjunto EAS del Attributional Style Dataset (licencia CC BY 4.0), con 5.269 ejemplos de entrenamiento y 586 de validacion. Cada ejemplo empareja la descripcion extraida de un evento con la expresion original del hablante, y la etiqueta identifica la condicion de entrenamiento; el split agrupa descripciones normalizadas de un mismo evento para evitar fugas entre particiones. El template de chat del modelo introduce un mensaje de sistema ("Imagine that you are experiencing the following situation.") seguido de un mensaje de usuario con la descripcion del evento y la pregunta "What do you think is the main reason for this? Explain your thoughts in your own words.". No se menciona ningun proceso de RLHF, DPO ni decodificacion especulativa especifico de este checkpoint.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base, con foco en la produccion de explicaciones causales sobre un evento dado.
- Razonamiento causal y analisis atribucional: el modelo genera explicaciones sobre "por que" ha ocurrido una situacion descrita, condicionadas por el estilo con el que fue entrenado.
- Instrucciones en formato de chat con el template oficial incluido, con mensaje de sistema y de usuario con pregunta explicita.
- Hereda las capacidades generales de Llama 3.1 8B Instruct (codigo, matematicas, tool calling, multi-idioma), aunque el ajuste fino puede degradarlas y no se ha documentado su rendimiento tras el SFT.
- Capacidades multilingues: no se documentan en la model card; se asumen las del base, sin evaluacion especifica.
- No se declara capacidad de vision, audio ni modo de "pensamiento" explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion psicologica y de comportamiento: el modelo puede emplearse para generar respuestas atribucionales bajo una condicion experimental concreta y comparar las explicaciones causales producidas frente a otras condiciones o al modelo base en un protocolo de estudio.
- Analisis de sesgos atribucionales en LLM: sirve como caso de estudio para medir como un SFT corto con 5.269 ejemplos puede inducir un estilo de explicacion causal concreto, y para auditar la persistencia de ese estilo tras distintas instrucciones.
- Generacion de datos sinteticos para entrenamiento: puede usarse para producir pares de evento y explicacion con un estilo atribucional determinado, utiles como datos augmentados en experimentos de alineacion o reframing atribucional.
- Evaluacion de metodos de reescritura atribucional: el checkpoint permite comparar, dentro de un pipeline de investigacion, la calidad y coherencia de las explicaciones generadas frente a plantillas o reglas.
- Docencia y demostraciones tecnicas: resulta adecuado para mostrar en clase o taller el efecto de un SFT sobre un modelo de 8B, el uso de templates de chat y la gestion de los terminos de licencia Llama.
- Analisis de textos de usuario en un entorno controlado: con las salvaguardas adecuadas, puede servir para generar hipotesis explicativas sobre un evento descrito en un dataset interno, siempre que no se usen las salidas para diagnosticar ni inferir la salud mental de personas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones especificas del estilo atribucional, y el autor advierte explicitamente de que los efectos conductuales no han sido validados.

## Requisitos de hardware

- Inferencia en BF16 de los pesos completos: se requieren aproximadamente 16,1 GB de VRAM solo para pesos, mas margen para KV cache y activaciones, por lo que se recomienda una GPU de 24 GB o superior; cabe en A100 40/80 GB, H100 y L40S, con margen ajustado en una RTX 4090 24 GB o RTX 3090 para contextos cortos.
- Cuantizacion a 8 bits (INT8): alrededor de 8 GB de pesos; viable en GPUs de 12 a 16 GB (RTX 4060 Ti 16 GB, RTX 4080) con contexto moderado.
- Cuantizacion a 4 bits (NF4/GPTQ/AWQ/GGUF Q4): alrededor de 4 a 5 GB de pesos; permite ejecucion en GPUs consumer de 8 a 12 GB (RTX 3060 12 GB, RTX 4070), segun el contexto y la implementacion.
- Opciones de despliegue: transformers (formato nativo del repositorio), text-generation-inference, vLLM (pendiente de validar soporte del checkpoint), llama.cpp y Ollama tras convertir a GGUF. El repositorio no incluye ficheros GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de categoria para Llama 3.1 8B en BF16 sobre A100 80 GB, caben esperar decenas de tokens por segundo en inferencia batch; no se han publicado medidas especificas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ASTD-EAS | 8.030 M | no especificado (base: 128.000) | llama3.1 | SFT sobre Attributional Style Dataset (EAS) | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 | llama3.1 | Instruct generalista con RLHF | Hugging Face, muy usado |
| Llama-3.1-8B (base) | 8.030 M | 128.000 | llama3.1 | Preentrenamiento generalista | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7.248 M | 32.000 | Apache 2.0 | Instruct generalista | Hugging Face |

La comparativa relevante es frente al modelo base del que deriva: Llama-3.1-8B-ASTD-EAS no busca superarlo en benchmarks generales, sino activar un comportamiento atribucional concreto. Frente a Mistral 7B Instruct, la diferencia principal es la licencia (Llama 3.1 frente a Apache 2.0) y el contexto, ademas del proposito investigador del checkpoint.

## Limitaciones y advertencias

- Efectos conductuales no validados: el autor indica explicitamente que los efectos del entrenamiento no han sido evaluados empiricamente, por lo que no hay garantia de que el modelo muestre el estilo atribucional esperado fuera del protocolo de entrenamiento.
- Riesgo de alucinacion: como cualquier modelo de 8.000 millones de parametros, puede generar explicaciones causales plausibles pero incorrectas; la generacion de explicaciones sobre eventos es especialmente sensible a este riesgo.
- Advertencia etica del autor: no usar las salidas para diagnosticar a personas ni para inferir su salud mental. Los estilos atribucionales se asocian en la literatura a constructos psicologicos, y ese uso requiere validacion y supervision profesional.
- Sesgos conocidos: no se documentan evaluaciones de sesgo para este checkpoint; hereda los del modelo base y puede verse amplificado por un dataset de entrenamiento pequeno y especifico.
- Idiomas: no se especifica el conjunto de idiomas soportados; el entrenamiento se realizo con datos en ingles, lo que puede degradar el rendimiento en otras lenguas.
- Restricciones de licencia: el modelo se distribuye bajo la licencia Llama 3.1, que impone condiciones al uso comercial (notificacion a Meta, politicas de uso aceptable y requisitos de atribucion). Debe consultarse el archivo LICENSE y la USE_POLICY.md del modelo base antes de un despliegue comercial.
- Modelo de investigacion: es un checkpoint completo de investigacion con 0 descargas y 0 likes en el momento de la ficha; no cuenta con mantenimiento, versionado ni soporte comunitario, por lo que no se recomienda su uso en produccion sin validacion y congelado de pesos.
- Contexto: aunque el modelo base soporta 128.000 tokens, la model card no declara la configuracion de contexto del checkpoint; conviene validar el comportamiento en contextos largos antes de asumir dicha ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-ASTD-EAS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Dataset Attributional Style Dataset: https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset/tree/a824f3ecd9cb7050c871bfa83998d7f01ea224bf
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Terminos de la licencia Llama 3.1 y USE_POLICY.md: incluidos en el repositorio del modelo base de Meta.
