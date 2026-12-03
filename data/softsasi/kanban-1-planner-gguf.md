# Softsasi/Kanban-1-Planner-GGUF

## Resumen

Kanban-1-Planner-GGUF es la distribucion cuantizada y empaquetada de forma independiente del modelo Softsasi/Kanban-1-Planner, un ajuste fino mediante LoRA (rango 32) sobre la base Qwen/Qwen3-14B. Lo desarrolla Softsasi, empresa de IA con sede en Bangladesh, y esta especializado en la generacion de tableros Kanban estructurados en JSON a partir de instrucciones en lenguaje natural. El problema que aborda es concreto: convertir peticiones de planificacion de tareas en salida JSON valida y consumible por aplicaciones de gestion de proyectos, evitando el formateo libre tipico de los modelos genericos.

El modelo conserva la arquitectura transformer densa de Qwen3-14B, con aproximadamente 14.768 millones de parametros totales. Esta version GGUF se distribuye en cuantizacion Q4_K_M, con un tamano de repositorio de 9.0 GB, pensada para ejecucion local mediante Ollama, LM Studio y llama.cpp. La licencia es Apache 2.0 y los idiomas declarados son ingles y bengali.

Su relevancia actual reside en el nicho: es un modelo pequeno-medio, ejecutable en hardware de consumo, orientado a una tarea de salida estructurada muy acotada. No compite en razonamiento general, sino en fiabilidad de formato JSON para un dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer denso de la familia Qwen3, y se ajusta mediante un adaptador LoRA de rango 32 que despues se fusiona con los pesos base para producir un checkpoint completo. Sobre ese checkpoint fusionado se aplica la cuantizacion Q4_K_M para generar el artefacto GGUF distribuido en este repositorio. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

El dataset de entrenamiento es Softsasi/Kanban-1-Planner-Dataset, orientado a la generacion de tableros Kanban en JSON (tarea denominada "Export v1 JSON Kanban Board Generation" en el model-index). La innovacion tecnica principal no es arquitectonica, sino de especializacion: el ajuste empuja al modelo hacia la produccion de salida estructurada y consistente en un esquema JSON concreto, en lugar de mejorar capacidades generales.

## Capacidades

- Generacion de texto y salida estructurada en JSON para tableros Kanban.
- Planificacion de tareas: transforma descripciones en lenguaje natural en tarjetas, columnas y estados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y bengali segun los metadatos.
- Capacidad especial: generacion de JSON estructurado para un esquema de tablero de gestion de proyectos.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion automatica de tableros Kanban: el modelo recibe una descripcion de proyecto y devuelve un JSON con columnas y tarjetas listo para persistir en una base de datos o API de gestion de tareas.
- Integracion en herramientas de gestion de proyectos: como backend de un endpoint que convierte texto libre en estructuras de tablero consumibles por el frontend, gracias a su salida JSON especializada.
- Asistentes de planificacion para equipos: el modelo traduce reuniones o notas en tareas accionables organizadas por estado, adecuado por su ajuste al dominio.
- Automatizacion de backlog: generacion de tarjetas iniciales a partir de requisitos, util para prototipar rapidamente la estructura de un sprint.
- Despliegue local y privado: al distribuirse como GGUF Q4_K_M de 9.0 GB, permite ejecutar la planificacion en equipos sin enviar datos a la nube, relevante para entornos con requisitos de privacidad.
- Soporte en bengali e ingles: aplicaciones de gestion de proyectos para equipos bangladesies o bilingues, dado el soporte declarado de ambos idiomas.
- Prototipado con Ollama: integracion rapida en flujos de desarrollo mediante `ollama run hf.co/Softsasi/Kanban-1-Planner-GGUF` para validar la generacion de tableros antes de pasar a produccion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Export v1 JSON Kanban Board Generation | Kanban-1-Planner-Dataset (validation) | Validation Loss (Step 30) | 0.17946 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9.0 GB para el archivo Q4_K_M, mas overhead de contexto; en la practica se recomienda disponer de 10-12 GB de VRAM para margen.
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM, como RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM (por ejemplo RTX 3060 12 GB o superiores) usando la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama, LM Studio y llama.cpp, segun la model card. Tambien es compatible con endpoints segun los tags del repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kanban-1-Planner-GGUF | 14.768 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en JSON Kanban |
| Qwen/Qwen3-14B (base) | 14.768 M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista, sin especializacion Kanban |
| Otros modelos de salida estructurada | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion |

La comparacion mas directa es con su modelo base Qwen3-14B: Kanban-1-Planner anade especializacion en salida JSON para tableros, a costa de un ajuste de dominio que puede reducir su flexibilidad general. No se dispone de datos de rendimiento comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste LoRA esta orientado a la generacion de tableros Kanban en JSON; su rendimiento en tareas generales puede degradarse respecto al Qwen3-14B original.
- Riesgo de alucinacion: como todo modelo generativo, puede producir campos JSON o tareas inventadas; conviene validar el esquema de salida en produccion.
- Idiomas: solo se declaran ingles y bengali; el castellano no figura como idioma soportado.
- Contexto: no se especifica la longitud de contexto, lo que impide garantizar el manejo de entradas largas.
- Datos de benchmark limitados: el unico dato publicado es una validation loss en el paso 30, no verificada y no comparable con benchmarks estandar.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Adopcion muy baja: 453 descargas y 1 like en el momento de la ficha, lo que limita la evidencia de uso en entornos reales.
- Cuantizacion unica: solo se publica Q4_K_M, lo que restringe el ajuste fino entre calidad y tamano.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/Softsasi/Kanban-1-Planner-GGUF
- LoRA adaptador: https://huggingface.co/Softsasi/Kanban-1-Planner
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Kanban-1-Planner-Dataset
- Demo interactiva: https://huggingface.co/spaces/Softsasi/Kanban-1-Planner-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Aplicacion en produccion: https://www.softsasi.com/account#kanban
- GitHub: https://github.com/Softsasi/Kanban-1-Planner
- GitHub (suite unificada): https://github.com/Softsasi/-Softsasi-AI-Suite
- Ollama: https://ollama.com/Softsasi/kanban-1-planner
- Kaggle (modelo): https://www.kaggle.com/models/shakilanowersamrat/kanban-1-planner
- Kaggle (dataset): https://www.kaggle.com/datasets/shakilanowersamrat/kanban-1-planner-dataset-structured-json-and-edits
- Web del autor: https://www.softsasi.com
