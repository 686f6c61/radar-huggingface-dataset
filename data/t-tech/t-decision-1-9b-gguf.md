# t-tech/T-Decision-1-9B-GGUF

## Resumen

T-Decision-1-9B es un modelo de decisión desarrollado por t-tech, pensado para tareas de clasificación, selección de opciones, respuestas sí/no con probabilidad y puntuación de respuestas según una rúbrica, en ruso e inglés. Forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida, y esta ficha concreta corresponde a la versión cuantizada en GGUF del modelo base de 9B.

El modelo no es un generador de texto conversacional al uso: su propósito es recibir un contexto junto con una o varias preguntas y devolver una decisión estructurada. Esto lo sitúa en la categoría de modelos de decisión y reranking, útiles para pipelines de enrutamiento, filtrado, evaluación automática y clasificación multietiqueta. La versión GGUF está orientada a despliegue local y a integraciones compatibles con endpoints.

Con 8.953.803.264 parámetros totales y licencia Apache 2.0, el modelo resulta atractivo para producción comercial sin restricciones adicionales de licencia. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks numéricos es limitada en esta ficha, por lo que varios apartados se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión y clasificación; transformer, presumiblemente, sin confirmar) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo con cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información pública detallada sobre la arquitectura interna del modelo base más allá de su naturaleza como modelo de decisión. La model card describe un formato de entrada compuesto por un contexto y una o más preguntas, y un formato de salida que puede ser la selección de una opción, una respuesta sí/no con probabilidad asociada o una puntuación según rúbrica. Esta estructura sugiere un entrenamiento orientado a tareas de clasificación y ranking más que a generación libre.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas como decodificación especulativa o mecanismos de atención alternativos. La evaluación se organiza mediante el T Decision Index, con 52 bancos de benchmarks en ruso y 54 en inglés, agrupados en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política.

## Capacidades

- Selección de opciones: dado un contexto y una pregunta con alternativas, el modelo elige la opción más adecuada.
- Respuestas sí/no con probabilidad: devuelve una decisión binaria acompañada de una probabilidad asociada.
- Puntuación según rúbrica: evalúa respuestas y las puntúa conforme a criterios definidos.
- Clasificación de texto: cubre categorías como emoción, toxicidad, sentimiento, temas sensibles y clasificación de titulares.
- Reranking y relevancia: evaluación de pares de recuperación y ordenación de candidatos.
- Enrutamiento y clasificación de intenciones: útil para decidir la acción o herramienta a invocar.
- Capacidades de visión: la etiqueta `vision` aparece en los tags del repositorio, aunque no se detalla su alcance.
- Soporte multilingüe limitado a ruso e inglés.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.
- Uso conversacional: etiquetado como `conversational`, aunque su función principal es la decisión estructurada.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario y una lista de departamentos o intenciones, y selecciona la opción correcta para derivar la conversación al flujo adecuado.
- Moderación de contenido: clasifica comentarios según toxicidad, temas sensibles o inapropiados, apoyándose en los bancos de evaluación rusos e ingleses documentados en la model card.
- Reranking en sistemas de recuperación: dado un conjunto de documentos candidatos y una consulta, puntúa la relevancia de cada par para reordenar los resultados antes de pasarlos a un generador.
- Evaluación automática de respuestas: puntúa respuestas de otros modelos o de humanos según una rúbrica, útil en pipelines de control de calidad y evaluación de asistentes.
- Análisis de sentimiento y emoción en redes sociales: clasifica publicaciones y comentarios en ruso o inglés según categorías emocionales e intensidad, con aplicación en monitorización de marca.
- Filtrado de PII y datos sensibles: detección y clasificación de información personal en textos antes de almacenarlos o enviarlos a otros servicios.
- Clasificación de documentos legales o médicos: selección de categorías en dominios especializados como LegalBench-RU o los bancos RuMed, para triaje y organización documental.
- Decisión de invocación de herramientas: en un agente, el modelo evalúa si debe llamar a una herramienta y cuál, actuando como capa de decisión previa a la ejecución.

## Benchmarks y rendimiento

La model card describe el T Decision Index, compuesto por 52 bancos en ruso y 54 en inglés, con puntuaciones en escala 0-100. Sin embargo, no se incluyen en la información proporcionada los resultados numéricos obtenidos por el modelo en dichos bancos ni comparaciones con otros modelos.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de ~9B parámetros, las cuantizaciones GGUF típicas suelen requerir aproximadamente 6-7 GB en Q4, 10-12 GB en Q8 y en torno a 18 GB en FP16, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor. Para cuantizaciones ligeras, una RTX 4090 o RTX 3090 con 24 GB debería ser suficiente; para FP16, se recomienda A100 40 GB o H100.
- Cabe en GPU de consumo: probablemente sí en cuantizaciones Q4 y Q5 en GPUs con 8-12 GB, si bien no hay confirmación oficial.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere integración con plataformas de endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos en la documentación proporcionada. La familia T-Decision-1 incluye cinco tamaños según la model card, pero no se detallan sus nombres ni especificaciones.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| T-Decision-1-9B-GGUF | 8.953.803.264 | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Alternativas de clasificación/reranking | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en tareas de decisión y clasificación; no debe esperarse de él una generación de texto libre de alta calidad.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- La model card advierte explícitamente que los usuarios son responsables de cualquier entrenamiento adicional y supervisión necesarios para que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae enteramente en quien lo despliega.
- Riesgo de sesgos y alucinaciones inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- No se especifican limitaciones de longitud de contexto, lo que dificulta planificar su uso en documentos largos.
- La versión GGUF es una cuantización; puede presentar degradación de precisión respecto al modelo base en tareas sensibles.
- Licencia Apache 2.0 permite uso comercial, pero no exime de las obligaciones de supervisión ética indicadas por el autor.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/t-tech/T-Decision-1-9B-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-9B
