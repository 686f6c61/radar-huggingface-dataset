# zai-org/GLM-5.4

## Resumen

GLM-5.4 es un modelo multimodal de generación de texto a partir de texto e imagen desarrollado por zai-org (Z.ai). Se presenta como el primer modelo insignia de la familia construido sobre la arquitectura Loop Transformer, que el autor describe como capaz de alcanzar niveles de inteligencia comparables a modelos de entre 2 y 3 billones de parámetros con un total de 753.985.860.610 parámetros en pesos. El modelo está orientado a lo que el autor denomina "Generalized Coding", esto es, usar el código como base para resolver un rango más amplio de tareas.

La relevancia inmediata del modelo está en su arquitectura: introduce el tipo de módulo `glm_loop` en la librería `transformers`, lo que lo convierte en una referencia temprana para evaluar Loop Transformers en producción. El repositorio de pesos ocupa 780,3 GB y se distribuye en safetensors con formato de cuantización mxfp8, lo que condiciona fuertemente los requisitos de hardware.

La model card está mayoritariamente orientada a la descripción del modelo y a los frameworks de despliegue (SGLang, vLLM, TokenSpeed y Transformers); no incluye datos detallados de entrenamiento, contexto ni resultados de benchmarks, por lo que esos campos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (`glm_loop`) |
| Parametros totales | 753.985.860.610 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (etiqueta del repositorio) |
| Idiomas soportados | ingles (en), chino (zh); el tag del repositorio incluye tambien arabe (ar) |
| Licencia | other (licencia personalizada, no estandar) |
| Formato de pesos | safetensors |
| Modalidades de entrada | texto e imagen (pipeline: image-text-to-text) |
| Libreria | transformers |
| Tamano del repositorio | 780,3 GB |
| Descargas / likes | 23.342 descargas, 1.453 likes (a 31 de diciembre de 2026) |

## Arquitectura y entrenamiento

GLM-5.4 se basa en la arquitectura Loop Transformer, identificada en el repositorio con el tipo de módulo `glm_loop` disponible en la librería `transformers`. Según la model card, esta arquitectura es la que le permite al modelo alcanzar niveles de rendimiento comparables a modelos de 2 a 3 billones de parámetros, lo que sugiere un esquema de reutilización de capas o iteración de bloques que reduce el coste paramétrico respecto a un transformer denso convencional. No se detalla el número de iteraciones del bucle, la composición interna de los bloques ni si hay componentes MoE (el Hub no expone parámetros activos).

No hay información disponible en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se describe el proceso de entrenamiento multimodal pese a que el pipeline declarado es image-text-to-text. El informe técnico de referencia, "GLM-5: from Vibe Coding to Agentic Engineering" (arXiv:2602.15763, 2026), es el documento donde presumiblemente se recogen estos detalles, pero su contenido no se incluye en la información proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes como entrada junto con texto.
- Enfoque en codigo ("Generalized Coding"): el autor lo presenta como base para resolver tareas de codigo y tareas generales auxiliares.
- Capacidades agente: el informe tecnico de la familia se titula "from Vibe Coding to Agentic Engineering", lo que apunta a uso en flujos agente; no obstante, la model card no detalla soporte concreto de tool calling ni de function calling.
- Multi-turno conversacional (pipeline `conversational` en los tags del repositorio).
- Despliegue en motores de inferencia de alto rendimiento: SGLang, vLLM, TokenSpeed y Transformers.

## Casos de uso

- Generacion y refactorizacion de codigo asistida: el modelo esta disenado en torno a la idea de "Generalized Coding", por lo que su uso natural es la asistencia a programacion (generacion, explicacion y correccion de codigo) en entornos de desarrollo. El soporte de los motores vLLM y SGLang permite servirlo como endpoint compatible con formatos de chat para IDE o CLI.
- Analisis de capturas y diagramas tecnicos: al ser un modelo image-text-to-text, puede recibir capturas de errores, esquemas de arquitectura o pantallas de interfaz junto con una pregunta en texto y devolver una explicacion o un parche de codigo.
- Automatizacion de tareas de agente: los tags `conversational` y `eval-results` y el enfoque "Agentic Engineering" del informe tecnico apuntan a su uso como cerebro de agentes que encadenan pasos; en la practica se integraria mediante API local servida por vLLM o SGLang con el bucle de agente gestionado por el orquestador externo.
- Soporte bilingue ingles-chino: para equipos con documentacion o usuarios en ambos idiomas, el modelo cubre las dos lenguas declaradas; el tag `ar` indica cobertura adicional de arabe aunque la model card solo declara en y zh.
- Evaluacion e investigacion de Loop Transformers: al ser el primer modelo insignia de la familia con esta arquitectura y estar integrado en `transformers` como `glm_loop`, es un objeto de estudio para comparar eficiencia de parametros frente a transformers densos de 2-3 billones.
- Despliegue on-premise con cuantizacion mxfp8: el repositorio ya se publica en formato mxfp8 con safetensors, lo que facilita servirlo en infraestructura propia con GPU de nueva generacion que soporten ese formato, sin pasar por un proceso de cuantizacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos; el repositorio únicamente lleva la etiqueta `eval-results` sin datos asociados en la informacion proporcionada.

## Requisitos de hardware

- Los pesos completos suman 753.985.860.610 parametros y el repositorio ocupa 780,3 GB; servir el modelo sin cuantizacion adicional exige un multiplo de ese espacio en VRAM/HBM, muy por encima de cualquier GPU de consumo.
- Se publica en formato mxfp8, que reduce el espacio teórico de pesos a aproximadamente 1 byte por parámetro (unos 754 GB), aunque el tamaño real del repositorio (780,3 GB) sugiere que conviven varios artefactos adyacentes. No hay datos en la informacion disponible sobre una variante GGUF o int4 reducida.
- GPU recomendadas: no disponibles de forma explícita; por volumen de pesos, el despliegue realista se plantea sobre nodos multi-GPU de centro de datos (clase H100/B200 o equivalente) con agregación de memoria.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de estaciones de trabajo single-GPU convencionales dado el tamaño de pesos.
- Opciones de despliegue documentadas en la model card: SGLang, vLLM, TokenSpeed y Transformers (SGLang y vLLM con recetas propias; TokenSpeed con receta de modelo; Transformers con la documentación de `glm_loop`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos en la informacion proporcionada para comparar GLM-5.4 con alternativas concretas en parametros, contexto, rendimiento o licencia: la model card no cita modelos rivales ni incluye cifras de benchmarks. La única referencia cualitativa del autor es que el modelo alcanza "niveles de inteligencia comparables a modelos de 2T-3T parametros", sin nombrar cuáles ni aportar métricas que permitan verificar la comparación.

## Limitaciones y advertencias

- Licencia `other` (personalizada): no es una licencia open source estándar; antes de uso comercial hay que revisar los términos exactos del repositorio, que no se detallan en la información disponible.
- Riesgo de alucinación: no hay datos de evaluación publicados en la model card que permitan acotar la tasa de alucinación; debe tratarse con las precauciones habituales en tareas sensibles.
- Idiomas: la model card declara únicamente ingles y chino (los tags añaden arabe); no hay evidencia de rendimiento en castellano, por lo que su uso en español requeriría evaluación propia.
- Longitud de contexto no disponible: sin dato oficial de ventana, no conviene asumir contextos largos en producción sin medirlo.
- Despliegue exigente: 780,3 GB de repositorio descartan entornos de GPU de consumo y obligan a infraestructura de centro de datos, con el coste asociado.
- Arquitectura nueva (`glm_loop`): el soporte en motores de inferencia está documentado, pero al ser una arquitectura reciente el ecosistema de optimizaciones (cuantizaciones, kernels) puede ser más limitado que en transformers convencionales.
- Sesgos: no hay información disponible sobre sesgos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/zai-org/GLM-5.4
- Blog del modelo: https://z.ai/blog/glm-5.4
- Informe técnico (arXiv): https://arxiv.org/abs/2602.15763
- Documentación de API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Repositorio de la familia GLM-5: https://github.com/zai-org/GLM-5
- Receta de SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Receta de vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación de Transformers (`glm_loop`): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Comunidad Discord: https://discord.gg/QR7SARHRxK
