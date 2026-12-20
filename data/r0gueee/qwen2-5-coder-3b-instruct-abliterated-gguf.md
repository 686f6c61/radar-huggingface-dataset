# R0GUEEE/Qwen2.5-Coder-3B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-Coder-3B-Instruct-abliterated-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje especializado en codigo de 3.085.938.688 parametros, derivado de Qwen2.5-Coder-3B-Instruct mediante la tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y cuantizado por bartowski con llama.cpp (release b4058) usando el metodo imatrix. El repositorio lo publica el usuario R0GUEEE y el modelo base es huihui-ai/Qwen2.5-Coder-3B-Instruct-abliterated.

El modelo resuelve tareas de generacion de codigo, chat tecnico y asistencia conversacional en un tamano que cabe en GPUs de consumo. Su relevancia radica en que ofrece una variante sin censura ("uncensored") de un modelo de codigo pequeno, distribuida en multiples niveles de cuantizacion (desde f16 de 6,18 GB hasta IQ4_XS de 1,74 GB), lo que facilita el despliegue local en entornos con recursos limitados.

La ficha se basa exclusivamente en los metadatos del Hub y la model card proporcionada; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder; detalles de capas y atencion no disponibles) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | f16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_K_S, Q4_0, Q4_0_8_8, Q4_0_4_8, Q4_0_4_4, Q3_K_XL, IQ4_XS, Q3_K_L |
| Idiomas soportados | en |
| Licencia | qwen-research (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp b4058 e imatrix) |

## Arquitectura y entrenamiento

El modelo es una adaptacion "abliterated" de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2.5-Coder orientado a generacion de codigo y chat tecnico. La abliteration consiste en identificar y suprimir las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder determinados contenidos. El proceso lo realiza huihui-ai sobre el modelo instruct original.

La cuantizacion la realiza bartowski con llama.cpp (release b4058) empleando el metodo imatrix con un dataset de calibracion publicado en un gist. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la propia abliteration y la cuantizacion imatrix.

## Capacidades

- Generacion de texto y codigo en ingles, con formato de chat basado en etiquetas `im_start`/`im_end`.
- Asistencia conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento tecnico y resolucion de problemas de programacion propios de la familia Qwen2.5-Coder.
- Comportamiento "uncensored": la abliteration reduce los rechazos ante peticiones que el modelo original filtraria.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistencia de programacion local: el modelo puede generar y completar codigo en ingles dentro de un IDE o terminal, ejecutandose con llama.cpp u Ollama en una GPU de consumo gracias a sus cuantizaciones de 1,74 a 2,61 GB.
- Chat tecnico sin filtros en entornos de investigacion: la variante abliterated permite estudiar el comportamiento del modelo ante peticiones que el original rechazaria, util en analisis de seguridad y red teaming.
- Prototipado rapido de aplicaciones de codigo: con la cuantizacion Q4_K_M (1,93 GB) se puede desplegar un asistente de codigo en portatiles o estaciones con poca VRAM.
- Generacion de scripts y automatizacion: el modelo puede producir scripts de shell, Python o configuraciones a partir de descripciones en ingles, integrándose en pipelines locales de CI.
- Educacion y aprendizaje de programacion: sirve como tutor de codigo en ingles en entornos sin conexion, con latencia baja al ejecutarse en local.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 17 variantes (f16 a Q3_K_L) que permiten medir el impacto de la cuantizacion en calidad y velocidad sobre una misma tarea de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para Q4_K_M (1,93 GB de pesos) y hasta unos 7 GB para f16 (6,18 GB de pesos), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio (mencionado en la model card), Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: las variantes Q4_0_8_8, Q4_0_4_8 y Q4_0_4_4 estan optimizadas para ARM (requieren soporte sve o i8mm) y no deben usarse en Mac ni Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct-abliterated-GGUF (este) | 3,09 B | no disponible | qwen-research | GGUF en Hub | Variante abliterated, 17 cuantizaciones |
| Qwen2.5-Coder-3B-Instruct (original) | 3,09 B | no disponible | qwen-research | Hub (safetensors y GGUF) | Modelo oficial con filtros de seguridad |
| huihui-ai/Qwen2.5-Coder-3B-Instruct-abliterated | 3,09 B | no disponible | qwen-research | Hub (safetensors) | Modelo base de esta cuantizacion |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | no disponible | qwen-research | Hub | Version menor, menos capacidad de codigo |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido que el original bloquearia; no es adecuado para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente a un modelo de 3B parametros, especialmente en tareas de codigo complejas o contextos largos.
- Idioma limitado a ingles segun los metadatos; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos completos antes de cualquier despliegue en produccion.
- Longitud de contexto no documentada en la informacion disponible; no asumir ventanas largas sin verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Las cuantizaciones Q4_0_8_8, Q4_0_4_8 y Q4_0_4_4 solo funcionan en ARM con sve o i8mm; no usar en Mac ni Windows.
- El tamano del repo (49,3 GB) incluye todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/R0GUEEE/Qwen2.5-Coder-3B-Instruct-abliterated-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Qwen2.5-Coder-3B-Instruct-abliterated
- Repositorio de cuantizaciones de bartowski: https://huggingface.co/bartowski/Qwen2.5-Coder-3B-Instruct-abliterated-GGUF
- Licencia: https://huggingface.co/huihui-ai/Qwen2.5-Coder-3B-Instruct-abliterate/blob/main/LICENSE
- llama.cpp (release b4058): https://github.com/ggerganov/llama.cpp/releases/tag/b4058
- Dataset de calibracion imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- LM Studio: https://lmstudio.ai/
