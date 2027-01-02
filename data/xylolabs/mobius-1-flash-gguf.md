# Xylolabs/mobius-1-flash-GGUF

## Resumen

`mobius-1-flash-GGUF` es la version cuantizada en formato GGUF del modelo `vllm-sr/mobius-1-flash`, publicada por Xylolabs para su uso con llama.cpp. El modelo base esta disenado para responder preguntas de opcion multiple, si/no y puntuacion sobre un texto (tareas de *decision* o *zero-shot classification*), no como un generador de texto abierto al uso. Es, por tanto, un modelo especializado en clasificacion y evaluacion de respuestas mas que en generacion libre.

Los pesos completos suman 7.937.729.024 parametros (aproximadamente 7,9 mil millones). La arquitectura no es un transformer estandar: el modelo almacena 32 capas pero, segun la model card, llama.cpp ejecuta 12 de ellas dos veces, replicando el comportamiento de la implementacion original. Requiere una rama especifica de llama.cpp de Xylolabs hasta que se integre la PR 35867 de llama.cpp con el codigo de mobius-1-flash.

Es relevante ahora porque Xylolabs publica metricas detalladas de fidelidad de cuantizacion frente a BF16 (acuerdo de respuestas y divergencia KL) medidas sobre 4.559 preguntas en una NVIDIA H200, lo que permite evaluar con datos concretos el coste de comprimir el modelo a distintos tamanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decision; 32 capas almacenadas, 12 ejecutadas dos veces) |
| Parametros totales | 7.937.729.024 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura del modelo base `vllm-sr/mobius-1-flash`, mas alla de indicar que cada archivo GGUF almacena 32 capas y que llama.cpp ejecuta 12 de esas capas dos veces, tal como hace el modelo original. Esta peculiaridad de ejecucion implica que el calculo no sigue el patron recto de un transformer convencional y exige una implementacion especifica en el runtime.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion emplea tecnicas con imatrix (la etiqueta `imatrix` aparece en los tags del repositorio) y se ha validado frente al modelo BF16 en una NVIDIA H200 sobre 4.559 preguntas pertenecientes a 1.765 peticiones, midiendo acuerdo exacto con BF16, divergencia KL de las probabilidades de respuesta y tasa de acierto en las 1.229 preguntas con respuesta conocida.

## Capacidades

- Respuesta a preguntas de eleccion multiple sobre un texto.
- Respuesta a preguntas de si/no sobre un texto.
- Asignacion de puntuaciones a textos o respuestas (tarea de *score*).
- Clasificacion zero-shot, segun la etiqueta `pipeline_tag` del Hub.
- Uso conversacional, segun la etiqueta `conversational` del repositorio.
- Procesamiento de cada pregunta como un unico batch: las instrucciones de despliegue exigen configurar `-b` y `-ub` al tamano del contexto.
- Generacion de texto libre, razonamiento abierto, codigo, matematicas, vision, tool calling y modo *thinking*: no consta que el modelo soporte estas capacidades; la model card solo describe tareas de decision.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo responde preguntas de eleccion multiple del tipo "a que categoria pertenece este texto", lo que permite enrutar incidencias a equipos sin necesidad de un modelo generativo.
- Verificacion de respuestas en pipelines de control de calidad: dadas una pregunta de referencia y una respuesta candidata, el modelo devuelve si es correcta (preguntas si/no) o la puntua, util para filtrar salidas de otros sistemas.
- Evaluacion automatizada de asistentes conversacionales: las preguntas de *score* permiten construir un juez ligero que puntua respuestas sobre registros de conversaciones, ejecutandose en local con llama.cpp.
- Moderacion y cribado de contenido: formulando preguntas si/no sobre textos entrantes, el modelo actua como clasificador binario de politicas antes de escalar al revisor humano.
- Monitorizacion de respaldos y logs: el ejemplo de la model card consulta "que ha pasado con un backup", lo que ilustra el uso como modelo de decision sobre estado operativo de sistemas.
- Orquestacion de agentes en local: con el servidor `llama-server` levantado en un equipo de desarrollo, un agente puede usar el endpoint `/v1/systemone` para tomar decisiones de eleccion multiple sin depender de una API externa.
- Clasificacion en entornos con GPU de consumo: al disponer de cuantizaciones Q4_K_M de 5,1 GB, el modelo puede desplegarse en estaciones de trabajo modestas para tareas de cribado.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor, medidas sobre 4.559 preguntas de 1.765 peticiones en una NVIDIA H200. "Acuerdo" es el porcentaje de preguntas con la misma respuesta que BF16; KL compara las probabilidades de respuesta con BF16; los aciertos se cuentan sobre 1.229 preguntas con respuesta conocida.

| Cuantizacion | Tamano | Acuerdo con BF16 | KL media | Aciertos |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8,5 GB | 99,50% | 0,00018 | 89,10% |
| Xylolabs Q6_K | 6,5 GB | 99,30% | 0,00051 | 89,26% |
| Xylolabs Q5_K_M | 5,8 GB | 99,36% | 0,00076 | 89,18% |
| Xylolabs Q4_K_M | 5,1 GB | 98,79% | 0,00251 | 88,36% |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,5 GB con Q8_0, 6,5 GB con Q6_K, 5,8 GB con Q5_K_M y 5,1 GB con Q4_K_M, a los que hay que sumar la memoria del contexto (el ejemplo de despliegue emplea `-c 8192`).
- GPU recomendadas: la validacion se ha realizado en NVIDIA H200; no se indican recomendaciones especificas para otras GPU.
- GPU de consumo: las cuantizaciones Q4_K_M (5,1 GB) y Q5_K_M (5,8 GB) caben en GPU de consumo con 8 GB o mas de VRAM; Q8_0 (8,5 GB) requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp con la rama de Xylolabs (incluye `llama-server`); en Mac se omite `-DGGML_CUDA=ON` en la compilacion; el endpoint de inferencia es `/v1/systemone`.
- Restriccion de despliegue: cada pregunta debe caber en un unico batch, por lo que `-b` y `-ub` deben igualarse al contexto; el ejemplo usa `-np 1`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision o clasificacion zero-shot de ~8 mil millones de parametros), y el formato de inferencia propio (`/v1/systemone`) no permite comparaciones directas con clasificadores estandar sin datos adicionales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad en GGUF |
|---|---:|---|---|---|
| mobius-1-flash-GGUF | 7.937.729.024 | no disponible | Apache-2.0 | Si |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es un generador de texto general: la model card lo describe como respuesta a preguntas de eleccion, si/no y puntuacion. Usarlo como chatbot o generador libre no es su proposito.
- Requiere una rama especifica de llama.cpp de Xylolabs; no funcionara con llama.cpp upstream hasta que se integre la PR 35867 y el codigo de mobius-1-flash.
- La ejecucion repite 12 capas dos veces, lo que implica un comportamiento de inferencia no estandar y un coste de calculo superior al que sugiere el numero de capas.
- Cada pregunta debe procesarse en un unico batch, con `-b` y `-ub` iguales al contexto; configuraciones con batching pequeno produciran resultados incorrectos.
- La cuantizacion Q4_K_M reduce el acuerdo con BF16 al 98,79% y multiplica por mas de diez la KL media frente a Q8_0 (0,00251 frente a 0,00018); para tareas sensibles es preferible Q6_K o Q8_0.
- Tasa de acierto de referencia: en torno al 88-89% en las preguntas con respuesta conocida, por lo que el modelo se equivoca aproximadamente en una de cada nueve preguntas.
- Sesgos, riesgos de alucinacion especificos e idiomas soportados: no disponible.
- Licencia Apache-2.0, compatible con uso comercial; deben revisarse los avisos `LICENSE` y `NOTICE` del repositorio y la model card del modelo base.
- Descargas registradas en el Hub: 778; 3 likes. El repositorio ocupa 25,9 GB en total.

## Enlaces

- Modelo GGUF: https://huggingface.co/Xylolabs/mobius-1-flash-GGUF
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mobius-1-flash-gguf/
- Rama de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/fa83b9be74c242e6112a88498b9c46972f1ec2ab
- PR de llama.cpp pendiente: https://github.com/ggml-org/llama.cpp/pull/35867
- Detalles de pruebas: `BENCHMARKS.md` en el repositorio del modelo
- Precisión por tamano (CSV): `accuracy-by-size.csv` en el repositorio del modelo
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
