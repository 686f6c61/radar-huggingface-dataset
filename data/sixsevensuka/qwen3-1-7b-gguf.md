# sixsevensuka/Qwen3-1.7B-GGUF

## Resumen

Qwen3-1.7B-GGUF es una redistribucion en formato GGUF del modelo Qwen3-1.7B, publicado por el usuario sixsevensuka en Hugging Face y quantizado en q8_0. El modelo original lo desarrolla Alibaba Cloud (equipo Qwen) dentro de la familia Qwen3, que combina modelos densos y de mezcla de expertos (MoE). Se trata de un modelo causal de lenguaje de 1.720.574.976 parametros totales (1.4B no-embedding), 28 capas y una ventana de contexto de 32.768 tokens.

Su relevancia practica radica en que permite ejecutar un modelo de la generacion Qwen3 en hardware modesto gracias a la quantizacion GGUF, con un unico fichero reutilizable en llama.cpp, Ollama y otros motores compatibles. Ademas, soporta el cambio entre modo "thinking" y modo "no-thinking" dentro del mismo modelo, lo que permite alternar entre razonamiento explicito para matematicas, codigo o logica, y respuestas directas para dialogo general.

La ficha se basa en los metadatos del Hub y en la model card heredada del repositorio oficial Qwen3-1.7B-GGUF, ya que la publicacion de sixsevensuka no anade documentacion propia. El repositorio ocupa 1.8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con GQA: 16 cabezas de atencion para Q y 8 para KV |
| Parametros totales | 1.720.574.976 (1.7B; 1.4B excluyendo embeddings) |
| Parametros activos | No aplica: es un modelo denso, no MoE |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | q8_0 (según la model card heredada; no se listan otros niveles en la informacion disponible) |
| Idiomas soportados | No disponibles en los metadatos del Hub; la model card del ancestro Qwen3 declara soporte de más de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), mas adaptado a llama.cpp y Ollama |
| Capas | 28 |
| Etapa de entrenamiento | Pretraining y post-training |
| Modo de razonamiento | Cambio entre thinking y no-thinking mediante los indicadores `/think` y `/no_think` |

## Arquitectura y entrenamiento

Qwen3-1.7B es un transformer causal denso con 28 capas y atencion con query grouping (GQA) de 16 cabezas para las consultas y 8 para claves y valores. La model card detalla que el modelo cubre pretraining y post-training, y que su ventana de contexto alcanza los 32.768 tokens. A diferencia de las variantes MoE de la serie, esta variante no tiene parametros activos distintos de los totales.

Sobre el entrenamiento no se publican en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO de forma especifica. La model card si atribuye al modelo mejoras en alineacion con preferencias humanas, razonamiento matematico y de codigo, y capacidades de agente con llamada a herramientas. Como innovacion operativa destaca el cambio de modo entre thinking y no-thinking dentro de un mismo modelo, controlable turno a turno; la model card recomienda no usar decodificacion greedy en modo thinking y fijar `presence_penalty` a 1.5 para modelos cuantizados. Tambien aconseja eliminar el contenido de razonamiento del historial en conversaciones multi-turno.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones multi-turno.
- Razonamiento explicito en modo thinking para problemas logicos, matematicos y de programacion.
- Modo no-thinking para dialogo general con menor coste de generacion.
- Generacion de codigo y resolucion de problemas de programacion, con recomendacion de prompts que piden paso a paso y respuesta en `\boxed{}`.
- Capacidades de agente: integracion con herramientas externas y function calling en ambos modos.
- Soporte multilingue declarado por la familia Qwen3 (mas de 100 idiomas y dialectos segun la model card heredada; los metadatos del Hub no especifican idiomas).
- Escritura creativa, role-playing y alineacion con preferencias humanas segun la model card.
- Formato de salida estandarizable mediante instrucciones (por ejemplo, respuestas JSON con campo `answer`).

## Casos de uso

- Asistente de programacion en local: ejecutar el modelo en q8_0 con llama.cpp u Ollama para completar y revisar codigo, aprovechando el modo thinking en tareas de depuracion y el modo no-thinking en autocompletado rapido.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con 32.768 tokens de contexto y respuestas directas en modo no-thinking, manteniendo el historial limpio de contenido de razonamiento.
- Agentes con herramientas: integrar function calling en pipelines de automatizacion (consulta de APIs, calculo de datos, busqueda interna) usando el formato Jinja2 del chat template.
- Tutoria y resolucion de problemas matematicos: activar el modo thinking con prompts que exijan solucion paso a paso y respuesta final en `\boxed{}` para ejercicios academicos.
- Prototipado en portatil o GPU de consumo: validar ideas de producto o generar borradores de codigo en un equipo sin GPU dedicada, gracias a la quantizacion q8_0 y al tamano de 1.8 GB del repositorio.
- Clasificacion y extraccion de informacion estructurada: pedir al modelo respuestas en JSON con campos fijos para extraer datos de textos largos dentro de la ventana de contexto.
- Traduccion y atencion multilingue: usarlo como base para traduccion de documentos o respuestas en varios idiomas, siempre que se validen los resultados por ausencia de listado de idiomas en la ficha del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card heredada remite al blog, GitHub y documentacion de Qwen para evaluaciones detalladas, pero no incluye cifras en el contenido analizado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 1.8 GB, lo que corresponde a una quantizacion q8_0 de 1.7B; el uso real de VRAM es ligeramente superior con el contexto activo y los buffers de llama.cpp.
- Cabe en GPU de consumo: practicamente cualquier GPU con 4 GB o mas de VRAM puede alojar el archivo q8_0; es viable incluso en CPU con llama.cpp.
- GPU recomendadas: no hay datos especificos del autor; dado el tamano del modelo, GPUs de 8 GB en adelante (por ejemplo, RTX 3060 o superiores) son suficientes, y GPUs de datacenter no son necesarias.
- Opciones de despliegue: llama.cpp (`./llama-cli -hf ...:Q8_0 --jinja -ngl 99 -fa -c 40960 -n 32768`) y Ollama (`ollama run hf.co/Qwen/Qwen3-1.7B-GGUF:Q8_0` segun la model card heredada). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: thinking con Temperature=0.6, TopP=0.95, TopK=20, MinP=0, PresencePenalty=1.5; no-thinking con Temperature=0.7, TopP=0.8, TopK=20, MinP=0, PresencePenalty=1.5. Longitud maxima de salida recomendada: 32.768 tokens, y 38.912 para problemas complejos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-GGUF (sixsevensuka, esta ficha) | 1.7B densos | 32.768 | Apache 2.0 | GGUF en Hugging Face | Redistribucion q8_0; 0 descargas y 0 likes; sin benchmarks publicados en la ficha |
| Qwen/Qwen3-1.7B-GGUF (oficial) | 1.7B densos | 32.768 | Apache 2.0 | GGUF en Hugging Face | Repositorio de origen, con documentacion y comandos de llama.cpp y Ollama |
| Qwen/Qwen3-1.7B (pesos originales) | 1.7B densos | 32.768 | Apache 2.0 | safetensors en Hugging Face | Base model del que deriva la quantizacion |
| Otros modelos de 1-2B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a un modelo de 1.7B: es probable en tareas de conocimiento detallado, matematicas de alto nivel y hechos poco comunes.
- La model card advierte de que la decodificacion greedy en modo thinking puede degradar el rendimiento y provocar repeticiones infinitas; deben seguirse los parametros de muestreo recomendados.
- En modelos cuantizados se recomienda `presence_penalty` 1.5 para suprimir repeticiones; valores altos pueden mezclar idiomas y reducir calidad.
- En conversaciones multi-turno debe eliminarse el contenido de razonamiento del historial si no se usa el chat template Jinja2; hacerlo mal degrada la calidad.
- El repositorio de sixsevensuka no documenta niveles de cuantizacion alternativos ni parametros propios; se desconoce si se han verificado los pesos frente al modelo original.
- Los metadatos del Hub no declaran idiomas soportados, por lo que la cobertura multilingue debe validarse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia enlazada del repositorio Qwen oficial ante redispersiones.
- Estado del repositorio: 0 descargas, 0 likes, creado y actualizado el mismo dia; no hay evidencia comunitaria de uso ni de calidad de la quantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/sixsevensuka/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio GGUF oficial citado: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Llama.cpp: https://github.com/ggerganov/llama.cpp
- Chat de Qwen: https://chat.qwen.ai/
