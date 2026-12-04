# uzidelgrave/huu-flash-1

## Resumen

huu-flash-1 es un modelo de lenguaje de 1.235.814.400 parametros (aproximadamente 1.2B) especializado en urdu, desarrollado por el usuario uzidelgrave. Se trata de un destilado por conocimiento del modelo Qalb-1.0-8B-Instruct (8B parametros, licencia Apache-2.0) sobre la base de Llama-3.2-1B-Instruct, lo que lo hace aproximadamente 6,5 veces mas pequeno que su profesor. El objetivo es ofrecer un asistente conversacional en urdu que quepa en hardware modesto, manteniendo buena parte de la calidad del modelo grande en tareas de instruccion.

El modelo emplea la arquitectura transformer decoder-only de Llama 3.2, con el mismo vocabulario de 128.256 tokens que Qalb, lo que facilita la transferencia de conocimiento entre profesor y alumno. El entrenamiento consistio en un ajuste fino completo sobre 36.000 respuestas generadas por el profesor a partir del split de entrenamiento del dataset `large-traversaal/urdu-instruct`, combinando entropia cruzada sobre los tokens del profesor con una destilacion de las distribuciones top-20.

Es relevante ahora porque demuestra que la destilacion de modelos especializados en idiomas de bajos recursos puede producir asistentes utiles en tamanos de 1B, desplegables en una sola GPU de consumo. No obstante, el modelo es muy reciente (creado en diciembre de 2026) y no registra descargas ni interacciones en Hugging Face en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 (aproximadamente 1.2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-1B-Instruct, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors bf16; se asume compatibilidad con cuantizacion estandar de Llama) |
| Idiomas soportados | urdu (ur) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-1B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y activacion SwiGLU, con un vocabulario de 128.256 tokens compartido con el profesor Qalb-1.0-8B-Instruct. El proceso de destilacion partio de 36.000 prompts del split de entrenamiento de `large-traversaal/urdu-instruct`, a los que el profesor (Qalb-8B, pesos fp8, decodificacion greedy en vLLM) respondio guardando las log-probabilidades top-20 del siguiente token en cada posicion de la respuesta.

El alumno se entreno con un ajuste fino completo durante 385 pasos de optimizador (aproximadamente 1,9 epocas, unos 32.000 tokens por paso), con una funcion de perdida que combina al 50% entropia cruzada sobre los tokens del profesor y al 50% entropia cruzada contra la distribucion top-20 renormalizada del profesor. Se uso tasa de aprendizaje 3e-5 con decaimiento coseno, AdamW de 8 bits y una unica GPU NVIDIA L4. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en urdu con formato de chat basado en las etiquetas especiales de Llama 3 (`start_header_id`, `end_header_id`, `eot_id`).
- Instrucciones generales: clasificacion, generacion, respuesta a preguntas, sentimiento y traduccion, segun las categorias evaluadas por el autor.
- Razonamiento basico y resolucion de problemas aritmeticos sencillos (evaluado en MGSM-Urdu).
- Sentido comun y conocimiento general limitado (evaluado en CommonsenseQA y OpenBookQA traducidos al urdu).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo es de 1.2B y la model card advierte de un razonamiento multi-paso mas debil que el del profesor.
- Capacidades multilingues: limitadas al urdu segun la etiqueta de idioma; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional en urdu para atencion al cliente: el modelo puede mantener dialogos multi-turno en urdu con el formato de chat de Llama, adecuado para despliegues ligeros en entornos con recursos limitados.
- Traduccion urdu-ingles y viceversa en pipelines de localizacion: obtuvo 64,7 chrF++ en la tarea de traduccion del benchmark del autor, lo que lo hace util para pretraduccion asistida o borradores que un humano revisa.
- Clasificacion y etiquetado de texto en urdu: por ejemplo, analisis de sentimiento de resenas o comentarios, con 15,6 chrF++ en la categoria de sentimiento del benchmark interno.
- Generacion de respuestas para formularios o FAQ: la categoria de respuesta a preguntas alcanzo 50,1 chrF++, suficiente para respuestas de dominio acotado con supervision humana.
- Filtrado y moderacion de contenido etico: la categoria de etica obtuvo 42,5 chrF++, cercano al profesor (42,6), por lo que puede emplearse en clasificacion de contenido sensible en urdu.
- Prototipado e investigacion en PLN de bajos recursos: sirve como base para experimentos de destilacion o ajuste fino adicional en urdu sobre una unica GPU de consumo.
- Educacion y tutoria basica: generacion de explicaciones y ejercicios sencillos en urdu, siempre con revision humana por el riesgo de errores factuales.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor. Todas las metricas se obtuvieron con el mismo formato de prompt y decodificacion greedy. Urdu-Instruct usa el split de test reservado y se puntua con chrF++; CommonsenseQA y OpenBookQA son traducciones al urdu puntuadas por la letra de opcion mas probable; MGSM-Urdu se puntua por coincidencia exacta del numero final.

| Benchmark | Metrica | n | Qalb-1.0-8B (profesor, fp8) | huu-flash-1 (1.2B) | Llama-3.2-1B-Instruct (inicial) |
|---|---|---|---|---|---|
| instruct-classification | chrF++ | 152 | 15,9 | 15,3 | 10,9 |
| instruct-ethics | chrF++ | 156 | 42,6 | 42,5 | 15,8 |
| instruct-generation | chrF++ | 144 | 30,0 | 28,5 | 17,2 |
| instruct-qa | chrF++ | 149 | 54,8 | 50,1 | 27,1 |
| instruct-reasoning | chrF++ | 170 | 51,9 | 52,6 | 17,8 |
| instruct-sentiment | chrF++ | 152 | 16,1 | 15,6 | 4,8 |
| instruct-translation | chrF++ | 161 | 71,1 | 64,7 | 28,4 |
| instruct-mean | chrF++ | 1084 | 40,3 | 38,5 | 17,4 |
| csqa | accuracy | 1221 | 35,3% | 17,7% | 19,5% |
| obqa | accuracy | 500 | 36,2% | 24,6% | 28,2% |
| mgsm | accuracy | 250 | 35,2% | 11,6% | 10,0% |

El autor advierte que estas puntuaciones no son comparables con las del paper de Qalb (que reporta 90,34 global con juez GPT-4o) y que Qalb fue ajustado sobre Urdu-Instruct, por lo que las filas de Urdu-Instruct favorecen a los modelos entrenados en esa distribucion. En las tareas de conocimiento (csqa, obqa) y matematicas (mgsm), el alumno queda por debajo del modelo inicial Llama-3.2-1B-Instruct en csqa (17,7% frente a 19,5%), lo que sugiere cierta perdida de conocimiento general tras la destilacion.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,5 GB de pesos mas memoria de activaciones y cache KV; en la practica, entre 3 y 4 GB para contextos cortos.
- En cuantizacion de 8 bits: alrededor de 1,3 GB de pesos; en 4 bits, en torno a 0,7 GB, con margen adicional para el contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el autor entreno con una NVIDIA L4. Una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), llama.cpp, Ollama, vLLM y TGI, siempre que se conviertan o carguen los pesos safetensors en el formato correspondiente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| huu-flash-1 | 1,2B | no disponible | llama3.2 | Hugging Face | Destilado de Qalb-8B, solo urdu |
| Llama-3.2-1B-Instruct | 1,2B | 128k (segun Llama 3.2) | llama3.2 | Hugging Face, ampliamente disponible | Multilingue generalista, base del anterior; en el benchmark del autor rinde peor en urdu |
| Qalb-1.0-8B-Instruct | 8B | no disponible | Apache-2.0 | Hugging Face | Profesor del modelo; mejor calidad pero 6,5 veces mas grande |
| Modelos urdu especializados de 1-3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de informacion sobre otros asistentes en urdu de tamano similar para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Menor conocimiento del mundo que el profesor de 8B: cabe esperar mas errores factuales y un razonamiento multi-paso mas debil.
- El autor recomienda verificar cualquier informacion importante, especialmente en ambitos medico, legal o religioso.
- En CommonsenseQA el modelo queda por debajo del Llama-3.2-1B-Instruct inicial (17,7% frente a 19,5%), lo que indica perdida de conocimiento general tras la destilacion.
- Rendimiento en matematicas muy limitado: 11,6% en MGSM-Urdu, solo ligeramente por encima del modelo inicial (10,0%).
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre salidas de un profesor y un dataset de instrucciones en urdu, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: elevado por el reducido tamano y la especializacion en un unico idioma.
- Limitaciones de idioma: el modelo esta etiquetado unicamente para urdu; no se garantiza un comportamiento correcto en otros idiomas.
- Restricciones de licencia: se distribuye bajo la Llama 3.2 Community License, que impone condiciones de uso comercial y de atribucion; el profesor Qalb es Apache-2.0, pero los pesos resultantes quedan bajo la licencia de Llama.
- Modelo muy reciente y sin traccion: cero descargas y cero likes en Hugging Face en el momento de la ficha, sin validacion independiente de los resultados.
- No se documenta la longitud de contexto efectiva ni el soporte de tool calling, por lo que no debe asumirse en produccion sin verificacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uzidelgrave/huu-flash-1
- Modelo base (estudiante): https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Modelo profesor (Qalb-1.0-8B-Instruct): https://huggingface.co/enstazao/Qalb-1.0-8B-Instruct
- Dataset de entrenamiento: `large-traversaal/urdu-instruct` (referenciado en la model card; no se proporciona URL directa)
