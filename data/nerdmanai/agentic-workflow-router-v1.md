# nerdmanai/agentic-workflow-router-v1

## Resumen

`agentic-workflow-router-v1` es un clasificador de texto en ingles, afinado a partir de DistilBERT base uncased (~67 millones de parametros), desarrollado por NerdMan LLC (empresa de consultoria en IA agentica con sede en West Allis, Wisconsin). El modelo recibe una peticion empresarial en lenguaje natural y predice a cual de cinco patrones de arquitectura de IA empresarial corresponde: RAG sobre base de conocimiento, orquestacion agentica con herramientas, automatizacion deterministica de flujos, modelo especialista afinado o flujo con aprobacion humana.

Su relevancia inmediata es operativa: actua como paso de triaje de primera pasada en talleres de estrategia de IA, formularios de admision de proyectos y pipelines de diseno de soluciones, con inferencia en CPU en milisegundos y un repositorio de 0,3 GB. No genera texto ni razona de forma abierta; es una cabecera de clasificacion de cinco clases con salida single-label, lo que lo hace adecuado para encaminar peticiones hacia el sistema adecuado (RAG, agente autonomo, automatizacion o revision humana) evitando coste innecesario.

Con licencia Apache 2.0, pesos en safetensors compatibles con `transformers` y `text-embeddings-inference`, y un conjunto de evaluacion especifico del dominio (`NerdManLLC/enterprise-agentic-eval-suite`), es una pieza acotada pero directamente desplegable como componente de router en arquitecturas empresariales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DistilBERT (encoder, destilado de BERT-base uncased) |
| Parametros totales | 66.957.317 (~67M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base DistilBERT, no especificada en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye por ajuste fino (`finetune`) de `distilbert/distilbert-base-uncased`, un encoder de 6 capas y ~67M de parametros. Sobre la representacion del token de clasificacion se situa una cabeza de clasificacion de 5 clases correspondientes a los patrones de arquitectura empresarial: `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` y `human_in_the_loop`. La tarea es clasificacion de texto single-label.

El entrenamiento se realizo sobre el dataset `NerdManLLC/enterprise-agentic-eval-suite`. El checkpoint final se selecciono por macro-F1 en validacion, correspondiente a la epoca 4 de 6. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (para un clasificador de este tipo no serian de aplicacion). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto en 5 clases de patron de arquitectura de IA empresarial a partir de peticiones en lenguaje natural.
- Triaje rapido de peticiones: distingue entre consulta documental (RAG), orquestacion multi-paso con herramientas, automatizacion deterministica, especialista afinado y flujo con aprobacion humana.
- Inferencia en CPU con latencia de orden de milisegundos, segun declara el autor en la model card.
- Salida single-label: devuelve una unica etiqueta por peticion, no probabilidades multi-etiqueta ni texto generado.
- Uso como componente de encaminamiento previo en pipelines de agentes, RAG y automatizacion.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling, modo pensamiento ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Formularios de admision de proyectos de IA: clasificar automaticamente cada solicitud entrante en una de las cinco categorias para asignarla al equipo y arquitectura correspondientes, sin revision manual inicial.
- Talleres de estrategia y consultoria: agrupar rapidamente decenas de peticiones empresariales en patrones de arquitectura para priorizar y disenar soluciones en la fase de descubrimiento.
- Enrutamiento de peticiones hacia un sistema RAG: detectar consultas de tipo "que dice el manual de RRHH sobre permisos parentales" y enviarlas al pipeline de recuperacion con citas en lugar de a un agente costoso.
- Deteccion de peticiones que requieren aprobacion humana: identificar solicitudes de alto riesgo (denegaciones de prestamos, decisiones legales, medicas o financieras) y bloquearlas hasta la revision de un responsable de cumplimiento.
- Separacion de automatizaciones deterministicas de procesos agenticos: distinguir tareas programadas tipo ETL o exportacion de CRM de tareas que requieren planificacion multi-paso con APIs, reduciendo el uso de agentes donde una regla fija basta.
- Clasificacion de alto volumen previa a un especialista afinado: encaminar solicitudes de normalizacion o extraccion masiva (por ejemplo, normalizar 200.000 titulos de puesto) hacia un modelo especialista economico.
- Analisis de cartera de peticiones internas: agregar las predicciones para medir que proporcion de demandas empresariales se resuelve con RAG frente a agentes o automatizacion.
- Filtro previo en pipelines de solucion: usar la etiqueta predicha para seleccionar plantillas, prompts o configuraciones de arquitectura en un sistema de diseno semi-automatico.

## Benchmarks y rendimiento

Resultados medidos sobre un split de test estrictamente reservado (nunca usado en entrenamiento ni seleccion de modelo), segun la model card:

| Metrica | Test reservado |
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

El unico error del test fue una peticion de tipo RAG ("una herramienta que responda que dice nuestro SLA sobre creditos de disponibilidad usando los documentos firmados del SLA") clasificada como `fine_tuned_specialist`. El soporte total de 56 ejemplos es muy reducido, por lo que las metricas tienen alta varianza. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~67M de parametros en float32 el modelo ocupa en torno a 0,27 GB de pesos, por lo que cabe en cualquier GPU consumer y en RAM de CPU.
- GPU recomendadas: no requiere GPU; el autor indica ejecucion en CPU. Cualquier GPU consumer (incluidas integradas o modelos de gama baja) es suficiente.
- Cabe en GPU consumer: si, en todas, y tambien en CPU de portatil convencional.
- Opciones de despliegue: `transformers` (libreria indicada en los metadatos), `text-embeddings-inference` (tag presente) y endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: el autor afirma latencia de orden de milisegundos en CPU; no se proporcionan cifras concretas de tokens por segundo ni de throughput bajo carga.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks comparativos frente a alternativas en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nerdmanai/agentic-workflow-router-v1` | ~67M | No disponible | Clasificacion 5 clases (ingles) | Apache-2.0 | Hugging Face (42 descargas, 1 like) |
| `distilbert/distilbert-base-uncased` (modelo base) | ~66M | No disponible | Masked LM / base para ajuste fino | Apache-2.0 | Hugging Face |
| `nerdmanai/ai-task-complexity-router-edu` (mismo autor) | No disponible | No disponible | Router educativo de complejidad de tareas (scikit-learn) | No disponible | Hugging Face |

No hay datos de rendimiento comparado con otros routers o clasificadores de este dominio.

## Limitaciones y advertencias

- Solo soporta ingles; las peticiones en castellano u otros idiomas no estan cubiertas y probablemente degraden la precision.
- El conjunto de evaluacion es muy pequeno (56 ejemplos en test, 11-12 por clase), por lo que las metricas de 0,98 no son extrapolables con fiabilidad a distribuciones reales de produccion.
- Riesgo de confusion entre `rag_knowledge_base` y `fine_tuned_specialist` ya observado en el unico error del test; conviene revisar manualmente los casos frontera entre consulta documental y normalizacion masiva.
- Entrenado sobre peticiones de un dominio empresarial concreto (`enterprise-agentic-eval-suite`); puede degradar con peticiones fuera de ese vocabulario o de otros sectores.
- No genera texto ni razona: cualquier uso que asuma salidas generativas o probabilidades multi-etiqueta es incorrecto; la salida es una unica etiqueta.
- La model card incluye material promocional y afirmaciones de negocio del autor; las metricas declaradas no han sido verificadas de forma independiente.
- Licencia Apache-2.0 por parte del modelo base y del afinado: uso comercial permitido; conviene conservar los avisos de licencia.
- No se documentan sesgos conocidos, tasas de alucinacion (no aplica a un clasificador) ni restricciones adicionales de uso en la informacion proporcionada.
- En produccion, usar la prediccion como triaje y no como decision final en flujos de alto riesgo (`human_in_the_loop`), donde debe prevalecer la revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdmanai/agentic-workflow-router-v1
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de evaluacion: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- Demo ROI (Space): https://huggingface.co/spaces/NerdManLLC/agentic-workflow-roi-studio
- Router educativo del mismo autor: https://huggingface.co/nerdmanai/ai-task-complexity-router-edu
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: mailto:hello@nerdmanai.com
