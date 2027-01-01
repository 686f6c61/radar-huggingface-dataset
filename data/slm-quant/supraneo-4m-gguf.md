# SLM-Quant/SupraNeo-4M-GGUF

## Resumen

SupraNeo-4M-GGUF es la versión cuantizada en formato GGUF del modelo base SupraLabs/SupraNeo-4M, publicada por SLM-Quant. Se trata de un modelo de apenas 4.070.240 parámetros (aproximadamente 4 millones), lo que lo sitúa en la categoría de modelos extremadamente pequeños, orientados a ejecución en dispositivos con recursos muy limitados o a experimentación con técnicas de cuantización.

La relevancia de esta publicación reside en su naturaleza de artefacto de cuantización: proporciona tres variantes GGUF (Q4_K_M, Q5_K_M y Q8_0) listas para usar con llama.cpp y herramientas compatibles, con tamaños de entre 4,12 MB y 5,01 MB. El modelo se distribuye bajo licencia Apache 2.0.

La información disponible sobre el modelo es muy escasa: no se publican detalles sobre arquitectura, datos de entrenamiento, idiomas soportados ni capacidades. Todo lo que puede afirmarse con rigor procede de los metadatos del repositorio y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.070.240 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M y Q8_0 (archivos GGUF publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base SupraLabs/SupraNeo-4M en los datos disponibles: no se especifica si es un transformer, MoE, SSM u otra variante, ni su número de capas, dimensiones o mecanismo de atención. Tampoco hay datos sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO).

Lo único documentado por el autor de la cuantización es el proceso de conversión: se generó con una copia parcheada del convertidor de llama.cpp usando el pre-tokenizador `gpt-2`, y el autor advierte de que los IDs de token coincidieron con Hugging Face en las entradas de prueba, pero que esto no constituye una garantía para cualquier entrada posible. Los archivos GGUF publicados tienen la siguiente composición de tipos tensoriales:

| Archivo | Tamano | Tipos tensoriales |
|---|---|---|
| SupraNeo-4M-Q4_K_M.gguf | 4,12 MB | F32: 49, Q8_0: 7, Q5_0: 66, F16: 12 |
| SupraNeo-4M-Q5_K_M.gguf | 4,27 MB | F32: 49, Q8_0: 7, Q5_1: 66, F16: 12 |
| SupraNeo-4M-Q8_0.gguf | 5,01 MB | F32: 49, Q8_0: 73, F16: 12 |

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- No hay constancia de soporte de tool calling, function calling ni agentes.
- No hay constancia de capacidades multilingües.
- No se mencionan capacidades especiales como modo de razonamiento, visión o audio.
- Por el tamaño del modelo (4 millones de parámetros), las capacidades de generación de texto coherente y razonamiento complejo son previsiblemente muy limitadas, aunque no se aportan datos que lo confirmen.

## Casos de uso

- Experimentación con cuantización GGUF: el modelo sirve como caso de prueba para validar pipelines de conversión a GGUF con pre-tokenizador `gpt-2`, incluyendo la verificación de coincidencia de IDs de token entre Hugging Face y llama.cpp.
- Pruebas unitarias de herramientas de inferencia: por su tamaño de 4-5 MB, puede usarse para test rápido de integración en llama.cpp, Ollama o servidores compatibles sin consumir recursos significativos.
- Evaluación de despliegue en entornos embebidos: sus archivos de ~4 MB permiten validar flujos de despliegue en dispositivos con almacenamiento y memoria extremadamente reducidos.
- Educación y demostraciones sobre cuantización: permite ilustrar visualmente la diferencia de tamaños entre Q4_K_M, Q5_K_M y Q8_0 y la composición de tipos tensoriales resultante.
- Reproducción de investigación sobre modelos diminutos: útil para quienes estudian el comportamiento de modelos de pocos millones de parámetros y su degradación tras cuantización.
- Validación de compatibilidad con endpoints: los tags indican `endpoints_compatible`, por lo que puede emplearse para probar integraciones de API con modelos mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño de los archivos (entre 4,12 MB y 5,01 MB), cabe holgadamente en cualquier GPU consumer actual e incluso en CPU o dispositivos embebidos.
- GPU recomendadas: no se especifican; cualquier GPU con unas pocas decenas de MB de memoria libre es suficiente.
- Cabe en consumer GPU: sí, en práctica totalidad de tarjetas actuales, y también en CPU sin GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se conocen modelos comparables en la información proporcionada (mismo tamaño de ~4 millones de parámetros o misma tarea de cuantización concreta).

## Limitaciones y advertencias

- La información publicada sobre el modelo base es mínima: no hay garantías documentadas sobre su calidad, capacidades o idoneidad para producción.
- Riesgo de alucinación: no cuantificado; por el tamaño del modelo no hay datos de evaluación que permitan descartar comportamiento errático.
- La propia model card advierte de que la coincidencia de IDs de token con Hugging Face se verificó solo en las entradas de prueba y no constituye una prueba exhaustiva para cualquier entrada.
- La conversión se realizó con una copia parcheada del convertidor de llama.cpp, lo que introduce un punto de dependencia no estándar.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero se recomienda revisar las condiciones de atribución al modelo base SupraLabs/SupraNeo-4M.
- No se dispone de información sobre sesgos, idiomas o restricciones adicionales.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/SLM-Quant/SupraNeo-4M-GGUF
- Modelo base: https://huggingface.co/SupraLabs/SupraNeo-4M
