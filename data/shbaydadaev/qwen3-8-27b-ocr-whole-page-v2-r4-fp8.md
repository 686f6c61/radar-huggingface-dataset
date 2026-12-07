# shbaydadaev/Qwen3.8-27B-ocr-whole-page-v2-r4-fp8

## Resumen

Qwen3.8-27B-ocr-whole-page-v2-r4-fp8 es un modelo multimodal de tipo image-text-to-text especializado en transcripcion OCR de pagina completa, publicado por el usuario shbaydadaev en Hugging Face. Deriva del modelo base shbaydadaev/Qwen3.8-27B-ocr-whole-page-v2-r4-bf16, del que constituye una cuantizacion en FP8, y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo.

El modelo cuenta con 27.356.728.560 parametros totales segun los pesos en safetensors, un tamano de repositorio de 30,4 GB y esta etiquetado con la arquitectura qwen3_5 dentro de la libreria transformers. Su pipeline declarado es image-text-to-text y los idiomas indicados en la model card son chg (chagatai) y fa (persa), lo que lo orienta a la digitalizacion de manuscritos y documentos historicos en escrituras de esa familia.

La relevancia actual del modelo reside en su enfoque de transcripcion de pagina completa en lugar de deteccion y reconocimiento por regiones, un planteamiento que simplifica los pipelines de digitalizacion documental. No obstante, la informacion publica disponible es muy limitada: no se han publicado detalles sobre el dataset de entrenamiento, los resultados de benchmarks ni las condiciones exactas de la cuantizacion FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (tag de Hugging Face); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (este repositorio); existe variante BF16 en el modelo base |
| Idiomas soportados | chg (chagatai), fa (persa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 30,4 GB |
| Acceso | restringido (gated) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo se etiqueta con la arquitectura qwen3_5, lo que sugiere una base derivada de la familia Qwen 3.5 de Alibaba, aunque no se dispone de informacion publica sobre la configuracion exacta de capas, atencion o mecanismos internos. La unica innovacion documentada de forma explicita es el enfoque de transcripcion de pagina completa (whole-page transcription), que evita la segmentacion previa en regiones y procesa la imagen del documento de forma integral.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de cuantizacion FP8 aplicado. El modelo base en BF16 (shbaydadaev/Qwen3.8-27B-ocr-whole-page-v2-r4-bf16) es el unico punto de referencia, y tampoco expone detalles de entrenamiento en la informacion disponible.

## Capacidades

- Transcripcion OCR de pagina completa: procesa imagenes de documentos y devuelve el texto completo, sin necesidad de deteccion previa de regiones.
- Reconocimiento de manuscritos: las etiquetas del repositorio indican entrenamiento orientado a manuscript, es decir, documentos manuscritos y no solo impresos.
- Modalidad conversacional: la etiqueta conversational sugiere soporte de interaccion multi-turno sobre la imagen o el texto transcrito.
- Idiomas: chagatai (chg) y persa (fa) segun la model card; no se declaran otros idiomas.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Tool calling, agentes, vision general, audio y modo thinking: no disponible en la informacion publicada.

## Casos de uso

- Digitalizacion de manuscritos persas: el modelo puede transcribir paginas completas de documentos historicos en escritura persa, lo que resulta adecuado para archivos y bibliotecas que necesitan convertir colecciones en texto indexable sin segmentacion manual.
- Procesamiento de fondos en chagatai: para corpus historicos en chagatai, el modelo ofrece transcripcion directa de pagina, un caso poco cubierto por los OCR genericos.
- Pipelines de archivo masivo: al operar sobre pagina completa, se puede integrar en flujos por lotes que envian imagenes y reciben texto, reduciendo la complejidad frente a sistemas de deteccion mas reconocimiento.
- Investigacion filologica: los investigadores pueden obtener transcripciones preliminares de documentos y revisarlas manualmente, acelerando la catalogacion de fuentes primarias.
- Servicio de consulta conversacional sobre documentos: gracias a la etiqueta conversational, se puede construir una interfaz que permita preguntar sobre el contenido de una pagina transcrita en varios turnos.
- Despliegue en endpoints gestionados: al ser compatible con endpoints, encaja en arquitecturas serverless de Hugging Face para prototipos y demos internas.
- Cuantizacion para inferencia con menos memoria: la version FP8 reduce el peso respecto al BF16, lo que facilita su despliegue en infraestructura con VRAM limitada, siempre que se acepten las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 27-30 GB solo para los pesos, mas memoria para activaciones y cache, por lo que se recomienda un minimo de 40 GB.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB o L40S 48 GB para inferencia comoda; en FP8 se requiere soporte de esa precision para aprovechar la cuantizacion.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) en FP8 sin tecnicas adicionales de offloading; no se dispone de datos sobre variantes GGUF.
- Opciones de despliegue: transformers con accelerate, vLLM o TGI si el soporte de qwen3_5 esta disponible en esas herramientas; llama.cpp y Ollama no estan confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-ocr-whole-page-v2-r4-fp8 | 27,36 B | no disponible | Apache 2.0 | Restringido | OCR de pagina completa, idiomas chg y fa |
| Qwen3.8-27B-ocr-whole-page-v2-r4-bf16 | no disponible | no disponible | no disponible | no disponible | Modelo base en BF16 del que deriva |
| Alternativas OCR genericas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatizacion de pipelines.
- Idiomas limitados: solo se declaran chagatai y persa; el rendimiento en otros idiomas o escrituras no esta documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad OCR, lo que impide comparar con alternativas de forma objetiva.
- Riesgo de alucinacion: como modelo generativo multimodal, puede producir texto plausible que no corresponda a la imagen, especialmente en manuscritos degradados.
- Cuantizacion FP8: puede introducir perdida de precision respecto al modelo BF16 original; no se han publicado evaluaciones comparativas entre ambas versiones.
- Falta de documentacion de entrenamiento: se desconoce la composicion del dataset, los sesgos potenciales y las condiciones de uso previstas por el autor.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que el modelo base y los datos de entrenamiento no impongan restricciones adicionales.
- Madurez: con 54 descargas y 0 likes en el momento de la consulta, se trata de un modelo reciente y con poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shbaydadaev/Qwen3.8-27B-ocr-whole-page-v2-r4-fp8
- Modelo base en BF16: https://huggingface.co/shbaydadaev/Qwen3.8-27B-ocr-whole-page-v2-r4-bf16
- Perfil del autor: https://huggingface.co/shbaydadaev
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web realizada.
