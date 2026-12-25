# terens-tare/granite-docling-v2-500m-f8_e4m3

## Resumen

`terens-tare/granite-docling-v2-500m-f8_e4m3` es un repositorio de Hugging Face publicado por el usuario terens-tare que distribuye pesos en formato GGUF asociados a Docling de IBM Granite, presumiblemente una variante del modelo de conversión de documentos a texto estructurado (Docling) con 577.049.900 parámetros de pesos según los metadatos del Hub. El identificador sugiere una variante de 500 millones de parámetros cuantizada o almacenada en formato de coma flotante de 8 bits con un elemento de bloque de 4 (`f8_e4m3`, formato FP8 E4M3).

La model card publicada es mínima: únicamente declara la licencia Apache 2.0 y no incluye descripción del modelo, arquitectura, datos de entrenamiento ni evaluación. Esto limita gravísimamente cualquier afirmación técnica verificable, por lo que la mayoría de las filas de la tabla de especificaciones se marcan como "no disponible".

Es relevante para desarrolladores que quieran ejecutar modelos de análisis de documentos en entornos con poca memoria, pero dado que el repositorio tiene 0 descargas, 0 likes y fue creado y actualizado el 2026-12-25, debe tratarse como un artefacto no validado por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 577.049.900 (según metadatos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | etiqueta `f8_e4m3` en el nombre; formato GGUF según los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card ni en los metadatos disponibles. El nombre del repositorio (`granite-docling-v2-500m-f8_e4m3`) sugiere que se trata de un modelo Docling de Granite (IBM), orientado a la extracción de estructura en documentos (convertir PDFs e imágenes de documentos a Markdown u otras representaciones estructuradas), con aproximadamente 500 millones de parámetros y una representación numérica de 8 bits en coma flotante E4M3. Sin embargo, estos extremos son inferencias basadas en el identificador y no están confirmados por la model card, que no contiene más que la línea de licencia.

Tampoco hay datos sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. El autor no ha incluido detalles adicionales en el repository.

## Capacidades

Dado que la model card no describe capacidades, solo puede deducirse lo siguiente del identificador y de los tags:

- Formato GGUF: pensado para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.).
- Codificación de pesos en 8 bits (`f8_e4m3` en el nombre), orientada a reducir el tamaño del modelo.
- Presunción de capacidades de parsing de documentos heredadas de Docling, sin confirmar.
- No se documentan: tool calling, agentes, capacidades multilingües específicas, visión, audio ni modo de razonamiento (etiquetas think).
- No hay información sobre context window efectivo.

Cualquier capacidad concreta debe considerarse no disponible hasta que el autor publique documentación o resultados.

## Casos de uso

Dado que no se documentan capacidades, los siguientes casos son orientativos y presuponen que el modelo se comporta como un Docling/Granite de análisis de documentos. Deben validarse antes de producción:

- Extracción de contenido estructurado de PDFs: convertir documentos técnicos en Markdown o JSON preservando encabezados, listas y tablas. Adecuado únicamente si se confirma que reproduce el comportamiento de Docling.
- Indexación para RAG: convertir documentos en chunks estructurados antes de pasarlos a un motor de búsqueda vectorial, aprovechando el bajo tamaño del modelo.
- Procesamiento en equipos de desarrollo (portátiles o CPU con llama.cpp) donde no hay acceso a GPU grande, dado que el tamaño del repo es de 0,6 GB.
- Pipelines de OCR complementario o normalización de salida de OCR en un flujo posterior de parsing estructural, si el modelo confirma comportamiento similar al de Granite Docling.
- Prototipado de extracción de tablas y listas en informes financieros o técnicos, para evaluación cualitativa antes de invertir en un modelo mayor.
- Ejecución offline o en redes aisladas: al ser un archivo GGUF de 0,6 GB y licencia Apache 2.0, encaja en entornos sin salida a internet y permite integración en herramientas internas.

En todos ellos la recomendación es validar primero con un conjunto pequeño de documentos etiquetados; la ausencia de documentación y de descargas no permite asumir calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,6 GB, coherente con 577 millones de parámetros en 8 bits (≈ 577 MB de pesos más overhead).
- VRAM estimada para inferencia: aproximadamente 0,6-1,0 GB en cuantización de 8 bits, con overhead de contexto y KV cache según la longitud de contexto real (no disponible). En cuantizaciones GGUF de 4 bits podría reducirse a ~0,4-0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 6 GB o superior) debería poder cargar el modelo; también cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: sí, con margen holgado, incluso en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio por ser GGUF (los formatos FP8 E4M3 en GGUF pueden requerir una versión reciente de llama.cpp con soporte FP8; conviene verificar compatibilidad antes de desplegar). vLLM y TGI no son opciones directas para GGUF sin conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre el modelo más allá de lo indicado; por tanto, no es posible una comparativa numérica fiable. Se listan solo referencias nominales y se recomienda comprobar disponibilidad y documentación directamente:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| terens-tare/granite-docling-v2-500m-f8_e4m3 | 577.049.900 (metadatos Hub) | no disponible | Apache 2.0 | Repositorio GGUF con 0 descargas y model card mínima |
| ibm-granite/granite-docling-258M (referencia) | ~258 M | no disponible | no disponible | Modelo de IBM Docling; el autor no confirma que el repositorio esté derivado de este |
| Otras variantes GGUF de Docling en el Hub | no disponible | no disponible | apache-2.0 (según repos) | No verificadas; requieren revisión individual |

La comparativa se limita a identificar que el repositorio almacena una variante GGUF de aprox. 577 M y no hay datos de rendimiento verificables.

## Limitaciones y advertencias

- Repositorio sin validación: 0 descargas y 0 likes, creado el 2026-12-25. Riesgo alto de que sea un artefacto experimental sin pruebas.
- Model card vacía: no se documenta arquitectura, context window, datos de entrenamiento ni evaluación. No debe asumirse ningún comportamiento concreto.
- No se confirma que los pesos sean funcionales ni que estén correctamente cuantizados en FP8 E4M3 en GGUF; puede necesitar herramientas específicas que aún no soporten esa configuración.
- Riesgo de alucinación: no evaluado por el autor; desconocido en este repositorio.
- Sesgos: no disponibles.
- Idiomas: no se documenta ningún soporte; no asumir multilingüe.
- Licencia: Apache 2.0 según la model card, pero el contenido puede derivar de un modelo original con su propia licencia; conviene revisar la cadena de procedencia antes de uso comercial.
- Riesgo de seguridad de la cadena de suministro: archivos GGUF descargados de un usuario desconocido (terens-tare) deben verificarse con hash y/o escaneo antes de cargarse en producción.
- No existen resultados de benchmarks ni métricas publicadas, por lo que cualquier uso en producción debe sustentarse en evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/terens-tare/granite-docling-v2-500m-f8_e4m3
- Modelo base de referencia de IBM (no confirmado por el autor): no disponible en la información proporcionada
