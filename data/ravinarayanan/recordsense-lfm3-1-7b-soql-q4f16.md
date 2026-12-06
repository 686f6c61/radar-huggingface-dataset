# ravinarayanan/recordsense-lfm3-1.7b-soql-q4f16

## Resumen

RecordSense LFM3 1.7B SOQL es un ajuste fino del modelo base LiquidAI/LFM3-1.7B orientado a una tarea muy concreta: traducir peticiones en lenguaje natural a consultas SOQL (Salesforce Object Query Language) de solo lectura. Lo desarrolla el usuario ravinarayanan y sirve como motor del complemento de Chrome "RecordSense for Salesforce", que ejecuta la inferencia íntegramente en el navegador mediante Transformers.js y WebGPU. El modelo no pretende ser un asistente general, sino un componente especializado dentro de un bucle de agente que decide entre emitir una consulta SOQL, responder una pregunta, pedir una aclaración o invocar una herramienta.

El ajuste se realizó con LoRA sobre el modelo base (revisión `ac2586a`) y los pesos se fusionaron posteriormente. El resultado se exportó a ONNX con cuantización de precisión mixta: la mayor parte de las proyecciones en int4 con tamaño de bloque 32, el LM head y 27 proyecciones sensibles en int8, y el embedding en fp16, lo que deja un artefacto de 1,56 GB. Es relevante porque demuestra un patrón de despliegue de LLM en el cliente (edge) para dominios con esquemas estructurados, sin enviar datos a un servidor.

El modelo se distribuye bajo la licencia lfm-open-license y su formato de pesos es ONNX, pensado para el runtime de Transformers.js en lugar de para servidores de inferencia tradicionales. No hay información publicada sobre idiomas soportados más allá de lo que herede del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de LiquidAI/LFM3-1.7B), ajuste LoRA fusionado |
| Parámetros totales | 1.7B (según el modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Precisión mixta: int4 (bloque 32) en la mayoría de proyecciones, int8 en LM head y 27 proyecciones sensibles, fp16 en el embedding |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license |
| Formato de pesos | ONNX (q4f16), para Transformers.js y WebGPU |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA que después se fusionó en los pesos base. Los datos de entrenamiento consistieron en un currículo generado a partir de un registro de esquemas y validado contra ese mismo registro, lo que cubre filtros, literales de fecha, agregados y cláusulas GROUP BY/HAVING, relaciones padre-hijo, semi-joins y anti-joins, campos polimórficos, objetos estándar y personalizados (incluidos namespaces), permisos, auditoría, metadatos, control de acceso a registros (`record_access`) y trazas de uso de herramientas.

La innovación técnica principal no está en la arquitectura sino en el empaquetado y el protocolo. La exportación a ONNX con precisión mixta busca mantener la calidad del modelo sin cuantizar mientras reduce el tamaño a 1,56 GB, y el protocolo de inferencia es deliberadamente rígido: se envía un `system_prompt.txt` literal como mensaje de sistema, el turno de usuario va como JSON con `execution_context`, `request`, `metadata` opcional y `tool_history` opcional, se renderiza la plantilla de chat con `enable_thinking=false` y se decodifica de forma greedy. La respuesta es un único sobre con uno de cuatro tipos: `soql`, `answer`, `clarification` o `tool_call`. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Traducción de lenguaje natural a SOQL de solo lectura, con soporte de filtros, fechas, agregados y GROUP BY/HAVING.
- Manejo de relaciones padre-hijo, semi-joins y anti-joins, y campos polimórficos.
- Cobertura de objetos estándar y personalizados, incluidos namespaces.
- Consultas sobre permisos, auditoría, metadatos y control de acceso a registros.
- Emisión de llamadas a herramienta dentro de un bucle de agente: `describe_object`, `find_objects`, `search_docs`, `get_limits`, `record_360`, `analyze_results` y `record_access`.
- Capacidad de responder preguntas (`answer`) o solicitar aclaración (`clarification`) cuando la petición es ambigua.
- Ejecución en navegador con Transformers.js y WebGPU, sin backend servidor.
- Modo de pensamiento desactivado por diseño en el protocolo de despliegue (`enable_thinking=false`).

## Casos de uso

- Asistente de consultas dentro de Salesforce: el usuario escribe "oportunidades que se cierran este mes" y el modelo emite el SOQL equivalente, que se ejecuta bajo los permisos del propio usuario.
- Complemento de navegador con privacidad por diseño: al correr en WebGPU con Transformers.js, los datos de la organización no salen del equipo del usuario, lo que encaja en entornos con requisitos estrictos de residencia de datos.
- Generación de informes ad hoc: el modelo compone agregados con GROUP BY/HAVING para que un analista obtenga métricas sin escribir SOQL a mano.
- Exploración de metadatos: mediante `describe_object` y `find_objects`, el agente descubre qué objetos y campos existen antes de construir la consulta.
- Depuración de consultas fallidas: con `tool_history` y `analyze_results`, el modelo puede razonar sobre resultados previos y reformular la consulta.
- Formación y onboarding: sirve como traductor didáctico de peticiones en inglés a SOQL para desarrolladores que aprenden el lenguaje.
- Automatización de auditoría y control de acceso: consultas sobre permisos y `record_access` para revisar quién puede ver qué registros.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Puerta de regresión (modelo fusionado) | 93,3% superado |
| Exact match en conjunto reservado (held-out) | 86% |
| Puerta de tareas de 44 prompts (export q4f16) | 88,6% |
| Puerta de tareas de 44 prompts (modelo sin cuantizar) | 86,4% |
| Evaluación de 52 escenarios contra org Salesforce real, vía bucle de agente | 43 de 52 superados |
| Preguntas de permisos (subconjunto de los 52 escenarios) | 2 de 6 superados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del artefacto: 1,56 GB en ONNX q4f16, lo que permite cargarlo en memoria de una GPU integrada o discreta de gama media.
- Ejecución principal en navegador mediante WebGPU; requiere un navegador con soporte WebGPU estable y suficiente memoria de GPU para el modelo y el contexto.
- VRAM estimada: no disponible de forma explícita; por el tamaño del artefacto, cabe en GPUs de consumo con 4 GB o más de memoria gráfica, aunque la cifra exacta depende del contexto y del runtime.
- GPU recomendadas: no disponible. El despliegue objetivo es WebGPU en el cliente, no servidores A100/H100.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web y WebGPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| RecordSense LFM3 1.7B SOQL | 1.7B | no disponible | SOQL / Salesforce | lfm-open-license | ONNX q4f16 |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | Propósito general | lfm-open-license | safetensors y otros |
| Otros ajustes SOQL de la comunidad | no disponible | no disponible | SOQL | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Las preguntas sobre permisos son el área más débil: solo 2 de 6 escenarios superados en la evaluación contra una org real.
- Las consultas generadas son sugerencias; deben ejecutarse bajo los permisos del usuario y limitarse a sentencias de solo lectura.
- El protocolo exige enviar el `system_prompt.txt` literal y el turno de usuario como JSON; desviarse de él puede degradar la calidad de forma significativa.
- El modo de pensamiento está desactivado (`enable_thinking=false`); no se debe esperar razonamiento extendido.
- No hay información publicada sobre sesgos, idiomas soportados ni riesgo de alucinación medido.
- La licencia lfm-open-license puede imponer restricciones al uso comercial; conviene revisar sus términos antes de producción.
- El modelo está empaquetado para navegador; no se documenta su uso en servidores de inferencia convencionales.
- Al ser un ajuste de nicho, su rendimiento fuera del dominio Salesforce/SOQL no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ravinarayanan/recordsense-lfm3-1.7b-soql-q4f16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de SOQL (Salesforce): https://developer.salesforce.com/docs/atlas.en-us.soql_sosl.meta/soql_sosl/
