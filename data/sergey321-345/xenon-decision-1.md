# Sergey321-345/XENON-DECISION-1

## Resumen

XENON Decision 1 v9 es un clasificador de texto experimental desarrollado por XenLogic (autor de Hugging Face Sergey321-345). No es un modelo generativo: su funcion es analizar una peticion entrante y asignarla a una de cuatro categorias predefinidas (`programming`, `mathematics`, `information`, `other`). Se presenta como un componente de investigacion dentro del ecosistema XenLogic, orientado al enrutamiento inteligente de peticiones y al reconocimiento de intencion en la orquestacion de servicios de IA.

El modelo es un Transformer encoder muy compacto, implementado en PyTorch y entrenado desde cero sin pesos preentrenados de terceros. Cuenta con 462.980 parametros totales, 2 capas de transformer, dimension de embedding de 128, 4 cabezas de atencion y dimension feedforward de 512. Utiliza un tokenizador propio de bytes UTF-8 y limita la entrada a 256 bytes UTF-8.

Es relevante ahora por su caracter didactico y de investigacion: demuestra como construir un clasificador de intencion minimo y desplegable en cualquier entorno, aunque sus propios resultados de evaluacion advierten de una brecha enorme entre la validacion sintetica (98,73%) y una prueba real separada (60,00%), lo que lo situa como una prueba de concepto y no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 2 capas, 4 cabezas de atencion, embedding 128, feedforward 512 |
| Parametros totales | 462.980 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 bytes UTF-8 (limite de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Ruso e ingles (experimental) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer encoder compacto escrito desde cero en PyTorch. El flujo es: tokenizacion por bytes UTF-8, embeddings de token, embeddings posicionales, dos capas de encoder con atencion multi-cabeza (4 cabezas), layer norm, cabeza de clasificacion y softmax sobre cuatro clases. No emplea pesos preentrenados de terceros ni tecnicas de generacion; la salida es una distribucion de probabilidad sobre las cuatro categorias.

El entrenamiento se realizo sobre un dataset sintetico de 20.000 ejemplos, dividido en 17.000 de entrenamiento y 3.000 de validacion, durante 5 epocas. La version v9 continua el entrenamiento desde el checkpoint v8. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF, DPO o tecnicas de alineacion; al ser un clasificador, estas tecnicas no aplican de forma directa. La innovacion tecnica destacable es el tokenizador propio de bytes UTF-8, que evita dependencias de vocabularios externos y permite manejar ruso e ingles con el mismo esquema.

## Capacidades

- Clasificacion de texto en cuatro categorias: `programming`, `mathematics`, `information` y `other`.
- Reconocimiento de intencion de programacion (peticiones de codigo, funciones, scripts).
- Deteccion de peticiones matematicas (ecuaciones, calculos).
- Clasificacion de peticiones de informacion general y explicaciones.
- Deteccion de saludos y mensajes miscelaneos.
- Procesamiento de texto en ruso e ingles (experimental).
- Salida estructurada en formato JSON con categoria y puntuaciones softmax por clase.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No genera respuestas conversacionales; solo clasifica.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de peticiones en un asistente: clasificar cada mensaje entrante como `programming`, `mathematics`, `information` u `other` para dirigirlo al modulo o servicio adecuado, aprovechando su tamano minimo y su salida JSON.
- Prefiltro en pipelines de atencion al cliente: separar consultas tecnicas de consultas generales antes de pasarlas a un modelo generativo mayor, reduciendo coste computacional.
- Orquestacion de servicios de IA: usar la categoria como senal de decision para seleccionar que herramienta o modelo invocar en un sistema multi-componente.
- Prototipado e investigacion educativa: servir como ejemplo reproducible de clasificador Transformer desde cero para docencia o experimentos de arquitectura.
- Clasificacion de intencion en bots de bajo recurso: desplegar en entornos con CPU o GPUs muy limitadas donde un modelo grande no es viable.
- Enrutamiento multilingue ruso-ingles: gestionar peticiones en ambos idiomas con el mismo tokenizador de bytes, util en comunidades bilingues.
- Etiquetado previo de datasets: clasificar grandes volumenes de texto sintetico o de prueba para generar etiquetas iniciales que luego se revisan manualmente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision en validacion sintetica | 98,73% |
| Macro F1 en validacion sintetica | 0,9873 |
| Precision en prueba separada de 60 preguntas | 60,00% |
| Macro F1 en prueba separada de 60 preguntas | 0,5454 |

El propio autor advierte que los resultados de validacion sintetica no representan la precision en el mundo real. En la prueba separada de 60 preguntas, el modelo mostro dificultades especialmente con las categorias `information` y `other`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 462.980 parametros, el modelo ocupa unos pocos megabytes en memoria.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o integrada; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo y tambien en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo (inference.py incluido en el repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por su tamano, la latencia esperada es de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XENON Decision 1 v9 | 462.980 | 256 bytes UTF-8 | Clasificacion de 4 clases | no disponible | Hugging Face |
| Alternativas de clasificacion de intencion (p. ej. DistilBERT fine-tuned) | ~66 M | 512 tokens | Clasificacion de intencion | variable (Apache 2.0 / MIT segun modelo) | Hugging Face |
| Modelos de intencion ligeros tipo fastText | ~1-10 M | variable | Clasificacion de texto | MIT | Repositorios propios |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia; el rendimiento relativo no esta disponible.

## Limitaciones y advertencias

- Brecha severa entre validacion sintetica (98,73%) y prueba real (60,00%): el modelo no generaliza bien fuera del dataset sintetico.
- Dificultades documentadas con las categorias `information` y `other`.
- Las puntuaciones softmax no estan calibradas como probabilidades de confianza.
- Modelo experimental: el autor indica explicitamente que no debe usarse como base unica para decisiones importantes.
- Licencia no disponible: riesgo legal para uso comercial sin aclaracion del autor.
- Limite de entrada de 256 bytes UTF-8, insuficiente para documentos o conversaciones largas.
- Soporte de idiomas limitado a ruso e ingles, y de forma experimental.
- No genera texto, por lo que no sirve para tareas conversacionales ni de generacion.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos sinteticos, puede reflejar los sesgos de su generador.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si de clasificacion erronea con alta confianza aparente.

## Enlaces

- Hugging Face: https://huggingface.co/Sergey321-345/XENON-DECISION-1
