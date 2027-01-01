# NerdManLLC/nerdman-qwen3-0.6b-agent-lora

## Resumen

`nerdman-qwen3-0.6b-agent-lora` es un adaptador LoRA desarrollado por NerdMan LLC (West Allis, Wisconsin, Estados Unidos), una empresa de soluciones de IA propiedad de un veterano de las fuerzas armadas. El adaptador se monta sobre el modelo base Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros con licencia Apache-2.0, y lo especializa en una unica tarea: convertir una descripcion de flujo de trabajo empresarial en ingles en un objeto JSON estricto de cinco campos.

El problema que resuelve es la salida no estructurada: los modelos pequenos sin ajustar producen texto libre o JSON con formato inconsistente. Tras el ajuste supervisado con PEFT LoRA, la validez estricta de JSON pasa de 0,8750 a 1,0000 y la exactitud por campo clave pasa de 0,1250-0,2500 a 0,8500-1,0000 en el conjunto de test retenido de 40 ejemplos. El adaptador ocupa unos 4,4 MB y anade 1,15 millones de parametros entrenables (0,19 % del modelo base).

Es relevante ahora porque demuestra que un adaptador de bajo rango puede imponer un esquema de salida fiable sobre un modelo de 0,6B ejecutable en CPU o en GPU de consumo, incluyendo AMD ROCm, lo que encaja con flujos de clasificacion y enrutamiento de planes de despliegue en entornos con requisitos de privacidad y residencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3-0.6B (transformer denso, adapter PEFT de bajo rango: r=8, alpha=16, modulos `q_proj` y `v_proj`) |
| Parametros totales | No disponible el total del modelo base; el adaptador anade 1.150.000 parametros entrenables (0,19 % del modelo base) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio de libreria `peft`); tamano del repo 0,0 GB (aproximadamente 4,4 MB) |

## Arquitectura y entrenamiento

El adaptador aplica Low-Rank Adaptation (LoRA) sobre las proyecciones `q_proj` y `v_proj` del modelo Qwen3-0.6B, con rango r=8 y alpha=16. El entrenamiento es un ajuste supervisado (SFT) sobre el dataset `NerdManLLC/enterprise-agentic-eval-suite`, del que se menciona un conjunto de test retenido de 40 ejemplos que no se uso ni para entrenar ni para seleccionar checkpoints. La model card no detalla el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion practica del adaptador es la imposicion de un esquema cerrado de cinco campos con valores permitidos explicitos: `workflow_category` (8 valores: healthcare, legal, finance, manufacturing, saas, retail, logistics, veteran_smb), `recommended_architecture` (5 valores: rag_knowledge_base, agentic_tool_use, workflow_automation, fine_tuned_specialist, human_in_the_loop), `local_rocm_tier` (edge_ai_pc, workstation_gpu, single_gpu_server, multi_gpu_cluster), `privacy_posture` (fully_local_private, private_cloud_vpc, hybrid_controlled) y `first_step_action` (5 valores). La evaluacion se realizo con el mismo system prompt en ambos modelos, la plantilla de chat de Qwen3 con modo de razonamiento desactivado (etiquetas think deshabilitadas) y decodificacion greedy.

## Capacidades

- Generacion de texto en ingles orientada a instrucciones y a la conversion de descripciones de negocio en JSON estricto sin bloques de codigo.
- Salida conforme a esquema: un unico objeto JSON con cinco claves y valores restringidos a enumerados cerrados.
- Clasificacion e inferencia de categoria de industria a partir de texto en lenguaje natural.
- Recomendacion de patron de arquitectura de IA empresarial (RAG, uso de herramientas agente, automatizacion de flujo, especialista ajustado, humano en el bucle).
- Inferencia de nivel de despliegue local AMD ROCm y de postura de privacidad segun la escala y los requisitos de residencia de datos descritos.
- Seleccion del primer paso de implementacion recomendado.
- No soporta: vision, audio, tool calling, function calling, razonamiento multi-paso como agente, capacidades multilingues mas alla del ingles ni modo de razonamiento activado.

## Casos de uso

- Clasificacion previa de propuestas de clientes: el modelo lee la descripcion de un flujo de trabajo y devuelve `workflow_category` y `recommended_architecture`, lo que permite enrutar automaticamente cada solicitud al equipo y a la plantilla de solucion correspondiente sin intervencion humana.
- Enrutamiento de triaje en consultoras y proveedores: dado el texto de una oportunidad, el adaptador asigna un patron de arquitectura y un primer paso de implementacion, reduciendo el tiempo de cualificacion de cientos de solicitudes a salida JSON consumible por un CRM.
- Generacion de borradores de plan de despliegue local: a partir de la escala indicada, el modelo elige el nivel `local_rocm_tier`, util para preseleccionar hardware AMD ROCm antes de una reunion tecnica.
- Evaluacion de requisitos de residencia de datos: el campo `privacy_posture` permite filtrar automaticamente por `fully_local_private`, `private_cloud_vpc` o `hybrid_controlled` en procesos de cumplimiento interno.
- Generacion de JSON para formularios y tickets: al emitir JSON estricto sin bloques de codigo, la salida se puede parsear directamente en sistemas de ticketing o bases de datos sin limpieza previa.
- Ejecucion en entornos sin GPU: al ser un adaptador sobre un modelo de 0,6B, puede ejecutarse en CPU, adecuado para oficinas con portatiles modestos o entornos con AMD ROCm de gama de entrada.
- Clasificacion de muestra en investigacion: el ajuste sirve como referencia reproducible de como un adaptador LoRA de 4,4 MB puede imponer un esquema de salida sobre un modelo base pequeno.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion sobre 40 ejemplos retenidos, con el mismo system prompt, plantilla de chat de Qwen3 con modo de razonamiento desactivado y decodificacion greedy.

| Metrica | Qwen3-0.6B base | Adaptador LoRA |
|---|---|---|
| Validez estricta de JSON (parsea sin bloques de codigo) | 0,8750 (35/40) | 1,0000 (40/40) |
| JSON objeto parseable (permitiendo bloques de codigo) | 1,0000 | 1,0000 |
| Completitud del esquema (5 claves presentes) | 0,9750 | 1,0000 |
| Esquema completo y todos los valores permitidos | 0,8000 | 0,9750 |
| Exactitud de `workflow_category` | 0,2500 | 0,8500 |
| Exactitud de `recommended_architecture` | 0,1250 | 1,0000 |
| Exactitud de `local_rocm_tier` | 0,6750 | 1,0000 |
| Exactitud de `privacy_posture` | 0,4250 | 1,0000 |
| Exactitud de `first_step_action` | 0,2000 | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Modelo base de 0,6B parametros: en precision FP16 requiere aproximadamente 1,2 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits cabe holgadamente por debajo de 1 GB.
- Adaptador LoRA: apenas 4,4 MB adicionales, despreciable frente a los pesos del modelo base.
- Cabe en GPU de consumo: cualquier RTX con 4 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060, RTX 4090) y tambien en CPU, segun indica la propia model card.
- Despliegue en local AMD ROCm: es uno de los casos de uso declarados por el autor, con niveles `edge_ai_pc`, `workstation_gpu`, `single_gpu_server` y `multi_gpu_cluster`.
- Opciones de despliegue: el autor solo documenta `transformers` y `peft`; para otros runners (llama.cpp, Ollama, vLLM, TGI) seria necesario convertir o fusionar el adaptador, dato no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible; el autor no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NerdManLLC/nerdman-qwen3-0.6b-agent-lora` | 0,6B base + 1,15M entrenables (LoRA) | No disponible | Validez JSON estricta 1,0000; exactitud por campo 0,8500-1,0000 (40 ejemplos) | Apache-2.0 | Hugging Face, 65 descargas |
| `Qwen/Qwen3-0.6B` sin ajustar | 0,6B | No disponible | Validez JSON estricta 0,8750; exactitud por campo 0,1250-0,6750 (mismos 40 ejemplos) | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA especializados en JSON sobre modelos de menos de 1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada en la informacion disponible es con el modelo base Qwen3-0.6B sin ajustar, sobre el mismo conjunto de test.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion en clasificacion: bajo en formato pero presente en contenido; la exactitud de `workflow_category` es de 0,8500, lo que implica un 15 % de clasificaciones incorrectas en el test retenido.
- Esquema completo y valores permitidos: 0,9750, es decir, un 2,5 % de salidas presentan algun valor fuera del enumerado permitido en la evaluacion.
- Evaluacion con muestra pequena (40 ejemplos), lo que limita la significacion estadistica de las metricas.
- Limitacion de idioma: el modelo solo se declara para ingles; no se documenta comportamiento fiable en castellano u otros idiomas.
- Enrutamiento del dataset: el adaptador aprende cinco campos con valores predefinidos; no razona sobre flujos de trabajo fuera de ese esquema.
- Uso comercial: licencia Apache-2.0 en el adaptador y en el modelo base, sin restricciones adicionales documentadas por el autor.
- En produccion: conviene validar la salida con un parser JSON y comprobar los valores contra el enumerado antes de actuar sobre ellos; el autor no publica evaluacion fuera de dominio.
- El autor indica que la evaluacion se realizo con modo de razonamiento desactivado (etiquetas think deshabilitadas); no se documenta el comportamiento con razonamiento activo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/NerdManLLC/nerdman-qwen3-0.6b-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- Resultados de evaluacion: `eval_results.json` y directorio `eval/` referenciados en la model card dentro del repositorio del adaptador
- Libreria PEFT: https://github.com/huggingface/peft
- Sitio web del autor: https://nerdmanai.com
