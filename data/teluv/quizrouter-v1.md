# Teluv/QuizRouter-V1

## Resumen

QuizRouter V1 es un clasificador binario de texto, desarrollado por Teluv, que decide si una peticion de generacion de cuestionarios (quizzes) en coreano puede resolverse con un modelo pequeno (ruta Small) o requiere uno grande (ruta Large). No es un modelo generativo: es un enrutador que se ejecuta en CPU antes de invocar al generador, con el objetivo de reducir coste de inferencia enviando solo las peticiones faciles al modelo pequeno. Combina un encoder multilingue MiniLM congelado (paraphrase-multilingual-MiniLM-L12-v2, 384 dimensiones) con ocho caracteristicas de metadatos de la peticion y una cabeza MLP de dos capas (392 → 128 → 1).

La relevancia del modelo es metodologica mas que de rendimiento: el autor publica una evaluacion honesta en la que el propio enrutador no supera a una regla simple basada en dificultad explicita en dos muestras piloto (45/45 en peticiones de una sola pregunta, pero solo 33/53 en peticiones multi-pregunta). El checkpoint se declara explicitamente como destinado a evaluacion en sombra, no a produccion. El repositorio es de tamano practicamente nulo (0.0 GB) y no registra descargas ni likes en el momento de la consulta.

El modelo esta entrenado sobre el dataset Teluv/QuizRouter-Data (192.404 peticiones), con un split agrupado por tema de 169.039 / 13.715 / 9.650. Soporta coreano e ingles, aunque el caso de uso descrito es la generacion de quizzes en coreano. La licencia no esta disponible, lo que impide confirmar si su uso comercial esta permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MiniLM congelado + MLP de dos capas (392 → 128 → 1) con LayerNorm, GELU y dropout 0.2 |
| Parametros totales | no disponible (cabeza MLP de ~50K parametros sobre encoder congelado de ~118M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (encoder MiniLM) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors, orientado a CPU en float32) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (router.safetensors) con estadisticas de escalado de caracteristicas |
| Modelo base | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 |
| Libreria | PyTorch |
| Pipeline | text-classification |
| Dataset de entrenamiento | Teluv/QuizRouter-Data (192.404 peticiones) |
| Umbral de decision | Small si score ≥ 0.51727 y score > 0.20 (costes asumidos 1 y 5) |
| Semilla de release | 42 |

## Arquitectura y entrenamiento

El enrutador procesa cada peticion en dos ramas. La primera pasa el texto por el encoder MiniLM congelado, que produce 384 valores normalizados (truncado a 128 tokens). La segunda transforma los metadatos de la peticion en 8 caracteristicas mediante un escalado ajustado con las estadisticas del conjunto de entrenamiento. Ambas ramas se concatenan (392 dimensiones) y pasan por una cabeza MLP: Linear → LayerNorm → GELU → dropout 0.2 → Linear, que emite un logit. Ese logit se calibra con Platt scaling y se compara con un umbral para decidir la ruta.

El entrenamiento usa AdamW con learning rate 0.003, batch de 1.024, hasta 60 epocas y paciencia de 8. El split esta agrupado por tema para evitar fuga de informacion entre train y validacion. Se compararon seis encoders en tres semillas (18 ejecuciones); en el split de desafio de 2.572 ejemplos, KURE-v1 alcanzo 95,54% de precision media en dificultad frente a 94,64% de MiniLM, pero MiniLM se retuvo por su latencia de codificacion mucho menor en CPU (12,29 ms p50 frente a 121,44 ms p50). La puntuacion estima "facilidad sintetica" y el propio autor advierte que no es una probabilidad calibrada de respuesta correcta de un generador desplegado.

## Capacidades

- Clasificacion binaria de peticiones de quiz en ruta Small o Large.
- Deteccion de dificultad implicita a partir del texto de la peticion en coreano e ingles.
- Integracion de metadatos de la peticion (8 caracteristicas adicionales al embedding).
- Ejecucion en CPU sin GPU y sin clave de API de generacion.
- Inferencia por lotes con el encoder cargado entre llamadas.
- Funcion `router.route(model, contexts, metadata)` para entradas con contexto e historial.
- No genera texto, no razona, no hace tool calling ni soporta agentes: es exclusivamente un clasificador de enrutamiento.

## Casos de uso

- Enrutamiento de coste en un servicio de generacion de quizzes: colocar QuizRouter delante del generador para enviar peticiones simples al modelo pequeno y reservar el grande para las complejas, reduciendo el coste medio por peticion.
- Evaluacion en sombra (shadow evaluation): ejecutar el enrutador en paralelo al flujo real, registrar sus decisiones y compararlas con la calidad observada antes de activarlo, tal como recomienda el autor.
- Filtrado previo en pipelines de generacion masiva de contenido educativo en coreano, donde el volumen hace rentable desviar peticiones faciles a un modelo barato.
- Analisis de distribucion de dificultad: usar la puntuacion del modelo para caracterizar el catalogo de peticiones de un sistema de quizzes y detectar sesgos hacia peticiones faciles o dificiles.
- Baseline de investigacion en LLM routing: servir como punto de partida reproducible (semilla 42, pesos publicados) para comparar con reglas heuristicas o modelos de enrutamiento mas complejos.
- Prototipado en CPU de bajo coste: desplegar el clasificador en un contenedor sin GPU para experimentar con enrutamiento antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados de seleccion de encoder (split de desafio de 2.572 ejemplos, media de tres semillas):

| Encoder | Precision media en dificultad |
|---|---|
| KURE-v1 | 95,54% |
| MiniLM | 94,64% |

Latencia de codificacion (batch 1, cinco calentamientos y 100 peticiones medidas, Ryzen 9 9900X3D con cuatro hilos y RTX 5090):

| Encoder | CPU p50 / p95 | GPU p50 / p95 |
|---|---|---|
| MiniLM | 12,29 / 19,14 ms | 6,66 / 8,56 ms |
| KURE-v1 | 121,44 / 188,07 ms | 9,58 / 14,90 ms |

Resultados de generador (misma respuesta guardada por peticion, revision automatica por Claude Sonnet 5.5 y GPT-6.1 Terra):

| Politica | Una pregunta · aprobadas / seleccionadas | Multi-pregunta · aprobadas / seleccionadas |
|---|---|---|
| MiniLM V1 | 45 / 45 | 33 / 53 |
| KURE-v1 | 46 / 46 | 48 / 70 |
| Solo peticiones explicitamente faciles | 50 / 50 | 26 / 28 |
| Siempre Small | 90 / 100 | 48 / 70 |

Intervalos de Wilson al 95% para MiniLM: 92,13–100% y 48,81–74,06%. El autor advierte que las muestras no son independientes (frases emparejadas) y que no se midieron resultados del modelo grande ni ahorro end-to-end.

## Requisitos de hardware

- VRAM: no requiere GPU; el encoder MiniLM y la cabeza MLP caben en memoria de sistema (del orden de cientos de MB en float32).
- GPU recomendadas: no necesarias; el modelo esta disenado para CPU. En GPU, la codificacion baja a 6,66 ms p50 (RTX 5090).
- Cabe en cualquier consumer GPU y en CPU de gama media; el hardware de referencia fue un Ryzen 9 9900X3D con cuatro hilos.
- Opciones de despliegue: ejecucion directa con PyTorch y sentence-transformers (scripts `router.py` y `demo.py` incluidos); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de este tamano).
- Latencia estimada: ~12 ms p50 y ~19 ms p95 por peticion en CPU con batch 1; throughput no publicado.

## Comparativa con modelos similares

No se dispone de una comparativa formal con otros enrutadores publicados en la informacion proporcionada. La comparacion interna del autor es con variantes del propio diseno:

| Alternativa | Tipo | Precision en dificultad | Latencia CPU p50 | Licencia |
|---|---|---|---|---|
| QuizRouter V1 (MiniLM) | Encoder + MLP | 94,64% | 12,29 ms | no disponible |
| Variante KURE-v1 | Encoder + MLP | 95,54% | 121,44 ms | no disponible |
| Regla de dificultad explicita | Heuristica | mejor en ambas muestras piloto | no aplica | no aplica |

## Limitaciones y advertencias

- El propio autor declara el checkpoint para evaluacion en sombra, no para enrutamiento automatico en produccion.
- En peticiones multi-pregunta el rendimiento cae notablemente (33/53 frente a 48/70 de KURE-v1 y 26/28 de la regla explicita).
- Las muestras de evaluacion son piloto, con frases emparejadas no independientes y cohortes con distinto idioma y material de referencia.
- La puntuacion no es una probabilidad calibrada de exito del generador; estima facilidad sintetica.
- Entrenado con peticiones que promedian 1,004 preguntas; el comportamiento en lotes multi-pregunta no esta bien cubierto.
- Contexto maximo de 128 tokens en el encoder: peticiones largas se truncan.
- Idiomas limitados a coreano e ingles; no se documenta soporte de castellano.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de sesgo hacia la dificultad etiquetada en el dataset sintetico, no validada contra trafico real.
- No se midieron resultados del modelo grande ni el ahorro economico end-to-end.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Teluv/QuizRouter-V1
- Dataset: https://huggingface.co/datasets/Teluv/QuizRouter-Data
- Codigo de inferencia: https://huggingface.co/Teluv/QuizRouter-V1/blob/main/router.py
- Demo ejecutable: https://huggingface.co/Teluv/QuizRouter-V1/blob/main/demo.py
- Configuracion: https://huggingface.co/Teluv/QuizRouter-V1/blob/main/config.json
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
