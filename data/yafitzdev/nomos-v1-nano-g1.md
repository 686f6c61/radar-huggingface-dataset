# yafitzdev/nomos-v1-nano-g1

## Resumen

nomos-v1-nano-g1 es un modelo de embeddings de frase especializado en el enrutamiento semantico de herramientas dentro de agentes LLM. Lo desarrolla el autor independiente yafitzdev y se construye como un fine-tuning de BAAI/bge-small-en-v1.5, una arquitectura BERT de 33,36 millones de parametros con salida de embeddings de 384 dimensiones. No es un generador de respuestas ni un clasificador de vocabulario cerrado: actua como capa de reduccion de candidatos, ordenando por similitud coseno las herramientas legales disponibles para el siguiente paso de un agente.

El modelo resuelve un problema concreto de los runtimes agenticos: cuando el registro de herramientas crece, inyectar todas las descripciones en el contexto del LLM principal es caro y degrada la seleccion. nomos-v1-nano-g1 codifica el estado de decision del agente y cada candidato a partir de metadatos semanticos (capacidades, esquemas, efectos secundarios, prerrequisitos), de modo que el LLM primario solo razona sobre un top-k corto. Al no depender de nombres de herramienta memorizados, el mismo checkpoint puede operar sobre registros de distintos agentes, incluidas herramientas con nombres nunca vistos.

Su relevancia practica esta en el coste: con 33 millones de parametros corre en CPU sin GPU, lo que permite mantener el enrutamiento local y de baja latencia junto al agente. Esta etiquetado como `other` con nombre de licencia `mixed-source-research-preview`, lo que condiciona su uso en produccion. El modelo solo declara soporte de ingles y tiene un volumen de descargas muy bajo (8 descargas, 0 likes en el momento de la consulta), por lo que debe tratarse como un artefacto de investigacion mas que como un componente maduro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publica exportacion ONNX en esta release) |
| Idiomas soportados | en (ingles) |
| Licencia | other, nombre declarado: mixed-source-research-preview |
| Formato de pesos | safetensors (checkpoint nativo de SentenceTransformers) |
| Dimension de embeddings | 384 |
| Funcion de similitud | coseno sobre embeddings normalizados |
| Tamano del repositorio | 0,1 GB |
| Pipeline | sentence-similarity |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-small-en-v1.5, un encoder BERT pequeno con pooling para producir embeddings de frase de 384 dimensiones. Sobre esa base se aplica un fine-tuning de similitud orientado a un dominio muy especifico: pares consulta-candidato donde la consulta serializa el objetivo, la necesidad actual, el estado del agente, el historial y las restricciones de gobierno, y el candidato serializa la descripcion de la herramienta junto con capacidades, modalidades aceptadas y devueltas, rol de evidencia, prerrequisitos, restricciones, efectos secundarios y esquema de argumentos.

El entrenamiento se realizo sobre el dataset yafitzdev/nomos-v1, que contiene los pares de la rama especialista final. La model card insiste en un punto critico de integracion: la serializacion de consulta y candidato debe mantenerse identica entre entrenamiento e inferencia, ya que el modelo aprende a alinear representaciones de ese formato concreto y no un espacio generico de similitud textual. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un encoder de similitud, lo esperable es entrenamiento contrastivo, pero ese detalle no se confirma.

La innovacion tecnica no esta en la arquitectura, sino en el contrato de salida: el modelo no emite una etiqueta de un conjunto cerrado, sino embeddings normalizados que el router combina con similitud coseno contra el conjunto legal de candidatos. Esto permite ranking relativo dentro de un registro arbitrario, identidad estable de candidatos mediante `semantic_fingerprint` y paginacion de candidatos cuando el agente rechaza la primera pagina. Toda la validacion de argumentos, ejecucion, politica de efectos secundarios y verificacion de procedencia queda fuera del modelo.

## Capacidades

- Generacion de embeddings de frase normalizados de 384 dimensiones para similitud semantica.
- Ranking de herramientas por metadatos semanticos (capacidades, esquemas, modalidades, efectos), no por nombre memorizado.
- Enrutamiento entre registros de distintos agentes, incluidas herramientas con nombres previamente no vistos.
- Reduccion de un registro grande de herramientas a una lista top-k para el LLM primario.
- Propuesta de una pagina nueva de candidatos cuando el agente rechaza la primera.
- Soporte de serializacion estructurada de estado de agente: objetivo, necesidad actual, estado, historial y gobierno.
- Ejecucion en CPU sin GPU, con embeddings de candidatos cacheables al cargar el registro.
- No soporta generacion de texto, razonamiento libre, codigo, matematicas, vision, audio ni tool calling directo: es exclusivamente un encoder de similitud.
- No soporta function calling ni ejecucion de herramientas; no valida argumentos ni autoriza efectos secundarios.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Enrutamiento de herramientas en agentes con registros grandes: el runtime cachea los embeddings de las 100 o mas herramientas legales al arrancar y en cada paso solo codifica el estado de decision, obteniendo un top-k con el que el LLM primario elige. Es adecuado porque elimina la necesidad de inyectar todas las descripciones en el contexto.
- Agentes con LLM primario de capacidad agentica limitada: al reducir el espacio de eleccion a unas pocas herramientas bien puntuadas, un modelo pequeno o con poco entrenamiento en uso de herramientas mejora su tasa de seleccion correcta sin cambiar de modelo base.
- Enrutamiento multiagente con registros heterogeneos: distintos agentes exponen registros propios con esquemas y convenciones de nombres diferentes; el modelo puntua candidatos por metadatos y no por nombre, por lo que un unico checkpoint sirve para todos ellos.
- Recuperacion y seleccion en pipelines RAG con herramientas de observacion: cuando el agente necesita decidir entre buscar en documentacion, inspeccionar codigo o consultar un catalogo, el modelo distingue por el rol de evidencia y las modalidades aceptadas y devueltas de cada candidato.
- Despliegue en entornos sin GPU o con requisitos de privacidad: al ejecutarse en CPU con latencias p50 de 187-292 ms para pools de 10 a 30 herramientas, encaja en edge devices, contenedores pequenos o infraestructura on-premise donde el trafico de enrutamiento no puede salir del perimetro.
- Paginacion de candidatos en bucles de agente: si el agente rechaza la primera pagina de herramientas propuestas, el router puede generar una nueva pagina con los siguientes candidatos por puntuacion, usando el mismo checkpoint y el mismo conjunto legal.
- Evaluacion offline de politicas de enrutamiento: al ser determinista y barato, permite medir el impacto de cambios en la serializacion de candidatos o en el filtrado de registros antes de desplegar el agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo incluye mediciones de latencia en CPU con PyTorch sin optimizar:

| Pool de candidatos legales | Warm p50 | Warm p95 | Registro en frio + consulta |
|---:|---:|---:|---:|
| 10 herramientas | 187 ms | 200 ms | 0,71 s |
| 30 herramientas | 292 ms | 295 ms | 1,07 s |
| 100 herramientas | 190 ms | 203 ms | 2,66 s |

El autor advierte que el texto de estado representativo difiere entre tamanos de pool, por lo que las cifras no son estrictamente comparables entre filas.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el checkpoint completo ocupa aproximadamente 0,1 GB en disco y cabe en memoria RAM de cualquier maquina moderna.
- GPU recomendadas: no aplica. Cualquier GPU consumer (por ejemplo RTX 4090) puede ejecutarlo, pero no aporta ventaja frente a CPU para este tamano.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: sentence-transformers en PyTorch; text-embeddings-inference segun los tags del repositorio; endpoints compatibles. No se incluye exportacion ONNX en esta release, lo que limita algunas rutas de despliegue optimizadas.
- Latencia y throughput: warm p50 de 187 ms con 10 candidatos, 292 ms con 30 y 190 ms con 100; p95 de 200-295 ms. El coste en frio incluye codificar el registro completo y llega a 2,66 s con 100 herramientas. El cacheo de embeddings de candidatos reduce el coste en caliente a codificar solo el estado de decision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embeddings | Licencia | Enfoque |
|---|---|---|---|---|---|
| nomos-v1-nano-g1 | 33,36 M | no disponible | 384 | other (mixed-source-research-preview) | Enrutamiento de herramientas por metadatos semanticos |
| BAAI/bge-small-en-v1.5 | no disponible en la informacion | no disponible | 384 | no disponible en la informacion | Embeddings de proposito general, recuperacion |
| BAAI/bge-base-en-v1.5 | no disponible en la informacion | no disponible | 768 | no disponible en la informacion | Embeddings de proposito general, recuperacion |

La comparacion directa con alternativas especializadas en enrutamiento de herramientas no esta disponible en la informacion proporcionada. Frente a su modelo base, nomos-v1-nano-g1 mantiene la arquitectura y dimension de salida pero desplaza el espacio de embeddings hacia la alineacion estado-candidato con metadatos, a costa de un dominio mucho mas estrecho y de una licencia no estandar.

## Limitaciones y advertencias

- Licencia `other` con nombre `mixed-source-research-preview`: no se detallan terminos de uso comercial; debe asumirse restriccion o necesidad de aclaracion legal antes de produccion.
- Modelo de investigacion con adopcion minima (8 descargas, 0 likes en la consulta): sin evidencia de validacion externa ni mantenimiento continuado.
- Solo ingles declarado; el rendimiento con estados de agente en castellano u otros idiomas no esta documentado.
- No genera respuestas ni ejecuta herramientas: usarlo como si fuera un LLM o un router completo produce resultados invalidos.
- Las puntuaciones son relativas al conjunto legal de candidatos de cada decision; no son comparables entre registros ni entre pasos distintos.
- Requiere consistencia estricta en la serializacion de consulta y candidato entre entrenamiento e inferencia; cambios de formato degradan la calidad del ranking sin aviso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de ranking erroneo: un candidato mal puntuado puede quedar fuera del top-k y el agente nunca lo considerara.
- No valida argumentos, no verifica procedencia, no aplica politica de efectos secundarios ni autoriza operaciones: esas responsabilidades deben permanecer en el runtime.
- Sin exportacion ONNX en esta release, lo que puede complicar despliegues con text-embeddings-inference u otras rutas que dependan de ese formato.
- Longitud maxima de contexto no documentada; estados de agente o descripciones de herramientas muy largas pueden truncarse de forma no especificada.
- No se documentan sesgos del dataset de entrenamiento ni composicion del mismo, lo que impide evaluar cobertura de dominios de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yafitzdev/nomos-v1-nano-g1
- Dataset de entrenamiento: https://huggingface.co/datasets/yafitzdev/nomos-v1
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
