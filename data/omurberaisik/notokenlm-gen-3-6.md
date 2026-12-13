# omurberaisik/NoTokenLM-Gen-3.6

## Resumen

NoTokenLM-Gen-3.6 es un modelo de lenguaje de 13,87 millones de parametros desarrollado por el usuario omurberaisik (publicado bajo el espacio VeroLM) dentro de la familia NoTokenLM. Se trata de un transformer byte-level entrenado desde cero, sin vocabulario de subpalabras ni BPE: la entrada y la salida son bytes UTF-8 crudos. El objetivo del proyecto no es competir en capacidades con modelos grandes, sino explorar cuanto puede rendir un modelo genuinamente pequeno cuando la arquitectura y el entrenamiento se cuidan, sin apoyarse en la escala para tapar deficiencias de diseno.

El checkpoint liberado corresponde al paso 13.000 de un preentrenamiento con aproximadamente 0,85 GB de texto en ingles y frances (texto web educativo, Wikipedia, historias simples y texto de estilo libro de texto). La mejor perdida de validacion registrada fue de 0,8915 nats por byte (aproximadamente 1,29 bits por byte) sobre una particion reservada de la mezcla de entrenamiento. Los pesos publicados son los pesos EMA del paso final.

Es relevante ahora como pieza de investigacion reproducible: un modelo de ~14M de parametros, licencia Apache 2.0, con codigo de arquitectura propio y evaluacion cualitativa publicada con prompts y salidas. No es un modelo para conversacion, matematicas ni respuesta a preguntas, y el propio autor lo advierte explicitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only byte-level con RoPE, RMSNorm, SwiGLU, convolucion de entrada corta, QK-norm, value residual y puertas de salida por cabeza |
| Parametros totales | 13.874.556 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con `d_model=320`, entrenado desde cero para operar directamente sobre bytes UTF-8. Incorpora varias decisiones de diseno orientadas a estabilizar y mejorar el rendimiento a escala pequena: codificacion posicional rotatoria (RoPE), normalizacion RMSNorm, activacion SwiGLU, una convolucion corta sobre la entrada, QK-norm, value residual y puertas de salida por cabeza. El modelo incluye su propio codigo de arquitectura, por lo que la carga exige `trust_remote_code=True`; el `AutoTokenizer` es solo un mapeo byte a id para permitir la carga estandar en Hugging Face.

El entrenamiento consistio en 13.000 pasos con batch 16, acumulacion de gradiente 4 y 1.024 bytes por muestra, lo que equivale a unos 0,85 GB de texto procesado. Se uso una tasa de aprendizaje maxima de 1e-3, 500 pasos de calentamiento y weight decay de 0.1. Es exclusivamente preentrenamiento: no hay ajuste por instrucciones ni RLHF/DPO. La mezcla de datos combina texto web educativo, Wikipedia, historias simples y texto tipo libro de texto en ingles y frances, lo que diferencia este checkpoint de Gen-4.5, entrenado solo con historias infantiles.

## Capacidades

- Generacion de texto por continuacion: completa fragmentos de historias, frases y parrafos cortos en ingles y frances.
- Modelado byte-level: procesa y emite bytes UTF-8 crudos, sin vocabulario de subpalabras.
- Continuacion de texto narrativo simple con coherencia local limitada (segun la evaluacion del autor, 62,7 % de continuaciones plenamente coherentes en 1.000 prompts de 35 bytes).
- Generacion de texto de estilo enciclopedico o educativo muy basico, derivada de la mezcla de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas a ingles y frances.
- No responde a preguntas ni mantiene conversaciones de forma fiable.

## Casos de uso

- Investigacion sobre tokenizacion: permite estudiar el comportamiento de un transformer sin vocabulario de subpalabras y comparar directamente con modelos BPE del mismo tamano en tareas de modelado de lenguaje.
- Experimentos educativos de arquitectura: sirve como banco de pruebas reproducible para variantes de RoPE, RMSNorm, SwiGLU o QK-norm en modelos de ~14M de parametros, con codigo propio incluido en el repositorio.
- Generacion de texto creativo muy acotado: continuacion de aperturas de historias infantiles o descripciones breves, donde el modelo produce fragmentos gramaticales de una o dos frases.
- Pruebas de pipelines de inferencia: su tamano reducido (repo de 0,1 GB) permite validar flujos de carga con `trust_remote_code`, generacion por bytes y muestreo (temperatura, top-k) en entornos con recursos minimos.
- Docencia y divulgacion: ilustra de forma tangible las diferencias entre modelado a nivel de byte y a nivel de subpalabra, y los limites de un modelo pequeno preentrenado solo.
- Evaluacion de metodos de grading automatico: el repositorio incluye 1.000 prompts con salidas y dos conjuntos de etiquetas, util para estudiar la variabilidad entre evaluadores humanos y automaticos.
- Prototipado de demos interactivas: el notebook incluido permite construir una interfaz sencilla de continuacion de texto sin infraestructura GPU significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada es cualitativa, sobre continuacion de historias:

| Metrica | Valor |
|---|---|
| Perdida de validacion (mejor registrada) | 0,8915 nats por byte (aprox. 1,29 bits por byte) |
| Pasos de entrenamiento del checkpoint | 13.000 (pesos EMA) |
| Volumen de entrenamiento | aprox. 0,85 GB de texto |
| Continuaciones plenamente coherentes (1.000 prompts) | 62,7 % (627) |
| Continuaciones solo gramaticalmente coherentes | 36,2 % (362) |
| Continuaciones completamente rotas | 1,1 % (11) |

La evaluacion se realizo con temperatura 0,5, top-k 40 y 35 bytes nuevos por prompt, usando una implementacion independiente en numpy de la arquitectura. El autor advierte que las etiquetas proceden de un evaluador automatico (Claude) y que una pasada anterior de un unico anotador dio 78,0 / 21,5 / 0,5 %, por lo que las cifras no son comparables entre evaluadores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 13,87M de parametros (aproximadamente 55 MB de pesos); en la practica, cualquier GPU consumer moderna es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs de gama baja (por ejemplo, GTX 1650, RTX 3050) o integradas.
- Cabe en cualquier GPU consumer, incluidas las de portatil con poca memoria.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo documentado); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada y la E/S por bytes complican su integracion en esos motores.
- Latencia y throughput: no disponibles. Por el tamano del modelo se espera inferencia muy rapida en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoTokenLM-Gen-3.6 | 13,87M | No disponible | Byte-level, sin tokenizer, preentrenamiento | Apache 2.0 | Hugging Face |
| NoTokenLM Gen-4.5 (mismo autor) | No disponible | No disponible | Byte-level, entrenado solo con historias infantiles | No disponible en la informacion | Referenciado en la model card |
| Modelos BPE pequenos tipo GPT-2 small | 124M | 1.024 tokens | Subpalabras, preentrenamiento | MIT (segun version) | Hugging Face |

La comparacion con Gen-4.5 es la mas directa segun el autor: Gen-3.6 usa una mezcla amplia de datos y rinde mejor en texto general, mientras que Gen-4.5, entrenado solo con historias infantiles, es mas estrecho. No hay datos de benchmarks que permitan comparar numericamente con modelos BPE de tamano similar.

## Limitaciones y advertencias

- No es un asistente: no responde preguntas, no hace matematicas de forma fiable y no mantiene conversaciones; el propio autor lo indica en la model card.
- Riesgo alto de incoherencia semantica: un 36,2 % de las continuaciones evaluadas son gramaticales pero con errores de sentido (pronombres incorrectos, detalles sin justificar), y un 1,1 % son completamente rotas.
- Alucinacion estructural: al ser un modelo de continuacion, genera texto plausible sin verificacion de hechos.
- Cobertura linguistica limitada a ingles y frances; no se documenta soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar usos con entradas largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisarlo antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero las capacidades del modelo no son adecuadas para aplicaciones de produccion orientadas al usuario.
- Las cifras de coherencia provienen de un evaluador automatico y de un unico anotador en una pasada previa; no deben tratarse como benchmarks comparables.
- Sin ajuste por instrucciones: no sigue instrucciones de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omurberaisik/NoTokenLM-Gen-3.6
- Notebook interactivo incluido en el repositorio: https://huggingface.co/omurberaisik/NoTokenLM-Gen-3.6/blob/main/notebook.ipynb
- Datos de evaluacion (1.000 prompts con salidas y etiquetas): https://huggingface.co/omurberaisik/NoTokenLM-Gen-3.6/blob/main/gen36_1000_graded.json
