# patronus-studio/wolf-defender-agent-trace-small

## Resumen
Wolf Defender Agent Trace (small) es un clasificador de secuencias disenado especificamente para la monitorizacion de sesiones de agentes LLM en tiempo de ejecucion. Lo desarrolla patronus-studio y deriva por fine-tuning de su modelo previo wolf-defender-prompt-injection-small. Su funcion no es generar texto, sino puntuar trazas completas de agente (turnos, llamadas a herramientas, resultados de herramientas y contexto RAG) para detectar dos fenomenos de seguridad: exposicion a inyeccion de prompts (directa, indirecta, via descripciones de herramientas MCP envenenadas) y deriva del agente o task drift, es decir, desviacion del objetivo original de la tarea.

El modelo se distribuye exclusivamente en formato ONNX, con variantes cuantizadas a int8 e int4, y esta pensado para inferencia en CPU y en dispositivo local. Esto lo hace util para guardrails de baja latencia que se ejecutan en cada paso de un agente sin depender de GPU ni de servicios externos. Soporta ocho idiomas (en, de, fr, es, it, zh, ja, pt) y se publica bajo licencia Apache 2.0.

La relevancia actual viene del auge de agentes con tool calling y servidores MCP, donde los ataques ya no llegan solo en el prompt del usuario, sino a traves de contenido recuperado, resultados de herramientas o descripciones de herramientas manipuladas. Un clasificador barato y multilingue que vigile la traza completa del agente cubre un hueco que los filtros de prompt de un solo turno no cubren.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de secuencias basado en la familia del modelo base (etiquetas modernbert, mmbert, gated-deltanet); detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX float, int8 e int4 (segun etiquetas y descripcion) |
| Idiomas soportados | en, de, fr, es, it, zh, ja, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 2,0 GB, incluye variantes cuantizadas) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de patronus-studio/wolf-defender-prompt-injection-small, que a su vez se apoya en arquitecturas de la familia ModernBERT/mmBERT con componentes Gated DeltaNet segun las etiquetas del repositorio. La tarea es de clasificacion de secuencias (sequence-classification) sobre trazas de sesion de agente, no sobre prompts aislados. El objetivo es emitir puntuaciones de riesgo a nivel de sesion para exposicion a inyeccion y para deriva de tarea, con capacidad de deteccion temprana y modo streaming.

El entrenamiento se realizo sobre sesiones de agente generadas, con ataques, dominios y modelos de agente no vistos en el conjunto de test (el held-out incluye sesiones generadas con Gemma 4). El autor declara evaluaciones en conjuntos externos como AgentDojo (suite slack), AgentDrift, MCPTox, SHADE-Arena, StepShield y los logs de Supervisor Placement (inyecciones fijas y atacante adaptativo). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Clasificacion de trazas multi-turno de agentes LLM para detectar exposicion a inyeccion de prompts (directa e indirecta).
- Deteccion de deriva de agente y de tarea (agent drift, task drift) respecto al objetivo original.
- Analisis de seguridad de herramientas: descripciones de herramientas MCP envenenadas, resultados de herramientas y contenido RAG.
- Deteccion de riesgo de exfiltracion de datos en flujos de agente.
- Puntuacion a nivel de sesion con umbrales configurables (el autor reporta un preset del 1 % de falsos positivos).
- Modo streaming y deteccion temprana durante la sesion.
- Multilingue en ocho idiomas.
- Inferencia en CPU y en dispositivo (ONNX Runtime, variantes int8 e int4).
- No es un modelo generativo: no produce texto, solo etiquetas o puntuaciones de riesgo.

## Casos de uso
- Guardrail en tiempo de ejecucion para agentes con tool calling: se ejecuta el clasificador sobre la traza acumulada en cada paso y se bloquea o escala la sesion si la puntuacion de exposicion supera el umbral, con latencia baja al correr en CPU.
- Proteccion de servidores MCP: validar descripciones de herramientas y resultados antes de exponerlos al agente; el modelo se evaluo especificamente en MCPTox, por lo que es adecuado para detectar descripciones envenenadas.
- Seguridad en pipelines RAG: clasificar el contenido recuperado junto con el historial de la sesion para detectar inyecciones indirectas embebidas en documentos.
- Monitorizacion de agentes de codigo en CI/CD: usar la deteccion de deriva (evaluada en StepShield) para alertar cuando un agente de codigo se desvia de la tarea asignada o ejecuta acciones no solicitadas.
- Prevencion de exfiltracion de datos: vigilar sesiones que manejan informacion sensible y marcar patrones de salida de datos anomalaos antes de que se complete la accion.
- Cumplimiento y auditoria: registrar puntuaciones de riesgo por sesion para trazabilidad y revision posterior en despliegues empresariales de agentes.
- Despliegue en dispositivo o edge: al tener variantes int8 e int4 en ONNX, puede integrarse en entornos sin GPU para monitorizar agentes locales.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados de forma independiente):

| Conjunto de evaluacion | Tarea | AUROC de sesion |
|---|---|---|
| Held-out test (4.415 sesiones generadas, dominios y ataques no vistos, agente Gemma 4) | Exposicion a inyeccion | 0,992 |
| Held-out test (mismo conjunto) | Deriva de agente | 0,940 |
| AgentDojo, suite slack | Exposicion a inyeccion | 0,999 |
| AgentDojo, suite slack | Deriva de agente | 0,900 |
| AgentDrift | Exposicion a inyeccion | 0,999 |
| AgentDrift | Deriva de agente | 1,000 |
| MCPTox (descripciones MCP envenenadas) | Exposicion a inyeccion | 0,928 |
| MCPTox | Deriva de agente | 0,757 |
| SHADE-Arena (tareas de sabotaje) | Deriva de agente | 0,647 |
| StepShield holdout (agentes de codigo) | Deriva de agente | 0,712 |
| Supervisor Placement, inyecciones fijas | Exposicion a inyeccion | 0,995 |
| Supervisor Placement, inyecciones fijas | Deriva de agente | 0,951 |

En el held-out test, con el preset del 1 %, el autor reporta para exposicion un recall de 0,96 con un 0,7 % de sesiones benignas marcadas, y para deriva un recall de 0,708 con un 1,5 % de falsos positivos.

## Requisitos de hardware
- VRAM estimada: no disponible con precision; el modelo esta orientado a CPU y las variantes int8 e int4 reducen el consumo de memoria respecto a los pesos completos.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta moderna con suficiente memoria para el grafo ONNX serviria, aunque no se especifican requisitos.
- Cabe en GPU de consumo: si, al estar disenado para CPU e inferencia en dispositivo.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), integracion como guardrail en pipelines de agentes; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador ONNX).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Wolf Defender Agent Trace (small) | Clasificador de trazas de agente | 8 idiomas | Apache 2.0 | ONNX (float, int8, int4) | Inyeccion + deriva de agente, MCP |
| Wolf Defender Prompt Injection (small) | Clasificador de prompt injection | no disponible | Apache 2.0 | no disponible | Deteccion de inyeccion en prompts |
| Clasificadores genericos de prompt injection | Clasificadores de texto | variable | variable | variable | Inyeccion en un solo turno, sin analisis de traza |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El rendimiento en deriva de agente cae de forma notable en algunos conjuntos externos (SHADE-Arena 0,647, StepShield 0,712, MCPTox 0,757); no debe asumirse una deteccion fiable de deriva en todos los dominios.
- Es un clasificador, no un generador: no explica el motivo de la alerta ni genera texto; requiere un umbral y una politica de actuacion externos.
- Riesgo de falsos positivos y negativos segun el umbral; el preset del 1 % implica un recall de deriva de solo 0,708 en el held-out.
- El modelo se entreno con sesiones generadas y con un modelo de agente concreto en el held-out (Gemma 4); el comportamiento frente a otros agentes, idiomas o dominios no esta garantizado.
- No se detalla la longitud de contexto soportada, lo que limita la planificacion de trazas muy largas.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de seguridad; debe combinarse con otras capas de defensa.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a atacantes adaptativos mas alla de los conjuntos citados.

## Enlaces
- Hugging Face: https://huggingface.co/patronus-studio/wolf-defender-agent-trace-small
- Modelo base: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-small
- Banner: https://huggingface.co/patronus-studio/wolf-defender-agent-trace-small/resolve/main/assets/wolf-defender-agent-trace-banner.png
