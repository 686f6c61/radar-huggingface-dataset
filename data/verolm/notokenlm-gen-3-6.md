# VeroLM/NoTokenLM-Gen-3.6

## Resumen

NoTokenLM-Gen-3.6 es un modelo de lenguaje de 13,87 millones de parametros desarrollado por VeroLM, entrenado desde cero sobre una mezcla de texto en ingles y frances. Su particularidad es que prescinde por completo de tokenizador de subpalabras: opera directamente sobre bytes UTF-8, tanto en entrada como en salida, sin vocabulario BPE ni SentencePiece. Forma parte de la familia NoTokenLM, una serie de modelos pequenos orientados a explorar cuanto puede lograr una arquitectura bien disenada sin recurrir a la escala.

El modelo es un transformer de 12 capas con `d_model=320`, que incorpora RoPE, RMSNorm, SwiGLU, una convolucion de entrada corta, QK-norm, value residual y compuertas de salida por cabeza. Se distribuye con codigo de arquitectura propio, por lo que requiere `trust_remote_code=True` al cargarse con Transformers. Su entrenamiento fue exclusivamente de preentrenamiento, sin ajuste por instrucciones, y cubre aproximadamente 0,85 GB de texto procesado en 13.000 pasos.

Es relevante ahora como referencia de investigacion para quienes estudian modelado a nivel de byte, tokenizacion libre y eficiencia en modelos de muy baja escala. No esta pensado para conversacion, matematicas ni respuesta a preguntas: la propia model card lo indica explicitamente. Su interes es experimental y educativo, no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only a nivel de byte (12 capas, d_model=320), con RoPE, RMSNorm, SwiGLU, convolucion de entrada corta, QK-norm, value residual y compuertas de salida por cabeza |
| Parametros totales | 13.874.556 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de 1.024 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo de arquitectura propio en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que procesa bytes UTF-8 en lugar de tokens de subpalabras. La arquitectura incluye 12 capas con `d_model=320`, normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) para la posicion, una convolucion corta sobre la entrada, QK-norm para estabilizar la atencion, value residual y compuertas de salida por cabeza. El tokenizador incluido es unicamente un mapeo byte a identificador para permitir la carga estandar con Transformers.

El entrenamiento consistio en un preentrenamiento desde cero de 13.000 pasos con batch de 16, acumulacion de gradiente de 4 y secuencias de 1.024 bytes, lo que equivale a aproximadamente 0,85 GB de texto. La tasa de aprendizaje maxima fue 1e-3 con 500 pasos de calentamiento y weight decay de 0,1. Los datos combinan texto web educativo, Wikipedia, historias simples y texto de estilo libro de texto en ingles y frances. La mejor perdida de validacion registrada fue 0,8915 nats por byte (aproximadamente 1,29 bits por byte) sobre una particion reservada de la mezcla de entrenamiento. Los pesos publicados corresponden a la media movil exponencial (EMA) del paso 13.000. No hubo ajuste por instrucciones ni RLHF/DPO.

## Capacidades

- Generacion de texto a nivel de byte: continuacion de historias y texto libre con coherencia gramatical basica.
- Modelado de lenguaje sin tokenizador: entrada y salida directas en UTF-8, sin vocabulario de subpalabras.
- Continuacion de texto corto: en la evaluacion del autor, el 62,7 % de 1.000 continuaciones de 35 bytes se etiquetaron como totalmente coherentes y el 36,2 % como gramaticalmente coherentes pero con fallos semanticos.
- Cobertura bilingue limitada: ingles y frances.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision ni audio.
- No responde a instrucciones ni mantiene conversacion: es un modelo de preentrenamiento puro.

## Casos de uso

- Investigacion en modelado a nivel de byte: sirve como punto de partida para estudiar arquitecturas sin tokenizador, comparar con modelos BPE de tamano similar y analizar el efecto de la tokenizacion en la perdida por byte.
- Experimentos educativos de entrenamiento desde cero: su tamano reducido (13,9 M de parametros) y su licencia Apache 2.0 permiten reproducir o modificar el pipeline de entrenamiento en hardware modesto.
- Generacion de texto creativo muy corto: continuaciones de una o dos frases en ingles o frances para demostraciones de sampling y visualizacion de distribuciones.
- Pruebas de infraestructura de inferencia: al requerir `trust_remote_code=True` y un tokenizador personalizado, es util para validar flujos de carga con codigo remoto en Transformers.
- Analisis de sesgos y artefactos en modelos pequenos: su comportamiento en pronombres y coherencia (documentado en la model card) lo hace adecuado para estudiar fallos sistematicos a baja escala.
- Docencia sobre tokenizacion: permite ilustrar de forma practica las diferencias entre modelado por byte y por subpalabra en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida de validacion (mejor registrada) | 0,8915 nats por byte (aprox. 1,29 bits por byte) |
| Continuacion de historia, totalmente coherente (1.000 prompts, 35 bytes) | 62,7 % |
| Continuacion de historia, solo gramaticalmente coherente | 36,2 % |
| Continuacion de historia, completamente rota | 1,1 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion de coherencia fue realizada por un modelo de IA (Claude) sobre 1.000 continuaciones con temperatura 0,5 y top-k 40, y el propio autor advierte que las etiquetas de distintos evaluadores no son comparables entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (13,9 M de parametros en fp32 ocupan aproximadamente 55 MB; el repositorio completo pesa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una GTX 1650, RTX 3060 o superior, e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; el repositorio incluye un notebook de Colab/Kaggle con controles de sampling. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoTokenLM-Gen-3.6 | 13,9 M | no disponible (entrenado con 1.024 bytes) | Byte-level, sin tokenizador | Apache 2.0 | Hugging Face |
| NoTokenLM-Gen-4.5 | no disponible | no disponible | Byte-level, entrenado solo con historias infantiles | no disponible | Mencionado en la model card |
| Alternativas BPE de escala similar | no disponible | no disponible | Tokenizacion por subpalabras | no disponible | no disponible |

La informacion disponible solo permite comparar con Gen-4.5 dentro de la misma familia: Gen-3.6 fue entrenado con una mezcla mas amplia (texto educativo, Wikipedia, historias y texto tipo libro de texto), mientras que Gen-4.5 se entreno solo con historias infantiles, lo que segun el autor explica las diferencias de comportamiento entre ambos. No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- No es un asistente: no responde preguntas, no hace matematicas ni mantiene conversaciones; la model card lo declara explicitamente.
- Riesgo alto de incoherencia semantica: el 36,2 % de las continuaciones evaluadas fueron gramaticalmente correctas pero con fallos de significado (pronombres incorrectos, detalles sin justificar).
- Sesgos conocidos: no documentados de forma especifica; el modelo se entreno con texto web y enciclopedico, por lo que puede reproducir sesgos presentes en esas fuentes.
- Limitacion de idioma: solo ingles y frances; no hay soporte documentado de castellano.
- Limitacion de contexto: entrenado con secuencias de 1.024 bytes; no se especifica una longitud de contexto operativa mayor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de utilidad practica para tareas de produccion mas alla de experimentacion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el codigo antes de desplegarlo en entornos sensibles.
- La evaluacion de calidad fue realizada por un modelo de IA y el autor advierte que los resultados de distintos evaluadores no son comparables.

## Enlaces

- Hugging Face: https://huggingface.co/VeroLM/NoTokenLM-Gen-3.6
- Notebook interactivo: incluido en el repositorio como `notebook.ipynb`
- Datos de evaluacion: incluidos en el repositorio como `gen36_1000_graded.json`
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
