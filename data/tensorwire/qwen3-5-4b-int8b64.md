# tensorwire/Qwen3.5-4B-int8b64

## Resumen

Qwen3.5-4B-int8b64 es una cuantizacion a 8 bits del modelo Qwen/Qwen3.5-4B, realizada por el usuario tensorwire y publicada en Hugging Face. El modelo original lo desarrolla Qwen (Alibaba Cloud) y este repositorio solo modifica el formato numerico y la disposicion de los ficheros, no el entrenamiento ni los datos. Se trata de un modelo multimodal image-text-to-text de 4B de parametros con 32 capas de texto, torre de vision y una capa de prediccion multi-token (MTP) que el motor usa para decodificacion especulativa.

La relevancia de esta version radica en que reduce el peso de las matrices lineales y de la cabeza de salida a enteros con signo de 8 bits agrupados en bloques de 64 con una escala FP16 por bloque, lo que permite ejecutar el modelo con menos memoria que la version BF16. Sin embargo, el formato int8b64 es propietario del motor Tensorwire: los tensores cuantizados no se pueden cargar con transformers ni con vLLM, y no es un GGUF compatible con llama.cpp. El repositorio ocupa 8,6 GB e incluye 32 ficheros de capa, el esqueleto (embedding, cabeza y norma final), la torre de vision y la cabeza de borrador.

Al estar cuantizado y no reentrenado, las capacidades funcionales, el contexto y los riesgos son los del modelo base Qwen3.5-4B, aunque las respuestas pueden diferir de las del original por la perdida de precision introducida en la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision, atencion lineal en parte de las capas y capa de prediccion multi-token (MTP) para decodificacion especulativa |
| Parametros totales | 4B (segun el nombre del modelo base); recuento no verificado en este repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card cita pruebas de recuperacion con prompts de hasta ~252.000 tokens |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos en int8 con una escala FP16 por bloque) en matrices lineales y cabeza de salida; FP16 en embedding, normas de atencion/MLP y torre de vision; FP32 en cuatro tensores pequenos de cada capa de atencion lineal |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con diseno de bloques propietario de Tensorwire (no compatible con GGUF ni con el layout estandar de transformers/vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 4B de parametros con 32 capas de texto, una torre de vision para entrada de imagenes y una capa MTP que funciona como borrador para decodificacion especulativa. Parte de las capas parece usar atencion lineal, a juzgar por la mencion a cuatro tensores FP32 por capa de atencion lineal en el formato de cuantizacion. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Esta version no reentrena el modelo: cuantiza a int8b64 las matrices lineales del modelo de texto y la cabeza de salida (y tambien la capa de borrador y su cabeza), tomando la escala de cada bloque del peso maximo del bloque. Ademas, convierte a FP16 los tensores que el original tenia en BF16, lo que provoca perdida de bits en valores muy pequenos. El embedding y la cabeza de salida, que en el original compartian una unica matriz, aqui tienen copias separadas, y los tensores se reorganizan en un fichero por capa. La cabecera del repositorio indica que las puntuaciones de benchmark de la model card original corresponden a los pesos originales, no a esta cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato de chat, con plantilla de chat heredada de Qwen (chat_template.jinja sin cambios).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), mediante la torre de vision incluida en vision.safetensors.
- Razonamiento y respuestas multi-turno; el modelo base Qwen3.5 esta orientado a tareas conversacionales y de razonamiento, aunque no se detallan capacidades especificas en la informacion disponible.
- Decodificacion especulativa acelerada por el propio modelo: la capa MTP y su cabeza permiten generar varios tokens por paso en el motor Tensorwire.
- Capacidades de codigo y matematicas propias del modelo base, no verificadas ni documentadas en este repositorio.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas del repositorio aparecen como no disponibles).

## Casos de uso

- Atencion al cliente con imagenes: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas o fotos y el sistema debe responder por texto; la torre de vision en FP16 se mantiene con precision completa para esa parte del computo.
- Analisis de documentos y formularios escaneados: se le envia la imagen de la pagina junto con una pregunta, y el modelo devuelve el campo solicitado; el formato de imagen-a-texto permite este flujo de un solo paso.
- Asistente de escritorio con motor propio: si la organizacion ya usa el motor Tensorwire, esta version int8b64 reduce la memoria de las matrices lineales respecto a BF16 y permite desplegar el modelo en equipos con GPU de menor capacidad.
- Generacion especulativa en produccion: el uso de la capa MTP como borrador acelera la inferencia en el motor para cargas de chat o resumenes donde la latencia es critica.
- Recuperacion y manejo de contexto muy largo: la model card reporta pruebas de recuperacion de registros en prompts de ~126.000 tokens (aciertos en 3 de 4) y errores en uno de ~252.000 tokens, lo que lo hace candidato para tareas de resumen o QA sobre documentos extensos, con la advertencia de perdida de precision en el limite.
- Entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite integracion en productos comerciales sin restricciones de copyleft, siempre que se cumplan las obligaciones de atribucion.
- Prototipado rapido de aplicaciones multimodales en local: al ser un modelo de 4B, puede ejecutarse en estaciones de trabajo con una sola GPU, siempre que se disponga del motor Tensorwire.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones de la tarjeta original pertenecen a los pesos originales y no a esta version cuantizada. El unico resultado de evaluacion propio es una prueba de recuperacion: encontro el registro correcto en 3 de 4 prompts largos de aproximadamente 126.000 tokens, y fallo en un prompt de unos 252.000 tokens, donde los pesos originales ejecutados en llama.cpp tambien fallaron.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,6 GB en disco, por lo que la memoria de pesos en GPU es del orden de esa cifra; a ello hay que sumar la cache KV y las activaciones, que dependen de la longitud de contexto y no estan cuantificadas en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de pesos, deberia caber en GPUs consumer con 16-24 GB, pero no hay datos confirmados de compatibilidad.
- Cabe en GPU consumer: no disponible de forma confirmada. El consumo de 8,6 GB de pesos sugiere que puede caber en tarjetas de 16 GB o mas, pero no hay verificacion publicada.
- Despliegue: exclusivamente mediante el motor Tensorwire. Los tensores cuantizados no se cargan en transformers ni en vLLM, y no hay GGUF para llama.cpp. La model card remite al repositorio original Qwen/Qwen3.5-4B para esos entornos.
- Latencia y throughput: no disponible. La decodificacion especulativa con la capa MTP reduce pasos de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-int8b64 (este) | 4B | no disponible | int8b64 propietario | Apache-2.0 | Hugging Face; requiere motor Tensorwire |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | BF16 original | Apache-2.0 | Hugging Face; compatible con transformers y vLLM |
| Alternativas de ~4B multimodal open source | no disponible | no disponible | GGUF, AWQ, weights nativos | variable | no disponible |

## Limitaciones y advertencias

- Dependencia de motor: los pesos no funcionan en transformers, vLLM ni llama.cpp; si no se tiene el motor Tensorwire, el repositorio no es utilizable.
- Perdida de calidad: los pesos int8 se aproximan a los originales pero no son iguales, y las respuestas pueden diferir; los tensores convertidos de BF16 a FP16 pierdan bits en valores muy pequenos.
- Concatenacion de contexto: en la prueba de recuperacion con prompts de ~252.000 tokens el modelo fallo al identificar el registro; si el caso de uso exige ese rango de contexto, hay riesgo de error.
- Alucinacion: no hay datos especificos de este repositorio; el riesgo inherente al modelo base aplica y la cuantizacion puede aumentarlo ligeramente.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas: no se especifican en el repositorio; conviene verificar la model card original antes de asumir cobertura.
- Licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la cuantizacion es trabajo de Tensorwire y que Qwen y Alibaba Cloud no lo han revisado, por lo que la responsabilidad de validacion en produccion recae en quien lo despliega.
- Integridad: la model card recomienda verificar las copias con md5sum -c MANIFEST.md5 en la carpeta principal y en mtp-draft-head/.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorwire/Qwen3.5-4B-int8b64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a/LICENSE
