# OpenIntelligenceNet/GLM-5.4-Uncensored-GGUF

## Resumen

GLM-5.4-Uncensored-GGUF es la version cuantizada en formato GGUF de OpenUncensored/GLM-5.4-Uncensored, un modelo de lenguaje de gran escala con aproximadamente 743 000 millones de parametros segun los metadatos del Hub de Hugging Face. La distribuye el usuario OpenIntelligenceNet y esta pensada para ejecucion local mediante llama.cpp, lo que permite desplegar un modelo de ese tamano en hardware que no podria alojar los pesos en precision completa.

El repositorio se publica con dos variantes de cuantizacion: IQ1_M (experimental, con expertos enrutados a 1 bit y sin matriz de importancia) y Q2_K (que mantiene en F32 las proyecciones de atencion de K/V, los routers y las puertas de loop). El modelo es solo texto: no incluye proyector de vision ni cabeza MTP. Su etiquetado como "uncensored" indica que se ha retirado total o parcialmente la alineacion de seguridad respecto al modelo original.

Su relevancia reside en la combinacion de escala y despliegue local: permite probar un modelo de cientos de miles de millones de parametros en infraestructura de consumo o de gama media mediante cuantizacion agresiva, a costa de perdida de calidad, y requiere una version de llama.cpp con soporte de `glm-loop` (b13688 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag del repo indica `glm_loop`; el tipo de arquitectura no se detalla) |
| Parametros totales | 743 377 032 194 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M y Q2_K (ambas en formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | glm-5.4 (identificada como "other" en el Hub) |
| Formato de pesos | GGUF (repositorio de 440,5 GB, dividido en carpetas por cuantizacion) |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF, DPO) en la informacion disponible. Los tags del repositorio apuntan a una arquitectura con mecanismo de loop (`glm_loop`) y a un modelo base tipificado como MoE por los metadatos de cuantizacion, que mencionan "routed experts" y "routers"; sin embargo, no se confirman el numero de expertos, los parametros activos por token ni la composicion del dataset.

En cuanto a la cuantizacion: el esquema Q2_K sigue la mezcla habitual de llama.cpp (Q3_K para proyecciones descendentes y salida de atencion, Q6_K para la cabeza de salida), con la excepcion de `attn_k_b`, routers y puertas de loop, que se mantienen en F32. IQ1_M utiliza la misma mezcla pero con los expertos enrutados en 1 bit; el propio autor advierte que llama.cpp rechaza IQ1_M sin una matriz de importancia y que aqui no se utilizo ninguna, por lo que la calidad puede degradarse gravemente. No se reclama ningun benchmark.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Capacidad de razonamiento y codigo: no verificada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades de vision: no, explicitamente excluidas ("Text only, no vision projector, no MTP head").
- Modo de razonamiento con etiquetas think: no disponible.
- Perfil "uncensored": el modelo base ha sido modificado para reducir filtros de contenido, lo que amplia el rango de respuestas pero elimina salvaguardas.

## Casos de uso

- Evaluacion de modelos a gran escala en local: permite ejecutar un modelo de 743 000 millones de parametros con llama.cpp (build b13688 o superior con soporte `glm-loop`) en un unico servidor de GPU, algo inviable con los pesos en BF16, para experimentar con sus capacidades sin depender de APIs externas.
- Investigacion sobre cuantizacion extrema: IQ1_M y Q2_K sirven como banco de pruebas para medir el impacto de reducir expertos enrutados a 1 bit frente a 2 bits en tareas de generacion y perplexidad.
- Generacion de texto creativo sin filtros: el perfil "uncensored" es adecuado para proyectos de escritura, guiones o ficcion adulta donde los modelos alineados suelen rechazar peticiones.
- Prototipado de asistentes conversacionales de dominio cerrado: con el tag `conversational` y despliegue compatible con endpoints, se puede integrar en un endpoint propio para dialogos multi-turno internos.
- Investigacion sobre seguridad y red-teaming: analizar el comportamiento de un modelo sin alineacion frente a modelos con RLHF/DPO para estudiar sesgos, riesgos y taxonomias de respuesta.
- Demo tecnica de despliegue GGUF a gran escala: validar pipelines de servido GGUF (llama-server, Ollama u otros que soporten `glm-loop`) y medir throughput y latencia de un modelo de ~740 B en cuantizacion Q2_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente "No benchmarks are claimed" y tampoco se aportan datos de perplexidad, MMLU, HumanEval u otras metricas.

## Requisitos de hardware

- VRAM estimada: con aproximadamente 743 000 millones de parametros, Q2_K (cerca de 2 bits por peso mas capas en F32/Q3_K/Q6_K) ronda del orden de 200-260 GB de memoria; IQ1_M (1 bit en expertos) aproximadamente 110-150 GB. Son estimaciones a partir del tamano de los pesos, no cifras oficiales.
- GPU recomendadas: configuraciones multi-GPU con 4x-8x H100 80 GB, A100 80 GB o similares para Q2_K; IQ1_M puede caber en 2x-4x H100 80 GB.
- Consumer GPU: no cabe en una unica RTX 4090 (24 GB). Solo es posible mediante offload masivo a RAM/SSD con llama.cpp, a costa de una latencia muy alta.
- Opciones de despliegue: llama.cpp (obligatorio build b13688 o superior por el soporte `glm-loop`), llama-server; debe apuntarse al fichero `-00001-of-` del split correspondiente. Otros motores (vLLM, TGI, Ollama) no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored-GGUF | 743,4 B (total) | no disponible | GGUF (IQ1_M, Q2_K) | glm-5.4 ("other") | Hugging Face (OpenIntelligenceNet) |
| GLM-5.4-Uncensored (base) | 743,4 B (total) | no disponible | pesos originales | glm-5.4 ("other") | Hugging Face (OpenUncensored) |
| Otras variantes GGUF de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~70-100 B cuantizadas (sin datos en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto del modelo base ni de alternativas de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Calidad degradada: IQ1_M es experimental, sin matriz de importancia, y el propio llama.cpp rechaza este tipo de cuantizacion por la perdida de calidad; incluso Q2_K implica una compresion muy agresiva con pesos en F32 solo en proyecciones de atencion K, routers y puertas de loop.
- Sin benchmarks: no hay evidencia cuantitativa del rendimiento del modelo ni del impacto de la cuantizacion.
- Modelo "uncensored": se ha reducido o eliminado la alineacion de seguridad, lo que aumenta el riesgo de respuestas daninas, ilegales o sesgadas; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y agravado por la cuantizacion a 1-2 bits; no se aporta ninguna evaluacion especifica.
- Solo texto: no admite vision ni otras modalidades (sin proyector de vision ni cabeza MTP).
- Idiomas y contexto desconocidos: no se declaran los idiomas soportados ni la longitud de contexto, por lo que no puede garantizarse cobertura multilingue ni peticiones de contexto largo.
- Licencia restrictiva o ambigua: la licencia es "other" con identificador glm-5.4; deben revisarse las condiciones antes de un uso comercial, ya que no se aclaran los terminos de redistribucion ni de modificacion derivada.
- Dependencia de una version concreta de llama.cpp: requiere soporte `glm-loop` (b13688 o superior) y el fichero correcto de split; las herramientas de inferencia estandar pueden no cargarlo.
- Repositorio de 440,5 GB: la descarga y el almacenamiento son un obstaculo practico importante.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin comunidad ni soporte establecido.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/OpenIntelligenceNet/GLM-5.4-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/GLM-5.4-Uncensored
