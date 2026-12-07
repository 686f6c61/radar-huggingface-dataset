# SceneWorks/qwen4-35b-a3b-mlx

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por Qwen (Alibaba), distribuido en este repositorio por SceneWorks como una conversión a formato MLX para su uso con la librería mlx-llm dentro del stack de inferencia de SceneWorks. Se trata de una cuantización del modelo base original Qwen/Qwen4-35B-A3B, no de un modelo nuevo, y su propósito es permitir la ejecución del modelo en hardware Apple Silicon mediante el framework MLX. La nomenclatura A3B sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parámetros activos sobre un total de 35 mil millones, aunque la model card no detalla esta estructura.

El repositorio ofrece dos niveles de cuantización: q4 y q8, ambos basados en grupos afines de MLX de tamaño 64 con tabla de búsqueda en bloques GGML. Esta elección de formato implica que las cuantizaciones son específicas para mlx-llm y pueden no cargarse en otro software. El modelo base es multimodal, con un codificador de visión incluido en bf16 en ambas variantes, lo que habilita tareas de comprensión de imagen y texto.

La relevancia de esta ficha radica en que permite evaluar rápidamente la viabilidad de desplegar un modelo multimodal de gran tamaño en entornos Apple Silicon con MLX, así como conocer las restricciones de formato y las limitaciones de información disponibles en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); posible MoE segun nomenclatura A3B, no confirmado en la model card |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (proyecciones, expertos, cabeza MTP y tabla de busqueda a 4 bits; embedding y cabeza de salida a 8 bits; resto bf16), q8 (proyecciones, expertos, cabeza MTP, tabla de busqueda, embedding y cabeza de salida a 8 bits; resto bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (grupos afines de 64, tabla de busqueda en bloques GGML) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B más allá de su naturaleza multimodal image-text-to-text. La nomenclatura A3B es consistente con una arquitectura de mezcla de expertos con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, patrón habitual en la familia Qwen, pero esta información no se confirma explícitamente en la documentación disponible.

Respecto al entrenamiento, no se dispone de datos sobre el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La conversión realizada por SceneWorks se limita a cuantizar los pesos bf16 del repositorio original de Qwen en la revisión 849378c8db0d4537b7c6731738147378729d8920, sin reentrenamiento. La innovación técnica destacable de este repositorio es el uso de grupos afines de MLX de tamaño 64 con tabla de búsqueda en bloques GGML, un formato propietario de mlx-llm que otras herramientas de inferencia pueden no ser capaces de cargar.

## Capacidades

- Generación de texto y comprensión de imágenes: el pipeline image-text-to-text indica soporte para entradas multimodales de imagen y texto.
- Codificador de visión incluido en bf16 en ambas variantes de cuantización.
- Posible razonamiento multi-paso y soporte de agentes: no confirmado en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Cabeza MTP (multi-token prediction) cuantizada en ambas variantes, lo que sugiere soporte de decodificación especulativa o predicción multi-token, aunque no se detalla su uso.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX permite ejecutar un modelo multimodal de 35B en equipos Mac con memoria unificada, usando mlx-llm como motor de inferencia.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales para extraer información estructurada.
- Prototipado de asistentes multimodales: útil para desarrolladores que quieran validar flujos de conversación con imagen y texto en un entorno local antes de pasar a producción en GPU.
- Evaluación comparativa de cuantizaciones: las variantes q4 y q8 permiten medir el compromiso entre calidad y uso de memoria en el mismo hardware.
- Investigación en eficiencia de inferencia: el uso de grupos afines de 64 y tabla de búsqueda GGML permite estudiar el rendimiento de técnicas de cuantización específicas de MLX.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos de imagen y texto no salen del equipo, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 94,9 GB en total, repartido entre las carpetas q4 y q8; cada snapshot completo puede requerir del orden de decenas de GB de memoria unificada, pero no se proporcionan cifras exactas por variante.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips M-series); no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no aplica en el sentido habitual; está pensado para memoria unificada de equipos Mac, no para GPU discretas.
- Opciones de despliegue: mlx-llm (SceneWorks/inference); otras herramientas como vLLM, llama.cpp, Ollama o TGI no están indicadas y podrían no cargar el formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos alternativos comparables.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos, riesgo de alucinación ni limitaciones de idioma.
- El formato de cuantización es específico de mlx-llm; otros software pueden no cargar los pesos, lo que limita la portabilidad.
- No se confirma la arquitectura MoE ni el número de parámetros activos; la nomenclatura A3B es la única indicación.
- No se dispone de información sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base original de Qwen.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación comunitaria.
- Al ser una cuantización, puede haber degradación de calidad respecto al modelo bf16 original, especialmente en q4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/qwen4-35b-a3b-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio de inferencia SceneWorks: https://github.com/SceneWorks/inference (referenciado en la model card, no verificado)
