# SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx

## Resumen

SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx es una redistribucion cuantizada en formato MLX del modelo huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated, que a su vez es una version "abliterated" (con las direcciones de rechazo suprimidas mediante edicion de pesos) del Gemma 4 26B A4B de Google. El modelo original es un transformer multimodal de tipo Mixture of Experts (MoE), con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, capaz de procesar entradas de imagen y texto. Esta variante concreta la publica el usuario SceneWorks para su uso con la libreria mlx-llm dentro de su propio stack de inferencia.

La relevancia de esta ficha es doble. Por un lado, documenta un caso tipico de la cadena de derivaciones que rodea a los modelos abiertos: modelo oficial, version abliterated de la comunidad y cuantizacion propietaria en MLX. Por otro, advierte de que los pesos solo son legibles por el software mlx-llm de SceneWorks, lo que limita su portabilidad a otros runners MLX convencionales.

El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no incluye model card detallada mas alla de la receta de cuantizacion. Toda la informacion tecnica sobre el modelo subyacente (arquitectura, entrenamiento, benchmarks) no esta disponible en la informacion proporcionada y se marca como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, segun modelo base Gemma 4 26B A4B |
| Parametros totales | 26 mil millones (segun denominacion del modelo base) |
| Parametros activos | aproximadamente 4 mil millones por token (segun denominacion "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (proyecciones del decoder y bancos de expertos MoE en 4 bits, embedding de tokens en 8 bits, vision encoder/proyector/router/norms en bf16); q8 (grupos afines MLX de 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (grupos afines de 64, lectura por mlx-llm) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo Mixture of Experts con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, disenado para tareas image-text-to-text. Incluye un codificador de vision, un proyector vision-lenguaje y un decoder MoE. La variante huihui-ai aplica la tecnica de "abliteration", que consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo responde a solicitudes que el modelo original declinaria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La capa especifica de SceneWorks es puramente de cuantizacion y empaquetado. Segun la model card, q4 usa proyecciones del decoder y bancos de expertos en 4 bits, embedding de tokens (y cabeza de salida no atada, si existe) en 8 bits, y mantiene en bf16 el codificador de vision, el proyector, el router, las normas y los escalares. Cada carpeta incluye un SOURCE_REVISION.json con la receta y un DIFFERENCES_FROM_OFFICIAL.json que enumera cada tensor en el que la fuente difiere de la release oficial de Google (google/gemma-4-26B-A4B-it); segun el autor, ninguna de esas diferencias afecta al codificador de vision, al proyector ni al embedding de tokens, lo que implica que las modificaciones de la version abliterated se concentran en el decoder.

## Capacidades

- Generacion de texto y razonamiento en el decoder MoE del modelo base.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto con texto (pipeline declarado en Hugging Face).
- Conversacion multi-turno con plantilla instruct (sufijo "it" en el modelo base).
- Capacidad multilingue: no disponible en detalle, aunque el modelo base Gemma suele cubrir varios idiomas; no confirmado en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking o razonamiento extendido: no disponible.
- Audio: no disponible.
- Efecto de la abliteration: el modelo evita los rechazos tipicos del modelo alineado, lo que amplia el rango de respuestas pero elimina barreras de seguridad.

## Casos de uso

- Investigacion sobre alineacion y rechazo: comparar las respuestas del modelo abliterated con las del Gemma 4 original para estudiar donde y como se manifiesta la negativa a responder, usando el diff de tensores incluido en el repositorio.
- Prototipado local en Apple Silicon: al estar en formato MLX, el modelo se puede cargar con mlx-llm en un Mac con memoria unificada suficiente, lo que permite experimentar con un MoE de 26B sin GPU dedicada.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas combinando vision y lenguaje en una sola pasada.
- Generacion de codigo y asistencia tecnica en entornos controlados: el decoder de 4B activos mantiene un coste de inferencia bajo por token, adecuado para autocompletado o generacion de scripts en herramientas internas.
- Analisis de contenido sin filtros para moderacion: usar el modelo para generar respuestas "sin restricciones" que luego un clasificador externo etiquete, como parte de un pipeline de evaluacion de seguridad.
- Despliegue en pipelines de SceneWorks: integracion directa con la libreria mlx-llm del autor para tareas de inferencia multimodal dentro de su stack, sin necesidad de conversion adicional.
- Experimentacion con cuantizacion q4 frente a q8: comparar calidad y velocidad entre ambas variantes en el mismo hardware para decidir el compromiso adecuado en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas multimodales, y el repositorio no aporta comparaciones con el modelo oficial ni con la version abliterated sin cuantizar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, un MoE de 26B en q4 ocupa del orden de 13-15 GB de pesos, y en q8 del orden de 26-28 GB, aunque estas cifras no las confirma el autor y dependen de la mezcla exacta de precisiones (embedding en 8 bits, vision encoder en bf16).
- GPU recomendadas: no disponible. El formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); no se garantiza su carga en CUDA.
- Compatibilidad con GPU de consumo: en Mac con memoria unificada de 16 GB o mas podria caber la variante q4, y de 32 GB o mas la q8, segun las estimaciones anteriores; no confirmado por el autor.
- Opciones de despliegue: exclusivamente mlx-llm de SceneWorks segun la model card; otros runners MLX pueden no cargar los grupos afines de 64 tal como estan empaquetados. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx | 26B totales / ~4B activos | no disponible | Apache-2.0 | MLX safetensors | Cuantizado q4/q8, solo mlx-llm |
| huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated | 26B totales / ~4B activos | no disponible | Apache-2.0 | safetensors | Version abliterated sin cuantizar, base directa |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | Gemma (terminos propios, no Apache-2.0) | safetensors | Modelo oficial alineado, con filtros de rechazo |

La comparacion con otros MoE multimodales de tamano similar (por ejemplo, variantes de Qwen o Mixtral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina las barreras de rechazo del modelo alineado: el modelo puede generar contenido danino, ilegal o inseguro sin filtros. No es apto para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que cuantifiquen la fiabilidad del modelo, y la edicion de pesos puede degradar capacidades de razonamiento y factualidad respecto al original.
- Portabilidad limitada: los pesos solo los lee mlx-llm de SceneWorks; otros runners MLX convencionales pueden fallar al cargar los grupos afines de 64.
- Licencia: Apache-2.0 en este repositorio, pero el modelo base de Google se distribuye bajo terminos Gemma, que imponen restricciones de uso adicionales; conviene revisar la compatibilidad antes de un uso comercial.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del ingles o de los idiomas cubiertos por el modelo base.
- Sin benchmarks ni evaluaciones de seguridad publicadas: cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por la comunidad.
- Contexto maximo no disponible: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Fecha de creacion en 2026-12-07: el repositorio es muy reciente y puede sufrir cambios o retiradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/gemma-4-26b-a4b-it-abliterated-mlx
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated
- Revision concreta del modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated/tree/bfa658000df7d734e0946595ab832abb7e34b1be
- Modelo oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Libreria mlx-llm de SceneWorks: no disponible como enlace directo en la informacion proporcionada.
