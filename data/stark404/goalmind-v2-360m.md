# stark404/goalmind-v2-360m

## Resumen

GoalMind v2 (360M) es un ajuste fino completo de SmolLM2-360M-Instruct desarrollado por el usuario stark404, orientado especificamente a la descomposicion de objetivos en planes de tareas estructurados en JSON. El modelo recibe una meta en lenguaje natural (por ejemplo, "construir una app de tareas con React en 2 semanas") y devuelve un objeto JSON con un analisis breve, preguntas aclaratorias, y una lista de tareas con dependencias y criterios de finalizacion verificables. Tambien gestiona seguimientos sobre el plan, conversacion trivial y preguntas basicas de sintaxis de Python.

Tecnicamente es un transformer de arquitectura Llama con 361.821.120 parametros (32 capas, hidden de 960, atencion con grouped-query attention), entrenado mediante destilacion desde Qwen2.5-7B-Instruct: el profesor genero y reviso aproximadamente 11.400 conversaciones que constituyen el dataset de entrenamiento. El modelo se entreno en una unica RTX 3090 durante 19 minutos, lo que da una idea de su escala y de la economia del proceso.

Su relevancia practica radica en el nicho: no compite como modelo generalista, sino como componente especializado de planificacion estructurada ejecutable en CPU de portatil, con salida JSON parseable y licencia Apache-2.0. Es un ejemplo de destilacion de tarea especifica que prioriza fiabilidad de formato sobre amplitud de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden 960, grouped-query attention) |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrenado con longitud maxima de 1.536 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/llama.cpp) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer denso de arquitectura Llama con 32 capas, dimension oculta de 960 y atencion con grouped-query attention. El ajuste es completo (full fine-tune, sin LoRA), con la funcion de perdida aplicada unicamente sobre la respuesta final del asistente. Se entreno durante 2 epocas con learning rate 1e-4 (coseno, 3% de warm-up), batch efectivo de 16, longitud maxima de 1.536 tokens y precision bf16, en una sola RTX 3090 durante 19 minutos.

Los datos de entrenamiento consisten en 11.444 conversaciones de entrenamiento, 467 de validacion y 580 de test, destiladas desde Qwen2.5-7B-Instruct. El dataset cubre planes, respuestas fuera de tema, seguimientos y respuestas de sintaxis de Python cuyos ejemplos de codigo fueron ejecutados para obtener la salida real. No se menciona uso de RLHF ni DPO; el proceso es puramente de destilacion supervisada sobre datos generados y verificados por el profesor.

## Capacidades

- Generacion de planes estructurados en JSON a partir de un objetivo en lenguaje natural, con analisis, preguntas aclaratorias, lista de tareas, dependencias y criterios "done when" verificables.
- Deteccion de cuando formular preguntas aclaratorias (solo cuando la respuesta cambiaria el plan).
- Gestion de seguimientos sobre un plan existente (por ejemplo, "explica el paso 2", "anade un paso de testing", "hazlo mas corto"), aunque con fiabilidad limitada.
- Conversacion trivial y respuestas fuera de tema en formato JSON `{"reply": "..."}`.
- Respuestas basicas sobre sintaxis de Python con explicacion, bloque de codigo, salida y consejo (calidad limitada).
- Salida siempre en un unico objeto JSON con una de dos formas predefinidas, facil de parsear.
- Capacidad de ejecucion en CPU de portatil con latencias de 10-30 segundos por respuesta.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision ni audio.

## Casos de uso

- Descomposicion automatica de objetivos en herramientas de gestion de proyectos: el modelo recibe una meta de alto nivel y devuelve tareas con dependencias y criterios de finalizacion que pueden volcarse directamente en Jira, Linear o Notion mediante un parser JSON.
- Asistente de planificacion en aplicaciones de productividad personal: integrado en una app de escritorio o movil, convierte metas del usuario ("aprender a nadar en 2 meses") en planes accionables sin requerir GPU ni infraestructura cloud.
- Generacion de checklists para onboarding o procesos internos: a partir de una descripcion de proceso, produce pasos ordenados con criterios de validacion, util para documentacion operativa.
- Prototipado rapido de flujos de planificacion en investigacion: al ser pequeno y con licencia Apache-2.0, sirve como linea base reproducible para experimentos de destilacion o de generacion estructurada.
- Componente de preprocesamiento en pipelines de agentes: el plan JSON generado puede alimentar a un modelo mayor o a un orquestador que ejecute las tareas, actuando GoalMind como descomponedor barato en CPU.
- Educacion y demostraciones de destilacion: el repositorio incluye pipeline completo de datos y entrenamiento, lo que lo convierte en material didactico para ensenar destilacion de tarea especifica con presupuesto minimo (19 minutos en una RTX 3090).
- Generacion de preguntas aclaratorias en formularios inteligentes: el modelo decide cuando una meta es ambigua y devuelve preguntas que desbloquean la planificacion, integrable en interfaces de captura de requisitos.

## Benchmarks y rendimiento

Resultados sobre 580 conversaciones de test reservadas. "Temas no vistos" son categorias de objetivo excluidas del entrenamiento (jardineria, voluntariado, fotografia y video). El juez es el mismo modelo que genero los datos de entrenamiento, por lo que las puntuaciones de calidad deben leerse como comparativas, no absolutas.

| Metrica | Resultado |
|---|---|
| JSON valido del tipo correcto (plan vs reply) | 92-100% en todos los grupos |
| Calidad del plan, temas vistos (1-5, juez profesor; planes del profesor = 4,49) | 4,22 |
| Calidad del plan, temas no vistos (profesor = 4,53) | 4,01 |
| Seguimientos de cambio de plan efectivamente aplicados | 48% |
| Respuestas de sintaxis de Python que incluyen ejemplo de codigo | 15% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bf16/fp16 (361,8M parametros), alrededor de 0,4 GB en cuantizacion de 8 bits y 0,2 GB en 4 bits, mas overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3090 se uso para el entrenamiento, pero para inferencia basta una GTX 1650, RTX 3050 o integrada con suficiente RAM.
- Cabe en GPU consumer y en CPU de portatil; el autor indica latencias de 10-30 segundos por respuesta en CPU.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag `text-generation-inference`), endpoints compatibles, y conversion a GGUF para llama.cpp u Ollama (no documentada oficialmente por el autor).
- Latencia y throughput: 10-30 segundos por respuesta en CPU segun el autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoalMind v2 360M | 361,8M | No disponible (entrenado a 1.536) | Planificacion JSON por destilacion | Apache-2.0 | Hugging Face, GitHub |
| SmolLM2-360M-Instruct | 361,8M | 8.192 tokens (segun model card del base) | Instruccion general | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (profesor) | 7,6B | 32.768 tokens (segun model card del profesor) | Instruccion general | Apache-2.0 | Hugging Face |

La comparativa con el modelo base es la mas directa: GoalMind sacrifica generalidad y contexto largo a cambio de fiabilidad de formato JSON y especializacion en planificacion. Frente al profesor Qwen2.5-7B-Instruct, GoalMind es unas 21 veces mas pequeno y ejecutable en CPU, pero solo cubre la tarea de planificacion y con calidad inferior (4,22 frente a 4,49 en temas vistos).

## Limitaciones y advertencias

- Los cambios de plan solicitados solo se aplican en aproximadamente el 48% de los casos; a menudo devuelve el plan anterior sin modificar.
- Las respuestas de sintaxis de Python son debiles: solo el 15% incluye ejemplo de codigo y las explicaciones pueden ser incorrectas. No debe usarse para ensenar programacion.
- Solo mantiene un intercambio previo en el historial; no soporta conversaciones multi-turno largas.
- Solo ingles; no hay soporte multilingue.
- Sin conocimiento posterior a los datos de entrenamiento (fecha de creacion del modelo: diciembre de 2026).
- Los planes pueden ser genericos u omitir pasos; deben revisarse antes de actuar sobre ellos en contextos criticos.
- Riesgo de alucinacion en explicaciones tecnicas y en la seleccion de pasos para dominios no vistos.
- La evaluacion la realiza el mismo modelo profesor que genero los datos, lo que introduce sesgo de auto-preferencia en las puntuaciones de calidad.
- Licencia Apache-2.0 permite uso comercial, pero la calidad en tareas fuera de planificacion no esta garantizada.
- No dispone de tool calling ni capacidades de agente, por lo que no debe integrarse como orquestador autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stark404/goalmind-v2-360m
- Repositorio GitHub (app, servidor FastAPI y pipeline): https://github.com/STARK-4044/goalmind
- Documento de arquitectura de entrenamiento: `TRAINING_ARCHITECTURE.md` en el repositorio GitHub
- Servidor de referencia: https://github.com/STARK-4044/goalmind/blob/main/small/server.py
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Modelo profesor Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
