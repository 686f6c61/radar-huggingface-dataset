# strangelab/cbx-pii-extractor-17m-fp16-storage

## Resumen

cbx-pii-extractor-17m-fp16-storage es una conversión de almacenamiento del modelo CobuildX-AI/cbx-pii-extractor-17M, un extractor de información personal identificable (PII) para inglés publicado por Strange Lab. El modelo original se construye sobre el encoder Ettin 17M (jhu-clsp/ettin-encoder-17m) y se presenta como una variante ModernBERT de 16.806.949 parámetros para token classification orientada a detección y redacción de datos personales.

La relevancia de esta release no está en una mejora de capacidades, sino en una reducción del peso de descarga: los pesos pasan de 67,2 MB a 33,6 MB manteniendo, según el autor, exactamente los mismos spans predichos en los 30 documentos del panel público de RedactionBench. Es, por tanto, un artefacto de despliegue pensado para entornos locales y con requisitos de almacenamiento ajustados.

El modelo se distribuye con licencia Apache 2.0, soporta únicamente inglés y se ejecuta en CPU con el cargador Python publicado por el editor. Su utilidad práctica es la detección de PII y la redacción previa a procesos de anonimización, aunque el propio autor advierte que la cobertura de anotaciones obligatorias es parcial y requiere revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), token classification |
| Parametros totales | 16.806.949 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Conversión de almacenamiento a fp16; el cargador copia los pesos a parámetros FP32 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | CobuildX-AI/cbx-pii-extractor-17M (relación: quantized) |
| Pipeline | token-classification |
| Tamaño de descarga de pesos | 33,6 MB (referencia upstream: 67,2 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 16.806.949 parámetros, derivado del encoder Ettin 17M y especializado mediante token classification para etiquetado de PII. La tarea de salida es el etiquetado a nivel de token, con spans de caracteres que el extractor Python del editor convierte en operaciones de redacción.

Esta release concreta no reentrena el modelo: es una conversión de almacenamiento que reduce el peso de descarga a la mitad (33,6 MB frente a 67,2 MB). El checkpoint de partida es CobuildX 17M v0.2, construido sobre Ettin 17M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; la model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Detección de información personal identificable (PII) en texto en inglés mediante etiquetado de tokens.
- Redacción de los spans detectados a través del extractor Python publicado (`pii.py`), que devuelve el texto con las entidades sustituidas.
- Ejecución en CPU con el cargador verificado por el autor.
- Inferencia local sin dependencia de servicios externos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Redacción previa a registro de logs: el modelo puede procesar texto de aplicaciones antes de escribirlo en sistemas de logging, sustituyendo correos y otros identificadores detectados para reducir la exposición de PII en almacenamiento.
- Anonimización de documentos antes de compartirlos con terceros: útil en flujos donde se envían documentos a revisores externos y se quiere eliminar información personal de forma automática, con revisión humana posterior.
- Preprocesado en pipelines de cumplimiento de privacidad: como paso previo a procesos de clasificación o análisis, el extractor marca y redacta entidades personales para minimizar datos tratados.
- Saneado de datasets para entrenamiento: permite filtrar PII de corpus en inglés antes de usarlos en el ajuste de otros modelos, reduciendo el riesgo de memorización de datos personales.
- Despliegue en entornos con almacenamiento restringido: al ocupar 33,6 MB de pesos, encaja en contenedores pequeños, dispositivos edge o imágenes de CI donde el tamaño de la imagen es crítico.
- Procesamiento por lotes en CPU: al ejecutarse en CPU con el cargador del editor, permite redactar lotes de documentos sin GPU, adecuado para tareas offline de volumen moderado.
- Módulo de redacción en herramientas internas: integrable como librería Python en utilidades de edición o revisión de documentos para marcar PII de forma interactiva.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el panel Strange Lab test (subconjunto de 30 documentos públicos de RedactionBench). Ninguno de los valores está verificado de forma independiente.

| Métrica | Valor | Referencia upstream |
|---|---|---|
| Descarga de pesos (MB) | 33,6 | 67,2 |
| Documentos con spans predichos idénticos al stock (de 30) | 30 | 30 |
| Etiquetas obligatorias cubiertas por completo (de 422) | 284 | 284 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el cargador verificado funciona en CPU y copia los pesos a FP32.
- GPU recomendadas: no aplica; cualquier GPU con soporte de PyTorch podría ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU de consumo y en CPU convencional; el peso de descarga es de 33,6 MB.
- Opciones de despliegue: el cargador Python propio del editor (`pii.py`) con `transformers`, `torch` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Peso de descarga |
|---|---|---|---|---|---|
| cbx-pii-extractor-17m-fp16-storage | 16,8 M | no disponible | en | apache-2.0 | 33,6 MB |
| CobuildX-AI/cbx-pii-extractor-17M (upstream) | 16,8 M | no disponible | en | no disponible en la información | 67,2 MB |
| Ettin 17M encoder (base) | 17 M aprox. | no disponible | en | no disponible en la información | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros extractores de PII de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cobertura incompleta: el modelo cubre por completo 284 de las 422 anotaciones obligatorias del panel, por lo que no garantiza detección total de PII.
- Requiere revisión humana en decisiones de redacción que exijan cobertura completa, según indica el propio autor.
- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- Es una conversión de almacenamiento, no una mejora de capacidades: los resultados dependen del modelo base CobuildX 17M v0.2.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre datos en inglés puede heredar sesgos del corpus de origen.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de spans.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo.
- Dependencia de versiones concretas de librerías (`huggingface-hub==2.5.0`, `transformers==5.24.1`, `torch==2.8.0`, `safetensors==0.8.0`) para reproducir el cargador verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/cbx-pii-extractor-17m-fp16-storage
- Modelo base: https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M
- Checkpoint de partida (v0.2): https://huggingface.co/CobuildX-AI/cbx-pii-extractor-17M/tree/a38729d3d85fa0619350b602052d506db5afe5aa
- Encoder Ettin 17M: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Dataset RedactionBench: https://huggingface.co/datasets/RedactionBench/RedactionBench
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/cbx-pii-extractor-17m-fp16-storage/blob/c3598ef5a169798be05b00c43d528a2cf63bb711/README.md
