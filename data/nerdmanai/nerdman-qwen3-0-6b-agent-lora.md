# nerdmanai/nerdman-qwen3-0.6b-agent-lora

## Resumen

`nerdman-qwen3-0.6b-agent-lora` es un adaptador LoRA publicado por NerdMan LLC (West Allis, Wisconsin) sobre el modelo base Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros con licencia Apache-2.0. El adaptador especializa al modelo base para una tarea muy acotada: recibir una descripcion en lenguaje natural de un flujo de trabajo empresarial y devolver un unico objeto JSON con cinco campos de planificacion (categoria de industria, arquitectura de IA recomendada, nivel de hardware AMD ROCm local, postura de privacidad y primera accion a tomar).

El entrenamiento se realizo mediante SFT con PEFT LoRA (r=8, alpha=16, sobre las proyecciones `q_proj` y `v_proj`), anadiendo unos 1,15 millones de parametros entrenables (0,19 % del modelo base) y un peso de adaptador de aproximadamente 4,4 MB. La relevancia practica del adaptador radica en que convierte a un modelo pequeno, ejecutable en CPU o en GPU de consumo, en un generador fiable de salida estructurada para pipelines de automatizacion, con una mejora sustancial en validez JSON estricta y exactitud de campos frente al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B) con adaptador LoRA PEFT |
| Parametros totales | ~0,6 mil millones (modelo base); adaptador de ~1,15 M parametros entrenables (0,19 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer denso de 0,6B parametros. La tecnica empleada es PEFT LoRA con rango r=8 y alpha=16, restringida a las matrices `q_proj` y `v_proj` de la atencion, lo que da lugar a ~1,15 M parametros entrenables. El entrenamiento es supervisado (SFT) para una tarea de instruccion a JSON estructurado con un esquema fijo de cinco claves y valores permitidos cerrados. El dataset asociado es `NerdManLLC/enterprise-agentic-eval-suite`, y se reservo un conjunto de test de 40 ejemplos nunca usados para entrenamiento ni seleccion de checkpoint.

La innovacion tecnica principal no esta en la arquitectura sino en la restriccion del espacio de salida: el modelo debe emitir exactamente un objeto JSON sin bloques de codigo ni texto adicional, con valores pertenecientes a enumeraciones cerradas. La evaluacion se realizo con el mismo system prompt (que enumera la tarea y todos los valores permitidos), la misma plantilla de chat de Qwen3 con modo de razonamiento desactivado y decodificacion greedy, tanto para el base como para el adaptador.

## Capacidades

- Generacion de texto en ingles orientada a instrucciones.
- Salida JSON estricta con esquema fijo de cinco campos: `workflow_category`, `recommended_architecture`, `local_rocm_tier`, `privacy_posture` y `first_step_action`.
- Clasificacion de flujos de trabajo en ocho categorias de industria: `healthcare`, `legal`, `finance`, `manufacturing`, `saas`, `retail`, `logistics` y `veteran_smb`.
- Seleccion de patron de arquitectura de IA empresarial entre cinco opciones: `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` y `human_in_the_loop`.
- Inferencia de nivel de despliegue local AMD ROCm (`edge_ai_pc`, `workstation_gpu`, `single_gpu_server`, `multi_gpu_cluster`) y postura de privacidad (`fully_local_private`, `private_cloud_vpc`, `hybrid_controlled`).
- Recomendacion de primera accion de implementacion entre cinco opciones predefinidas.
- No dispone de capacidades de vision, audio, tool calling generico ni razonamiento multi-paso fuera del esquema; el modo de razonamiento de Qwen3 se usa desactivado en la evaluacion.

## Casos de uso

- Triage de requisitos empresariales: dado un texto libre que describe un proceso de negocio, el adaptador devuelve el JSON con categoria de industria y arquitectura recomendada, lo que permite enrutar automaticamente la solicitud a un equipo o plantilla de proyecto sin intervencion humana.
- Generacion de propuestas tecnicas preliminares: a partir de la descripcion del cliente, el modelo produce el nivel de hardware ROCm y la postura de privacidad, que se usan como punto de partida para presupuestar despliegues locales en entornos con requisitos de residencia de datos.
- Automatizacion de formularios internos: el JSON de salida se mapea directamente a campos de un sistema de ticketing o CRM, eliminando el parseo de texto libre y reduciendo errores de integracion.
- Clasificacion de proyectos por sector regulado: la enumeracion cerrada de industrias (salud, legal, finanzas) permite etiquetar solicitudes para aplicar politicas de compliance especificas antes de asignar recursos.
- Prototipado en CPU o hardware modesto: al ser un adaptador sobre un modelo de 0,6B, puede ejecutarse en estaciones de trabajo sin GPU dedicada o en equipos con GPU AMD bajo ROCm, adecuado para demos y validaciones internas.
- Filtro previo en pipelines de agentes: el campo `first_step_action` sirve como guia de arranque para orquestadores que deciden si el siguiente paso es indexar documentos, mapear APIs, definir reglas o recopilar ejemplos de entrenamiento.
- Evaluacion comparativa de arquitecturas: el campo `recommended_architecture` permite agrupar solicitudes por patron (RAG, agentes, automatizacion, fine-tuning, human-in-the-loop) y priorizar inversiones tecnicas.

## Benchmarks y rendimiento

Evaluacion sobre 40 ejemplos de test reservados, mismo system prompt, plantilla de chat Qwen3 con razonamiento desactivado y decodificacion greedy:

| Metrica | Base Qwen3-0.6B | Adaptador LoRA |
|---|---|---|
| Validez JSON estricta (sin bloques de codigo) | 0,8750 (35/40) | 1,0000 (40/40) |
| JSON parseable (permitiendo bloques de codigo) | 1,0000 | 1,0000 |
| Completitud de esquema (5 claves presentes) | 0,9750 | 1,0000 |
| Esquema completo y valores permitidos | 0,8000 | 0,9750 |
| Exactitud `workflow_category` | 0,2500 | 0,8500 |
| Exactitud `recommended_architecture` | 0,1250 | 1,0000 |
| Exactitud `local_rocm_tier` | 0,6750 | 1,0000 |
| Exactitud `privacy_posture` | 0,4250 | 1,0000 |
| Exactitud `first_step_action` | 0,2000 | 1,0000 |

Los resultados completos y las predicciones individuales estan en `eval_results.json` y en el directorio `eval/` del repositorio.

## Requisitos de hardware

- El modelo base tiene 0,6B parametros; el adaptador anade ~4,4 MB de pesos, por lo que la huella total es muy reducida.
- Inferencia en CPU viable segun la model card ("on CPU"), adecuada para pruebas y cargas ligeras.
- En GPU de consumo (por ejemplo, RTX 4090 o inferiores) cabe con holgura en VRAM; no se proporcionan cifras exactas de VRAM en la informacion disponible.
- Despliegue orientado a hardware AMD con ROCm segun los tags y el esquema de salida (`local_rocm_tier`), aunque no se detallan GPUs concretas ni versiones de ROCm.
- Librerias: `transformers`, `peft` y `torch` (instalacion indicada en la model card).
- No se proporcionan datos de latencia ni throughput.
- No se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT, el flujo natural es cargarlo con `peft` sobre el modelo base en `transformers`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| nerdman-qwen3-0.6b-agent-lora | 0,6B base + 1,15 M adaptador | No disponible | LoRA para JSON estructurado empresarial | Apache-2.0 |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | Modelo generalista de texto | Apache-2.0 |
| Otros adaptadores LoRA de la comunidad sobre Qwen3-0.6B | Variable | No disponible | Tareas especializadas diversas | Variable |

La comparativa mas directa es frente al propio Qwen3-0.6B sin ajustar: el adaptador mejora la validez JSON estricta de 0,875 a 1,000 y la exactitud de los campos de esquema de valores entre 0,125 y 0,675 en el base a 0,850-1,000 en el adaptador. No se dispone de datos de benchmarks frente a otros adaptadores LoRA de la comunidad ni frente a modelos de mayor tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado para una unica tarea y un esquema JSON cerrado; fuera de ese dominio su comportamiento no esta garantizado.
- Solo soporta ingles (`en`); no hay evaluacion multilingue.
- El conjunto de evaluacion tiene 40 ejemplos, por lo que las metricas tienen alta varianza estadistica.
- El campo `workflow_category` alcanza 0,8500 de exactitud en el adaptador, inferior al resto de campos (1,0000), lo que indica mayor ambiguedad en la clasificacion de industria.
- El 2,5 % de las salidas del adaptador (1 de 40) no cumple simultaneamente esquema completo y valores permitidos, por lo que en produccion conviene validar la salida con un JSON Schema antes de consumirla.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen3-0.6B; no es un modelo autocontenido.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0.
- El autor indica que la evaluacion se hizo con el modo de razonamiento desactivado; activar el razonamiento podria alterar el formato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdmanai/nerdman-qwen3-0.6b-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset asociado: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- PEFT (libreria): https://github.com/huggingface/peft
- Web del autor: https://nerdmanai.com
- Contacto: hello@nerdmanai.com
