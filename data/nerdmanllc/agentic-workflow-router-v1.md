# NerdManLLC/agentic-workflow-router-v1

## Resumen

`agentic-workflow-router-v1` es un clasificador de texto de etiqueta única (5 clases) desarrollado por NerdMan LLC, una consultora estadounidense de arquitectura de IA y flujos agénticos con sede en West Allis, Wisconsin. Se trata de un ajuste fino de `distilbert/distilbert-base-uncased` que, a partir de una petición empresarial redactada en inglés, predice qué patrón de arquitectura de IA es el más adecuado: RAG sobre base de conocimiento, orquestación de herramientas, automatización determinista, especialista ajustado o flujo con aprobación humana.

Con unos 67 millones de parámetros y un repositorio de 0,3 GB, el modelo está pensado para funcionar en CPU con latencias de milisegundos, lo que lo convierte en una pieza de triaje de primer paso para formularios de admisión, talleres de estrategia de IA y pipelines de diseño de soluciones. Su relevancia actual radica en que la mayoría de las decisiones de arquitectura en proyectos empresariales se toman a partir de texto libre en una fase temprana, y este clasificador ofrece una vía barata y determinista de encaminar cada solicitud al patrón correcto antes de invocar modelos generativos de mayor coste.

El modelo se publicó el 22 de diciembre de 2026, cuenta con licencia Apache-2.0, soporta únicamente inglés y está entrenado sobre el conjunto de evaluación publicado por el propio autor, `NerdManLLC/enterprise-agentic-eval-suite`. La model card documenta una precisión de 0,9821 y un macro-F1 de 0,9826 sobre un conjunto de test estrictamente reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, base destilada de BERT) |
| Parametros totales | 66.957.317 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (DistilBERT base admite 512 tokens como maximo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio de 0,3 GB, compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert/distilbert-base-uncased`, un encoder de 66,9 millones de parámetros obtenido por destilación de BERT base. La tarea de salida es clasificación de texto en 5 clases mediante la cabeza de clasificación estándar de `transformers`: `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` y `human_in_the_loop`.

El entrenamiento partió del checkpoint base y se ejecutó durante 6 épocas, con el checkpoint final seleccionado por macro-F1 en validación en la época 4. La model card indica que el conjunto de test se mantuvo estrictamente reservado, sin uso para entrenamiento ni selección del modelo. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de técnicas de alineación como RLHF o DPO; es un ajuste fino supervisado de clasificación. El corpus de entrenamiento y evaluación procede de `NerdManLLC/enterprise-agentic-eval-suite`.

Una elección técnica destacable es el sesgo de diseño hacia la velocidad: al partir de una base destilada de 67 millones de parámetros, la inferencia se resuelve en CPU y con latencias de milisegundos, lo que permite aplicar el router como preprocesado en cada petición de entrada sin cuello de botella.

## Capacidades

- Clasificación de texto en 5 patrones de arquitectura de IA empresarial a partir de peticiones en inglés.
- Identificación de señales asociadas a cada patrón, por ejemplo: consulta de documentación con cita de fuente (`rag_knowledge_base`), planificación y llamadas a varios sistemas o herramientas (`agentic_tool_use`), ETL programado o reglas fijas (`workflow_automation`), clasificación, extracción o normalización de alto volumen (`fine_tuned_specialist`) y decisiones de alto riesgo que requieren aprobación humana (`human_in_the_loop`).
- Inferencia sobre CPU sin GPU, con coste computacional reducido.
- Integración como paso de triaje previo a un pipeline generativo que invoque después un LLM, un sistema RAG o un orquestador de agentes.
- Compatibilidad con `transformers`, `text-embeddings-inference` y endpoints compatibles del Hub.
- No dispone de capacidades generativas, de tool calling, de razonamiento multi-paso ni de visión o audio: es un modelo de clasificación single-label.

## Casos de uso

- Triage de solicitudes en formularios de admisión de proyectos de IA: el modelo lee la petición en inglés y decide en milisegundos si debe encaminarse a un sistema RAG, a un automatismo, a un agente o a un flujo con aprobación, evitando análisis manual preliminar.
- Talleres de estrategia de IA y consultoría: se procesan las cientos de peticiones recogidas durante el descubrimiento y se agrupan automáticamente por patrón arquitectónico para priorizar el roadmap.
- Automatización determinista de integraciones: las peticiones del tipo «exporta oportunidades cerradas de Salesforce, convierte a CSV y súbalo por SFTP cada noche» se detectan como `workflow_automation` y se derivan a un motor de reglas o a un flujo de trabajo programado, sin coste de un LLM generativo.
- Clasificación de alta volumen previa a otro modelo: solicitudes de normalización de títulos de puesto o de extracción de datos de currículums se encaminan a un especialista ajustado, lo que evita enviar cientos de miles de registros a un modelo grande.
- Control de riesgos en flujos legales o financieros: la detección de `human_in_the_loop` en peticiones que mencionan aprobaciones de cumplimiento o cartas de denegación de préstamos permite activar automáticamente un gate de revisión humana antes de ejecutar cualquier acción.
- Enrutado en asistentes corporativos con varios backends: el router decide por petición entre una consulta a base documental, una llamada a APIs internas o una automatización, reduciendo el número de llamadas a modelos generativos y el coste por interacción.
- Construcción de pipelines de diseño de soluciones: como paso previo a la generación de propuestas técnicas, el resultado de la clasificación sirve de contexto estructurado para que un LLM redacte el diseño correspondiente al patrón detectado.

## Benchmarks y rendimiento

Los datos de evaluación proceden de un conjunto de test reservado de 56 ejemplos, no del entrenamiento ni de la selección del checkpoint.

| Metrica | Conjunto de test reservado |
|---|---|
| Accuracy | 0,9821 (55 / 56) |
| Macro-F1 | 0,9826 |

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| `rag_knowledge_base` | 1,0000 | 0,9167 | 0,9565 | 12 |
| `agentic_tool_use` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `workflow_automation` | 1,0000 | 1,0000 | 1,0000 | 11 |
| `fine_tuned_specialist` | 0,9167 | 1,0000 | 0,9565 | 11 |
| `human_in_the_loop` | 1,0000 | 1,0000 | 1,0000 | 11 |

El único error del test consistió en una petición de estilo RAG («a tool that answers "what does our SLA say about uptime credits" using the signed SLA documents») clasificada como `fine_tuned_specialist`. No se han publicado en la información disponible comparaciones frente a otros modelos de enrutado o de clasificación de intenciones.

## Requisitos de hardware

- VRAM estimada para inferencia: los 66,9 millones de parámetros en precisión float32 ocupan aproximadamente 268 MB, y en float16 alrededor de 134 MB, sin contar activaciones ni el vocabulario del tokenizador.
- No requiere GPU: la model card indica explícitamente que funciona en CPU y que la inferencia se resuelve en milisegundos.
- GPU recomendadas: cualquiera con VRAM mínima, incluyendo RTX 4090, A100, H100 y tarjetas de gama consumer inferior; su uso en GPU solo aporta ganancia de throughput en lotes grandes.
- Cabe en GPU consumer: cabe en cualquier GPU consumer, así como en CPU de portátil.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (los tags del Hub lo marcan como compatible con endpoints), y por tamaño puede convertirse a ONNX o ejecutarse con `llama.cpp` u Ollama si se generara el formato, aunque estos formatos no constan publicados en la información disponible.
- Latencia y throughput estimados: la model card solo afirma latencias de milisegundos en CPU; no se publican cifras concretas de latencia, throughput ni tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| `NerdManLLC/agentic-workflow-router-v1` | 66,9 M | No disponible (base de 512 tokens) | Clasificacion 5 clases de patrones de arquitectura IA | Apache-2.0 | Accuracy 0,9821 y macro-F1 0,9826 en test reservado de 56 ejemplos |
| `distilbert/distilbert-base-uncased` | 66,9 M | 512 tokens | Modelo base sin ajustar; requiere cabeza propia | Apache-2.0 | No disponible en la informacion proporcionada |
| `nerdmanai/ai-task-complexity-router-edu` | No disponible | No disponible | Enrutado educativo basado en scikit-learn | No disponible en la informacion proporcionada | No disponible |
| Modelos de clasificacion de intenciones de proposito general (p. ej. DeBERTa ajustado) | No disponible | No disponible | Clasificacion de intenciones | Variable | No disponible |

La comparativa se limita a los datos publicados; no consta en la información proporcionada una evaluación de modelos alternativos con la misma taxonomía de cinco patrones de arquitectura, por lo que no se pueden ofrecer cifras comparativas de rendimiento.

## Limitaciones y advertencias

- La evaluación se realizó sobre 56 ejemplos de test, con 11 o 12 por clase: las métricas tienen un intervalos de confianza amplio y no garantizan el mismo rendimiento en dominios o vocabularios distintos.
- El modelo solo entiende inglés y las etiquetas están definidas para peticiones empresariales de ese idioma; peticiones en castellano u otros idiomas no están cubiertas.
- Al ser un clasificador de etiqueta única, no devuelve probabilidad calibrada ni explicación de la decisión; en peticiones ambiguas puede forzar una única etiqueta aunque sean válidos varios patrones.
- Riesgo de deriva semántica: el error documentado en test muestra que peticiones con señales mixtas de RAG y de especialista ajustado se confunden; conviene revisar los casos con margen de confianza bajo.
- La salida no es una recomendación vinculante: el enrutado debe validarse en contexto, especialmente cuando el resultado implique derivar una decisión sensible a un flujo sin aprobación humana.
- La licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantía alguna sobre sesgos, robustez en producción ni adecuación regulatoria para decisiones de crédito, salud o empleo.
- La base es una destilación de BERT: no tiene capacidades generativas ni de razonamiento, de modo que no sustituye al modelo que finalmente ejecuta la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NerdManLLC/agentic-workflow-router-v1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- Demo interactiva (Agentic Workflow ROI Studio): https://huggingface.co/spaces/NerdManLLC/agentic-workflow-roi-studio
- Ejemplo educativo relacionado: https://huggingface.co/nerdmanai/ai-task-complexity-router-edu
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: hello@nerdmanai.com
