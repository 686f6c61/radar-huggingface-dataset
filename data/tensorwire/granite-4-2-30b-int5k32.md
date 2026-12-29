# tensorwire/granite-4.2-30b-int5k32

## Resumen

`granite-4.2-30b-int5k32` es una cuantización a 5 bits del modelo `ibm-granite/granite-4.2-30b` de IBM, realizada por el usuario `tensorwire`. El original es un modelo de lenguaje de 30.000 millones de parámetros orientado a generación de texto y conversación; esta versión reduce los pesos de las capas lineales y de la cabeza de salida a un formato propietario denominado int5k32 (5,5 bits por peso) y reorganiza el conjunto en 64 ficheros `safetensors`, uno por capa, más un fichero `skeleton.safetensors` con embeddings y normas.

La relevancia de esta ficha es acotada: el resultado no es un modelo autónomo utilizable con las herramientas habituales. Los ficheros requieren el motor Tensorwire; transformadores y vLLM no pueden cargar esta disposición como modelo, y llama.cpp tampoco, puesto que no es GGUF. El repositorio ocupa 21,22 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: transformer de IBM Granite; 64 capas segun los ficheros del repositorio) |
| Parametros totales | No disponible de forma verificada; el recuento de parametros de la plataforma no se ha verificado y no debe inferirse a partir del tamano de pesos |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso: entero de 5 bits, bloques de 32 con escala y minimo de 6 bits, dos factores FP16 por grupo de 256); 449 tensores int5k32 (19,84 GB) y 130 tensores F16 (0,82 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (disposicion propia de Tensorwire: un fichero por capa, `L00000.safetensors` a `L00063.safetensors`, mas `skeleton.safetensors`); ligero `chain-freeze.json`, `model.safetensors.index.json` y `MANIFEST.md5` |

## Arquitectura y entrenamiento

De la arquitectura del modelo base no se aportan detalles en la informacion disponible. Lo que si se documenta es la cuantizacion: cada fila de una matriz de pesos se divide en grupos de 256 pesos, y cada grupo en 8 bloques de 32; cada peso se almacena como entero de 5 bits, cada bloque lleva una escala y un minimo de 6 bits y cada grupo aporta dos factores FP16. La estructura de bloques coincide con la de Q5_K de llama.cpp, pero el orden de los bytes es propio de Tensorwire. Las capas lineales y la cabeza de salida usan int5k32; los embeddings y las normas se almacenan en FP16.

Respecto al original, Tensorwire realizo tres cambios: cuantizacion de capas lineales y cabeza de salida, conversion de embeddings y normas de BF16 a FP16 (con perdida de bits en valores muy pequenos) y redistribucion de los tensores en un fichero por capa. El modelo fuente es `ibm-granite/granite-4.2-30b` en la revision `9e668ce1c538387ef24d3644e9b0606647762636`. No se describe el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto: la etiqueta de pipeline es `text-generation` y el modelo es de tipo conversacional.
- Conversacion multiturno: se incluye una plantilla de chat (`chat_template.jinja`) y ficheros de tokenizacion completos, copiados sin cambios del autor original.
- Capacidades detalladas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, vision, audio): no disponibles en la informacion proporcionada; deben consultarse en la model card de `ibm-granite/granite-4.2-30b`.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de cuantizacion: comparar las salidas de este repositorio frente a los pesos originales para medir la perdida introducida por la cuantizacion a 5 bits y por el paso de BF16 a FP16 en embeddings y normas.
- Experimentos con el motor Tensorwire: probar la carga y la ejecucion de un modelo de 30.000 millones de parametros con un formato de pesos propio del motor.
- Despliegue en entornos con el motor Tensorwire ya integrado: usar este repositorio como alternativa de menor huella (21,22 GB) al modelo original dentro de esa infraestructura.
- Conversacion en produccion: solo es viable si la pila de inferencia es Tensorwire; el modelo expone plantilla de chat y ficheros de tokenizacion listos para uso.
- Investigacion sobre formatos de bloque tipo Q5_K con orden de bytes alternativo: el repositorio documenta el formato en `chain-freeze.json` y puede servir de referencia para implementaciones.
- Verificacion de integridad de pesos: el `MANIFEST.md5` permite validar copias descargadas con `md5sum -c MANIFEST.md5` antes de desplegar.

Ninguno de estos casos emplea transformadores, vLLM o llama.cpp, porque el repositorio no es cargable en esas herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card senala expresamente que las puntuaciones de la ficha original corresponden a los pesos originales en el software del autor y no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parametros de la plataforma no es fiable y no se debe derivar el requisito de memoria del tamano del repositorio.
- Tamano en disco: 21,22 GB (19,84 GB en tensores int5k32 y 0,82 GB en tensores F16); hay que anadir el espacio de la cache del motor Tensorwire.
- GPU recomendadas: no disponibles; dependen del modelo base y del motor Tensorwire, no del formato de cuantizacion en si.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con llama.cpp (no es GGUF), ni con transformadores o vLLM (no pueden cargar esta disposicion). Para esas herramientas hay que usar el repositorio original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Compatibilidad | Licencia |
|---|---|---|---|---|---|
| tensorwire/granite-4.2-30b-int5k32 | No disponible (base de 30.000 millones segun el nombre) | No disponible | safetensors con disposicion Tensorwire, int5k32 + F16 | Solo motor Tensorwire | Apache-2.0 |
| ibm-granite/granite-4.2-30b | 30.000 millones (segun el nombre del identificador) | No disponible | safetensors del autor original | Transformadores, vLLM y herramientas compatibles | Apache-2.0 |
| Cuantizaciones GGUF del modelo base | No disponible | No disponible | GGUF (Q5_K y similares) | llama.cpp, Ollama y derivados | Apache-2.0 |

El formato int5k32 replica la estructura de bloques de Q5_K, pero con un orden de bytes distinto, de modo que no es intercambiable con los ficheros GGUF habituales.

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales, pero no son iguales: las respuestas pueden diferir de las del modelo original.
- La conversion de embeddings y normas de BF16 a FP16 hace perder bits en valores muy pequenos.
- Los ficheros necesitan el motor Tensorwire; transformadores y vLLM no pueden cargar esta disposicion como modelo y llama.cpp no puede leerla porque no es GGUF.
- No hay datos de benchmarks propios; los resultados publicados por IBM corresponden al modelo original, no a esta cuantizacion.
- Las limitaciones, sesgos, riesgos de alucinacion y restricciones de uso del modelo original se aplican tambien a esta version.
- La licencia Apache-2.0 se mantiene, pero el repositorio original no incluye fichero de licencia; el `LICENSE` de este repositorio es el texto estandar de Apache-2.0 anadido por Tensorwire.
- IBM no ha revisado estos cambios; es trabajo de Tensorwire.
- El modelo no tiene descargas ni valoraciones en el momento de la consulta y no se indican idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/granite-4.2-30b-int5k32
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Revision del modelo base citada: `9e668ce1c538387ef24d3644e9b0606647762636` (repositorio `ibm-granite/granite-4.2-30b`)
- No se han encontrado en la busqueda otros enlaces (papers, blogs, repositorios o demos) para esta cuantizacion.
