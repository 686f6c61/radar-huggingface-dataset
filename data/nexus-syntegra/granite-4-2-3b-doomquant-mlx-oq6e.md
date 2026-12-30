# nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ6e

## Resumen

Granite-4.2-3B-DoomQuant-MLX-oQ6e es una cuantizacion de 6 bits (media de 6,49 bits por parametro) del modelo ibm-granite/granite-4.2-3b, realizada por nexus-syntegra mediante su metodo DoomQuant y empaquetada en formato MLX para su ejecucion en Macs con chip de Apple (M1 o posterior). El modelo base es un transformer de 3.659.737.600 parametros con una ventana de contexto de 131.072 tokens, orientado a generacion de texto y conversacion multilingue (12 idiomas), y esta distribuido bajo licencia Apache 2.0.

La relevancia de esta version concreta radica en el compromiso entre tamano y fidelidad: el repositorio ocupa 2,97 GB frente a los 7,32 GB del original (un 59 % menor) y, segun las mediciones del autor sobre 274.050 tokens de texto no visto durante el proceso de cuantizacion, coincide con el modelo original en la eleccion del siguiente token el 97,7 % de las veces (una tasa de palabras cambiadas del 2,3 %). El autor afirma que, de 14 ficheros MLX publicados que probo, esta version queda mas cerca del original que 11 de ellos.

Se trata de un artefacto de cuantizacion para inferencia local en macOS, no de un modelo nuevo: no aporta arquitectura ni entrenamiento propios, sino pesos comprimidos cargables directamente con mlx-lm (probado con la version 0.32.3.dev0+bd0c171) o LM Studio, y servibles mediante una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-3b; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.659.737.600 (segun la model card del repositorio; el recuento de parametros del Hub figura sin verificar) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 6 bits, media de 6,49 bits por parametro (formato oQ6e de DoomQuant); el mismo modelo se publica en oQ3e, oQ3.5e, oQ4e y oQ5e, ademas de GGUF, vLLM W4A16, W4A16-L y NVFP4 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); biblioteca mlx |

Datos adicionales del repositorio: tamano del repo 3,0 GB, descarga 2,97 GB, 0 descargas y 1 like en el momento de la consulta, creado el 2026-12-30 y actualizado el mismo dia, pipeline text-generation, region us.

## Arquitectura y entrenamiento

El modelo base es granite-4.2-3b de IBM, un transformer de 3.659.737.600 parametros con 131.072 tokens de contexto. La informacion proporcionada no incluye detalles sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO; tampoco se documentan innovaciones tecnicas especificas de la arquitectura del base.

La contribucion de este repositorio es el proceso de cuantizacion DoomQuant, que el autor describe como un enfoque que prioriza la calidad sobre el tamano: cada version se calcula especificamente para su modelo y para el runtime que lo ejecuta, y se valida con texto no visto frente a ficheros MLX publicados. El resultado es un conjunto de pesos MLX estandar, sin requisitos adicionales de instalacion mas alla de mlx-lm, con una media de 6,49 bits por parametro frente a los 16 bits del original. El autor reporta una metrica propia de "drift" de 15,4 (0 seria una copia perfecta) y una tasa de coincidencia del 97,7 % en la prediccion del siguiente token.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento, codigo y matematicas: capacidades esperables del modelo base Granite 4.2 3B, aunque la informacion proporcionada no las detalla ni las cuantifica.
- Multilingue: 12 idiomas declarados (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Ventana de contexto larga de 131.072 tokens, apta para documentos extensos y conversaciones con historial amplio.
- Soporte de tool calling, function calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking con etiquetas think, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: cargar el modelo con `mlx_lm.chat` o LM Studio y mantener conversaciones multi-turno en el equipo del desarrollador sin conexion a servicios externos, gracias a los 131.072 tokens de contexto y a un peso de 2,97 GB.
- Servidor OpenAI-compatible en estacion de trabajo Apple: `mlx_lm.server` expone una API en `http://localhost:8080`, lo que permite sustituir llamadas a la API de OpenAI en prototipos y herramientas internas sin cambiar el codigo cliente.
- Procesamiento de documentos largos en local: resumen, extraccion de datos y preguntas sobre contratos, informes o articulos que quepan en 131.072 tokens, con la ventaja de que los datos no salen del equipo.
- Prototipado multilingue: atencion o generacion en los 12 idiomas soportados (por ejemplo, respuestas en espanol o aleman a partir de entradas en ingles) para validar flujos antes de pasar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: gracias a la familia oQ3e/oQ3.5e/oQ4e/oQ5e/oQ6e con metricas de drift y palabras cambiadas, un equipo puede medir en su propio corpus el punto de equilibrio entre calidad y memoria y elegir la variante adecuada.
- Educacion e investigacion en Mac: ejecucion de experimentos de generacion de texto y prompting en portatiles Apple sin GPU dedicada, con fidelidad del 97,7 % respecto al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, HumanEval, GSM8K ni similares).

El autor publica, en cambio, metricas propias de fidelidad de la cuantizacion, evaluadas sobre 274.050 tokens de texto no visto:

| Metrica | oQ6e (este repo) | Original |
|---|---|---|
| Descarga | 2,97 GB | 7,32 GB |
| Misma siguiente palabra, de 100 | 97,7 | 100 |
| Palabras cambiadas, de 100 | 2,3 | 0 |
| Drift (0 = copia perfecta) | 15,4 | 0 |
| Bits por parametro (media) | 6,49 | 16 |
| Parametros | los mismos | 3.659.737.600 |
| Contexto (tokens) | 131.072 | 131.072 |

El autor declara que, de 14 ficheros MLX publicados probados, esta version queda mas cerca del original que 11 de ellos; no desglosa cuales ni con que metricas.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: no disponible como cifra oficial; el fichero de pesos ocupa 2,97 GB, por lo que hay que sumar el overhead de KV cache y runtime (a 131.072 tokens de contexto el coste de KV cache puede ser elevado y no se cuantifica en la documentacion).
- GPU recomendadas: el autor indica que funciona en un Mac con chip de Apple M1 o posterior. No se mencionan GPU NVIDIA, AMD ni Intel para este repositorio concreto (las variantes GGUF, vLLM W4A16 y NVFP4 cubren esos casos).
- Cabe en hardware de consumo: si, en cualquier Mac con chip de Apple M1 o posterior segun el autor. No se menciona viabilidad en GPU de consumo NVIDIA/AMD para este formato.
- Opciones de despliegue: mlx-lm (chat, servidor OpenAI-compatible) y LM Studio. Probado con mlx-lm 0.32.3.dev0+bd0c171; versiones anteriores pueden no reconocer el modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Tamano | Fidelidad | Licencia |
|---|---|---|---|---|---|---|
| Granite-4.2-3B-DoomQuant-MLX-oQ6e (este) | 3.659.737.600 | 131.072 | MLX (mlx-lm, LM Studio) | 2,97 GB | 97,7 % misma siguiente palabra; drift 15,4 | Apache 2.0 |
| Granite-4.2-3B-DoomQuant-MLX-oQ5e | 3.659.737.600 | 131.072 | MLX | 2,63 GB | 96,6 % misma siguiente palabra; drift 25,5 | Apache 2.0 |
| Granite-4.2-3B-DoomQuant-MLX-oQ4e | 3.659.737.600 | 131.072 | MLX | 2,29 GB | 95,0 % misma siguiente palabra; drift 44,7 | Apache 2.0 |
| ibm-granite/granite-4.2-3b (original) | 3.659.737.600 | 131.072 | formato original del modelo base | 7,32 GB | 100 % (referencia) | Apache 2.0 |

Nota: todos los valores de fidelidad proceden de la model card del autor. No se han proporcionado resultados de benchmarks que permitan comparar el rendimiento en tareas (MMLU, HumanEval, GSM8K) con otras familias de modelos del mismo tamano como Qwen o Llama, por lo que esa comparacion queda como no disponible. El autor menciona que existen 14 ficheros MLX publicados con los que comparo, y que su version supera a 11 en proximidad al original, pero no identifica cuales.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: un 2,3 % de palabras cambiadas respecto al original en la evaluacion del autor. En tareas sensibles a la precision (codigo, matematicas, extraccion exacta de datos) esa deriva puede traducirse en errores no presentes en el modelo completo.
- Todas las metricas de calidad son autoevaluadas por el autor y con una metrica propia (drift) no estandarizada; no hay validacion independiente ni benchmarks publicos de tareas.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros; la informacion disponible no documenta mitigaciones especificas ni alineamiento (RLHF/DPO) del base.
- Restriccion de plataforma: solo ejecuta en Macs con chip de Apple (M1 o posterior) mediante MLX; no es usable en Windows/Linux con GPU sin recurrir a las otras variantes (GGUF, vLLM W4A16, NVFP4).
- Dependencia de version: el autor advierte que versiones antiguas de mlx-lm pueden no cargar el modelo; requiere mlx-lm reciente (probado con 0.32.3.dev0+bd0c171).
- Contexto muy largo con KV cache no cuantificado: a 131.072 tokens, el consumo adicional de memoria del KV cache puede superar con creces los 2,97 GB de pesos en equipos con memoria unificada limitada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base ibm-granite/granite-4.2-3b por si existieran requisitos adicionales (la informacion proporcionada solo indica apache-2.0).
- Idiomas: los 12 idiomas declarados no implican calidad homogenea; no hay evaluaciones por idioma disponibles.
- Recuento de parametros del Hub marcado como no verificado; no se debe inferir el tamano en VRAM a partir de el.

## Enlaces

- Repositorio principal: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ6e
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante oQ3e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3e
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ5e
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante vLLM W4A16: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
- Variante vLLM W4A16-L: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L
- Variante vLLM NVFP4: la model card muestra la URL truncada (https://hu), por lo que no se puede indicar el enlace completo.
