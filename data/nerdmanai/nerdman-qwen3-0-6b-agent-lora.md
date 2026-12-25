# nerdmanai/nerdman-qwen3-0.6b-agent-lora

## Resumen

`nerdman-qwen3-0.6b-agent-lora` es un adaptador LoRA de PEFT publicado por NerdMan LLC (West Allis, Wisconsin, EE. UU.) sobre el modelo base Qwen3-0.6B de Alibaba. Su funcion es convertir una descripcion en lenguaje natural de un flujo de trabajo empresarial en un unico objeto JSON con cinco campos de planificacion: categoria del sector, arquitectura de IA recomendada, nivel de hardware AMD ROCm local, postura de privacidad y primera accion a ejecutar.

El adaptador tiene 1,15 millones de parametros entrenables (0,19 % del modelo base) y ocupa aproximadamente 4,4 MB, por lo que se carga de forma casi instantanea junto con el modelo base de 0,6B. La relevancia practica reside en que elimina la variabilidad de formato del modelo base: en la evaluacion publicada pasa de un 80 % de salidas con esquema completo y valores permitidos a un 97,5 %, y de un 12,5 % de acierto en `recommended_architecture` a un 100 %.

Por su tamano y su naturaleza de adaptador especializado, no compite como modelo generalista, sino como componente de enrutamiento y triaje en pipelines de consultoria, pre-venta tecnica o generacion de propuestas, ejecutable incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-0.6B; LoRA r=8, alpha=16, modulos `q_proj` y `v_proj` |
| Parametros totales | 0,6B en el modelo base; 1,15M parametros entrenables en el adaptador (0,19 % del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y puede combinarse con el base en cuantizaciones GGUF/otros formatos soportados por el runtime |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria PEFT); tamano del repo 0,0 GB, adaptador ~4,4 MB |

## Arquitectura y entrenamiento

El adaptador aplica PEFT LoRA con rango 8 y alpha 16 sobre las proyecciones `q_proj` y `v_proj` del transformer Qwen3-0.6B. El entrenamiento fue supervisado (SFT) sobre el dataset `NerdManLLC/enterprise-agentic-eval-suite`, orientado a instrucciones de negocio con etiquetas JSON restringidas a un conjunto cerrado de valores por campo. El prompt de sistema de entrenamiento y evaluacion enumera la tarea y todos los valores permitidos, y la plantilla de chat de Qwen3 se usa con el modo de razonamiento desactivado.

La innovacion principal no es arquitectonica sino de control de formato: la restriccion del espacio de salida a cinco claves con enumeraciones cerradas reduce la necesidad de parseo defensivo o de reparacion de JSON en produccion. No se documenta RLHF, DPO ni decodificacion especulativa. La evaluacion se realizo sobre 40 ejemplos de test nunca usados en entrenamiento ni en seleccion de checkpoint, con decodificacion greedy; los artefactos estan en `eval_results.json` y en el directorio `eval/`.

## Capacidades

- Generacion de texto en ingles orientada a una unica tarea: conversion de descripciones de flujos empresariales en JSON estructurado.
- Salida estricta de cinco campos con valores de enumeracion cerrados: `workflow_category`, `recommended_architecture`, `local_rocm_tier`, `privacy_posture` y `first_step_action`.
- Clasificacion de sector entre ocho opciones (`healthcare`, `legal`, `finance`, `manufacturing`, `saas`, `retail`, `logistics`, `veteran_smb`).
- Recomendacion de patron de arquitectura (RAG, uso de herramientas agenticas, automatizacion de flujos, especialista afinado, human-in-the-loop).
- Estimacion de nivel de despliegue local en AMD ROCm (`edge_ai_pc`, `workstation_gpu`, `single_gpu_server`, `multi_gpu_cluster`) y de postura de privacidad (`fully_local_private`, `private_cloud_vpc`, `hybrid_controlled`).
- Propuesta de primera accion de implantacion entre cinco opciones predefinidas.
- Compatibilidad con el modo sin razonamiento de Qwen3 (plantilla de chat con las etiquetas think desactivadas).
- No se documentan capacidades de tool calling, uso de agentes multi-paso, vision, audio ni razonamiento matematico general; el adaptador esta afinado para un esquema fijo, no para generacion abierta.

## Casos de uso

- Triaje de consultoria pre-venta: el modelo recibe la descripcion de un flujo de cliente por correo o formulario y devuelve directamente el sector, la arquitectura y el primer paso, lo que permite enrutar la oportunidad a la practica correspondiente sin intervencion humana.
- Generacion de borradores de propuesta tecnica: la salida JSON alimenta una plantilla posterior que sustituye las plantillas manuales de alcance y hardware en estudios de viabilidad.
- Dimensionado de infraestructura AMD ROCm: para clientes con requisitos de despliegue local, el campo `local_rocm_tier` indica el perfil de GPU (PC edge, workstation, servidor mononodo o cluster) y acelera la estimacion de coste de hardware.
- Clasificacion de requisitos de residencia de datos: el campo `privacy_posture` separa casos de computo totalmente local, VPC privada o hibrido controlado, util como pre-filtro en revisiones de cumplimiento.
- Automatizacion de intakes en ERP o sistemas de ticketing: la salida JSON valida contra el esquema se inserta directamente en campos estructurados, evitando parsear texto libre generado por un modelo generalista.
- Compatibilidad con entornos de CPU y equipos modestos: al tratarse de un LoRA de 4,4 MB sobre un modelo de 0,6B, puede ejecutarse en portatiles y en servidores sin GPU para procesamiento por lotes de cientos o miles de descripciones de flujo.
- Clasificacion previa en pipelines RAG: la etiqueta de arquitectura recomendada permite decidir si un caso necesita indice documental, permisos de herramientas o revision humana antes de invocar modelos mayores.

## Benchmarks y rendimiento

Evaluacion sobre 40 ejemplos de test no vistos, mismo prompt de sistema, plantilla de chat de Qwen3 con think desactivado y decodificacion greedy:

| Metrica | Qwen3-0.6B base | Adaptador LoRA |
|---|---|---|
| Validez estricta de JSON (sin bloques de codigo) | 0,8750 (35/40) | 1,0000 (40/40) |
| JSON parseable como objeto (permitiendo bloques de codigo) | 1,0000 | 1,0000 |
| Completitud de esquema (las 5 claves presentes) | 0,9750 | 1,0000 |
| Esquema completo y todos los valores permitidos | 0,8000 | 0,9750 |
| Exactitud en `workflow_category` | 0,2500 | 0,8500 |
| Exactitud en `recommended_architecture` | 0,1250 | 1,0000 |
| Exactitud en `local_rocm_tier` | 0,6750 | 1,0000 |
| Exactitud en `privacy_posture` | 0,4250 | 1,0000 |
| Exactitud en `first_step_action` | 0,2000 | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,6B en precision completa (bf16/fp16) ocupa del orden de 1,2 GB de pesos, mas la cache KV; en cuantizaciones de 8 bits ronda los 0,7 GB y en 4 bits por debajo de 0,5 GB, cifras estimadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: no se especifican GPU concretas. El autor etiqueta el proyecto como orientado a despliegue local AMD ROCm, aunque no publica mediciones de latencia ni de throughput.
- Compatibilidad con GPU de consumo: cabe con holgura en cualquier GPU de consumo con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090), y tambien en un Apple Silicon o en CPU dedicando un nucleo por instancia.
- Opciones de despliegue: `transformers` + `peft` segun el fragmento de uso del autor; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama si se fusiona el adaptador o si el runtime soporta carga de LoRA en caliente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La decodificacion es greedy y las salidas son de 5 campos, por lo que la longitud generada es muy corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en JSON estructurado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nerdmanai/nerdman-qwen3-0.6b-agent-lora` | 0,6B base + 1,15M entrenables | No disponible | 40/40 JSON valido estricto en su dominio | Apache-2.0 | Hugging Face, 41 descargas, 1 like |
| `Qwen/Qwen3-0.6B` (modelo base) | 0,6B | No disponible | 35/40 JSON estricto; 0,80 en esquema completo y valores permitidos | Apache-2.0 | Hugging Face, ampliamente descargado |
| Modelos genericos de 0,5B-1B (p. ej. familias Llama o SmolLM) | 0,5B-1B | No disponible | Requieren prompt y validacion posteriores; sin resultados publicados para esta tarea | Variable | Hugging Face |
| Otros adaptadores LoRA de esquema fijo para empresas | No disponible | No disponible | No disponible | Variable | Hugging Face |

El caso comparativo mas directo y el unico con datos numericos es el del modelo base: el adaptador multiplica por 3,4 la exactitud en `workflow_category`, por 8 en `recommended_architecture`, por 5 en `first_step_action` y ldera la validez estricta de JSON (40/40 frente a 35/40).

## Limitaciones y advertencias

- Tarea monoespecifica: el adaptador solo produce el objeto JSON de cinco campos; usarlo para generacion libre, razonamiento o codigo degrada la calidad esperada y no esta evaluado.
- Solo ingles: la etiqueta de idioma es `en` y no hay datos de evaluacion en castellano; la cobertura para textos de negocio en otros idiomas es incierta.
- Cifras de evaluacion sobre 40 ejemplos: los porcentajes de exactitud deben interpretarse con esa base muestral; una sola prediccion fallida en un campo equivale a 2,5 puntos.
- Dependencia del prompt de sistema: el autor indica que la evaluacion usa el mismo prompt de sistema con la lista de valores permitidos y la plantilla de chat de Qwen3 con think desactivada; alterar ese prompt puede variar el comportamiento.
- Esquema completo con valores permitidos en un 97,5 %: queda un 2,5 % de casos en los que todos los campos estan presentes pero algun valor no pertenece a la enumeracion, por lo que se recomienda validacion JSON Schema en produccion.
- Riesgo de alucinacion de codigos de sector o niveles de hardware: al ser un modelo de 0,6B, la recomendacion puede ser plausible pero incorrecta en casos ambiguos; el campo de primera accion no exime de revision humana.
- Sin datos de sesgo publicados; el dataset de entrenamiento (`NerdManLLC/enterprise-agentic-eval-suite`) es propio y no se documenta su composicion.
- Licencia Apache-2.0 en el adaptador, compatible con uso comercial, pero conviene verificar la licencia del modelo base Qwen3-0.6B para el despliegue previsto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nerdmanai/nerdman-qwen3-0.6b-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/NerdManLLC/enterprise-agentic-eval-suite
- Repositorio de PEFT: https://github.com/huggingface/peft
- Sitio del autor: https://nerdmanai.com
- Contacto del autor: hello@nerdmanai.com
- Artefactos de evaluacion en el repo: `eval_results.json` y directorio `eval/`
