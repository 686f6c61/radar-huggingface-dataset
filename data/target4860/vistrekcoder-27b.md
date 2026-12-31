# target4860/VisTrekCoder-27B

## Resumen

VisTrekCoder-27B es un modelo multimodal de generacion y edicion de codigo para artefactos visuales (graficos SVG, HTML interactivo, etc.), desarrollado por target4860 como ajuste fino supervisado de Qwen/Qwen3.5-27B. Resuelve un problema concreto: dada una instruccion en ingles y, opcionalmente, una imagen de referencia, produce un fichero fuente completo que se puede revisar en turnos sucesivos manteniendo los requisitos anteriores.

El modelo tiene 27.356.728.560 parametros en BF16 (safetensors, 11 shards, 54,71 GB) y se distribuye con licencia Apache 2.0. Su entrenamiento se basa en el dataset propio VisTrek-180K y se evalua con VisTrekBench, ambos publicados por el mismo autor.

Es relevante para quienes necesitan un asistente de programacion visual multi-turno que devuelva codigo completo en cada iteracion (en lugar de diffs parciales), con soporte declarado de vLLM y Transformers. Se ofrece tambien en variantes de 4B y 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-27B, pipeline image-text-to-text) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo oficial usa max_model_len=16384 |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 (datos de entrenamiento y benchmark con terminos separados) |
| Formato de pesos | safetensors (BF16, 11 shards, 54,71 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-27B y se ajusta mediante supervisado (SFT) para la tarea de codificacion visual. El pipeline es image-text-to-text: acepta instrucciones en ingles, imagenes de referencia opcionales (insertadas con los tokens especiales de vision antes del contenido del usuario) y, en ediciones, el historial de peticiones y el codigo fuente previo completo. La salida es siempre un fichero fuente completo, lo que simplifica el ciclo de revision en multi-turno.

El corpus de ajuste es VisTrek-180K (dataset propio de target4860) y la evaluacion se realiza con VisTrekBench. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El prompt de ejemplo indica el uso de etiquetas think en el formato de conversacion, sin detallar si el modo de razonamiento esta activo durante la inferencia.

## Capacidades

- Generacion de codigo para artefactos visuales: SVG, HTML, graficos y visualizaciones interactivas.
- Edicion iterativa multi-turno: recibe peticiones previas y el codigo fuente anterior, y devuelve el fichero completo actualizado.
- Entrada multimodal: acepta imagenes de referencia opcionales para guiar la generacion o edicion.
- Salida autocontenida: un unico fichero fuente completo por respuesta, sin bloques Markdown ni explicaciones.
- Conversacion en ingles con formato de chat (etiquetas im_start/im_end).
- Integracion con vLLM (con soporte de multi_modal_data para imagenes) y Transformers.
- Capacidad de tool calling, agentes y razonamiento multi-paso no documentada en la informacion disponible.

## Casos de uso

- Generacion de graficos SVG a partir de instrucciones: el modelo produce el SVG completo con colores y tooltips definidos en la peticion, listo para renderizar en navegador.
- Edicion iterativa de visualizaciones: tras un primer grafico, se puede pedir "ordenar descendente manteniendo colores y tooltips" y el modelo devuelve el fichero completo actualizado mediante el historial de peticiones y el codigo previo.
- Prototipado rapido de dashboards HTML interactivos: ideal para desarrollar demos de un solo fichero que se revisan en bucle con el modelo.
- Replicado de visualizaciones a partir de capturas: usando la imagen de referencia como entrada multimodal, el modelo genera codigo que reproduce el aspecto deseado.
- Automatizacion de tareas de visualizacion recurrente: al fijar un estilo y requisitos previos, las ediciones sucesivas preservan las restricciones anteriores.
- Evaluacion reproducible en pipelines propios: el modelo se puede integrar con vLLM (tensor_parallel_size ajustable) y validar cada salida ejecutando el programa en un entorno aislado.

## Benchmarks y rendimiento

La model card referencia dos tablas de resultados en VisTrekBench (Table 3, tareas centricas en texto; Table 4, tareas centricas en vision), pero solo como imagenes enlazadas del dataset visTrekBench-Harbor, no como valores en texto. No se han publicado resultados numericos de benchmarks en la informacion textual disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 54,71 GB en disco; con overhead de activaciones y KV cache, se requeriran GPUs de 80 GB o repartir con tensor parallelism.
- GPUs recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU con vLLM (el ejemplo oficial permite ajustar tensor_parallel_size).
- ¿Cabe en consumer GPU? No en BF16 con 24 GB; se requieren cuantizaciones adicionales, no documentadas oficialmente.
- Opciones de despliegue: vLLM (documentado, con soporte multimodal) y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo oficial fija temperature=0 y max_tokens=4096 por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| VisTrekCoder-27B | 27,36B | no disponible (ejemplo: 16384) | Apache 2.0 | Codigo visual multi-turno |
| VisTrekCoder-9B | no disponible | no disponible | no disponible | Mismo enfoque, menor tamano |
| VisTrekCoder-4B | no disponible | no disponible | no disponible | Mismo enfoque, menor tamano |
| Qwen3.5-27B (base) | no disponible | no disponible | no disponible | Modelo generalista multimodal |

No hay datos comparativos numericos con modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Idioma: la model card declara solo ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: al generar codigo completo en cada turno, las ediciones pueden introducir cambios no solicitados; la propia model card recomienda ejecutar el programa en un entorno aislado y comprobar el render tras cada edicion.
- Longitud de contexto: no se documenta el maximo oficial; el ejemplo usa 16384 tokens, lo que puede resultar limitante con historiales largos y codigo extenso.
- Licencia: el checkpoint es Apache 2.0, pero los datos de entrenamiento (VisTrek-180K) y el benchmark tienen terminos separados que conviene revisar antes de uso comercial.
- Cuantizaciones: no se publican versiones cuantizadas oficiales, lo que limita el despliegue en GPUs de consumo.
- Advertencia de seguridad: el modelo emite codigo ejecutable (HTML, JavaScript, SVG); el despliegue en produccion requiere sandboxing y revision.

## Enlaces

- Hugging Face: https://huggingface.co/target4860/VisTrekCoder-27B
- Dataset VisTrek-180K: https://huggingface.co/datasets/target4860/VisTrek-180K
- Benchmark VisTrekBench-Harbor: https://huggingface.co/datasets/target4860/VisTrekBench-Harbor
- Variante 4B: https://huggingface.co/target4860/VisTrekCoder-4B
- Variante 9B: https://huggingface.co/target4860/VisTrekCoder-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia: https://huggingface.co/target4860/VisTrekCoder-27B/blob/main/LICENSE
