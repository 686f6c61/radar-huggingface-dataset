# NerdManLLC/nerdman-qwen3-0.6b-agent-lora

## Resumen

`nerdman-qwen3-0.6b-agent-lora` es un adaptador LoRA de PEFT publicado por NerdMan LLC, una consultora de IA con sede en Milwaukee (Wisconsin, EE. UU.), que se aplica sobre el modelo base `Qwen/Qwen3-0.6B` de Alibaba. El adaptador convierte una descripcion de flujo de trabajo empresarial en ingles en un objeto JSON estricto con cinco campos: categoria de industria, arquitectura de IA recomendada, nivel de hardware local AMD ROCm, postura de privacidad y primera accion de implementacion.

El adaptador es muy pequeno: r=8, alpha=16, aplicado solo a las proyecciones `q_proj` y `v_proj`, con unos 1,15 millones de parametros entrenables (0,19 % del modelo base) y un peso de aproximadamente 4,4 MB. El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parametros con licencia Apache-2.0, pensado para ejecucion en CPU y GPUs de consumo.

Su relevancia practica es la de un ejemplo de ajuste fino extremadamente ligero para salidas estructuradas: el autor publica una evaluacion honesta sobre un conjunto de test retenido de 40 ejemplos en el que el adaptador pasa de un 0,335 de precision macro por campo con el modelo base a un 0,97, y de un 0 % de coincidencia exacta en los cinco campos a un 85 %. Es, por tanto, un caso de estudio de como un LoRA de bajo rango puede arreglar el formato y la adherencia a un esquema sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B) con adaptador LoRA PEFT sobre `q_proj` y `v_proj` |
| Parametros totales | Modelo base de 0,6 mil millones; adaptador de ~1,15 M parametros entrenables (~4,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador se distribuye en safetensors y puede combinarse con el modelo base en cuantizaciones de Qwen3-0.6B |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria `peft` |
| Configuracion LoRA | r=8, alpha=16, modulos `q_proj` y `v_proj` |
| Modelo base | `Qwen/Qwen3-0.6B` |
| Esquema de salida | JSON con 5 claves de valores cerrados |
| Tamano del repositorio | 0,0 GB (adaptador de ~4,4 MB) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante ajuste fino supervisado con PEFT LoRA de rango bajo (r=8, alpha=16) sobre las proyecciones de consulta y valor (`q_proj`, `v_proj`) del transformer denso Qwen3-0.6B. No se modifica el resto de los pesos del modelo base, lo que explica el reducido tamano del adaptador y que la inferencia pueda ejecutarse en CPU.

Los datos de entrenamiento proceden de un conjunto sintetico propio del autor, `nerdmanai/enterprise-agentic-eval-suite`, con 200 descripciones de flujos de trabajo empresariales: 25 por cada una de ocho industrias (sanidad, legal, finanzas, manufactura, SaaS, retail, logistica y pequenas empresas de veteranos), equilibradas entre cinco patrones de arquitectura. Cada descripcion combina una peticion de flujo de trabajo con una senal de escala de despliegue y otra de residencia de datos. El autor indica explicitamente que no se trata de datos reales de clientes. La particion es estratificada por industria y arquitectura (40 estratos de 5), con 3 ejemplos de entrenamiento, 1 de validacion y 1 de test retenido por estrato.

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. La evaluacion se realiza con la plantilla de chat de Qwen3 con el modo de razonamiento desactivado y decodificacion voraz.

## Capacidades

- Generacion de texto en ingles con salida restringida a un objeto JSON de cinco campos.
- Clasificacion de flujos de trabajo en ocho categorias de industria (`healthcare`, `legal`, `finance`, `manufacturing`, `saas`, `retail`, `logistics`, `veteran_smb`).
- Recomendacion de patron de arquitectura de IA empresarial (`rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist`, `human_in_the_loop`).
- Estimacion de nivel de despliegue local en AMD ROCm (`edge_ai_pc`, `workstation_gpu`, `single_gpu_server`, `multi_gpu_cluster`).
- Determinacion de postura de privacidad (`fully_local_private`, `private_cloud_vpc`, `hybrid_controlled`).
- Sugerencia de primera accion de implementacion (`inventory_and_index_source_documents`, `map_systems_apis_and_tool_permissions`, `document_triggers_rules_and_exceptions`, `collect_and_label_training_examples`, `define_reviewer_roles_and_approval_policy`).
- Cumplimiento estricto de formato JSON sin bloques de codigo Markdown (100 % de validez JSON estricta en el conjunto de test).
- Capacidad de ejecucion en CPU, sin necesidad de GPU.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni razonamiento extendido en la informacion disponible.

## Casos de uso

- Clasificacion inicial de oportunidades de consultoria: a partir de la descripcion en texto libre de un proceso empresarial, el modelo devuelve la industria y el patron de arquitectura recomendado, lo que permite priorizar y enrutar propuestas sin revision manual.
- Dimensionamiento de hardware para despliegues locales: dado un caso descrito por un cliente con requisitos de escala y residencia de datos, el modelo sugiere un nivel de hardware AMD ROCm (desde PC de borde hasta cluster multi-GPU) y una postura de privacidad coherente.
- Generacion de la primera accion de proyecto: el campo `first_step_action` sirve como punto de partida operativo (inventariar documentos, mapear APIs, definir roles de revision, etc.) para arrancar un piloto con el equipo tecnico.
- Enrutamiento de solicitudes en una consultora: con un JSON limpio y de valores cerrados, la salida se puede insertar directamente en un pipeline o CRM sin postprocesado ni expresiones regulares.
- Evaluacion comparativa de opciones de despliegue: el campo `local_rocm_tier` permite construir una matriz de decision entre opciones de hardware local y nube privada para clientes con requisitos de cumplimiento.
- Prototipado de asistentes de triaje interno: el adaptador puede ejecutarse en CPU en portatiles o servidores modestos para demostraciones y pruebas internas de clasificacion de casos antes de invertir en un modelo mayor.
- Filtrado previo en pipelines de datos: al ser un modelo de 0,6 B con salida JSON garantizada, puede usarse como paso de etiquetado barato en lotes de descripciones de procesos.

## Benchmarks y rendimiento

Evaluacion sobre 40 ejemplos de test retenidos, mismo prompt de sistema, plantilla de chat de Qwen3 con razonamiento desactivado y decodificacion voraz:

| Metrica | Qwen3-0.6B base | Adaptador LoRA |
|---|---|---|
| Validez JSON estricta (sin bloques de codigo) | 0,8750 (35/40) | 1,0000 (40/40) |
| JSON parseable (permitiendo bloques de codigo) | 1,0000 | 1,0000 |
| Completitud de esquema (5 claves presentes) | 0,9750 | 1,0000 |
| Esquema completo y todos los valores permitidos | 0,8000 | 0,9750 |
| Precision exacta en `workflow_category` | 0,2500 | 0,8500 |
| Precision exacta en `recommended_architecture` | 0,1250 | 1,0000 |
| Precision exacta en `local_rocm_tier` | 0,6750 | 1,0000 |
| Precision exacta en `privacy_posture` | 0,4250 | 1,0000 |
| Precision exacta en `first_step_action` | 0,2000 | 1,0000 |
| Precision macro por campo | 0,3350 | 0,9700 |
| Coincidencia exacta en los 5 campos | 0,0000 (0/40) | 0,8500 (34/40) |

El autor senala que los errores residuales del adaptador se concentran en `workflow_category`: 6 de los 40 ejemplos no nombran explicitamente su industria y el modelo eligio `logistics`, `legal` o `manufacturing`, ademas de una ocasion en la que emitio `security`, valor no permitido.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,6 B en punto flotante de 16 bits, el peso ronda los 1,2 GB; con cuantizacion de 8 bits baja a unos 0,6 GB y en 4 bits a unos 0,3-0,4 GB. El adaptador anade apenas 4,4 MB. No se han publicado mediciones de VRAM especificas en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor destaca despliegue en AMD ROCm, por lo que GPUs AMD con soporte ROCm (por ejemplo, gama Radeon o Instinct) son el objetivo declarado. En el ecosistema NVIDIA, cualquier RTX con 4 GB o mas es holgada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual; tambien funciona en CPU, que es el escenario que el autor menciona explicitamente.
- Opciones de despliegue: la libreria indicada es `peft`; el adaptador puede cargarse junto al modelo base Qwen3-0.6B en frameworks compatibles con PEFT (Transformers, vLLM, TGI). No se documentan recetas especificas para llama.cpp u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NerdMan Qwen3-0.6B Agent LoRA | 0,6 B base + 1,15 M LoRA | No disponible | Salida JSON de 5 campos para planificacion de IA empresarial | Apache-2.0 | Hugging Face, PEFT |
| Qwen3-0.6B (base) | 0,6 B | No disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Modelos de 0,5-1 B de proposito general (p. ej. familias Qwen2.5-0.5B, Llama 3.2 1B) | 0,5-1 B | No disponible | Generacion de texto general | Apache-2.0 / licencia comunitaria | Hugging Face |

La comparacion directa mas relevante es con el propio modelo base Qwen3-0.6B: el adaptador mejora la precision macro por campo de 0,335 a 0,97 y la coincidencia exacta de los cinco campos de 0 a 0,85 en el conjunto de test del autor. Frente a modelos generalistas de tamano similar, la ventaja del adaptador es la adherencia estricta a un esquema cerrado, a cambio de una tarea mucho mas restringida. No se dispone de datos de benchmarks de terceros que permitan comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo solo esta entrenado para una tarea muy concreta (planificacion de IA empresarial en JSON) y en ingles; fuera de ese dominio su utilidad no esta evaluada.
- La evaluacion se apoya en un conjunto de test de solo 40 ejemplos, generado de forma sintetica por el propio autor; los resultados pueden no generalizar a descripciones reales de clientes.
- Sesgos conocidos: el conjunto de datos incluye una categoria especifica de pequenas empresas de veteranos y vocabulario propio de consultoria estadounidense; no se documentan analisis de sesgo.
- Riesgo de alucinacion: aunque el formato JSON es fiable, el contenido de los campos (especialmente `workflow_category`) puede ser incorrecto cuando la descripcion no nombra la industria de forma explicita; el autor reporta un caso con un valor fuera del esquema (`security`).
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto heredada de Qwen3-0.6B no se detalla en la informacion disponible.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, tanto en el adaptador como en el modelo base.
- Caveats para produccion: el adaptador requiere cargar el modelo base Qwen3-0.6B; conviene validar la salida contra el esquema JSON en el pipeline (por ejemplo, con un validador de JSON Schema) y monitorizar la precision por campo en datos reales antes de automatizar decisiones.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NerdManLLC/nerdman-qwen3-0.6b-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Conjunto de datos: https://huggingface.co/datasets/nerdmanai/enterprise-agentic-eval-suite
- Resultados de evaluacion: https://huggingface.co/NerdManLLC/nerdman-qwen3-0.6b-agent-lora/blob/main/eval_results.json
- Directorio de evaluacion: https://huggingface.co/NerdManLLC/nerdman-qwen3-0.6b-agent-lora/tree/main/eval
- Libreria PEFT: https://github.com/huggingface/peft
- Sitio del autor: https://nerdmanai.com
