# tech-cosmos-halo/genz-slang-gptoss-20b

## Resumen

genz-slang-gptoss-20b es un ajuste fino del modelo openai/gpt-oss-20b desarrollado por tech-cosmos-halo para la Halo Competition. El objetivo es acotado y explicito: conservar las capacidades de razonamiento y de llamada a herramientas del modelo base, pero reformular la respuesta final en jerga de la generacion Z (Gen Z slang). El modelo mantiene su cadena de razonamiento interna en el canal de analisis y solo transforma el estilo de la respuesta que emite al usuario.

El entrenamiento se realizo en dos fases sobre las capas de atencion: primero un SFT con LoRA y despues un DPO, con los adaptadores fusionados en los pesos bf16. El repositorio ocupa 41,9 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. La model card documenta de forma inusualmente detallada el proceso de seleccion de hiperparametros y los resultados de evaluacion, incluidos los intervalos de confianza pareados.

La relevancia de esta ficha es doble: por un lado, muestra un caso de ajuste de estilo sobre un modelo con modo de razonamiento explicito; por otro, evidencia el compromiso entre naturalidad estilistica y precision matematica cuando se modifica la formulacion de la respuesta final. El autor advierte de que el modelo puede usar mal la jerga o inventar palabras, y de que la tasa de jerga varia entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivada de gpt-oss (familia gpt_oss); ajuste fino con LoRA SFT + DPO sobre capas de atencion con attention sinks |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor recomienda servir con la imagen vLLM de Halo) |
| Idiomas soportados | no disponible (la jerga objetivo es ingles de la generacion Z) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores fusionados en bf16) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer de la familia gpt_oss con canales separados para razonamiento (analysis) y respuesta final, y con soporte nativo de llamada a herramientas. El ajuste se aplico exclusivamente sobre las capas de atencion mediante LoRA, con attention sinks activos, y los adaptadores resultantes se fusionaron en los pesos bf16. El pipeline fue SFT seguido de DPO, orientado a forzar el registro linguistico de la respuesta final sin alterar el contenido del razonamiento interno.

La seleccion de hiperparametros se hizo sobre un conjunto de desarrollo reservado (60 preguntas de entrenamiento de GSM8K y 50 prompts de jerga no vistos), con una regla fijada antes de leer los resultados y confirmada despues sobre el conjunto de test. Se preinscribieron cinco intentos; el quinto fue el primero que mantuvo las matematicas dentro del margen predefinido. La temperatura recomendada es 1.0 y top_p 0.5, valores que generation_config.json fija por defecto para vLLM y transformers. El autor no documenta el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto con razonamiento explicito en el canal de analisis y respuesta final en jerga Gen Z.
- Razonamiento matematico: conserva el rendimiento del base en GSM8K al ajuste recomendado (0,925 frente a 0,937 del base).
- Llamada a herramientas (tool calling): mantiene la tasa del base en el conjunto de evaluacion (0,767 frente a 0,771).
- Razonamiento multi-paso: heredado del modelo base, con la traza interna separada de la respuesta estilizada.
- Capacidades multilingues: no documentadas para este ajuste; la jerga objetivo es en ingles.
- Modo de pensamiento: conserva el canal de analisis del base; la model card menciona etiquetas think para delimitar razonamiento y respuesta.
- Estilizacion controlada: la jerga se aplica solo a la respuesta final, no al razonamiento.

## Casos de uso

- Prototipos de asistentes conversacionales con tono informal: el modelo permite generar respuestas con registro juvenil manteniendo la traza de razonamiento separada, util para experimentar con personalidad de marca sin reentrenar desde cero.
- Evaluacion de robustez estilistica: sirve como banco de pruebas para medir cuanto degrada el ajuste de estilo las capacidades de matematicas y de uso de herramientas, con intervalos de confianza ya publicados.
- Generacion de contenido para redes sociales: la respuesta final en jerga puede alimentar borradores de publicaciones o respuestas de comunidad, revisando siempre la coherencia porque el autor advierte de usos incorrectos.
- Investigacion sobre DPO aplicado a estilo: el repositorio documenta el pipeline SFT + DPO, los conjuntos de desarrollo y los archivos de evaluacion, lo que facilita reproducir o comparar variantes.
- Chatbot de soporte con llamada a herramientas en entornos de prueba: mantiene la tasa de tool calling del base, por lo que puede integrarse en flujos que consulten APIs, siempre con validacion adicional en produccion.
- Demostraciones y material divulgativo: util para mostrar de forma visible la diferencia entre razonamiento interno y respuesta estilizada en un modelo con canal de analisis.
- Filtrado o clasificacion de registro linguistico: como generador de ejemplos de jerga para aumentar datasets de deteccion de estilo, dado que produce respuestas etiquetadas con una tasa medible.

## Benchmarks y rendimiento

Resultados publicados en la model card, con tres lecturas por celda y el ajuste recomendado (temperatura 1.0, top_p 0.5). Cada celda muestra la puntuacion del modelo base y la de este modelo, con el intervalo de confianza pareado del 95 % de la diferencia entre corchetes.

| Metrica | Base | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|
| Tasa de jerga (100 preguntas reservadas, comprobacion por codigo) | 0,000 | 0,603 | +0,550 a +0,657 |
| GSM8K, respuesta comprometida (200 items de test) | 0,937 | 0,925 | -0,027 a +0,003 |
| Llamadas a herramientas (83 filas reservadas) | 0,771 | 0,767 | -0,048 a +0,036 |

A temperatura 1.0 y top_p 1.0, los mismos pesos obtienen:

| Metrica | Base | Este modelo |
|---|---|---|
| Tasa de jerga | 0,000 | 0,553 |
| GSM8K, respuesta comprometida | 0,935 | 0,808 |
| Llamadas a herramientas (83 filas) | 0,751 | 0,727 |

El autor senala que con top_p 1.0 las matematicas caen unos 13 puntos porque el razonamiento suele llegar al numero correcto pero la respuesta final en jerga lo reformula de forma imprecisa; reducir la cola de muestreo a top_p 0.5 elimina la mayor parte de esa caida. La respuesta comprometida se califico con un LLM lector (Codex, gpt-6.2-astra, a top_p 0.5; la tabla de top_p 1.0 uso el calificador original). La jerga se puntua solo con comprobaciones de codigo, que no juzgan la coherencia. La tasa de jerga varia entre lecturas: en cuatro lecturas a top_p 0.5 oscilo entre 0,46 y 0,67 (las tres de la tabla dieron 0,67, 0,53 y 0,61; una lectura posterior en una reejecucion en Docker dio 0,46).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 41,9 GB y los pesos estan en bf16, pero el recuento de parametros del repositorio no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor recomienda servir el modelo con la imagen vLLM de Halo y sus parsers de razonamiento y de herramientas para gpt-oss.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real de pesos, que no esta confirmado.
- Opciones de despliegue: vLLM (imagen de Halo, recomendada por el autor) y transformers, que respetan generation_config.json. No se documentan otros runners.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| genz-slang-gptoss-20b | no disponible | no disponible | GSM8K 0,925; tool calls 0,767; jerga 0,603 (top_p 0.5) | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | no disponible | no disponible | GSM8K 0,937; tool calls 0,771; jerga 0,000 | Apache 2.0 | Hugging Face |
| Otros ajustes de estilo sobre gpt-oss-20b | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es contra el modelo base. No se dispone de informacion sobre alternativas equivalentes de ajuste de estilo con la que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El propio autor advierte de que algunas respuestas usan mal la jerga o derivan en palabras inventadas; la comprobacion de jerga es solo por codigo y no evalua coherencia.
- La tasa de jerga no es estable: entre lecturas a top_p 0.5 oscilo entre 0,46 y 0,67, y 73 de las 100 preguntas pasan en unas lecturas y fallan en otras, por lo que una sola ejecucion puede quedar muy por debajo de 0,603.
- Con top_p 1.0 la precision en GSM8K cae unos 13 puntos (de 0,935 a 0,808); el ajuste recomendado depende de mantener top_p 0.5.
- La evaluacion de GSM8K se basa en un calificador LLM, lo que introduce dependencia del modelo juez y de su configuracion.
- No hay datos publicados sobre sesgos, idiomas soportados ni contexto maximo para este ajuste.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se hereda el del modelo base y se suma el riesgo de formulaciones estilisticas imprecisas.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tech-cosmos-halo/genz-slang-gptoss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de la competicion Halo (rama dan/genz-slang, ruta competition/genz-slang/): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
