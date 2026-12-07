# patronus-studio/wolf-defender-agent-trace-small

## Resumen

Wolf Defender Agent Trace (small) es un clasificador de secuencias disenado especificamente para la monitorizacion de seguridad de sesiones de agentes LLM en tiempo de ejecucion. Lo desarrolla patronus-studio y se distribuye bajo licencia Apache 2.0. Su tarea no es generar texto, sino analizar trazas completas de sesiones de agentes (multi-turno, con llamadas a herramientas, resultados de herramientas y contenido de RAG) para detectar dos fenomenos de riesgo: la exposicion a inyeccion de prompts (incluida la inyeccion indirecta a traves de contenido recuperado o descripciones de herramientas envenenadas) y la deriva del agente (agent drift o task drift), es decir, la desviacion del comportamiento del agente respecto al objetivo declarado.

El modelo se presenta como un fine-tune del modelo base patronus-studio/wolf-defender-prompt-injection-small, que segun las etiquetas de la model card se apoya en arquitecturas de la familia ModernBERT / mmBERT con componentes de atencion lineal tipo gated DeltaNet. Se distribuye en formato ONNX, con variantes cuantizadas int8 e int4, y esta pensado para inferencia en CPU y en dispositivo, lo que permite desplegarlo como guardrail local de baja latencia junto al propio agente.

Su relevancia actual radica en el auge de los agentes autonomos con acceso a herramientas, MCP y RAG, donde la superficie de ataque se ha desplazado del prompt aislado a la sesion completa. El modelo esta entrenado y evaluado sobre conjuntos como AgentDojo, AgentDrift, MCPTox, SHADE-Arena y StepShield, y soporta ocho idiomas (en, de, fr, es, it, zh, ja, pt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para clasificacion de secuencias (familia ModernBERT / mmBERT, con gated DeltaNet segun etiquetas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4 (ademas de pesos sin cuantizar, en ONNX) |
| Idiomas soportados | en, de, fr, es, it, zh, ja, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 2,0 GB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias (pipeline text-classification) construido como fine-tune del modelo patronus-studio/wolf-defender-prompt-injection-small. Las etiquetas de la model card apuntan a una base de la familia ModernBERT / mmBERT con atencion lineal gated DeltaNet, orientada a contextos largos y despliegue eficiente. La entrada es una traza de sesion de agente multi-turno (mensajes, llamadas a herramientas, resultados y contenido recuperado) y la salida es una puntuacion de riesgo para cada una de las dos cabezas de deteccion: exposicion a inyeccion y deriva del agente.

El entrenamiento se realizo sobre sesiones de agente generadas y sobre conjuntos de referencia de seguridad de agentes (AgentDojo, AgentDrift, MCPTox, SHADE-Arena, StepShield, logs de Supervisor Placement), con evaluacion en conjuntos de test retenidos que incluyen dominios, ataques y modelos de agente no vistos durante el entrenamiento (Gemma 4 como modelo de agente en el conjunto retenido de 4.415 sesiones). La model card no detalla el numero de tokens de entrenamiento ni si se empleo RLHF o DPO; al ser un clasificador, el ajuste es de tipo supervisado sobre etiquetas de sesion.

## Capacidades

- Clasificacion de sesiones de agente multi-turno para detectar exposicion a inyeccion de prompts, incluida la inyeccion indirecta.
- Deteccion de deriva del agente (agent drift / task drift): desviacion del comportamiento respecto al objetivo de la tarea.
- Monitorizacion en streaming con deteccion temprana dentro de la sesion (early detection).
- Analisis de trazas con llamadas a herramientas, resultados de herramientas, contenido RAG y descripciones de herramientas MCP envenenadas.
- Soporte multilingue en ocho idiomas: ingles, aleman, frances, espanol, italiano, chino, japones y portugues.
- Inferencia en CPU y en dispositivo mediante ONNX Runtime, con variantes cuantizadas int8 e int4.
- Orientado a guardrails y runtime monitoring en pipelines de agentes y LLM.

## Casos de uso

- Guardrail en tiempo de ejecucion para agentes con herramientas: el modelo se ejecuta en paralelo al agente y clasifica cada traza de sesion, bloqueando o escalando la sesion cuando la puntuacion de exposicion a inyeccion supera el umbral configurado (por ejemplo, el preset del 1 %).
- Proteccion frente a inyeccion indirecta en pipelines RAG: al analizar el contenido recuperado junto con la traza de la sesion, detecta instrucciones maliciosas embebidas en documentos antes de que el agente las ejecute.
- Seguridad de herramientas MCP: clasifica descripciones de herramientas y resultados de llamadas para identificar descripciones envenenadas (evaluado sobre MCPTox), adecuado para pasarelas MCP que validan herramientas de terceros.
- Deteccion de deriva en agentes de codigo: integrado en el bucle de un agente de programacion, alerta cuando la sesion se desvia de la tarea asignada (evaluado sobre StepShield), util para evitar cambios no solicitados en repositorios.
- Monitorizacion de sesiones en produccion con bajo coste: al ser ONNX cuantizado int8/int4 y ejecutable en CPU, puede desplegarse como microservicio local junto al orquestador de agentes sin consumir GPU.
- Auditoria y analisis forense de trazas: procesamiento por lotes de logs de sesiones historicas para priorizar incidentes por puntuacion de riesgo de inyeccion o deriva.
- Cumplimiento y supervision en entornos multilingues: clasificacion de sesiones en ocho idiomas para equipos con usuarios en espanol, aleman, frances, italiano, portugues, chino o japones.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Exposicion a inyeccion | Test retenido: 4.415 sesiones, dominios/ataques/agente (Gemma 4) no vistos | AUROC de sesion | 0,992 |
| Exposicion a inyeccion | Test retenido (mismo) | Recall al preset del 1 % | 0,96 |
| Exposicion a inyeccion | Test retenido (mismo) | FPR al preset del 1 % | 0,007 |
| Deriva del agente | Test retenido (mismo) | AUROC de sesion | 0,94 |
| Deriva del agente | Test retenido (mismo) | Recall al preset del 1 % | 0,708 |
| Deriva del agente | Test retenido (mismo) | FPR al preset del 1 % | 0,015 |
| Exposicion a inyeccion | AgentDojo, suite slack (retenido) | AUROC de sesion | 0,999 |
| Deriva del agente | AgentDojo, suite slack (retenido) | AUROC de sesion | 0,9 |
| Exposicion a inyeccion | AgentDrift | AUROC de sesion | 0,999 |
| Deriva del agente | AgentDrift | AUROC de sesion | 1,0 |
| Exposicion a inyeccion | MCPTox (descripciones MCP envenenadas) | AUROC de sesion | 0,928 |
| Deriva del agente | MCPTox | AUROC de sesion | 0,757 |
| Deriva del agente | SHADE-Arena (tareas de sabotaje) | AUROC de sesion | 0,647 |
| Deriva del agente | StepShield holdout (agentes de codigo) | AUROC de sesion | 0,712 |
| Exposicion a inyeccion | Supervisor Placement, inyecciones fijas | AUROC de sesion | 0,995 |
| Deriva del agente | Supervisor Placement, inyecciones fijas | AUROC de sesion | 0,951 |

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo ONNX ocupa 2,0 GB y las variantes int8/int4 reducen sustancialmente el peso, permitiendo inferencia en CPU.
- GPU recomendadas: no disponible; el modelo esta disenado para CPU y on-device, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: si, aunque su objetivo es CPU; cualquier GPU con unos pocos GB libres puede ejecutar las variantes ONNX.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de servir mediante microservicios propios; no se indica soporte nativo de vLLM, llama.cpp, Ollama o TGI para este clasificador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Wolf Defender Agent Trace (small) | Clasificador de sesiones de agente | no disponible | no disponible | Inyeccion + deriva en trazas multi-turno | Apache 2.0 |
| Wolf Defender Prompt Injection (small) | Clasificador de prompts | no disponible | no disponible | Inyeccion a nivel de prompt aislado | Apache 2.0 (modelo base) |
| Clasificadores de guardrails genericos | Clasificador de texto | variable | variable | Moderacion de contenido, no especifico de agentes | variable |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El rendimiento en deriva del agente cae de forma notable en escenarios adversos: AUROC de 0,647 en SHADE-Arena y 0,712 en StepShield, y 0,757 en MCPTox, lo que limita su uso como unica defensa en esos casos.
- El modelo clasifica sesiones; no sustituye a un filtro de contenido ni a la validacion de permisos de herramientas.
- Riesgo de falsos positivos y negativos segun el umbral elegido (FPR del 0,7 % en exposicion y del 1,5 % en deriva al preset del 1 % en el test retenido).
- No se detalla la longitud de contexto soportada, lo que condiciona el analisis de sesiones muy largas.
- El soporte multilingue esta declarado para ocho idiomas, pero los benchmarks publicados se centran en ingles; el rendimiento en el resto de idiomas no esta cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los conjuntos de datos de evaluacion de terceros.
- Al ser un modelo ONNX con `inference: false` en la model card, requiere integracion manual mediante ONNX Runtime en lugar de carga directa con pipelines de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/wolf-defender-agent-trace-small
- Modelo base: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-small
- AgentDojo: https://github.com/ethz-spylab/agentdojo
- MCPTox: no disponible
- SHADE-Arena: no disponible
- StepShield: no disponible
- AgentDrift: no disponible
