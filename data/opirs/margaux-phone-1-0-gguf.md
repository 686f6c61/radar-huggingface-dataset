# opirs/Margaux-Phone-1.0-GGUF

## Resumen

Margaux Phone 1.0 es un modelo de generacion de texto publicado por OPIRS (operado por SILPION LIMITED) y derivado de Qwen/Qwen3.5-2B, el modelo base de 2 mil millones de parametros de Alibaba Cloud. No se trata de un entrenamiento desde cero, sino de una modificacion aplicada sobre el modelo base mediante un sistema de investigacion automatizado denominado Mother, que genera nuevas versiones, las evalua contra la version en produccion y solo libera aquellas que superan un umbral de mejora estadisticamente significativo.

El modelo se distribuye exclusivamente en formato GGUF cuantizado a 4 bits (Q4_K_M), orientado a inferencia local y a su integracion en el cliente voluntario de OPIRS, que descarga los pesos a traves de un catalogo firmado y rechaza cualquier copia cuya huella no coincida con la registrada. El repositorio ocupa 2,0 GB y contiene 1.881.825.088 parametros segun los datos de safetensors del modelo base.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de ciclo de publicacion automatizado con evaluacion estadistica documentada (pruebas de significacion sobre conjuntos held-out y tests sellados), y de un caso de uso de cuantizacion Q4_K_M sobre un modelo de 2B para despliegue en dispositivos de recursos limitados, coherente con el nombre "Phone" del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen/Qwen3.5-2B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.881.825.088 (1,88 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits), unico archivo publicado: `Margaux-Phone-1.0-Q4_K_M.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de creacion | cambio de "phone 1.15" aplicado al 100% de intensidad sobre el modelo de partida, sin entrenamiento propio |
| Run de OPIRS | phone 1.23 |
| Tamano del repositorio | 2,0 GB |
| Modalidad | solo texto |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; lo unico verificable es que hereda la de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parametros. Tampoco se especifican la longitud de contexto nativa, la composicion del vocabulario ni los idiomas cubiertos.

El proceso de creacion no consiste en un entrenamiento convencional: segun el autor, se aplico el cambio de la version "phone 1.15" al 100% de intensidad sobre el modelo de partida, sin entrenamiento propio de esta version. El sistema Mother entrena variantes, las compara con la version en uso y solo publica cuando la mejora es significativa. La validacion reportada incluye una suite held-out de 4.227 preguntas de benchmarks publicos nunca vistos en entrenamiento, tests sellados propios (sealed_v2, sealed_v3), una evaluacion de ciencia sobre respuestas escritas y gsm8k_200. Los resultados de ganancias y perdidas se detallan en la seccion de benchmarks. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno (tag `conversational` en el repositorio).
- Razonamiento basico y respuesta a preguntas de conocimiento general, segun la suite held-out de OPIRS.
- Razonamiento cientifico sobre respuestas escritas, evaluado en el conjunto de 1.172 preguntas del autor.
- Aritmetica basica y problemas de tipo GSM8K, evaluados en el subconjunto gsm8k_200.
- Inferencia local en formato GGUF mediante Ollama y otros runners compatibles con GGUF.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional en dispositivo movil o embebido: el modelo, con 1,88 B de parametros y cuantizacion Q4_K_M en un archivo de aproximadamente 2 GB, puede ejecutarse en telefonos de gama alta y en placas tipo Raspberry Pi con suficiente RAM, ofreciendo respuestas sin conexion.
- Prototipado rapido de chatbots: al ser compatible con Ollama (`ollama run hf.co/opirs/Margaux-Phone-1.0-GGUF:Q4_K_M`), permite levantar un endpoint de generacion de texto en minutos para validar flujos de producto.
- Clasificacion y extraccion de informacion en local: tareas de resumen, etiquetado y extraccion de entidades sobre textos cortos donde no se requiere un modelo grande y prima la privacidad de los datos.
- Educacion y tutoria basica: generacion de explicaciones y respuestas a preguntas de ciencia y matematicas elementales, ambito en el que el autor reporta mejoras frente al modelo base.
- Evaluacion de pipelines de cuantizacion: util como banco de pruebas para comparar el comportamiento de Q4_K_M frente al modelo base en tareas de razonamiento y aritmetica.
- Integracion en el cliente voluntario de OPIRS: el modelo esta pensado para descargarse a traves del catalogo firmado de OPIRS, con verificacion de huella, lo que lo hace adecuado para despliegues donde se exige integridad de los pesos.

## Benchmarks y rendimiento

Los unicos datos disponibles son los recuentos de ganancias y perdidas reportados por el autor frente a Qwen/Qwen3.5-2B. No se publican puntuaciones absolutas (porcentajes de acierto) ni comparaciones con otros modelos.

| Evaluacion | Tamano del conjunto | Ganadas | Perdidas |
|---|---|---|---|
| Suite held-out (benchmarks publicos) | 4.227 preguntas | 687 | 191 (p = 0,000) |
| Ciencia, respuestas escritas | 1.172 preguntas | 341 | 4 |
| Ciencia, verosimilitudes (likelihoods) | no disponible | 57 | 90 |
| sealed_v2 | no disponible | 43 | 18 |
| sealed_v3 | no disponible | 5 | 6 |
| gsm8k_200 | 200 preguntas | 111 | 90 |

Nota: el resultado en verosimilitudes de ciencia (57 ganadas frente a 90 perdidas) y en sealed_v3 (5 frente a 6) no muestra mejora clara; el autor no aporta interpretacion adicional. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completos) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2 GB; se recomienda al menos 3-4 GB de memoria libre para el modelo mas la cache de contexto.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, entre otras), y en CPU con 4 GB de RAM o mas.
- GPU recomendadas para mayor throughput: RTX 3060/4060/4090, A10, L4; en A100/H100 el modelo queda limitado por ancho de banda y no aprovecha la GPU.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp, y cualquier runtime compatible con GGUF; no se documenta soporte especifico de vLLM o TGI para este archivo.
- Latencia y throughput: no disponibles. En un modelo de este tamano en Q4_K_M sobre GPU de consumo se espera un throughput alto, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Margaux Phone 1.0 (este) | 1,88 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Derivado de Qwen3.5-2B; solo texto; evaluacion propia de OPIRS |
| Qwen/Qwen3.5-2B | ~2 B | no disponible | safetensors (modelo base) | Apache 2.0 | Modelo de referencia frente al que se mide Margaux |
| OPIRS Child 0.9 Phone | no disponible | no disponible | no disponible | no disponible | Version anterior que Margaux Phone 1.0 reemplaza segun el autor |
| Otros modelos ~2B en GGUF (p. ej. familias Qwen/Llama de 1-3 B) | ~1-3 B | variable | GGUF Q4_K_M | variable | Alternativas genericas de la misma categoria; no se dispone de comparacion de rendimiento con este modelo |

No se dispone de datos de rendimiento comparables con alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5-2B, hereda los sesgos del modelo base y de sus datos de entrenamiento, no auditados en esta ficha.
- Riesgo de alucinacion: elevado en un modelo de 1,88 B, especialmente en conocimiento factual y aritmetica; el propio autor reporta perdidas en verosimilitudes de ciencia y en sealed_v3.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se debe asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el archivo `LICENSE` y el credito a Qwen/Alibaba Cloud y a OPIRS; OPIRS no esta afiliado a Alibaba Cloud.
- Integridad de los pesos: el cliente de OPIRS rechaza copias cuya huella no coincida con la del catalogo firmado; fuera de ese cliente, la verificacion corre a cargo del usuario.
- Trazabilidad de la evaluacion: las cifras de mejora proceden del propio autor y no se acompanan de puntuaciones absolutas ni de artefactos reproducibles en la informacion disponible; conviene tratarlas con cautela.
- Produccion: no se documentan tool calling, agentes ni modo thinking; para tareas que requieran estas capacidades hay que buscar alternativas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-04), lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opirs/Margaux-Phone-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio de OPIRS con resultados de todas las versiones: https://opirs.org
- Comando de ejecucion: `ollama run hf.co/opirs/Margaux-Phone-1.0-GGUF:Q4_K_M`
