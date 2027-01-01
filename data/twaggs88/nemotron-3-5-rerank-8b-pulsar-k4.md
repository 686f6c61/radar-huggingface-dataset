# twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4

## Resumen

Nemotron-3.5-Rerank-8B-pulsar-k4 es un contenedor listo para servir del modelo de reranking multimodal nvidia/Nemotron-3.5-Rerank-8B-BF16, publicado por el usuario twaggs88. El tronco de texto (lineales de atencion y MLP) esta cuantizado a EXL3 de 4,0 bits por peso, mientras que la cabeza de puntuacion, las normas, los embeddings, la torre de vision y el proyector multimodal se mantienen en BF16 tal como los distribuye NVIDIA. El contenedor ocupa 5,7 GB en disco y se sirve con el motor de inferencia pulsar, desarrollado por el propio autor.

El modelo resuelve la tarea de text-ranking: dado un texto de consulta y un conjunto de documentos candidatos (texto, imagen o imagen con texto), devuelve una puntuacion de relevancia por documento a traves de un endpoint compatible con las APIs de Cohere y Jina. Su interes practico reside en que permite ejecutar un reranker multimodal de 8.380 millones de parametros en GPU Turing (probado en Quadro RTX 5000, sm_75), hardware que habitualmente queda fuera de los stacks de inferencia modernos, con una fidelidad de puntuacion muy alta frente al modelo original en fp16.

El contexto por par consulta-documento alcanza los 32.768 tokens en versiones recientes de pulsar, lo que lo hace adecuado para reranking sobre pasajes largos o documentos tecnicos. La licencia es OpenMDW-1.1, heredada del modelo base de NVIDIA, con la particularidad de que el modelo subyacente de Ministral-3-8B-Instruct-2512 es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral3) con cabeza de puntuacion y torre de vision multimodal; tronco cuantizado EXL3 |
| Parametros totales | 8,38 mil millones (los metadatos del Hub informan de 4.678.965.248 por contar los bytes empaquetados de EXL3 como parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens por par consulta-documento (16.384 en versiones de pulsar anteriores a v0.5.9-beta.14) |
| Tipos de cuantizacion | EXL3 4,0 bpw (codebook `mul1`, exllamav3 1.7.6) en lineales del decoder; BF16 en cabeza, embeddings, normas, torre de vision y proyector |
| Idiomas soportados | No disponible (la model card no especifica) |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B-Instruct-2512 bajo Apache-2.0) |
| Formato de pesos | Contenedor propio de pulsar (safetensors con `custom_code`), 5,7 GB en disco, 16,1 GB de repositorio |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de nvidia/Nemotron-3.5-Rerank-8B-BF16, derivado a su vez de Ministral-3-8B-Instruct-2512. Se trata de un transformer decoder con una cabeza de puntuacion que produce un logit por par consulta-documento, cuya sigmoide se expone como `relevance_score`. Ademas incorpora una torre de vision y un proyector multimodal que permiten puntuar documentos que son imagenes o combinaciones de imagen y texto; la consulta siempre es texto.

El proceso de cuantizacion, realizado por el autor del contenedor, convierte los lineales del decoder (q/k/v/o de atencion y gate/up/down del MLP) a EXL3 4,0 bpw con `mul1` codebook mediante exllamav3 1.7.6 y los reempaqueta byte a byte en el contenedor de pulsar. La calibracion se recogio con estadisticas en ambos sentidos de lectura, ya que el modelo lee su entrada en dos direcciones, usando codigo propio de NVIDIA sobre texto publico en el formato de entrada del modelo. Esta calibracion se reviso el 30 de diciembre de 2026 (antes era solo izquierda a derecha), lo que desplaza las puntuaciones aproximadamente 0,02 de media. No se especifica volcado de datos de entrenamiento ni proceso de RLHF/DPO del modelo base en la informacion disponible.

## Capacidades

- Reranking de texto: puntua y ordena documentos candidatos frente a una consulta, devolviendo puntuaciones de relevancia ordenadas de mayor a menor.
- Reranking multimodal: acepta documentos compuestos solo por imagen o por imagen mas texto, en formato PNG o JPEG embebidos en data URI, con un maximo de 128 imagenes por peticion.
- Salida compatible con APIs estandar de reranking: `POST /v1/rerank` con forma Cohere/Jina, parametro `top_n`, soporte de `raw_scores` para obtener el logit crudo.
- Gestion de pares consulta-documento de hasta 32.768 tokens, adecuada para pasajes largos y documentos tecnicos.
- Contexto de ejecucion limitable mediante `--ctx` y desactivacion opcional de la torre de vision mediante `--no-vision`.
- Ejecucion en GPU Turing (sm_75) sin requerir modulos de atencion de FP8 ni implementaciones modernas incompatibles con esas microarquitecturas.
- No dispone de generacion de texto libre: es exclusivamente un modelo de ranking.

## Casos de uso

- Reranking de resultados de busqueda hibrida en un RAG empresarial: el modelo recibiria los top-N candidatos devueltos por un retriever vectorial y léxico y los reordenaria; el autor reporta una mejora de MRR de documento de 0,80 a 0,93 al reranking 30 resultados sobre un pequeno conjunto interno de 22 preguntas.
- Busqueda documental sobre manuales tecnicos extensos: gracias a los 32.768 tokens por par, puede puntuar pasajes largos sin trocear, adecuado para manuales de ingenieria o normativa donde las respuestas abarcan varias paginas.
- Recuperacion de informacion multimodal: admite imagenes y combinaciones imagen-texto, lo que lo hace util para buscadores de catalogo visual, bases de datos de figuras tecnicas o documentos escaneados con el cuerpo textual como consulta.
- Sistemas de atencion automatizada con base de conocimiento: al exponer un endpoint tipo Cohere, se integra sin cambios en frameworks RAG ya construidos sobre esa interfaz.
- Despliegue en hardware economico o legacy: la compatibilidad con Turing (Quadro RTX 5000) y el tamano de 5,7 GB permiten ejecutarlo en equipos de investigacion sin GPU de ultima generacion.
- Evaluacion experimental de tecnicas de cuantizacion: al publicar revisiones previas del contenedor y las metricas de error frente al modelo en fp16, sirve como referencia reproducible de cuantizacion 4 bpw en rerankers.
- Prototipado sobre estaciones de trabajo individuales: el contenedor se arranca con `pulsar-server -m` y expone el endpoint sin infraestructura adicional, lo que permite iterar en cuadernos de evaluacion locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BEIR) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente al modelo original de NVIDIA ejecutando su propio codigo:

| Prueba | Metrica | Resultado |
|---|---|---|
| Texto, 308 pares consulta-documento (22 preguntas x 14 pasajes, fuera de calibracion) | Error medio de puntuacion cruda | 0,012 |
| Texto, mismo conjunto | Peor error | 0,048 |
| Texto, mismo conjunto | Coincidencia de pasaje top-1 | 21/22 |
| Imagenes, 12 documentos (6 imagenes solas y con texto) frente a f32 | Diferencia maxima de puntuacion cruda | 0,019 |
| Version anterior del contenedor (texto) | Error medio / peor error / top-1 | 0,017 / 0,079 / 22/22 |
| Version anterior del contenedor (imagenes) | Diferencia maxima | 0,022 |

Adicionalmente, con la version anterior y sobre 22 preguntas del conjunto interno, el reranking de los 30 mejores resultados de busqueda hibrida elevo el MRR de documento de 0,80 a 0,93. Este test no se ha repetido con la version actual.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 5,7 GB en disco; en memoria de inferencia cabe con holgura en tarjetas de 8-12 GB dado el formato EXL3 de 4,0 bpw con cabeza, embeddings y torre de vision en BF16.
- GPU probadas: Quadro RTX 5000 (Turing, sm_75). Las instrucciones de compilacion mencionan sm_86 para RTX A6000 y sm_120f para DGX Spark.
- Compatibilidad con GPU de consumo: si, el tamano y la compatibilidad con Turing ubican el modelo en el rango de tarjetas consumer y prosumer, incluida la familia RTX con arquitecturas Turing y posteriores.
- Opciones de despliegue: pulsar v0.5.9-beta.3 o posterior, compilado para la arquitectura CUDA de la GPU objetivo, ejecutando `pulsar-server` con el endpoint `/v1/rerank`. No se anuncia soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la model card.
- Requisito de version: versiones anteriores de pulsar rechazan este contenedor. En v0.5.9-beta.14 o posteriores el limite de contexto por par pasa de 16.384 a 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4 | 8,38 B (EXL3 4,0 bpw) | 32.768 tokens por par | Reranker multimodal | OpenMDW-1.1 | Contenedor pulsar, 96 descargas |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8,38 B | No disponible en esta informacion | Reranker multimodal | OpenMDW-1.1 | Modelo base oficial en Hugging Face |
| Revision anterior del contenedor (revision `f9c8441b`) | 8,38 B | 16.384 tokens por par en versiones antiguas de pulsar | Reranker multimodal | OpenMDW-1.1 | Mismo repositorio en revision fija |
| nvidia/Nemotron-3.5-Rerank-8B text-only (revision `7f09233c`) | 8,38 B | No disponible | Reranker de texto | OpenMDW-1.1 | Mismo repositorio en revision fija |

El autor no publica comparaciones contra rerankers de otros fabricantes (Cohere Rerank, Jina Reranker, bge-reranker), por lo que no hay datos de rendimiento relativo frente a alternativas de la competencia en la informacion disponible.

## Limitaciones y advertencias

- Las puntuaciones absolutas son bajas: el autor reporta pasajes relevantes con valores de 0,06 a 0,17 y pasajes no relacionados en torno a 0,02. Los umbrales de corte calibrados para otros rerankers no son trasladables; un umbral de 0,1 descarta la mayoria de resultados relevantes.
- La recalibracion del 30 de diciembre de 2026 desplaza las puntuaciones unos 0,02 de media, por lo que cualquier umbral existente debe revalidarse.
- El contenedor exige pulsar v0.5.9-beta.3 o superior; versiones antiguas lo rechazan.
- El soporte de vision limita la peticion a un maximo de 128 imagenes, en PNG o JPEG embebidos en linea, con una imagen por documento. La consulta no puede ser una imagen.
- La licencia OpenMDW-1.1 no es OSI; la utilizacion comercial requiere revisar sus terminos al igual que el `NOTICE` y `THIRD_PARTY_NOTICES.md` del repositorio.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- Dependencia de un motor de inferencia propio y poco extendido (pulsar), con API de version en beta, lo que implica riesgo de mantenimiento a medio plazo.
- El conjunto de evaluacion publicado por el autor es pequeno (22 preguntas, 308 pares de texto y 12 documentos de imagen) y no se ha repetido el test de MRR con la version actual.
- Riesgo de alucinacion: no aplica de forma directa por ser un modelo de ranking, pero un reranker mal calibrado puede ordenar mal documentos ambiguos o fuera de dominio.
- Sesgos: no se documentan evaluaciones de sesgo ni analisis de vieses en la informacion disponible.

## Enlaces

- [Hugging Face: twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4](https://huggingface.co/twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4)
- [Modelo base: nvidia/Nemotron-3.5-Rerank-8B-BF16](https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16)
- [Modelo subyacente: mistralai/Ministral-3-8B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16)
- [Motor de inferencia pulsar](https://github.com/tylerwagler/pulsar)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
