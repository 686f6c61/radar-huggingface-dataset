# Twu31/Qwen3-VL-8B-Instruct-Ascend-LowLatency

## Resumen

Twu31/Qwen3-VL-8B-Instruct-Ascend-LowLatency es una cuantizacion W8A8 dinamica del modelo multimodal Qwen3-VL-8B-Instruct, publicada por el usuario Twu31 y optimizada especificamente para inferencia de baja latencia sobre un acelerador Ascend 910B2 con el backend vLLM-Ascend. El checkpoint mantiene el vision encoder en BF16 y aplica cuantizacion W8A8 dinamica a las proyecciones de atencion y MLP de las 36 capas del modelo de lenguaje, con el objetivo de reducir el tiempo hasta el primer token sin degradar apenas la precision respecto al modelo original en BF16.

El modelo resuelve el problema del coste de memoria y la latencia en despliegues multimodales sobre hardware Huawei Ascend: frente al checkpoint W8A8 oficial de vLLM-Ascend, reduce el tiempo medio hasta el primer token un 24,18% (de 168,7 ms a 127,9 ms) y el pico de memoria HBM de 18,14 GiB a 16,70 GiB, empatando practicamente con el BF16 original (127,7 ms) pero con 6,46 GiB menos de memoria. La ficha resulta relevante para equipos que despliegan modelos de vision-lenguaje en entornos Ascend y necesitan latencias interactivas.

El modelo base es Qwen3-VL-8B-Instruct, de arquitectura multimodal transformer con aproximadamente 8.000 millones de parametros, orientado a tareas de image-text-to-text con soporte conversacional. La licencia es Apache 2.0 y el repositorio ocupa 12,7 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + modelo de lenguaje de 36 capas), base Qwen3-VL-8B-Instruct |
| Parametros totales | 8B (segun el nombre del modelo base; dato no verificado en la informacion disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1.024 tokens en la configuracion de ejemplo (presupuesto de contexto de la receta, incluye imagen, prompt y tokens generados); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W8A8 dinamica en proyecciones de atencion y MLP del modelo de lenguaje; vision encoder en BF16; formato de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados para Ascend, etiqueta `quantization="ascend"` en vLLM-Ascend) |

Datos adicionales de memoria y tamano: 10,61 GB de descarga, 9,87 GiB en tensores de pesos y 16,70 GiB de pico de HBM muestreado en inferencia sobre Ascend 910B2.

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen3-VL-8B-Instruct original, no un modelo reentrenado. La innovacion de la receta consiste en separar el tratamiento de los dos componentes: el vision encoder se mantiene en precision BF16 para no degradar la comprension visual, mientras que el modelo de lenguaje (36 capas) emplea cuantizacion W8A8 dinamica en las proyecciones de atencion y MLP. Esta combinacion busca un equilibrio entre la reduccion de memoria y la preservacion de la calidad respecto a la cuantizacion W8A8 estandar de vLLM-Ascend, que cuantiza tambien el codificador visual.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La receta documenta evaluaciones comparativas sobre el mismo backend vLLM-Ascend, con el mismo procesador, plantilla de prompt y ajustes de decodificacion, procesando una peticion cada vez sobre un unico Ascend 910B2 de 64 GiB.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno en modo instruct.
- Comprension de imagenes combinada con texto (image-text-to-text), incluyendo lecturas de documentos como recibos, menus y horarios.
- Extraccion de informacion estructurada de imagenes: codigos postales, codigos de recogida con ceros iniciales, fechas y valores en tablas.
- Tareas de razonamiento textual evaluadas en la receta: conteo, aritmetica de fechas, ordenacion, extraccion, aritmetica basica y orden de letras.
- Tareas de opcion multiple en texto e imagen, evaluadas sobre 608 preguntas.
- Soporte de respuestas de longitud fija y respuestas de parada natural (capped a 32 tokens en los ejemplos).
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes o modos de razonamiento extendido para esta receta concreta; el modelo base Qwen3-VL-8B-Instruct podria disponer de ellos, pero no esta verificado aqui.
- Idiomas: la evaluacion incluye prompts en chino e ingles, pero la lista de idiomas soportados no esta disponible.

## Casos de uso

- Lectura automatica de recibos y documentos en entornos de bajo coste: el modelo puede extraer codigos de recogida o importes de imagenes de recibos, con 588 tokens visuales por imagen de 896x672 y un tiempo hasta el primer token de unos 180,3 ms en peticiones imagen+texto sobre Ascend 910B2.
- Digitalizacion de menus y horarios: la evaluacion incluye pares sinteticos de menus y horarios en chino con una unica diferencia de valor entre imagenes; el modelo sirve para responder preguntas concretas sobre tablas y horarios en aplicaciones de atencion en hosteleria o transporte.
- Asistente de atencion al cliente multimodal: el checkpoint mantiene capacidades de respuesta conversacional en texto e imagen con una latencia de respuesta natural media de 300,0 ms en peticiones imagen+texto, adecuada para interacciones donde el usuario envia capturas o fotografias.
- Clasificacion de preguntas de opcion multiple en pipelines educativos o de evaluacion: el modelo obtuvo 415/560 aciertos en cuestiones de opcion multiple de texto y 24/48 en imagen, con un 93,09% de coincidencia con el modelo BF16 en el primer token de respuesta.
- Extraccion de campo unico en interfaces de campo: el tiempo hasta el primer token de 95,2 ms en peticiones de texto permite mostrar resultados de forma casi inmediata en aplicaciones de consulta simple, como el capital de un pais.
- Inferencia de baja latencia en hardware Ascend existente: el checkpoint permite desplegar un modelo de 8B multimodal en un unico Ascend 910B2 con 16,70 GiB de HBM pico, reduciendo la memoria necesaria frente al BF16 (23,16 GiB) y frente al W8A8 oficial (18,14 GiB), lo que deja espacio para mayor concurrencia o para el propio runtime.
- Evaluacion comparativa de cuantizaciones en entornos industriales: la receta documenta 608 preguntas y 72 prompts adicionales fuera del conjunto de seleccion, lo que sirve como referencia para equipos que quieran reproducir la comparativa de latencia y precision en su propio despliegue.

## Benchmarks y rendimiento

Los datos publicados en la model card son comparativas de latencia y precision sobre el mismo backend vLLM-Ascend y un unico Ascend 910B2 de 64 GiB, con una peticion cada vez. Se presentan a continuacion.

| Checkpoint | Pico HBM | Primer token (ms) | 16 tokens fijos (ms) | Respuesta natural (ms) | Texto extra (ms) | Aciertos /608 | Top-1 vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen BF16 | 23,16 GiB | 127,7 | 354,9 | 403,9 | 242,5 | 450 | 100,00% |
| vLLM-Ascend W8A8 | 18,14 GiB | 168,7 | 363,6 | 340,6 | 260,0 | 435 | 88,82% |
| Dynamic W8A8 (este checkpoint) | 16,70 GiB | 127,9 | 303,0 | 329,3 | 210,6 | 439 | 93,09% |

| Entrada | Checkpoint | Primer token (ms) | 16 fijos (ms) | Respuesta natural (ms) | Tokens por respuesta natural |
|---|---|---:|---:|---:|---:|
| Texto | vLLM-Ascend W8A8 | 138,9 | 329,3 | 368,8 | 18,2 |
| Texto | Dynamic W8A8 | 95,2 | 269,6 | 347,6 | 21,9 |
| Imagen + texto | vLLM-Ascend W8A8 | 216,5 | 418,5 | 295,5 | 7,1 |
| Imagen + texto | Dynamic W8A8 | 180,3 | 356,4 | 300,0 | 10,0 |

| Checkpoint | Opcion multiple texto | Opcion multiple imagen | Respuestas cortas | Respuestas de texto extra |
|---|---:|---:|---:|---:|
| Qwen BF16 | 425/560 | 25/48 | 10/26 | 29/72 |
| vLLM-Ascend W8A8 | 410/560 | 25/48 | 11/26 | 28/72 |
| Dynamic W8A8 | 415/560 | 24/48 | no disponible | no disponible |

Notas de los resultados reportados por el autor: la reduccion de latencia a 16 tokens fijos frente a vLLM-Ascend W8A8 tiene un intervalo de confianza bootstrap pareado del 95% entre 15,51% y 17,96%. En los 72 prompts adicionales de texto, fuera del conjunto de seleccion, el checkpoint fue mas rapido en 68 de 72 casos, con una latencia media un 19,02% inferior; los aciertos exactos fueron 27/72 frente a 28/72 del W8A8 oficial. La coincidencia del primer token con el BF16 original fue de 566/608 (93,09%) frente a 540/608 (88,82%) en el W8A8 oficial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: un unico ascend 910B2 de 64 GiB de HBM. Todas las mediciones se hicieron sobre ese dispositivo.
- VRAM/HBM de inferencia: 16,70 GiB de pico muestreado en HBM para el checkpoint dynamic W8A8, frente a 18,14 GiB del W8A8 oficial y 23,16 GiB del BF16. Los tensores de pesos ocupan 9,87 GiB y la descarga completa son 10,61 GB (tamano del repo: 12,7 GB).
- Compatibilidad con GPU consumer: no disponible. El checkpoint esta cuantizado para Ascend y usa la etiqueta `quantization="ascend"` de vLLM-Ascend, por lo que no se documenta ejecucion en GPUs NVIDIA consumer.
- Backend de despliegue: vLLM-Ascend con el entorno correspondiente. El ejemplo incluido (`run_example.py`) usa `quantization="ascend"` y los ajustes de `ascend_runtime.json`. No se mencionan otros motores como llama.cpp, Ollama o TGI para este checkpoint.
- Presupuesto de contexto del ejemplo: 1.024 tokens en total (imagen, prompt y generacion); las imagenes de prueba de 896x672 consumen 588 tokens visuales. Las respuestas se limitan a 32 tokens por defecto y emiten un aviso si se alcanza el limite.
- Latencia y throughput: tiempos de un token hasta el primer token de 127,9 ms de media global (95,2 ms en texto, 180,3 ms en imagen+texto); 303,0 ms para respuestas de 16 tokens fijos; 329,3 ms en respuestas naturales con un cap de 32 tokens. No se reportan metricas de throughput concurrente, solo inferencia con una peticion cada vez.
- Descarga: desde Hugging Face con `hf download` o desde ModelScope (`royray31/Qwen3-VL-8B-Instruct-Ascend-LowLatency`), seguido de `sha256sum -c SHA256SUMS` y de la ejecucion del ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Latencia primer token | Pico HBM | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Twu31 Qwen3-VL-8B-Instruct-Ascend-LowLatency (esta ficha) | 8B (modelo base) | 1.024 tokens en la receta de ejemplo | Un Ascend 910B2 | 127,9 ms media (95,2 ms texto / 180,3 ms imagen) | 16,70 GiB | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-VL-8B-Instruct BF16 (Qwen) | 8B (modelo base) | no disponible en la informacion | no disponible | 127,7 ms | 23,16 GiB | Apache 2.0 (segun la ficha de este modelo) | Hugging Face |
| vLLM-Ascend Qwen3-VL-8B-Instruct-W8A8 | 8B (modelo base) | no disponible en la informacion | Un Ascend 910B2 | 168,7 ms media (138,9 ms texto / 216,5 ms imagen) | 18,14 GiB | no disponible | ModelScope |

Las tres variantes comparten el mismo modelo base y fueron evaluadas en el mismo backend y dispositivo, por lo que la comparativa es directa en latencia, memoria y coincidencia con BF16 (93,09% del checkpoint dynamic W8A8 frente a 88,82% del vLLM-Ascend W8A8). No hay datos disponibles de modelos de la competencia en la misma categoria.

## Limitaciones y advertencias

- El checkpoint esta especificamente cuantizado para Ascend (`quantization="ascend"`, 8 bits, W8A8 dinamica) y su despliegue documentado es vLLM-Ascend sobre 910B2; no hay evidencia de que funcione en GPUs convencionales sin reconversion.
- La cuantizacion W8A8 introduce perdida de precision: el 93,09% de coincidencia del primer token con BF16 en 608 preguntas no es perfecto; en respuestas cortas y en prompts de texto adicional se observan errores de exactitud (27/72 aciertos exactos en la muestra de 72 prompts, frente a 28/72 del W8A8 oficial).
- La receta de ejemplo limita el contexto a 1.024 tokens y la generacion a 32 tokens; las respuestas largas requieren aumentar `sampling.max_tokens` y ajustar el contexto, con el consiguiente aumento de memoria y latencia.
- Las imagenes de prueba de 896x672 consumen 588 tokens visuales cada una; imagenes de mayor resolucion reduciran drasticamente la ventana disponible en el presupuesto de contexto.
- Todos los benchmarks publicados miden inferencia de una unica peticion a la vez; no se han publicado datos de concurrencia, throughput agregado ni comportamiento bajo carga elevada.
- No se dispone de informacion sobre sesgos, datos de entrenamiento, composicion del dataset ni evaluaciones de seguridad del modelo base en esta ficha; estos riesgos deben consultarse en la model card oficial de Qwen3-VL-8B-Instruct.
- La lista de idiomas soportados no esta disponible; las evaluaciones solo cubren chino e ingles.
- Riesgo de alucinacion: no existe evaluacion especifica en la informacion proporcionada; el uso en extraccion de campos (codigos, fechas, importes) deberia validarse con comprobaciones posteriores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una receta reciente publicada por un autor individual, no por el equipo de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen3-VL-8B-Instruct-Ascend-LowLatency
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint W8A8 de referencia en ModelScope: https://modelscope.cn/models/vllm-ascend/Qwen3-VL-8B-Instruct-W8A8
- Checkpoint en ModelScope de esta receta: royray31/Qwen3-VL-8B-Instruct-Ascend-LowLatency
- Script de ejemplo incluido en el repositorio: run_example.py
- Ajustes de runtime incluidos en el repositorio: ascend_runtime.json
