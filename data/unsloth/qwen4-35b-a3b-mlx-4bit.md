# unsloth/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B, publicada por Unsloth para su ejecucion en hardware Apple Silicon mediante la libreria MLX. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal con codificador de vision, arquitectura MoE (mixture of experts) y un diseno hibrido de atencion lineal y atencion dispersa que le permite alcanzar una ventana de contexto nativa de 1.000.000 de tokens.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo de categoria frontier en equipos con memoria unificada relativamente modesta. Segun la model card, la tecnica Engram de Qwen4 descarga los n-gram embeddings a SSD, lo que reduce el uso de RAM/VRAM y permite ejecutar esta cuantizacion de 4 bits con 24 GB de RAM. Ademas, incorpora MTP (multi-token prediction) opcional para decodificacion especulativa, lo que acelera la inferencia.

El modelo combina 35B parametros activos de lenguaje (3B activados por token), 20B parametros de n-gram embedding y 2B de MTP, con una dimension oculta de 2048 y un vocabulario de 248.320 tokens. Esta orientado a tareas agenticas de largo horizonte, generacion de codigo y flujos de trabajo de productividad profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; MoE con atencion hibrida (lineal + dispersa) y n-gram embeddings |
| Parametros totales | 55.964.571.376 (safetensors); 35B de lenguaje + 20B n-gram embedding + 2B MTP segun model card |
| Parametros activos | 3B por token (lenguaje) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | 4-bit (MLX); el repositorio base ofrece otras opciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con un diseno hibrido de atencion lineal y atencion dispersa. Esta combinacion reduce drasticamente la huella de cache en secuencias largas y acelera la inferencia, lo que hace viable una ventana de contexto nativa de 1.000.000 de tokens. La dimension oculta es de 2048 y el vocabulario tiene 248.320 tokens (con padding). Ademas de los 35B parametros de lenguaje (3B activos por token), incorpora 10.000 n-gram embeddings (20B parametros) que mejoran la calidad del modelo sin coste adicional de computo ni memoria en acelerador, y 2B parametros de MTP.

El entrenamiento del modelo base incluye fases de pre-entrenamiento y post-entrenamiento, aunque la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion de Unsloth en 4 bits para MLX preserva las capacidades del modelo base y anade soporte para MTP (decodificacion especulativa) integrado en cada cuantizacion, asi como la posibilidad de descargar los n-gram embeddings a SSD mediante la tecnologia Engram, lo que permite ejecutar el modelo con 24 GB de RAM en equipos Apple.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) configurable mediante `enable_thinking`.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades de vision: el modelo incluye un codificador de vision y su pipeline es image-text-to-text.
- Soporte de tool calling y function calling (implicito en su orientacion a agentes y productividad).
- Capacidades agenticas de largo horizonte: disenado para tareas que requieren entrega sostenida a lo largo de multiples rondas de interaccion.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso en cada nivel de esfuerzo.
- Capacidades multilingues: no disponible (los idiomas no estan listados en la informacion).
- Decodificacion especulativa mediante MTP opcional para acelerar la inferencia.

## Casos de uso

- Asistente de productividad profesional: el modelo puede gestionar flujos de trabajo de conocimiento de multiples pasos gracias a su contexto de 1.000.000 de tokens y su capacidad agentica de largo horizonte, manteniendo coherencia en tareas prolongadas.
- Generacion de codigo en produccion: su soporte de tool calling y su especializacion en desarrollo frontend y videojuegos lo hacen adecuado para integrarse en pipelines de CI/CD y asistentes de programacion.
- Desarrollo frontend y creativo: puede generar interfaces, modelado 3D y contenido para videojuegos usando herramientas profesionales, segun la model card.
- Analisis de documentos extensos con vision: al ser image-text-to-text, puede procesar imagenes y texto combinados en contextos largos, util para revision de documentacion tecnica o contratos.
- Despliegue local en Apple Silicon: gracias a la cuantizacion MLX de 4 bits y la descarga de n-gram embeddings a SSD, puede ejecutarse en equipos con 24 GB de RAM unificada, ideal para desarrolladores que necesitan privacidad y coste cero de API.
- Agentes autonomos multi-paso: su arquitectura de atencion eficiente y su MTP opcional permiten ejecutar agentes que realizan tareas largas con menor coste por tarea completada.
- Atencion al cliente automatizada: la ventana de contexto de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de referencia sin truncamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una grafica comparativa de KLD (divergencia KL) de la cuantizacion MLX 4-bit frente a GGUF, pero no se proporcionan valores numericos de MMLU, HumanEval, GSM8K ni otros benchmarks en el texto disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 24 GB de RAM unificada para la cuantizacion MLX 4-bit, segun la model card, gracias a la descarga de n-gram embeddings a SSD mediante Engram.
- Tamano del repositorio: 34,9 GB.
- GPU recomendadas: hardware Apple Silicon (MLX). No se especifican modelos concretos de GPU NVIDIA en la informacion disponible.
- Cabe en GPU consumer: si, en equipos Apple con al menos 24 GB de memoria unificada. Para GPU NVIDIA consumer no hay datos disponibles.
- Opciones de despliegue: Unsloth Desktop, llama.cpp y mlx-lm (requiere el parche `mlx_qwen4_moe.py` del repositorio de Unsloth).
- Latencia y throughput: no disponible. La model card menciona que MTP acelera la inferencia y que la arquitectura reduce la huella de cache, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (este) | 55,96B totales / 3B activos | 1.000.000 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B (base) | 35B lenguaje + 20B n-gram + 2B MTP | 1.000.000 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |

No se dispone de datos de rendimiento comparativo ni de especificaciones de otras alternativas en la informacion proporcionada. La comparativa se limita a la variante base y al modelo flagship mencionado en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como todo modelo generativo, presenta riesgo de generar contenido incorrecto, especialmente en tareas de largo horizonte.
- Limitaciones de contexto o idioma: aunque el contexto es de 1.000.000 de tokens, el rendimiento en secuencias extremas puede degradarse; los idiomas soportados no estan listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que ciertos componentes opcionales de Unsloth (como la UI de Unsloth Studio) tienen licencias distintas.
- Caveat para produccion: esta cuantizacion esta pensada para MLX (Apple Silicon); requiere el parche `mlx_qwen4_moe.py` para funcionar con mlx-lm. La cuantizacion de 4 bits puede introducir perdida de calidad respecto al modelo base, aunque la model card muestra una comparativa de KLD sin valores numericos.
- Dependencia de SSD para Engram: la ejecucion con 24 GB de RAM depende de la descarga de n-gram embeddings a SSD, lo que puede afectar la latencia si el almacenamiento es lento.

## Enlaces

- [Hugging Face: unsloth/Qwen4-35B-A3B-MLX-4bit](https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit)
- [Guia de Qwen4 en Unsloth](https://unsloth.ai/docs/models/qwen4)
- [Guia de Engram](https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram)
- [Guia de MTP (decodificacion especulativa)](https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding)
- [Unsloth Desktop](https://unsloth.ai/docs/desktop)
- [Repositorio de Unsloth en GitHub](https://github.com/unslothai/unsloth)
- [Blog de Qwen4-35B-A3B](https://qwen.ai/blog?id=qwen4-35b-a3b)
- [Blog de Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Sitio web de Unsloth](https://unsloth.ai/)
