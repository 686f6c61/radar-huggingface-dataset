# ravinarayanan/lfm3-1.7b-salesforce-soql-onnx-q4f16

## Resumen

RecordSense LFM3 1.7B es un ajuste fino (LoRA fusionado) del modelo base LiquidAI/LFM3-1.7B, especializado en traducir peticiones en lenguaje natural a consultas SOQL de solo lectura para Salesforce. Lo desarrolla el usuario ravinarayanan y alimenta la extension de Chrome "RecordSense for Salesforce", que ejecuta el modelo enteramente en el navegador mediante Transformers.js y WebGPU. El modelo se publica en formato ONNX con cuantizacion mixta q4f16, lo que reduce el peso total a 1,56 GB y permite inferencia local sin servidor.

La relevancia actual del modelo reside en su enfoque de despliegue en el borde (edge): un modelo de 1.700 millones de parametros cuantizado que cabe en el navegador y resuelve una tarea vertical concreta (generacion de SOQL validado contra un esquema) con una tasa de exito del 88,6% en el conjunto de evaluacion de tareas. El contexto y el numero de idiomas no estan disponibles en la informacion proporcionada.

Se distribuye bajo la licencia lfm-open-license del modelo base, con el tag de licencia "other". El repositorio tiene 86 descargas y ningun "like" en el momento de la consulta, y fue creado el 10 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LiquidAI/LFM3-1.7B; detalles no disponibles) |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: int4 (block size 32) en la mayoria de proyecciones, int8 en el LM head y 27 proyecciones sensibles, fp16 en el embedding; export ONNX q4f16 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license (tag "other") |
| Formato de pesos | ONNX (q4f16), para Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B (revision ac2586a) y se obtiene mediante un ajuste fino LoRA que posteriormente se fusiona en los pesos base. La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza transformer, ni el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Los datos de entrenamiento consisten en un curriculo generado a partir de un registro de esquemas y validado contra dicho registro. Cubre filtros, literales de fecha, agregados y GROUP BY/HAVING, relaciones padre-hijo, semi-joins y anti-joins, campos polimorficos, objetos estandar y personalizados (incluidos namespaces), permisos, auditoria, metadatos, acceso a registros (record_access) y trazas de uso de herramientas. No se menciona el uso de RLHF o DPO. La innovacion tecnica destacable es la cuantizacion mixta selectiva: se mantienen en int8 el LM head y 27 proyecciones identificadas como sensibles, mientras el resto pasa a int4, preservando calidad con un tamano de 1,56 GB.

## Capacidades

- Generacion de consultas SOQL de solo lectura a partir de peticiones en lenguaje natural.
- Manejo de filtros, literales de fecha, agregados, GROUP BY y HAVING.
- Relaciones padre-hijo, semi-joins, anti-joins y campos polimorficos.
- Soporte de objetos estandar y personalizados, incluidos namespaces.
- Consultas sobre permisos, auditoria, metadatos y acceso a registros (record_access).
- Tool calling con un conjunto definido de herramientas: describe_object, find_objects, search_docs, get_limits, record_360, analyze_results y record_access.
- Respuesta estructurada en un unico envelope: soql, answer, clarification o tool_call.
- Capacidad de solicitar aclaracion cuando la peticion es ambigua.
- Ejecucion local en navegador mediante Transformers.js y WebGPU.
- Capacidades multilingues: no disponibles.
- Modo thinking: el protocolo exige renderizar la plantilla de chat con enable_thinking=false; no se documentan otras capacidades especiales.

## Casos de uso

- Asistente de consultas en Salesforce: el modelo traduce peticiones como "oportunidades que cierran este mes" a SOQL valido contra el esquema del org, ejecutable bajo los permisos del usuario.
- Extension de navegador para equipos de ventas: al correr con Transformers.js y WebGPU, permite consultar datos sin enviar peticiones a un servidor externo, lo que reduce exposicion de datos.
- Generacion de informes agregados: soporta GROUP BY y HAVING, por lo que puede construir consultas de resumen (por ejemplo, totales por etapa o por propietario) directamente desde lenguaje natural.
- Navegacion de relaciones entre objetos: los semi-joins, anti-joins y relaciones padre-hijo permiten responder preguntas como "contactos sin oportunidades asociadas".
- Auditoria y control de acceso: las herramientas record_access y las consultas sobre permisos y auditoria sirven para verificar quien puede ver que registros antes de ejecutar una consulta.
- Agente multi-paso con tool calling: el bucle del agente puede encadenar describe_object, find_objects y analyze_results para resolver peticiones que requieren descubrir el esquema antes de consultar.
- Soporte a desarrolladores de Salesforce: util para generar borradores de SOQL en entornos de desarrollo o sandbox antes de integrarlos en codigo.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Puerta de regresion (modelo fusionado) | 93,3% |
| Exact match en conjunto retenido (held-out) | 86% |
| Puerta de tareas de 44 prompts (export q4f16) | 88,6% |
| Puerta de tareas de 44 prompts (modelo sin cuantizar) | 86,4% |
| Evaluacion de 52 escenarios contra org Salesforce real (bucle del agente) | 43 de 52 superados |
| Preguntas de permisos (subconjunto de la evaluacion anterior) | 2 de 6 superados |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el export q4f16 ocupa 1,56 GB en disco; en inferencia WebGPU el consumo de memoria de GPU es del orden de esa cifra mas overhead del runtime, aunque no se proporciona una medida exacta.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 1,7B cuantizado a int4/int8 y disenado para ejecutarse en el navegador.
- Opciones de despliegue: Transformers.js con WebGPU (objetivo principal); el formato ONNX tambien puede ejecutarse con ONNX Runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecordSense LFM3 1.7B (este) | 1,7B | no disponible | SOQL Salesforce, ONNX q4f16 para navegador | lfm-open-license | Hugging Face, 86 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | Modelo generalista | lfm-open-license | Hugging Face |
| Otros modelos especializados en text-to-SQL | no disponible | no disponible | Generacion de SQL generico | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Las preguntas sobre permisos son el area mas debil: solo 2 de 6 superadas en la evaluacion contra un org real.
- Las consultas generadas son sugerencias; deben ejecutarse bajo los permisos del propio usuario de Salesforce y limitarse a sentencias de solo lectura.
- Riesgo de alucinacion en esquemas no cubiertos por el curriculo de entrenamiento o en orgs con metadatos muy personalizados.
- El protocolo es estricto: exige enviar system_prompt.txt literalmente, el turno de usuario como JSON con execution_context, plantilla de chat con enable_thinking=false y decodificacion greedy; desviarse puede degradar la salida.
- Idiomas soportados no disponibles; el entrenamiento se describe en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto no disponible, lo que impide evaluar su comportamiento en conversaciones o historiales de herramientas muy largos.
- Licencia lfm-open-license: conviene revisar sus terminos antes de uso comercial, dado que el tag figura como "other".
- El modelo esta empaquetado para Transformers.js/ONNX; su uso fuera de ese ecosistema requiere conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ravinarayanan/lfm3-1.7b-salesforce-soql-onnx-q4f16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Transformers.js: https://github.com/huggingface/transformers.js
- WebGPU: https://developer.chrome.com/docs/web-platform/webgpu
- Documentacion de SOQL de Salesforce: https://developer.salesforce.com/docs/atlas.en-us.soql_sosl.meta/soql_sosl/
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
