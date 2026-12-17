# ppdd123/basalt-collection

## Resumen

`ppdd123/basalt-collection` es una colección de pesos cuantizados publicada por el usuario ppdd123 bajo licencia Apache 2.0, orientada a la generación de texto y distribuida a través de la librería `basalt`. Los tags del repositorio indican que agrupa cuantizaciones en formatos NVFP4 y MXFP8 de modelos de las familias Qwen y Gemma, lo que sugiere que no se trata de un modelo único sino de un paquete de artefactos derivados de terceros.

El interés de esta colección reside en su enfoque en formatos de precisión reducida (4 y 8 bits) pensados para aprovechar aceleración hardware de nueva generación, reduciendo la huella de memoria frente a los pesos en bf16 originales. El repositorio ocupa 52,5 GB y está sujeto a acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

No se dispone de model card pública con detalles de arquitectura, entrenamiento o evaluación; la información disponible se limita a los metadatos de Hugging Face y a la naturaleza derivada (cuantizada) de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pesos derivados de modelos Qwen y Gemma; arquitectura original no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (librería `basalt`; formatos NVFP4 y MXFP8) |

## Arquitectura y entrenamiento

La colección no documenta arquitectura propia ni proceso de entrenamiento: se trata de artefactos derivados mediante cuantización de modelos preentrenados de las familias Qwen y Gemma, según los tags del repositorio. Los formatos NVFP4 (4 bits, punto flotante con escala por bloque) y MXFP8 (8 bits, formato microscaling) son esquemas de baja precisión diseñados para ejecutar inferencia sobre hardware con soporte de tipos reducidos, típicamente GPUs de centros de datos de última generación.

No hay información disponible sobre el método exacto de cuantización (calibración, granularidad de escala, posible destilación o ajuste posterior), ni sobre el dataset o los hiperparámetros empleados. Tampoco consta si los pesos incluyen ajuste por RLHF/DPO o si son cuantizaciones directas de checkpoints base o instruct.

## Capacidades

- Generación de texto en los modelos subyacentes (Qwen y Gemma), sujeto a las capacidades de cada checkpoint original.
- Ejecución en precisión reducida (NVFP4 y MXFP8) para reducir el consumo de memoria y aprovechar unidades de cómputo de baja precisión.
- Capacidades de razonamiento, código o matemáticas: no verificables sin model card; dependen íntegramente del modelo base cuantizado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados en el repositorio).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue de inferencia con memoria reducida: cargar los pesos NVFP4 o MXFP8 en GPUs con soporte de estos formatos permite servir modelos Qwen o Gemma con una huella de VRAM menor que sus equivalentes en bf16, útil en entornos con presupuesto de memoria ajustado.
- Evaluación de cuantización en pipelines de investigación: comparar la calidad de salida de los pesos cuantizados frente al checkpoint original en tareas de generación de texto para medir la degradación introducida por NVFP4 y MXFP8.
- Servicio de generación de texto en producción con vLLM o motores compatibles: si el motor soporta los formatos NVFP4/MXFP8, la colección puede integrarse como checkpoint alternativo para reducir coste por token.
- Prototipado de aplicaciones de chat o asistencia textual: usar los pesos cuantizados de Qwen o Gemma como backend de un asistente conversacional en fases de desarrollo, donde la reducción de memoria facilita el despliegue en nodos pequeños.
- Benchmarking interno de hardware: medir throughput y latencia de kernels NVFP4/MXFP8 sobre GPUs concretas (por ejemplo, generación Blackwell) usando estos checkpoints como carga de trabajo representativa.
- Archivado y distribución de checkpoints cuantizados: el repositorio actúa como punto único de descarga de múltiples variantes cuantizadas de Qwen y Gemma bajo una misma licencia Apache 2.0, simplificando la gestión de dependencias en equipos de ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 52,5 GB, pero cada variante individual (NVFP4 o MXFP8 de un modelo Qwen o Gemma concreto) tendrá una huella menor. Como referencia general, los pesos NVFP4 ocupan aproximadamente 0,5 bytes por parámetro y los MXFP8 aproximadamente 1 byte por parámetro, más overhead de escalas.
- GPU recomendadas: no disponible. Los formatos NVFP4 y MXFP8 requieren hardware con soporte nativo de estos tipos (GPUs de centro de datos de última generación); su ejecución en GPUs consumer no está garantizada.
- Compatibilidad con GPU consumer: no disponible; probablemente limitada, dado que NVFP4 y MXFP8 no son formatos estándar en GPUs de consumo.
- Opciones de despliegue: la librería `basalt` es la indicada por los metadatos; no consta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni métricas que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio está sujeto a acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No existe model card con detalles de arquitectura, entrenamiento, evaluación o idiomas; la evaluación rigurosa del modelo requiere consultar la documentación de los checkpoints originales de Qwen y Gemma.
- La cuantización a NVFP4 y MXFP8 puede introducir degradación de calidad frente a los pesos en bf16/fp16 originales; no se han publicado métricas que cuantifiquen esta pérdida.
- Los formatos NVFP4 y MXFP8 tienen soporte limitado en herramientas y hardware; la portabilidad respecto a GGUF o safetensors estándar no está documentada.
- Riesgo de alucinación y sesgos: heredados del modelo base cuantizado; no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los checkpoints originales de Qwen y Gemma incluidos respetan dicha licencia, ya que algunos modelos Gemma se distribuyen bajo términos específicos de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ppdd123/basalt-collection
