# youtonghy/Ling-3.0-tiny-abliterated-GGUF

## Resumen

Ling-3.0-tiny-abliterated-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo youtonghy/Ling-3.0-tiny-abliterated, una versión "abliterated" (con las direcciones de rechazo eliminadas) del modelo base inclusionAI/Ling-3.0-tiny. Lo publica el usuario youtonghy en Hugging Face y está pensado para ejecutarse con llama.cpp, ya que este incluye soporte para la arquitectura bailingmoe3. El modelo cuenta con 7.893.392.800 parámetros totales según los metadatos del Hub.

El interés del repositorio reside en que ofrece cuatro niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K y Q8_0) en un rango de 4,49 GB a 7,83 GB, lo que facilita la inferencia local en GPUs de consumo. La licencia es MIT y los archivos se han convertido con la versión principal de llama.cpp. El modelo está etiquetado como conversacional.

No se dispone de información detallada en la model card sobre el entrenamiento, la longitud de contexto ni los idiomas soportados, por lo que estos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (soporte en llama.cpp); detalles internos no disponibles |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,49 GB), Q5_K_M (5,25 GB), Q6_K (6,05 GB), Q8_0 (7,83 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene cuantizaciones GGUF generadas con llama.cpp a partir de youtonghy/Ling-3.0-tiny-abliterated, que a su vez deriva de inclusionAI/Ling-3.0-tiny. La etiqueta bailingmoe3 indica que el modelo base pertenece a la familia Ling de inclusionAI con arquitectura MoE (mixture of experts), aunque la model card no detalla el número de expertos, los parámetros activos ni la longitud de contexto.

La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "abliterated" implica una modificación posterior al entrenamiento orientada a eliminar las direcciones de rechazo del modelo, pero no se documenta el procedimiento seguido ni sus efectos cuantificados. La cuantización se realizó con la implementación principal de llama.cpp con soporte para bailingmoe3.

## Capacidades

- Generación de texto y uso conversacional, según la etiqueta conversational del repositorio.
- Ejecución local mediante llama.cpp y herramientas compatibles con GGUF.
- Inferencia en endpoints compatibles, según la etiqueta endpoints_compatible.
- Capacidad de seguimiento de instrucciones y menor rechazo a solicitudes, por la modificación abliterated; no se documenta el grado de efecto.
- Tool calling, razonamiento multi-paso, capacidades multimodales, visión o audio: no disponibles en la información.

## Casos de uso

- Chat local en escritorio: ejecutar el modelo con `llama-cli -hf youtonghy/Ling-3.0-tiny-abliterated-GGUF:Q4_K_M` para conversaciones interactivas sin depender de servicios en la nube, con un archivo de 4,49 GB que cabe en GPUs de consumo.
- Prototipado de asistentes conversacionales: usar la cuantización Q8_0 (7,83 GB) para obtener la mayor fidelidad respecto al modelo original en entornos de desarrollo con GPUs de 16 GB o más.
- Integración en aplicaciones con llama.cpp: cargar el GGUF desde bindings de llama.cpp (Python, C++, Rust) para incorporar generación de texto en herramientas de escritorio o scripts.
- Evaluación de modelos abliterated: comparar el comportamiento de esta variante frente al modelo base inclusionAI/Ling-3.0-tiny en tareas de seguimiento de instrucciones y rechazo de solicitudes.
- Despliegue en servidores compatibles con endpoints: aprovechar la etiqueta endpoints_compatible para servir el modelo en plataformas que acepten GGUF, con la cuantización Q5_K_M (5,25 GB) como equilibrio entre calidad y memoria.
- Investigación sobre cuantización MoE: analizar el impacto de Q4_K_M, Q5_K_M, Q6_K y Q8_0 en un modelo bailingmoe3 de ~7,9 mil millones de parámetros totales, útil para estudios de degradación por cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño de los archivos GGUF va de 4,49 GB (Q4_K_M) a 7,83 GB (Q8_0); hay que añadir la memoria de contexto KV, no cuantificada en la información disponible.
- Cabe en GPU de consumo: sí, con toda probabilidad en GPUs de 8 GB para Q4_K_M (con contexto moderado), de 12 GB para Q5_K_M y Q6_K, y de 16 GB para Q8_0; la cifra exacta de contexto tolerable no está documentada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 para las cuantizaciones superiores; A100 o H100 no son necesarias para este tamaño, salvo para servir varias instancias.
- Opciones de despliegue: llama.cpp (soporte bailingmoe3 confirmado por la model card), y otras herramientas compatibles con GGUF si incorporan la misma arquitectura; vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| youtonghy/Ling-3.0-tiny-abliterated-GGUF | 7,893 mil millones | GGUF (4 cuantizaciones) | MIT | Hugging Face, 0 descargas al consultar |
| youtonghy/Ling-3.0-tiny-abliterated | no disponible en la información | pesos originales | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny | no disponible en la información | no disponible | no disponible | Hugging Face |

No hay datos de rendimiento ni de contexto para comparar entre estas variantes; la comparativa se limita a disponibilidad, formato y licencia.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede responder a solicitudes que el modelo base rechazaría, lo que incrementa el riesgo de contenido inapropiado o dañino en producción sin filtros adicionales.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para aplicaciones multilingües o de contexto largo.
- La cuantización introduce pérdida de calidad respecto al modelo en precisión completa; el grado exacto por nivel no está publicado.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni documentación de rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria.
- No se detalla el procedimiento de abliteration ni su impacto medido en conocimiento o capacidades.
- El soporte de bailingmoe3 en llama.cpp debe estar actualizado en la versión empleada; versiones antiguas pueden no cargar el GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/youtonghy/Ling-3.0-tiny-abliterated
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
