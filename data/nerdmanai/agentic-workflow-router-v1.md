# nerdmanai/agentic-workflow-router-v1

## Resumen

`agentic-workflow-router-v1` es un clasificador de texto basado en DistilBERT, desarrollado por NerdMan LLC (Anthony Horton), que enruta peticiones empresariales en lenguaje natural hacia una de cinco arquitecturas de IA empresarial: RAG sobre base de conocimiento, orquestación agéntica con herramientas, automatización determinista de flujos, especialista ajustado para alto volumen, o flujo con aprobación humana. El modelo actúa como triaje de primera pasada en talleres de estrategia de IA, formularios de admisión y pipelines de diseño de soluciones.

Con aproximadamente 67 millones de parámetros (66.957.317 según los metadatos del Hub), es un modelo compacto que se ejecuta en CPU y clasifica en milisegundos, lo que lo hace adecuado para prefiltrar solicitudes antes de invocar sistemas más costosos. Está afinado sobre `distilbert/distilbert-base-uncased` y se distribuye con licencia Apache-2.0.

Su relevancia actual radica en que resuelve un problema de enrutamiento previo al despliegue de agentes: decidir qué patrón de arquitectura conviene a cada caso de uso antes de construir la solución, evitando asignar tareas simples a agentes autónomos caros o dejar decisiones de alto riesgo sin supervisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, fine-tuned) |
| Parametros totales | 66.957.317 (~67M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilBERT base, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0.3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder destilado de BERT con ~67M de parámetros, y se ha afinado como clasificador de texto de etiqueta única con cinco clases: `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` y `human_in_the_loop`. El pipeline declarado en el Hub es `text-classification`.

El entrenamiento se realizó sobre el dataset `NerdManLLC/enterprise-agentic-eval-suite`. El checkpoint final se seleccionó por macro-F1 de validación en la época 4 de 6. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste fino supervisado.

## Capacidades

- Clasificación de texto de etiqueta única en cinco patrones de arquitectura de IA empresarial.
- Enrutamiento rápido de peticiones en lenguaje natural con inferencia en CPU y latencia de milisegundos.
- Detección de señales asociadas a cada patrón: preguntas sobre documentos y políticas (RAG), planificación multi-paso con APIs (agéntico), ETL programado y reglas fijas (automatización), clasificación y normalización de alto volumen (especialista), y decisiones de alto riesgo con aprobación humana (HITL).
- Soporte de inferencia mediante `transformers` y compatibilidad con Text Embeddings Inference y endpoints del Hub.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Triaje en formularios de admisión de proyectos de IA: el modelo lee la descripción de la petición de un cliente y asigna automáticamente el patrón de arquitectura recomendado, reduciendo el tiempo de cualificación manual en talleres de estrategia.
- Prefiltrado en pipelines de diseño de soluciones: antes de lanzar un agente autónomo o un pipeline RAG, el router clasifica la solicitud y deriva las peticiones simples hacia automatización determinista, evitando costes innecesarios de inferencia con modelos grandes.
- Detección de casos que requieren aprobación humana: el modelo marca como `human_in_the_loop` las solicitudes con señales de alto riesgo (decisiones legales, financieras, de RRHH o médicas) para que entren en un flujo con revisión obligatoria.
- Clasificación masiva de solicitudes internas: en un portal de empleados, el router procesa en CPU cientos de peticiones por segundo y las enruta a la cola o al sistema correspondiente.
- Enrutamiento previo en sistemas RAG: las consultas que el modelo etiqueta como `rag_knowledge_base` se envían al índice documental, mientras que las de automatización se derivan a los conectores de CRM o ERP.
- Evaluación comparativa de arquitecturas en pruebas de concepto: el modelo permite etiquetar un conjunto de peticiones reales de una organización para dimensionar qué proporción corresponde a cada patrón antes de invertir en desarrollo.
- Integración en herramientas de consultoría: el router alimenta calculadoras de ROI o guías de decisión que recomiendan la arquitectura y estiman costes según la categoría asignada.

## Benchmarks y rendimiento

Resultados medidos sobre un conjunto de test estrictamente reservado (56 ejemplos), con checkpoint seleccionado por macro-F1 de validación (época 4 de 6):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9821 (55/56) |
| Macro-F1 | 0.9826 |

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| `rag_knowledge_base` | 1.0000 | 0.9167 | 0.9565 | 12 |
| `agentic_tool_use` | 1.0000 | 1.0000 | 1.0000 | 11 |
| `workflow_automation` | 1.0000 | 1.0000 | 1.0000 | 11 |
| `fine_tuned_specialist` | 0.9167 | 1.0000 | 0.9565 | 11 |
| `human_in_the_loop` | 1.0000 | 1.0000 | 1.0000 | 11 |

El único error del test fue una petición de tipo RAG ("a tool that answers 'what does our SLA say about uptime credits' using the signed SLA documents") clasificada como `fine_tuned_specialist`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~67M de parámetros y el repo pesa 0.3 GB; en FP32 ocupa aproximadamente 0.27 GB de pesos, por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) permite inferencia por lotes de forma trivial.
- Cabe en cualquier GPU consumer y también en CPU de portátil.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (TEI), endpoints del Hub; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a un clasificador encoder de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card indica únicamente ejecución en CPU en milisegundos.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos similares en la información proporcionada. Como referencia estructural, el modelo base `distilbert/distilbert-base-uncased` (Apache-2.0, ~66M parámetros) es el punto de partida; no se han encontrado en la información disponible otros clasificadores de enrutamiento de arquitecturas de IA empresarial comparables.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El conjunto de test tiene solo 56 ejemplos, por lo que las métricas (accuracy 0.9821, macro-F1 0.9826) tienen alta varianza y deben interpretarse con cautela.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificación errónea en peticiones ambiguas: el único error documentado confundió una consulta RAG con un especialista ajustado.
- Sesgos conocidos: no documentados en la información disponible; al derivar de DistilBERT base, puede heredar sesgos del corpus original.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia base de DistilBERT.
- En producción, debe considerarse como un triaje de primera pasada y no como decisión final: las clases `human_in_the_loop` y `agentic_tool_use` implican acciones de alto impacto que requieren validación adicional.
- No se documentan límites de longitud de contexto específicos en la ficha; se asumen los de DistilBERT base (no disponibles en la información proporcionada).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdmanai/agentic-workflow-router-v1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de evaluación: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- Demo (ROI Studio): https://huggingface.co/spaces/NerdManLLC/agentic-workflow-roi-studio
- Modelo educativo relacionado: https://huggingface.co/nerdmanai/ai-task-complexity-router-edu
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: hello@nerdmanai.com
