# TizzyT566/Muse-Glimmer-1.5-30B-NVFP4-GGUF-Compatible

## Resumen

Muse Glimmer 1.5 30B NVFP4 es un modelo multimodal de generacion de texto e imagen-a-texto desarrollado por Meta Superintelligence Labs, distribuido originalmente en formato NVFP4 (cuantizacion de 4 bits de punto flotante con escalas por bloque). Esta ficha cubre la conversion comunitaria a GGUF realizada por el usuario TizzyT566 para su uso con llama.cpp, que preserva los pesos NVFP4 nativos en las 52 capas del modelo de lenguaje y en la cabeza de salida.

La relevancia de esta conversion radica en que permite ejecutar un modelo multimodal de aproximadamente 27.850 millones de parametros en hardware de consumo mediante llama.cpp, sin necesidad de un runtime personalizado. El repositorio ocupa 21,5 GB en disco y separa el modelo de lenguaje (17,62 GB) del codificador de vision (3,85 GB), de modo que el usuario puede descargar solo el primero si no necesita capacidades visuales.

El modelo base esta bajo licencia Apache 2.0 y su arquitectura subyacente es un transformer multimodal con soporte de razonamiento configurable mediante niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision), 52 capas en el modelo de lenguaje |
| Parametros totales | 27.854.794.813 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma oficial; los ejemplos de la model card usan 4.096 tokens |
| Tipos de cuantizacion | NVFP4 (pesos del modelo de lenguaje), FP16 (embeddings, vision MLP y atencion), FP32 (normalizacion, sesgos y embeddings posicionales de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta Superintelligence Labs que combina un modelo de lenguaje de 52 capas con un codificador de vision y un proyector. Los pesos originales se distribuyen en NVFP4 para las matrices del modelo de lenguaje y en una mezcla de MXFP8, NVFP4 y BF16 para el componente de vision. La model card de la conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos deben consultarse en la model card del modelo base.

La conversion a GGUF presenta varias decisiones tecnicas relevantes. Las 417 matrices del modelo de lenguaje se mantienen en NVFP4, con reempaquetado de pesos y reordenacion conjunta de filas de query y key junto con sus escalas de bloque, sin recuantizar. La tabla de embeddings de tokens y los pesos cuantizados de vision se expandieron a FP16 por incompatibilidad de las rutas de ejecucion de llama.cpp b13523: la ruta `GET_ROWS` de Muse no aplica la escala FP32 separada de la tabla completa, y el codificador de vision usa rutas de multiplicacion matricial que no aceptan la escala NVFP4 separada ni la escala E8M0 por bloque de 32 pesos E4M3. Esta expansion a FP16 anade aproximadamente 1,93 GB en embeddings y 2,12 GB en el archivo de vision, y no recupera la precision perdida en la cuantizacion original. La conversion se realizo con llama.cpp en el commit 055a5ff y un adaptador especifico para Muse.

## Capacidades

- Generacion de texto conversacional con plantilla de chat integrada.
- Procesamiento de imagen-a-texto: descripcion de imagenes, lectura de texto en imagenes (OCR) y respuesta a prompts visuales.
- Razonamiento configurable mediante niveles de esfuerzo (`low`, `medium`, `high`, `xhigh`) en la plantilla de chat.
- Razonamiento aritmetico basico (verificado con una multiplicacion en la model card).
- Soporte de conversacion multi-turno en modo interactivo con llama.cpp.
- Capacidades de codigo: la model card indica que el archivo principal es adecuado para texto y programacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- OCR y extraccion de texto en imagenes: el modelo puede leer texto en imagenes, como demuestra la verificacion con la imagen de prueba de OCR de llama.cpp, lo que lo hace util para digitalizar documentos, titulares o capturas de pantalla en local.
- Descripcion automatica de imagenes: con el archivo `mmproj` cargado, el modelo genera descripciones de contenido visual para catalogacion de imagenes, accesibilidad o moderacion de contenido.
- Asistente de programacion local: el archivo principal de 17,62 GB permite generar y revisar codigo en una GPU de consumo sin depender de servicios en la nube.
- Razonamiento aritmetico y resolucion de problemas: los niveles de esfuerzo de razonamiento permiten ajustar la profundidad de la respuesta segun la tarea, desde calculos rapidos con `low` hasta problemas complejos con `xhigh`.
- Conversacion multi-turno en local: la plantilla de chat integrada y el modo interactivo de llama.cpp permiten desplegar un asistente conversacional privado en una estacion de trabajo.
- Prototipado de pipelines multimodales: la separacion entre modelo de lenguaje y codificador de vision permite usar solo el primero para tareas de texto y anadir vision cuando sea necesario, facilitando pruebas incrementales.
- Evaluacion de cuantizacion NVFP4 en llama.cpp: el repositorio sirve como referencia para desarrolladores que quieran validar el soporte de NVFP4 en sus propios despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion documentada es cualitativa: en una NVIDIA RTX 5090 con la build CUDA de Windows de llama.cpp b13523, el modelo devolvio `391` para la multiplicacion 17 x 23 y leyo correctamente el titular de dos lineas de la imagen de prueba de OCR de llama.cpp, con una ventana de 4.096 tokens. La inferencia de video y de contexto largo no se ha probado.

## Requisitos de hardware

- VRAM estimada: los archivos suman 21,47 GB en disco; la memoria en ejecucion depende de la longitud de contexto, la configuracion de cache y el offload a GPU. Para texto solo, el archivo principal ocupa 17,62 GB.
- GPU recomendadas: la model card documenta pruebas en una NVIDIA RTX 5090. No se especifican otras GPU.
- GPU de consumo: el modelo cabe en GPU de gama alta con 24 GB o mas de VRAM (por ejemplo, RTX 4090 o RTX 5090) para texto; con vision hay que sumar el archivo `mmproj` de 3,85 GB.
- Opciones de despliegue: llama.cpp (build b13523 probada), con `llama-cli`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints, aunque no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La expansion a FP16 de embeddings y pesos de vision no recupera la precision perdida durante la cuantizacion NVFP4 original.
- La inferencia de video y de contexto largo no ha sido probada por el autor de la conversion.
- Los idiomas soportados no estan documentados.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible; deben consultarse en la model card del modelo base y en la politica de uso de Muse Glimmer.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la politica de uso de Muse Glimmer y a la model card original para la guia de uso previsto, limitaciones y seguridad.
- La conversion depende de una build concreta de llama.cpp (b13523); versiones anteriores pueden no soportar las rutas NVFP4 utilizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extendida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TizzyT566/Muse-Glimmer-1.5-30B-NVFP4-GGUF-Compatible
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Snapshot del modelo base (revision 10be8b0): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/tree/10be8b0abc62ea899ac715f7d9ad29517b203604
- Especificacion de cuantizacion del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/blob/10be8b0abc62ea899ac715f7d9ad29517b203604/qat_quantization_spec.json
- Release de llama.cpp b13523: https://github.com/ggml-org/llama.cpp/releases/tag/b13523
- Commit de llama.cpp 055a5ff: https://github.com/ggml-org/llama.cpp/tree/055a5ff6dc75d2d1bd8b98ea808ee3dac367a904
- Imagen de prueba de OCR de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/055a5ff6dc75d2d1bd8b98ea808ee3dac367a904/tools/mtmd/tests/test-1-positive.png
