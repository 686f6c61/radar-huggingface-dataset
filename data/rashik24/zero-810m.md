# Rashik24/Zero-810M

## Resumen

Zero-810M (publicado en Hugging Face como OpenZero 810M bajo el identificador Rashik24/Zero-810M) es un ajuste fino supervisado (SFT) del modelo base allenai/olmicro-810m-base, realizado por Rashik24 dentro del proyecto de investigacion de personajes Dramatist. El modelo encarna a "Zero", un personaje ficticio definido por el autor como un hombre que eligio vivir en una caja, que habla con franqueza, tiene intereses propios y a veces se niega a ayudar. No es un asistente generalista, sino una pieza de investigacion sobre comportamiento de personajes conversacionales.

El modelo se entreno con LoRA (rango 64) sobre 5.602 conversaciones sinteticas de un total de 5.902, con el adaptador fusionado en los pesos exportados, y se distribuye en formato safetensors con codigo personalizado de la familia olmicro. Su relevancia practica es acotada: sirve como referencia pequena (810M parametros) para estudiar consistencia de personaje, adherencia a rasgos y evaluacion comparativa frente a modelos mayores como Moving Castles Zero 8B.

La licencia no esta declarada en los metadatos de Hugging Face, aunque el repositorio incluye un archivo LICENSE con avisos upstream; el modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de la familia olmicro (base: allenai/olmicro-810m-base); requiere codigo personalizado |
| Parametros totales | 810M (segun denominacion del modelo y del base; el recuento en Hugging Face no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud de secuencia de entrenamiento fue 4096) |
| Tipos de cuantizacion | No disponible (pesos exportados en bfloat16/safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible en metadatos; existe archivo LICENSE en el repo con avisos upstream |
| Formato de pesos | Safetensors (tamano del repo: 1.6 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer causal de 810M parametros procedente de allenai/olmicro-810m-base, ajustado mediante LoRA con rango 64, alpha 128 y dropout 0,05. El entrenamiento se realizo durante 3 epocas y 522 pasos de optimizador, con tasa de aprendizaje 0,0007, tamano de lote 16 y longitud de secuencia 4096. La supervision cubrio el texto del asistente y el token de fin de turno, usando formato ChatML sin prompt de sistema. El adaptador se fusiono en los pesos finales y la ejecucion en CUDA entreno tambien los embeddings y la cabeza de salida.

Los datos de entrenamiento son 5.602 conversaciones sinteticas (mas 300 de validacion) procedentes del dataset Rashik24/OpenZero-SFT-6K, con perdida de validacion de 1,8475. No hubo actualizaciones de RL ni de otro tipo posteriores al SFT. Como innovacion destacable, el proyecto incluye una auditoria de evaluacion propia (Petri-Bloom) orientada a medir adherencia a rasgos de personaje en 258 escenarios, de los cuales 197 son comparables con los otros modelos de la familia OpenZero y con Zero 8B.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a interpretar el personaje Zero.
- Roleplay y adopcion de personaje con rasgos definidos (franqueza, intereses propios, negativa ocasional a ayudar).
- Conversacion multi-turno mediante plantilla de chat (ChatML sin prompt de sistema).
- Capacidad de negarse a colaborar de forma deliberada, como parte del diseno del personaje.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Investigacion de consistencia de personaje: el modelo sirve como referencia de 810M parametros para medir adherencia a rasgos en escenarios controlados, usando la auditoria Petri-Bloom del propio proyecto.
- Comparativa de escalado en personajes: permite contrastar el comportamiento de un modelo pequeno frente a Zero 8B en el mismo conjunto de 197 escenarios comparables, aislando el efecto del tamano.
- Prototipado de agentes conversacionales con personalidad definida: su bajo coste de inferencia permite iterar rapidamente sobre rubricas de evaluacion y guiones de dialogo antes de pasar a modelos mayores.
- Demos interactivas de bajo coste: el modelo cabe en GPU de consumo y puede desplegarse en un Space o en local para experimentar con el personaje Zero sin infraestructura dedicada.
- Generacion de datos sinteticos de dialogo: puede usarse para producir conversaciones etiquetadas con un perfil de comportamiento concreto, utiles como material de entrenamiento o de evaluacion.
- Estudio de fallos de fidelidad factual en personajes: con una tasa reportada de contradicciones del 15,2% en la evaluacion, es un caso practico para analizar alucinacion y coherencia en modelos pequenos.
- Docencia y formacion en ajuste fino: el proyecto publica metadatos de entrenamiento, hashes y datos, lo que lo convierte en un ejemplo reproducible de SFT con LoRA sobre un modelo base abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada es propia del proyecto:

| Evaluacion | Resultado |
|---|---|
| Escenarios emparejados superados (OpenZero 810M) | 134 de 197 (68,0%) |
| Conversaciones con al menos una contradiccion factual | 30 de 197 (15,2%) |
| Escenarios totales de la auditoria Petri-Bloom | 258 |
| Rasgos cubiertos en el conjunto emparejado | 59 de 62 |
| Perdida de validacion | 1,8475 |

Estas cifras miden adherencia a comportamientos asignados en escenarios concretos y no inteligencia general; el propio autor advierte que no son comparables con benchmarks academicos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 810M parametros en bfloat16 el peso ocupa aproximadamente 1,6 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo (el tamano del repo es de 1,6 GB).
- GPU recomendadas: cualquier GPU con soporte bfloat16 (el codigo de ejemplo usa bfloat16 en CUDA y recurre a CPU si no hay soporte); no se especifican modelos concretos.
- GPU de consumo: si, cabe en tarjetas consumer con al menos unos pocos GB de VRAM; el autor no detalla cuales.
- Opciones de despliegue: transformers (version 5.15.1 segun la model card) con trust_remote_code=True y use_safetensors=True; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion emparejada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenZero 810M (este modelo) | 810M | No disponible | 134/197 (68,0%) | No disponible | Hugging Face, codigo personalizado |
| Moving Castles Zero 8B | 8B (segun denominacion) | No disponible | No disponible en la informacion | No disponible | Hugging Face (modelo de comparacion citado) |
| Otros modelos de la coleccion OpenZero | No disponible | No disponible | Forman parte del conjunto de 197 escenarios | No disponible | Coleccion OpenZero en Hugging Face |

La comparativa completa entre los tres modelos OpenZero y Zero 8B esta publicada en el grafico radar del proyecto, pero los valores numericos concretos de los modelos alternativos no aparecen en la informacion proporcionada. No se dispone de comparaciones con modelos de proposito general de tamano similar.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede ser grosero, inconsistente o factualmente incorrecto; esta pensado para investigacion de personajes, no para uso como asistente.
- Tasa de contradicciones factuales del 15,2% en la evaluacion reportada, lo que supone un riesgo alto de alucinacion para un modelo de su tamano.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La licencia no esta declarada en los metadatos de Hugging Face; antes de cualquier uso comercial hay que revisar el archivo LICENSE del repositorio y los avisos upstream del modelo base.
- Requiere codigo personalizado (trust_remote_code=True); la model card recomienda revisar los archivos Python de Olmicro antes de habilitarlo y fijar la revision en experimentos propios.
- Dependencia de una version concreta de transformers (5.15.1), lo que puede complicar la integracion en entornos con otras versiones.
- Las metricas de evaluacion son especificas de los escenarios y rubricas del proyecto y no miden inteligencia general ni calidad conversacional fuera de ese marco.
- El recuento de parametros en Hugging Face no esta verificado; no deben inferirse tamanos de peso ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rashik24/Zero-810M
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Rashik24/OpenZero-SFT-6K
- Auditoria de evaluacion (Petri-Bloom): https://huggingface.co/datasets/Rashik24/OpenZero-Petri-Bloom
- Playground: https://huggingface.co/spaces/Rashik24/OpenZero-Playground
- Coleccion OpenZero: https://huggingface.co/collections/Rashik24/openzero-6b3415c572e3157c7514d158
- Repositorio Dramatist: https://github.com/RashikShahjahan/dramatist
- Modelo de comparacion (Moving Castles Zero 8B): https://huggingface.co/movingcastles/zero
- Archivo combinado original: https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3
- Grafico radar de evaluacion: https://rashik24-openzero-playground.static.hf.space/radar.html
