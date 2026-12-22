# ZoomieProject/Qwen3.6-35B-A3B-Zoomie

## Resumen

Qwen3.6-35B-A3B-Zoomie es un paquete de pesos cuantizados del modelo base Qwen/Qwen3.6-35B-A3B, publicado por el usuario ZoomieProject en Hugging Face bajo licencia Apache 2.0. Se trata de una conversión de los pesos originales a un formato propio denominado "zoomie", distribuida mediante la herramienta Zoomie (disponible en GitHub), que organiza el checkpoint en carpetas por variante junto con la receta de cuantización y los archivos de configuración necesarios para reconstruirlo.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, tal y como indica su nombre (35B-A3B). El repositorio ocupa 40,2 GB e incluye dos variantes cuantizadas en precisión de 4 bits: NVFP4 (20,09 GiB) y NVFP4-Compact (17,33 GiB), lo que reduce significativamente el espacio necesario frente a los pesos en precisión completa.

La relevancia de esta ficha radica en que documenta una conversión de terceros de un modelo Qwen de última generación a un formato de empaquetado experimental. Al no existir información pública sobre benchmarks, idiomas soportados ni detalles de entrenamiento en la model card, la evaluación debe apoyarse en las características conocidas del modelo base y en las advertencias propias de un repositorio sin validación comunitaria (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) y NVFP4-Compact (4 bits, empaquetado reducido) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario "zoomie" (`model.zoomie`) empaquetado con compressed-tensors; repo etiquetado como safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de tipo Mixture of Experts, en la que cada token activa únicamente una fracción de los 35.000 millones de parámetros totales (alrededor de 3.000 millones), lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación elevada. Sin embargo, la model card del repositorio Zoomie no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica de esta publicación no reside en la arquitectura del modelo, sino en el formato de empaquetado "zoomie": cada carpeta de variante contiene un archivo `model.zoomie` con los pesos cuantizados, un registro del checkpoint de origen sin pesos, la receta de cuantización y un archivo `build.toml` que permite reconstruir el paquete. La cuantización NVFP4 (formato de punto flotante de 4 bits de NVIDIA) y su variante Compact reducen el tamaño del checkpoint a 20,09 GiB y 17,33 GiB respectivamente, frente a los 40,2 GB del repositorio completo.

## Capacidades

- Generacion de texto autoregresiva basada en el modelo base Qwen3.6-35B-A3B.
- Razonamiento y resolucion de problemas, heredados del modelo base (no verificados en esta conversion).
- Generacion de codigo y matematicas, segun las capacidades conocidas de la familia Qwen3.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en entornos con memoria limitada: las variantes NVFP4 (20,09 GiB) y NVFP4-Compact (17,33 GiB) permiten cargar un modelo MoE de 35B en GPUs de 24 GB o 32 GB de VRAM, algo inviable con pesos en precisión completa.
- Experimentacion con formatos de cuantizacion: el repositorio sirve como referencia para probar el formato zoomie y la herramienta build.toml en pipelines de conversión de checkpoints.
- Investigacion sobre eficiencia de MoE: al conservar la estructura de activación de 3B parámetros, el modelo es adecuado para estudiar el equilibrio entre calidad y coste computacional en tareas de generación de texto.
- Generacion de codigo en local: si el modelo base mantiene las capacidades de Qwen3 en programación, la variante cuantizada puede integrarse en asistentes de código autoalojados en estaciones de trabajo con una sola GPU.
- Prototipado de agentes conversacionales: el bajo número de parámetros activos reduce la latencia por token, lo que facilita pruebas de conversaciones multi-turno en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: comparar NVFP4 frente a NVFP4-Compact permite medir la degradación de calidad frente al ahorro de memoria en tareas concretas.
- Uso educativo: el repositorio documenta el proceso completo de empaquetado (checkpoint de origen, receta y build.toml), lo que lo convierte en material didáctico sobre conversión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,1 GiB para la variante NVFP4 y 17,3 GiB para NVFP4-Compact, solo para los pesos; hay que sumar la memoria del contexto y del runtime.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100 (80 GB) o GPUs con soporte nativo de NVFP4; también tarjetas de 24 GB como RTX 4090 o RTX 3090 si el runtime permite cargar la variante Compact con overhead reducido.
- Cabe en consumer GPU: sí, en GPUs de 24 GB o superiores con la variante NVFP4-Compact, siempre que el runtime soporte el formato zoomie.
- Opciones de despliegue: no disponible; la model card solo menciona la herramienta Zoomie (GitHub) para construir el paquete, sin indicar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Zoomie (NVFP4) | 35B / 3B | No disponible | Apache 2.0 | Hugging Face (formato zoomie) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B / 3B | No disponible | Apache 2.0 | Hugging Face (safetensors) |
| Qwen3-30B-A3B (generacion anterior) | 30B / 3B | No disponible | Apache 2.0 | Hugging Face |
| Mixtral 8x7B | 46,7B / 12,9B | 32K (segun documentacion publica) | Apache 2.0 | Hugging Face |

La comparativa se limita a parámetros, licencia y disponibilidad porque no hay datos de benchmarks ni de contexto en la información proporcionada para el modelo Zoomie.

## Limitaciones y advertencias

- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que impide confirmar la calidad de la conversión.
- Formato propietario: el formato zoomie no es estándar (safetensors, GGUF); requiere la herramienta Zoomie y un runtime compatible, cuya disponibilidad no se detalla.
- Sin datos de benchmarks: no hay evidencia publicada de que la cuantización NVFP4 preserve la calidad del modelo base.
- Idiomas no declarados: la model card no especifica idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- Contexto desconocido: no se indica la longitud de contexto, dato crítico para planificar despliegues.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica para esta variante.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen puede tener términos adicionales que conviene revisar antes de producción.
- Fecha de creación futura en los metadatos (2026-12-21), lo que sugiere que el repositorio puede ser reciente o que los metadatos no están verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.6-35B-A3B-Zoomie
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Herramienta Zoomie: https://github.com/dillon-blake/Zoomie
- Variante NVFP4: https://huggingface.co/ZoomieProject/Qwen3.6-35B-A3B-Zoomie/tree/main/nvfp4
- Variante NVFP4-Compact: https://huggingface.co/ZoomieProject/Qwen3.6-35B-A3B-Zoomie/tree/main/nvfp4-compact
