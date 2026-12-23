# Xylolabs/LegoReview-35B-A3B-MLX-8bit

## Resumen

LegoReview-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para el framework MLX de Apple del modelo Lego-X/LegoReview-35B-A3B, publicada por Xylolabs. Se trata de un modelo de generacion de texto orientado a revision de codigo, derivado de una arquitectura MoE (mixture of experts) con 35B parametros totales y 3B activos, segun indica el propio nombre del modelo. La cuantizacion usa grupos afines de 64 pesos para el modelo de lenguaje, mientras que la torre de vision se mantiene en BF16.

La relevancia de esta ficha radica en que ofrece una version ejecutable en hardware Apple Silicon (Mac con chip M-series) de un modelo especializado en code review, con licencia Apache 2.0 que permite uso comercial. El repositorio ocupa 37,7 GB, coherente con una cuantizacion de 8 bits de un modelo MoE de 35B parametros mas la torre de vision en BF16.

Se trata de un modelo con muy poca traccion en el momento de la consulta (20 descargas, 0 likes), por lo que la informacion disponible es limitada y procede casi exclusivamente de la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tag `qwen3_5_moe`; transformer con mezcla de expertos |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (grupos afines de 64 pesos); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Lego-X/LegoReview-35B-A3B, un modelo MoE identificado con la arquitectura `qwen3_5_moe` en los tags de Hugging Face. Esto sugiere que deriva de la familia Qwen 3.5 MoE, con 35B parametros totales y 3B activos por token, aunque no se dispone de detalles verificados sobre la configuracion exacta de capas, numero de expertos ni dimensiones del modelo.

La model card de esta version cuantizada no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta es el esquema de cuantizacion: pesos del modelo de lenguaje cuantizados a 8 bits con grupos afines de 64 pesos, y torre de vision mantenida en BF16 para preservar precision en la parte multimodal. El modelo base parece incluir capacidad de vision, dado que la cuantizacion menciona explicitamente una torre de vision.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Revision de codigo (`code-review` como tag principal), presumiblemente su especialidad.
- Capacidad multimodal de vision: la model card menciona una torre de vision en BF16, lo que implica soporte de entrada de imagenes, aunque no se detallan las tareas concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Revision automatizada de pull requests: el modelo puede integrarse en un pipeline de CI/CD que analice diffs de codigo y genere comentarios de revision. Su especializacion en code review lo hace adecuado para este flujo, aunque no se dispone de datos de rendimiento que lo confirmen.
- Asistente de revision en IDE local: al ser una cuantizacion MLX de 8 bits, puede ejecutarse en un Mac con Apple Silicon, permitiendo revision de codigo sin enviar codigo propietario a servicios en la nube.
- Analisis de capturas de pantalla de errores o interfaces: la presencia de torre de vision permite procesar imagenes junto con texto, util para diagnosticar fallos a partir de capturas.
- Generacion de informes de calidad de codigo: el modelo puede resumir hallazgos de revision en lenguaje natural para equipos de desarrollo.
- Chat tecnico conversacional: el tag `conversational` sugiere uso en conversaciones multi-turno sobre codigo y revisiones.
- Prototipado de herramientas de revision en entornos de investigacion: con licencia Apache 2.0 y pesos abiertos, es adecuado para experimentar con tecnicas de evaluacion de codigo sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 37,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos completos en 8 bits.
- Hardware objetivo: chips Apple Silicon (M-series) con MLX. No se especifica el minimo, pero 37,7 GB de pesos exige configuraciones de 48 GB o superiores (por ejemplo, Mac Studio o MacBook Pro con M-series Max/Ultra de 48 GB o mas).
- GPU NVIDIA: no aplicable de forma nativa, ya que el formato es MLX; requeriria conversion.
- Opciones de despliegue: libreria MLX (mlx-lm y ecosistema MLX de Apple). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LegoReview-35B-A3B-MLX-8bit | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion 8-bit para Apple Silicon |
| Lego-X/LegoReview-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Modelos Qwen 3.5 MoE | no disponible | no disponible | no disponible | no disponible | Familia de origen inferida por el tag `qwen3_5_moe` |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion muy escasa: la model card solo documenta el proceso de cuantizacion; no hay datos de entrenamiento, benchmarks ni evaluaciones.
- El modelo tiene 20 descargas y 0 likes, por lo que no ha sido validado por la comunidad.
- La cuantizacion a 8 bits puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento o generacion de codigo complejo; no se aportan mediciones de esta perdida.
- Riesgo de alucinacion: no evaluado ni documentado.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano.
- Longitud de contexto: no disponible, lo que dificulta planificar su uso en revisiones de ficheros grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio por los cambios introducidos en la cuantizacion.
- Dependencia de hardware Apple Silicon: el formato MLX limita el despliegue a entornos Apple, salvo conversion previa.
- El modelo parece incluir vision, pero no se documentan capacidades ni limites de la torre de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-8bit/blob/main/LICENSE
- NOTICE de cambios: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-8bit/blob/main/NOTICE
