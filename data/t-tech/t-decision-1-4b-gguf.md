# t-tech/T-Decision-1-4B-GGUF

## Resumen

T-Decision-1 es una familia de modelos de decisión desarrollada por t-tech, diseñada específicamente para tareas de clasificación, selección de opciones y puntuación de respuestas en ruso e inglés. A diferencia de los modelos generativos convencionales, el modelo recibe un contexto y una o varias preguntas, y devuelve una opción seleccionada, una respuesta sí/no con probabilidad asociada, o una puntuación según una rúbrica. La familia consta de cinco tamaños que comparten el mismo formato de entrada y salida, lo que facilita la sustitución entre variantes según los requisitos de latencia y coste.

La versión aquí descrita es la cuantización GGUF del modelo base de aproximadamente 4.841 millones de parámetros (4B), publicada con licencia Apache 2.0. El modelo está orientado a tareas de enrutamiento, reranking, clasificación y evaluación de respuestas, con soporte declarado para visión y etiquetas de compatibilidad con endpoints conversacionales.

Su relevancia actual radica en la creciente demanda de modelos especializados en decisiones estructuradas dentro de pipelines de agentes y sistemas RAG, donde un modelo generativo grande no es eficiente para tareas de selección binaria o ranking. La cuantización GGUF con imatrix permite desplegar el modelo en hardware de consumo, algo relevante para equipos que necesitan evaluar o integrar este tipo de modelos sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones GGUF; niveles especificos no disponibles) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 19,3 GB); el modelo base usa safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base es t-tech/T-Decision-1-4B, del que esta version es una cuantizacion GGUF con imatrix. La model card no especifica si se trata de un transformer denso, un modelo con atencion lineal, una arquitectura hibrida o cualquier otra variante, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal declarada por el autor no es arquitectonica sino de formato: un unico esquema de entrada (contexto mas una o varias preguntas) y salida (opcion seleccionada, probabilidad si/no o puntuacion de rubrica) compartido por los cinco tamanos de la familia. La evaluacion se organiza en el llamado T Decision Index, con 52 bancos para ruso y 54 para ingles, agrupados en ocho categorias: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificacion, recuperacion y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y politica.

## Capacidades

- Clasificacion y seleccion de opciones: dado un contexto y una pregunta con opciones, el modelo selecciona la mas adecuada.
- Respuestas si/no con probabilidad: devuelve una decision binaria acompanada de una probabilidad asociada.
- Puntuacion por rubrica: evalua una respuesta segun criterios definidos y asigna una puntuacion.
- Reranking: ordenacion de candidatos por relevancia, segun la categoria "retrieval and relevance" del indice de evaluacion.
- Enrutamiento y clasificacion: categorizacion de consultas o intenciones, util en sistemas de routing.
- Soporte de vision: la etiqueta "vision" aparece en los tags del repositorio, aunque no se detallan las capacidades visuales concretas.
- Capacidades multilingues limitadas a ruso e ingles.
- Formato conversacional y compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso mas alla de las tareas de decision descritas.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: el modelo clasifica la intencion del usuario y la dirige al departamento o flujo adecuado, aprovechando su capacidad de seleccion de opciones sobre contextos conversacionales.
- Reranking en pipelines RAG: dado un conjunto de documentos recuperados y una consulta, el modelo puntua y reordena los candidatos por relevancia, mejorando la precision del contexto entregado al modelo generativo final.
- Moderacion de contenido en ruso e ingles: clasificacion de toxicidad, temas sensibles o inapropiados, apoyandose en los bancos de evaluacion de toxicidad y temas sensibles incluidos en el indice.
- Evaluacion automatica de respuestas de LLM: puntuacion por rubrica de salidas generadas, util para construir sistemas de evaluacion y control de calidad en produccion.
- Clasificacion de resenas y sentimiento: analisis de opiniones de usuarios en ruso (resenas de restaurantes, productos, peliculas) para extraer sentimiento y categorias.
- Deteccion de PII y datos sensibles: clasificacion token a token para identificar informacion personal en textos, segun el banco PII token BIO del indice de evaluacion.
- Filtrado de candidatos en busqueda empresarial: seleccion de pares pregunta-respuesta o consulta-documento relevantes antes de un paso de generacion costoso.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe la composicion del T Decision Index (52 bancos en ruso, 54 en ingles, escala 0-100) pero no incluye las puntuaciones obtenidas por este modelo ni por las otras variantes de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.841 millones de parametros, las necesidades dependen de la cuantizacion. En Q4_K_M se situaria aproximadamente en 3-4 GB; en Q8_0 en torno a 5-6 GB; en FP16 unos 9,7 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados por el autor.
- GPU recomendadas: para cuantizaciones ligeras, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para FP16 se recomienda una RTX 4090 (24 GB) o una A100/H100 en entornos de servidor.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones GGUF habituales (Q4, Q5, Q6) cabe en GPUs de 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. Para el modelo base en safetensors, vLLM o TGI serian las opciones naturales, aunque no se confirma compatibilidad explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos directamente comparables en la documentacion proporcionada. La categoria de modelos de decision especializados en ruso e ingles con formato unificado de clasificacion, si/no y puntuacion por rubrica es poco comun, y el autor no ofrece comparaciones con alternativas en la model card. Se indica por tanto "no disponible" para esta seccion.

## Limitaciones y advertencias

- El autor advierte explicitamente que los usuarios son responsables de cualquier entrenamiento adicional y supervision necesaria para que las respuestas cumplan estandares eticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Cobertura linguistica limitada a ruso e ingles; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion y de decisiones incorrectas en contextos ambiguos, especialmente en tareas de clasificacion con categorias solapadas.
- No se detallan sesgos conocidos ni se publican analisis de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no cubiertos por su indice de evaluacion.
- Al ser una cuantizacion GGUF, puede existir una perdida de precision respecto al modelo base en tareas sensibles a cambios numericos, aunque no se cuantifica en la documentacion.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en escenarios con contextos largos.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/t-tech/T-Decision-1-4B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
