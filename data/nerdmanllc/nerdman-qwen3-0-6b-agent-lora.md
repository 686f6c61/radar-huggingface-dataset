# NerdManLLC/nerdman-qwen3-0.6b-agent-lora

## Resumen
`NerdManLLC/nerdman-qwen3-0.6b-agent-lora` es un adaptador LoRA de PEFT publicado por NerdMan LLC (consultora de IA de West Allis, Wisconsin) sobre el modelo base Qwen3-0.6B de Alibaba. El adaptador convierte una descripcion de flujo de trabajo empresarial en un unico objeto JSON estructurado con cinco campos de planificacion: categoria de industria, arquitectura de IA recomendada, nivel de hardware local AMD ROCm, postura de privacidad y primera accion a ejecutar.

El modelo aborda un problema concreto: los modelos pequenos rara vez respetan esquemas JSON estrictos ni aciertan con valores discretos restringidos. El LoRA se entreno especificamente para seguir instrucciones y emitir JSON valido sin texto adicional, algo practico para integrar en pipelines de software, ticketing o bases de datos.

Es relevante ahora por su tamano extremadamente reducido (0.6B parametros en el base, adaptador de unos 4,4 MB y 1,15M parametros entrenables) y por su enfoque declarado en despliegue local sobre AMD ROCm y CPU, lo que permite ejecutar el modelo en hardware modesto. El repositorio registra 41 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-0.6B |
| Parametros totales | Adaptador: ~1,15M parametros entrenables (~4,4 MB de pesos); base Qwen3-0.6B con ~0,6B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el base Qwen3-0.6B admite cuantizacion GGUF/4-bit en herramientas externas, no confirmado en esta ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (base Qwen3-0.6B tambien Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Categoria de pipeline | text-generation |
| Configuracion LoRA | r=8, alpha=16, modulos `q_proj` y `v_proj` |
| Tamano del repo | ~0.0 GB (adaptador, ~4,4 MB) |
| Dataset de evaluacion | NerdManLLC/enterprise-agentic-eval-suite |

## Arquitectura y entrenamiento
El adaptador sigue el metodo LoRA estandar de PEFT aplicado sobre el transformer denso Qwen3-0.6B. Se congelan los pesos del base y se entrena una capa de rango bajo r=8 con alpha=16 unicamente en las proyecciones de atencion `q_proj` y `v_proj`, que representa aproximadamente el 0,19% de los parametros del modelo base. No se indica si el base es denso o hibrido/SSM; Qwen3-0.6B es un transformer denso, aunque no se detalla en la informacion disponible.

El entrenamiento es de tipo supervised fine-tuning sobre el dataset `NerdManLLC/enterprise-agentic-eval-suite`, con ejemplos de descripcion de flujos empresariales y sus etiquetas JSON de cinco campos. No se especifica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. La model card indica que la evaluacion se realizo con template de chat de Qwen3, etiquetas think desactivadas y decodificacion codiciosa sobre un conjunto de test de 40 ejemplos no usados en entrenamiento ni seleccion de checkpoint.

## Capacidades
- Generacion de texto con salida en JSON estructurado estricto sin bloques de codigo ni texto admitido.
- Clasificacion en categorias controladas: `workflow_category` (healthcare, legal, finance, manufacturing, saas, retail, logistics, veteran_smb), `recommended_architecture` (rag_knowledge_base, agentic_tool_use, workflow_automation, fine_tuned_specialist, human_in_the_loop), `local_rocm_tier` (edge_ai_pc, workstation_gpu, single_gpu_server, multi_gpu_cluster), `privacy_posture` (fully_local_private, private_cloud_vpc, hybrid_controlled) y `first_step_action` (cinco valores definidos).
- Seguimiento de instrucciones via system prompt con lista de valores permitidos.
- Capacidad multilingue limitada al ingles segun la informacion disponible.
- No se mencionan soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Clasificacion y triaje de briefs empresariales: el adaptador toma una descripcion libre de un flujo de negocio y devuelve `workflow_category` en un valor cerrado, lo que permite enrutar solicitudes a equipos o tickets sin postprocesado fuzzy.
- Recomendacion de arquitectura de IA: a partir de una descripcion de proceso (por ejemplo, un buscador de politicas de enfermeria), el modelo elige entre `rag_knowledge_base`, `agentic_tool_use`, `workflow_automation`, `fine_tuned_specialist` o `human_in_the_loop`, utilizable como orientacion automatica en una consultoria.
- Seleccion de hardware para despliegue local AMD ROCm: el campo `local_rocm_tier` permite asignar rapidamente un flujo a `edge_ai_pc`, `workstation_gpu`, `single_gpu_server` o `multi_gpu_cluster` sin evaluacion manual.
- Politica de privacidad y cumplimiento: `privacy_posture` clasifica requisitos de residencia de datos en `fully_local_private`, `private_cloud_vpc` o `hybrid_controlled`, utilizable en triaje de compliance.
- Generacion del primer paso de implementacion: `first_step_action` devuelve una accion concreta como `inventory_and_index_source_documents` o `map_systems_apis_and_tool_permissions`, util en checklists automatizados de proyecto.
- Generacion de JSON en pipelines de integracion: al producir JSON valido de forma estricta, la salida puede consumirse directamente desde APIs, ERPs o sistemas de ticketing sin parseo heuristico.
- Ejecucion en CPU o hardware modesto: con 0,6B parametros y un adaptador de 4,4 MB, es viable como microservicio de clasificacion en entornos de borde o portatiles sin GPU dedicada.
- Prototipado de agentes empresariales: como paso de planificacion previa en un sistema multiagente mayor que decide la arquitectura y el siguiente paso del flujo.

## Benchmarks y rendimiento
Los datos de la model card comparan el base `Qwen/Qwen3-0.6B` sin ajustar frente al LoRA en 40 ejemplos de test mantenidos fuera del entrenamiento, mismo system prompt, template de chat de Qwen3 con etiquetas think desactivadas y decodificacion codiciosa:

| Metrica | Base Qwen3-0.6B | LoRA |
|---|---|---|
| Validez JSON estricta (sin cercas de codigo) | 0.8750 (35/40) | 1.0000 (40/40) |
| JSON parseable (permitiendo cercas) | 1.0000 | 1.0000 |
| Completitud de esquema (5 claves) | 0.9750 | 1.0000 |
| Esquema completo y todos los valores permitidos | 0.8000 | 0.9750 |
| `workflow_category` exact accuracy | 0.2500 | 0.8500 |
| `recommended_architecture` exact accuracy | 0.1250 | 1.0000 |
| `local_rocm_tier` exact accuracy | 0.6750 | 1.0000 |
| `privacy_posture` exact accuracy | 0.4250 | 1.0000 |
| `first_step_action` exact accuracy | 0.2000 | 1.0000 |

No se han publicado benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas se refieren exclusivamente al conjconjunto de evaluacion propio del autor.

## Requisitos de hardware
- El adaptador pesa aproximadamente 4,4 MB y el base Qwen3-0.6B tiene ~0,6B parametros, por lo que la inferencia en precision completa cabe en pocos GB de VRAM/RAM.
- Despliegue en CPU es viable segun la propia model card ("on CPU"); latencia y throughput concretos no disponibles.
- GPU consumer compatibles: cualquier GPU con al menos unos pocos GB de VRAM (no confirmado un modelo concreto; no se proporcionan cifras de VRAM minimas en la informacion).
- El autor enfatiza despliegue local sobre AMD ROCm, pero no se especifican tarjetas AMD concretas ni niveles de rendimiento.
- Opciones de despliegue: `transformers` + `peft` mediante `pip install transformers peft torch` (citado en la model card); soporte en vLLM, llama.cpp, Ollama o TGI no confirmado en la informacion.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NerdManLLC/nerdman-qwen3-0.6b-agent-lora` (esta ficha) | Adaptador LoRA ~1,15M sobre base 0.6B | No disponible | JSON estructurado para planificacion de flujos empresariales en ingles | Apache-2.0 | Hugging Face, 41 descargas, 1 like |
| `Qwen/Qwen3-0.6B` (base) | ~0,6B | No disponible | Modelo generalista de texto, 0.8750 de validez JSON estricta en el test del autor | Apache-2.0 | Ampliamente disponible |
| Otros adaptadores LoRA de clasificacion JSON sobre modelos pequenos | No disponible | No disponible | Especialistas equivalentes | No disponible | No disponible |

No se han localizado en la informacion proporcionada modelos comparables adicionales con datos verificables de rendimiento.

## Limitaciones y advertencias
- Solo soporta ingles segun el campo `language: en` de la model card.
- El adaptador esta especializado en un esquema JSON fijo de cinco claves con valores cerrados; usarlo fuera de ese esquema no esta soportado ni evaluado.
- La evaluacion se limita a 40 ejemplos de test del dataset propio del autor; la generalizacion a otros dominios o distribuciones no esta validada.
- Riesgo de alucinacion y de emitir valores fuera del conjunto permitido: en el test la tasa de "esquema completo y valores permitidos" es 0.9750, no 1.0000.
- La precision en `workflow_category` es 0.8500, inferior a la de los otros cuatro campos (1.0000), lo que sugiere mayor ambiguedad en la clasificacion de industria.
- El modelo base es muy pequeno (0.6B), por lo que su razonamiento general y su capacidad de mundo son limitados frente a modelos mayores.
- Licencia Apache-2.0: no se indican restricciones adicionales de uso comercial, pero conviene revisar los terminos del base Qwen3-0.6B y del dataset de evaluacion antes de produccion.
- La model card menciona AMD ROCm pero no aporta cifras de compatibilidad verificadas con tarjetas especificas.
- No se documentan sesgos, datos de entrenamiento detallados ni proceso de red-teaming.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/NerdManLLC/nerdman-qwen3-0.6b-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Libreria PEFT: https://github.com/huggingface/peft
- Dataset de evaluacion: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- Sitio del autor: https://nerdmanai.com
- Contacto del autor: mailto:hello@nerdmanai.com
- Resultados detallados de evaluacion: `eval_results.json` y directorio `eval/` en el repositorio del modelo
