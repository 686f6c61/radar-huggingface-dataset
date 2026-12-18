# the-mitre-corporation/BUSTA-IFCE-Qwen3-0.6B-GGUF

## Resumen

BUSTA-IFCE-Qwen3-0.6B-GGUF es la version cuantizada en formato GGUF de BUSTA-IFCE-Qwen3-0.6B, un modelo de embeddings de codigo "identifier-free" (IFCE) desarrollado por The MITRE Corporation. A diferencia de los modelos de embeddings de codigo convencionales, esta disenado para representar funciones decompiladas cuyo nombre original se ha perdido (binarios strippeados), de modo que la busqueda se base en lo que hace el codigo y no en como se llama. Su caso de uso principal es EBSim (Embedding BSim), una extension de Ghidra que permite buscar funciones dentro de un programa por similitud semantica.

El modelo deriva de Qwen/Qwen3-Embedding-0.6B (licencia Apache-2.0) y conserva su arquitectura de transformer decoder con pooling de ultimo token, salida L2-normalizada, dimension de embedding de 1024 y contexto de 32768 tokens. Los pesos no se reentrenan al convertir a GGUF: los ficheros F16 y Q8_0 se generan a partir del mismo checkpoint y se validan contra el modelo de referencia con umbrales de paridad explicitos (coseno minimo de 0,9999 para F16 y 0,999 para Q8_0). Es relevante ahora porque cubre una necesidad especifica del analisis de binarios y la ingenieria inversa asistida por IA, un nicho con pocas alternativas abiertas y con requisitos de trazabilidad (huellas de verificacion, manifiestos con checksums) que este paquete incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Qwen3-Embedding-0.6B), pooling de ultimo token, salida L2-normalizada |
| Parametros totales | 595.776.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); dimension de embedding 1024 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 0,6B de parametros derivado de Qwen3-Embedding-0.6B, configurado para extraccion de caracteristicas (feature-extraction) con pooling de ultimo token y normalizacion L2 de la salida, produciendo vectores de 1024 dimensiones. La ventana de contexto es de 32768 tokens, y el servidor de llama.cpp rechaza prompts que llenan por completo el contexto en lugar de truncarlos, lo que obliga a controlar la longitud de entrada en produccion.

Los datos de entrenamiento del modelo base (BUSTA-IFCE-Qwen3-0.6B) se describen en su model card y en el articulo asociado (arXiv:2605.05251, "Identifier-Free Code Embedding Models for Scalable Search", Wolos y Doyle, 2026). Los pares de entrenamiento derivan de binarios de codigo abierto de terceros recopilados por Assemblage y no se redistribuyen en este repositorio. La informacion disponible no detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos deben consultarse en la model card del modelo base. La innovacion tecnica principal es el enfoque "identifier-free": el modelo aprende a emparejar funciones decompiladas y strippeadas con codigo fuente o con otras funciones decompiladas sin depender de identificadores, lo que permite busqueda por comportamiento en binarios sin simbolos.

## Capacidades

- Generacion de embeddings de codigo para similitud y recuperacion (pipeline sentence-similarity), con vectores de 1024 dimensiones y salida L2-normalizada.
- Busqueda de funciones por comportamiento en binarios decompilados y strippeados ("identifier-free"), tanto contra codigo fuente como contra otras funciones decompiladas.
- Integracion con Ghidra mediante la extension EBSim (Embedding BSim), que descarga los ficheros, verifica su manifiesto y los sirve con llama-server, o bien se conecta a un servidor propio.
- Soporte de entradas de hasta 32767 tokens (contexto de 32768), incluyendo funciones decompiladas largas.
- Verificacion de paridad frente al modelo de referencia: coseno minimo de 0,9999 en F16 y 0,999 en Q8_0, con al menos 48 de 50 consultas manteniendo el top-1 en Q8_0.
- Comprobacion de huella (fingerprint) por parte de EBSim antes de almacenar o comparar vectores, para evitar mezclar espacios de embeddings.
- No dispone de capacidades de generacion de texto, razonamiento conversacional, tool calling, agentes ni vision: es un modelo exclusivamente de embeddings.

## Casos de uso

- Ingenieria inversa de binarios strippeados: dado un ejecutable sin simbolos, el modelo genera embeddings de cada funcion decompilada y permite recuperar funciones similares a otras ya analizadas o a fragmentos de codigo fuente conocidos, acelerando la identificacion de rutinas criptograficas, parsers o protocolos.
- Busqueda de vulnerabilidades por patron: se indexan funciones de un corpus de binarios y se consulta con funciones vulnerables conocidas para localizar implementaciones potencialmente afectadas en otros binarios, usando la similitud coseno como filtro de candidatos.
- Analisis de malware y atribucion: al comparar funciones decompiladas entre muestras, el modelo ayuda a detectar codigo compartido entre familias de malware aunque los nombres de simbolos hayan sido eliminados.
- Integracion en Ghidra con EBSim: el analista abre BSim > Embedding > Set Up Embedding BSim, deja que el motor integrado descargue el GGUF verificado o apunta a un llama-server propio, y consulta funciones por comportamiento dentro del entorno de desensamblado.
- Deduplicacion y agrupacion de funciones en proyectos grandes: los embeddings permiten clusterizar funciones equivalentes o casi equivalentes en firmware y binarios de gran tamano, reduciendo el trabajo manual de revision.
- Construccion de bases de datos de similitud de codigo en pipelines de seguridad: un servidor llama-server con Q8_0 (639 MB) puede atender consultas de embeddings en un flujo automatizado de analisis de artefactos, con la precaucion de no mezclar vectores de distintas cuantizaciones o stacks de servicio.
- Recuperacion de codigo fuente a partir de binarios: al indexar un repositorio fuente con el mismo modelo y consultar con funciones decompiladas, se pueden proponer implementaciones originales candidatas para reingenieria o auditoria de licencias.

## Benchmarks y rendimiento

La informacion disponible solo incluye los umbrales de paridad de la cuantizacion frente al modelo de referencia, no resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros). La tabla siguiente recoge los datos de paridad que si aparecen en la model card:

| Fichero | Coseno minimo frente a la referencia | Top-1 retrieval mantenido |
|---|---|---|
| F16 | al menos 0,9999 | reportado |
| Q8_0 | al menos 0,999 | al menos 48 de 50 consultas |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero F16 ocupa 1.197.629.888 bytes (aproximadamente 1,2 GB) y el Q8_0 ocupa 639.150.848 bytes (aproximadamente 639 MB); el consumo de VRAM es del orden del tamano del fichero mas la sobrecarga de contexto, por lo que ambos caben con holgura en GPUs consumer.
- GPU recomendadas: la model card indica que Q8_0 se usa por defecto en Metal y CUDA, y F16 en CPU; no se especifican modelos concretos de GPU (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU consumer: si, dado que el fichero Q8_0 es de 639 MB y el F16 de 1,2 GB; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp mediante llama-server con los parametros `--embedding --pooling last -c 32768`, y la extension EBSim de Ghidra, que puede descargar y servir el modelo con llama-server o conectarse a un servidor propio. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La informacion disponible no incluye comparativas con otros modelos de embeddings de codigo. Como referencia directa, el modelo base declarado es Qwen/Qwen3-Embedding-0.6B, del que este GGUF es una cuantizacion sin reentrenamiento; no se dispone de datos comparativos de rendimiento frente a el ni frente a alternativas como modelos de embeddings de codigo de otros proveedores.

| Modelo | Parametros | Contexto | Licencia | Formato | Relacion |
|---|---|---|---|---|---|
| BUSTA-IFCE-Qwen3-0.6B-GGUF | 595.776.512 | 32768 | Apache-2.0 | GGUF (F16, Q8_0) | Este modelo |
| BUSTA-IFCE-Qwen3-0.6B | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | no disponible en la informacion | Modelo base del que se cuantiza |
| Qwen/Qwen3-Embedding-0.6B | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | no disponible en la informacion | Modelo base original citado en la licencia |

## Limitaciones y advertencias

- La cuantizacion altera ligeramente los vectores: no se deben mezclar vectores generados por ficheros distintos (F16 frente a Q8_0) ni por otros stacks de servicio en una misma base de datos; la comprobacion de huella de EBSim lo impide.
- Los resultados de busqueda pueden ser erroneos: cada coincidencia debe tratarse como un candidato y verificarse de forma independiente cuando la correccion sea critica.
- El modelo esta pensado para busqueda y similitud de codigo en ingenieria inversa; no es un modelo generativo y no debe usarse para generacion de texto, razonamiento o tareas conversacionales.
- Idiomas soportados limitados a ingles y codigo; no se declara soporte multilingue natural.
- Contexto de 32768 tokens, con la particularidad de que llama-server rechaza prompts que llenan el contexto completo en lugar de truncarlos, lo que exige controlar la longitud de las entradas.
- Los pares de entrenamiento derivan de binarios de codigo abierto de terceros recopilados por Assemblage y no se redistribuyen; no se detalla la composicion del dataset ni posibles sesgos derivados de esa coleccion.
- Licencia Apache-2.0, coherente con el modelo base Qwen3-Embedding-0.6B; los ficheros GGUF se generaron con llama.cpp (licencia MIT). No se indican restricciones adicionales de uso comercial en la informacion disponible.
- Aviso de publicacion: Approved for Public Release; Distribution Unlimited, Public Release Case Number 26-2769; el codigo acompanante se publico con el caso 26-0894.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/the-mitre-corporation/BUSTA-IFCE-Qwen3-0.6B-GGUF
- Modelo base: https://huggingface.co/the-mitre-corporation/BUSTA-IFCE-Qwen3-0.6B
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Articulo: arXiv:2605.05251, "Identifier-Free Code Embedding Models for Scalable Search" (Wolos y Doyle, 2026): https://arxiv.org/abs/2605.05251
- llama.cpp: https://github.com/ggml-org/llama.cpp
