# tobiaswuerth/sift-voyage-4-nano

## Resumen

`sift-voyage-4-nano` es un paquete de pesos en formato ONNX del modelo de embeddings `MongoDB/voyage-4-nano`, empaquetado por el usuario `tobiaswuerth` para su uso dentro de SIFT, un motor de busqueda local. El modelo convierte preguntas o pasajes de texto en vectores de 1.024 dimensiones, pensados para tareas de similitud semantica y recuperacion de informacion (retrieval). No se ha reentrenado: el empaquetador lee los pesos publicados por MongoDB y los reescribe como grafos ONNX.

La relevancia de este repositorio es de despliegue, no de investigacion: ofrece dos variantes de grafo, una en CPU con pesos en 32 bits y otra en GPU con pesos en 16 bits (con escalado entre capas y la normalizacion final en 32 bits), junto con un fichero `reference.bin` de comprobacion que permite validar cada carga frente a las salidas de referencia del grafo de 32 bits. El paquete incluye tambien el tokenizer original y un `package.json` que describe entradas, salidas y una ventana de hasta 8.192 tokens.

El repositorio tiene un tamano de 2,1 GB, licencia Apache-2.0 heredada del modelo base y no registra descargas ni valoraciones en el momento de la consulta. No esta afiliado ni respaldado por el publicador original del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings; grafo ONNX exportado de `MongoDB/voyage-4-nano`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens (segun `package.json`) |
| Tipos de cuantizacion | pesos en 32 bits (grafo CPU) y en 16 bits (grafo GPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`graphs.cpu/`, `graphs.gpu/`) + `tokenizer.json`, `package.json`, `reference.bin` |
| Dimension del embedding | 1.024 |
| Pipeline | sentence-similarity |
| Revision del modelo base | `587d8d6dcaec029a9779c2098d6af020e4a07c01` |
| Hash del paquete | `3d0d5b6e846b3c6dae43521b884d607b45f765650c31fcadbb648026080f7a8c` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `MongoDB/voyage-4-nano` en la documentacion proporcionada: no se indica si es un transformer encoder, su numero de capas, dimension oculta ni el regimen de entrenamiento. Lo unico documentado es su funcion: generar representaciones vectoriales de 1.024 dimensiones a partir de texto de hasta 8.192 tokens.

El trabajo realizado en este repositorio es exclusivamente de empaquetado. El packer de SIFT lee los pesos del fichero publicado y los escribe como grafos ONNX ejecutables con ONNX Runtime. Para el grafo de GPU convierte los pesos a 16 bits aplicando escalado para mantener los valores entre capas dentro de rango, y conserva la ultima normalizacion en 32 bits para limitar la perdida de precision. El fichero `reference.bin` almacena entradas de prueba junto con las salidas del grafo de 32 bits, de modo que cada carga se valida contra esas referencias. No hubo entrenamiento adicional ni ajuste fino.

## Capacidades

- Generacion de embeddings de texto de 1.024 dimensiones para similitud semantica.
- Busqueda semantica y recuperacion de pasajes (retrieval) sobre documentos largos, con entradas de hasta 8.192 tokens.
- Ejecucion en CPU mediante ONNX Runtime con el grafo de 32 bits.
- Ejecucion en GPU mediante ONNX Runtime con el grafo de 16 bits.
- Verificacion de integridad en cada carga: el motor comprueba los ficheros contra el checksum de la release y valida las salidas contra `reference.bin`.
- Tokenizacion incluida en el propio repositorio (`tokenizer.json`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.
- Soporte multilingue: no disponible.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio: SIFT carga el paquete por nombre, valida los checksums y ejecuta el grafo ONNX en el equipo del usuario, sin depender de una API externa de embeddings.
- Recuperacion aumentada (RAG) en entornos con requisitos de privacidad: el modelo indexa fragmentos de documentacion interna de hasta 8.192 tokens por pasaje y permite recuperar los mas similares a una consulta sin enviar datos a terceros.
- Indexacion de bases de conocimiento tecnicas: manuales, RFC, documentacion de API y tickets se vectorizan una sola vez y se consultan por similitud coseno en un indice vectorial local.
- Deduplicacion y agrupacion de contenido: comparar embeddings de articulos, incidencias o correos para detectar duplicados o clusters tematicos.
- Clasificacion zero-shot por prototipos: calcular el embedding de cada etiqueta y asignar a cada texto la etiqueta mas cercana, util cuando no hay datos etiquetados.
- Filtrado previo en pipelines de atencion al cliente: recuperar los articulos de ayuda mas relevantes para una consulta antes de pasarla a un modelo generativo, reduciendo el contexto enviado.
- Despliegue en servidores sin GPU: el grafo de 32 bits para CPU permite servir el modelo en infraestructura convencional cuando no hay acelerador disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (MTEB, BEIR ni similares) para este paquete ni para el modelo base, y tampoco se documentan medidas de latencia o throughput.

## Requisitos de hardware

- El repositorio ocupa 2,1 GB, lo que da una cota superior del espacio en disco necesario para ambos grafos y el tokenizer.
- VRAM estimada: no disponible de forma explicita. El grafo GPU almacena los pesos en 16 bits, por lo que la huella de pesos es aproximadamente la mitad que la del grafo CPU; el total exacto depende del numero de parametros, que no se documenta.
- GPU recomendadas: no disponible. Cualquier GPU compatible con ONNX Runtime (CUDA o similar) puede ejecutar el grafo de 16 bits.
- Ejecucion en CPU: soportada de forma nativa mediante `graphs.cpu/`, sin necesidad de GPU.
- Opciones de despliegue: ONNX Runtime a traves del motor SIFT (https://github.com/tobiaswuerth/sift). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de embeddings en formato ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a aspectos de formato y licencia.

| Modelo | Tipo | Dimension del embedding | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| `tobiaswuerth/sift-voyage-4-nano` | Paquete ONNX de `MongoDB/voyage-4-nano` | 1.024 | 8.192 tokens | ONNX (32 y 16 bits) | Apache-2.0 |
| `MongoDB/voyage-4-nano` | Modelo original | 1.024 | no disponible | no disponible | Apache-2.0 |
| Alternativas de embeddings de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un paquete de terceros: no esta afiliado ni respaldado por MongoDB, publicador del modelo original. Para producción conviene valorar el repositorio oficial `MongoDB/voyage-4-nano`.
- Los pesos no se han reentrenado; cualquier limitacion del modelo base (sesgos, calidad en dominios concretos, comportamiento multilingue) se hereda sin cambios.
- El grafo GPU usa pesos en 16 bits, lo que puede introducir diferencias numericas frente al grafo de 32 bits; la model card no cuantifica esa desviacion, solo indica que la normalizacion final se mantiene en 32 bits.
- No hay informacion sobre idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas con los que se entreno el modelo base.
- No se publican benchmarks, latencias ni requisitos de memoria, lo que dificulta estimar costes de despliegue sin medirlos en el entorno objetivo.
- El repositorio no registra descargas ni valoraciones, senal de que no ha sido validado por la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` tal como se distribuyen.
- El modelo solo produce embeddings; no debe usarse para generacion de texto ni para tareas que requieran razonamiento o salida estructurada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tobiaswuerth/sift-voyage-4-nano
- Modelo base: https://huggingface.co/MongoDB/voyage-4-nano
- Motor SIFT: https://github.com/tobiaswuerth/sift
- Revision del modelo base empaquetada: `587d8d6dcaec029a9779c2098d6af020e4a07c01`
