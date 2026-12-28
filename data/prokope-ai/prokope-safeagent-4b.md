# ProKope-AI/ProKope-SafeAgent-4B

## Resumen

ProKope-SafeAgent-4B es un modelo de clasificacion de texto y extraccion de caracteristicas desarrollado por ProKope-AI, disenado como guardrail para agentes: evalua la seguridad de llamadas a herramientas (tool-call safety) y decide si una accion propuesta por un agente debe permitirse o bloquearse. Deriva de Qwen/Qwen3-4B mediante fine-tuning y se distribuye con arquitectura custom (`prokope_safeagent`) y pipeline `text-classification`.

El modelo sigue el paradigma de "system-one" (razonamiento rapido, no deliberativo), orientado a decisiones binarias o de clasificacion de baja latencia dentro de bucles de agentes autonomos. Su proposito es actuar como capa de control en entornos donde un agente ejecuta comandos o invoca herramientas potencialmente peligrosas, y los datos de evaluacion declarados en la model card hacen referencia a benchmarks de tareas terminales de horizonte largo (`ia03/terminal-bench` e `IntelligenceLab/Long-Horizon-Terminal-Bench`).

Con 4.027.737.097 parametros y un repositorio de 8,1 GB en safetensors, es relevante por su enfoque especializado: no compite en generacion generalista sino en seguridad de agentes. El acceso esta restringido (gated) y la licencia es propietaria (`prokope-proprietary`), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-4B con implementacion custom (`prokope_safeagent`) |
| Parametros totales | 4.027.737.097 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | prokope-proprietary (licencia `other` en el Hub, acceso restringido) |
| Formato de pesos | safetensors (libreria `transformers`, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3-4B (familia Qwen3, transformer denso de aproximadamente 4.000 millones de parametros) y se somete a fine-tuning supervisado por ProKope-AI para convertirlo en un clasificador de decisiones de seguridad. La model card declara la arquitectura `prokope_safeagent` y exige `trust_remote_code` o codigo custom para cargar el modelo, lo que implica una cabecera de clasificacion y logica de preprocesado propias sobre el backbone Qwen3. La pipeline declarada es `text-classification` y los tags incluyen `feature-extraction` y `decision-model`, coherente con un uso como evaluador de acciones de agente.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento. Los datasets referenciados en los metadatos (`ia03/terminal-bench` e `IntelligenceLab/Long-Horizon-Terminal-Bench`) apuntan a evaluacion en entornos de terminal de horizonte largo, pero no se detalla su uso como datos de entrenamiento frente a evaluacion.

## Capacidades

- Clasificacion de seguridad de llamadas a herramientas (tool-call safety) en agentes autonomos.
- Funcion como guardrail (decision-model) para permitir o bloquear acciones propuestas por un agente.
- Clasificacion de texto en ingles con salida orientada a decision.
- Extraccion de caracteristicas (feature-extraction) como uso secundario declarado.
- Enfoque "system-one": decisiones rapidas sin cadena de razonamiento deliberativa.
- Modelo asociado a evaluacion en tareas de terminal (terminal-bench), aunque no se detalla el protocolo de evaluacion.
- Soporte de tool calling nativo: no disponible; el modelo evalua tool calls, no se declara que las emita.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Vision, audio o modos think: no disponibles.

## Casos de uso

- Guardrail en agentes de escritura en terminal: interponer el modelo antes de ejecutar comandos sobre el sistema de ficheros, bloqueando operaciones destructivas (`rm`, escrituras fuera de sandbox) antes de que el agente las lance.
- Control de llamadas a APIs externas: validar cada tool call generada por un agente antes de enviarla, reduciendo el riesgo de exfiltracion de datos o invocaciones a endpoints no autorizados.
- Pipeline de revision en CI/CD: ejecutar el clasificador sobre las acciones que un agente de codigo propone durante tareas automatizadas de reparacion o refactorizacion, como capa adicional a las politicas estaticas.
- Supervisio de agentes de horizonte largo: en tareas multistep de terminal, clasificar cada decision intermedia y abortar la trayectoria cuando el riesgo supera un umbral configurable.
- Filtro de entrada en aplicaciones de asistencia: analizar prompts o comandos en lenguaje natural antes de pasarlos al modelo generador, bloqueando categorias de riesgo definidas por la organizacion.
- Auditoria y post-procesado: extraer caracteristicas y etiquetas de seguridad sobre un registro de acciones historicas de agentes para generar informes de cumplimiento y analisis de incidentes.
- Seleccion de politicas en orquestadores multiagente: usar el modelo como arbitro que decide si se delega una accion a un subagente con permisos elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los metadatos referencian los datasets `ia03/terminal-bench` e `IntelligenceLab/Long-Horizon-Terminal-Bench` y el tag `eval-results`, pero no se incluyen cifras ni tablas comparativas.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 8-9 GB solo para pesos (4.027.737.097 parametros), mas overhead de activaciones y del codigo custom.
- Cuantizacion en 8 bits: alrededor de 4-5 GB de VRAM; en 4 bits, aproximadamente 2-3 GB, aunque no se declaran cuantizaciones oficiales publicadas para este checkpoint.
- GPU recomendadas: A100 u H100 para despliegue con concurrencia; L40S o A10G como alternativas de inferencia.
- Consumer GPU: cabe en tarjetas de 12 GB o superiores (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) en bf16 con margen, o en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: `transformers` con `trust_remote_code` es el minimo viable; vLLM y TGI son opciones si soportan arquitectura custom; no se declara soporte GGUF ni Ollama en los metadatos.
- Latencia y throughput: no disponibles. Por su naturaleza de modelo "system-one" y 4B, se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProKope-SafeAgent-4B | 4,03B | Guardrail de tool calls / clasificacion de seguridad | no disponible | propietaria (gated) | Hub con acceso restringido |
| Qwen/Qwen3-4B (base) | ~4B | Generacion de texto general | no disponible en esta ficha | Apache 2.0 (segun modelo base) | Publico en el Hub |
| Modelos guardrail de clasificacion de texto (p. ej., clasificadores de seguridad 4B) | 1-8B | Clasificacion de seguridad generica | no disponible | variable | variable |

La comparativa se limita a la relacion directa con su modelo base, dado que no se dispone de datos de rendimiento del modelo ni de especificaciones verificadas de alternativas especializadas en seguridad de agentes dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Licencia propietaria (`prokope-proprietary`): el uso comercial exige revisar los terminos de ProKope-AI; la distribucion es gated y requiere aceptar condiciones.
- Solo ingles: los metadatos declaran `en` como unico idioma; no hay garantia de comportamiento en castellano u otros idiomas.
- Cobertura limitada de contexto: la longitud de contexto no esta publicada, lo que impide planificar tareas con historial largo sin pruebas previas.
- Riesgo de falsos negativos: como clasificador de seguridad, un fallo de deteccion puede permitir acciones destructivas del agente; debe combinarse con sandboxing y permisos minimos.
- Riesgo de falsos positivos: metricas desconocidas; un guardrail demasiado conservador puede bloquear trayectos validos en produccion.
- Requiere codigo custom (`custom_code` y preprocesado propio): la portabilidad a frameworks de inferencia genericos (vLLM, TGI, llama.cpp) no esta garantizada.
- Datos de entrenamiento no publicados: no se puede auditar el dataset ni evaluar sesgos de forma independiente.
- No es un modelo generativo de uso general: los tags lo orientan a clasificacion y feature extraction; no debe asumirse capacidad de generacion o de emision de tool calls.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProKope-AI/ProKope-SafeAgent-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset referenciado: https://huggingface.co/datasets/ia03/terminal-bench
- Dataset referenciado: https://huggingface.co/datasets/IntelligenceLab/Long-Horizon-Terminal-Bench
- Paper, repositorio y demo: no disponibles en la informacion proporcionada.
