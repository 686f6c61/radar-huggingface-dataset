# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo base es un transformer híbrido de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 55.518.000.128 parámetros totales según los safetensors del repositorio y aproximadamente 3.000 millones de parámetros activos por token, de ahí el sufijo A3B. La cuantización elimina el codificador de visión y el módulo MTP del modelo original, por lo que se trata de una variante exclusivamente de texto.

La relevancia de esta ficha reside en que permite ejecutar un modelo de escala 35B-A3B (con contexto nativo de hasta 1.000.000 de tokens en el modelo original) en equipos Apple Silicon con memoria unificada de 48 GB o más, algo imposible con los pesos en BF16. El repositorio ocupa 34,8 GB en disco y mantiene una fidelidad alta respecto a la referencia BF16: divergencia KL de 0,053613 en WikiText-2 con un 90,36 % de coincidencia top-1, y 0,031849 de KL en el conjunto de chat.

La arquitectura Qwen4 combina atención lineal con atención dispersa, incorpora embeddings de n-gramas y está orientada a tareas agénticas de largo horizonte y a la eficiencia en tokens. La licencia Apache 2.0 del modelo base se mantiene en esta conversión, lo que facilita su uso comercial. La librería de ejecución es MLX (mlx-lm), con soporte para Qwen4 a partir de la versión 0.32.5 y el PR #2140 de mlx-lm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa y embeddings de n-gramas (familia Qwen4) |
| Parámetros totales | 55.518.000.128 |
| Parámetros activos | ~3.000 millones (denominación A3B) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo base; en esta cuantización MLX: 32K con 64 GB de memoria unificada, 128K con 128 GB, 256K con 256 GB |
| Tipos de cuantización | 4 bits (esta variante); la familia Xylolabs ofrece también 3, 6 y 8 bits |
| Idiomas soportados | No disponible en la información proporcionada (la model card menciona evaluación en coreano, código y prosa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamaño del repositorio | 34,8 GB |
| Modalidad | Solo texto (sin codificador de visión ni módulo MTP) |
| Versión de mlx requerida | mlx >= 0.32.5 y mlx-lm con soporte Qwen4 (PR #2140) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con un diseño híbrido de atención: combina capas de atención lineal con capas de atención dispersa, lo que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas. Esta combinación es la que permite alcanzar una ventana de contexto nativa de 1.000.000 de tokens. Además, incorpora embeddings de n-gramas, un mecanismo que mejora la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador.

Con 55.518 millones de parámetros totales y unos 3.000 millones activos por token, el modelo sigue un patrón de enrutamiento disperso típico de los MoE de la familia Qwen4, optimizado para eficiencia en inferencia y para aplicaciones agénticas de largo horizonte. El entrenamiento del modelo base incluye una fase de post-entrenamiento orientada a asistencia laboral, con énfasis en flujos de trabajo de conocimiento, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens: menos rondas de interacción y razonamiento más conciso por ronda, con niveles de esfuerzo de razonamiento claramente separados.

La conversión de Xylolabs aplica cuantización de 4 bits sobre los pesos de texto en MLX, omitiendo el codificador de visión y el módulo MTP. El proceso se validó comparando la divergencia KL frente a la referencia BF16 en tres conjuntos: WikiText-2 (80 fragmentos), Chat (40 fragmentos) y un conjunto retenido de coreano, código y prosa (40 fragmentos). Los detalles de entrenamiento del modelo base (número exacto de tokens, composición del dataset, uso de RLHF/DPO) no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de formato largo, con soporte de contexto extenso (hasta 256K en configuraciones de 256 GB de memoria unificada).
- Razonamiento con niveles de esfuerzo ajustables (modo de pensamiento con etiquetas think), con separación clara entre niveles según la model card del modelo base.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas de varios pasos orientadas a entregables de trabajo de conocimiento.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Soporte de herramientas y function calling en el modelo base (la model card menciona herramientas integradas en el servicio Qwen Cloud; el soporte local depende del runtime).
- Capacidades multilingües: la model card cita evaluación en coreano, aunque no se detalla la lista completa de idiomas.
- Modalidad exclusivamente de texto en esta cuantización (sin visión, sin audio).

## Casos de uso

- Asistencia de programación en local: el modelo puede generar y revisar código en un Mac Studio con 128 GB de memoria unificada, aprovechando el contexto de 128K para cargar repositorios completos y mantener coherencia entre archivos sin depender de la nube.
- Desarrollo frontend y prototipado visual: gracias a las capacidades de código para entregables visuales del modelo base, se puede usar para generar componentes de interfaz y maquetación en un flujo de trabajo iterativo con contexto de diseño largo.
- Agentes autónomos de larga duración: con contexto de hasta 256K y arquitectura de caché KV reducida, es adecuado para tareas que requieren muchas rondas de interacción (investigación, extracción de datos, generación de informes) manteniendo el estado de la tarea.
- Procesamiento de documentos extensos: la ventana de contexto permite analizar contratos, informes técnicos o bases de código de gran tamaño en una sola pasada, con menor coste de memoria que un transformer denso equivalente.
- Atención al cliente y asistentes conversacionales: el modelo gestiona conversaciones multi-turno con historial largo y razonamiento conciso, lo que reduce la latencia percibida y el coste por interacción.
- Análisis de código y revisión automatizada en pipelines de CI/CD: se puede integrar como paso de revisión local en un Mac mini o MacBook Pro con 48 GB, sin enviar código a servicios externos, lo que resulta relevante para equipos con requisitos de privacidad.
- Evaluación e investigación en Apple Silicon: sirve como banco de pruebas para estudiar el comportamiento de modelos MoE de 35B-A3B cuantizados a 4 bits, con métricas de fidelidad KL y top-1 publicadas para comparar contra otras cuantizaciones.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Check 7-Q |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 59,35 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| Xylolabs MLX-6bit | 46,17 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 34,81 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| Xylolabs MLX-3bit | 27,76 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 48 GB para ejecutar el archivo de 34,8 GB, aunque requiere elevar el límite de memoria GPU de macOS; con 64 GB se obtiene contexto de 32K.
- Configuraciones recomendadas: MacBook Pro o Mac Studio con M4/M5 Max y 64 GB para 32K de contexto; Mac Studio M5 Max con 128 GB para 128K; Mac Studio M5 Ultra con 256 GB para 256K.
- GPU dedicadas: no aplica; esta cuantización es específica de Apple Silicon mediante MLX. Para GPU NVIDIA se debería usar el modelo base en formato Transformers con vLLM, SGLang o TokenSpeed.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 48 GB o superior; no está pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: mlx-lm (requiere mlx >= 0.32.5 y el PR #2140), con el comando `mlx_lm.generate`. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | 55,5B | ~3B | 32K–256K según memoria (1M nativo en el base) | 4 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 55,5B | ~3B | Igual que la variante 4 bits | 8 bits MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 55,5B | ~3B | 1.000.000 tokens | BF16 y otras | Apache 2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |
| Xylolabs/Qwen4-35B-A3B-MLX-3bit | 55,5B | ~3B | Igual que la variante 4 bits | 3 bits MLX | Apache 2.0 | Hugging Face, MLX |

La comparativa se limita a variantes de cuantización del mismo modelo base, ya que no se dispone de datos de benchmarks de capacidad que permitan comparar con modelos de otras familias. La variante de 4 bits ofrece el mejor equilibrio entre tamaño (34,8 GB) y fidelidad (90,36 % top-1 en WikiText-2) para equipos de 48–64 GB; la de 8 bits requiere 59,35 GB y ofrece 93,37 % top-1, mientras que la de 3 bits reduce el tamaño a 27,76 GB con una caída notable de fidelidad (86,54 % top-1).

## Limitaciones y advertencias

- Solo texto: el codificador de visión y el módulo MTP han sido eliminados, por lo que no se pueden usar capacidades multimodales ni decodificación especulativa con MTP.
- Fidelidad reducida: la cuantización a 4 bits introduce una divergencia KL de 0,053613 en WikiText-2 y un 90,36 % de coincidencia top-1 frente a BF16; en tareas sensibles a la precisión (matemáticas, código crítico) conviene validar los resultados.
- Contexto limitado por hardware: aunque el modelo base soporta 1M de tokens, en esta cuantización el contexto práctico depende de la memoria unificada (32K con 64 GB, 128K con 128 GB, 256K con 256 GB). En equipos de 48 GB hay que elevar el límite de memoria GPU de macOS, lo que puede afectar a la estabilidad del sistema.
- Dependencia de MLX: requiere mlx >= 0.32.5 y una versión de mlx-lm con el PR #2140, lo que implica instalar desde una rama de desarrollo y no desde una release estable.
- Idiomas: la lista completa de idiomas soportados no está disponible; la evaluación de la cuantización incluye coreano, pero no hay garantías documentadas para otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible; se debe aplicar validación y filtrado en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y las dependencias de mlx-lm.
- Sin benchmarks de capacidad: no hay datos de MMLU, HumanEval ni GSM8K para esta cuantización, por lo que las decisiones de producción deben basarse en evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
- Comparativa de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/accuracy-by-size.csv
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
