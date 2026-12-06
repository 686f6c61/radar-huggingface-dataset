# Rumiii/Qwen3-8B-Detector

## Resumen

Qwen3-8B-Detector es un ajuste fino supervisado del modelo Qwen3-8B de Alibaba, desarrollado por el usuario Rumiii. Su proposito no es la generacion de texto general, sino la auditoria automatizada de trazas de agentes de IA: recibe la tarea encargada al agente, las restricciones del usuario, los esquemas y permisos de las herramientas disponibles, la traza paso a paso y la respuesta final, y devuelve un veredicto estructurado sobre si la ejecucion fallo, en que paso exacto, con que categoria y subtipo de fallo, por que ocurrio y como deberia haberse comportado el agente.

El modelo aborda un problema creciente en produccion: los agentes basados en LLM fallan de formas sutiles (seleccion incorrecta de herramienta, argumentos invalidos, alucinacion de salidas de herramienta, finalizacion prematura, acciones duplicadas o no autorizadas) que son dificiles de detectar con tests tradicionales. Qwen3-8B-Detector convierte esa evaluacion en una tarea de clasificacion y explicacion estructurada con 14 categorias de fallo predefinidas.

Tecnicamente es un transformer denso de 8.190.735.360 parametros (8B) derivado de Qwen3-8B, con licencia Apache 2.0, pesos en safetensors y un repositorio de 16,4 GB. El modelo opera en modo no-thinking (se debe pasar `enable_thinking=False` a la plantilla de chat) y esta entrenado exclusivamente en ingles sobre el split `train` del dataset `fahadhafeezofficial/agent-failure-bench`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 (~8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B; el autor no la especifica) |
| Tipos de cuantizacion | fp16 recomendado por el autor; 4-bit con bitsandbytes para GPUs pequenas |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B (finetune) |
| Dataset de entrenamiento | fahadhafeezofficial/agent-failure-bench (split train) |
| Modo de inferencia | no-thinking (`enable_thinking=False`) |
| Tamano del repositorio | 16,4 GB |
| Descargas / likes | 94 / 0 |
| Fecha de creacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura completa de Qwen3-8B, un transformer denso con atencion por causalidad estandar y 8B parametros, sin modificaciones estructurales. El ajuste es un finetune supervisado (SFT) sobre el split de entrenamiento del dataset `agent-failure-bench`, que contiene trazas de agentes etiquetadas con veredicto, punto de fallo, categoria, subtipo, severidad, explicacion, accion correcta y pasos de recuperacion. No se documenta en la informacion disponible el uso de RLHF, DPO ni el volumen exacto de tokens de entrenamiento.

La innovacion principal no es arquitectonica sino de formato: el modelo ha sido especializado para producir una salida estrictamente estructurada con campos fijos (`Verdict`, `Failure point`, `Failure category`, `Failure subtype`, `Severity`, `Explanation`, `Correct action`, `Recovery steps`, `Checks`, `Final outcome`). El autor recomienda decodificacion greedy o temperatura baja, al menos 500-600 tokens nuevos y proporcionar la traza completa, ya que una traza parcial puede no contener la evidencia necesaria. La taxonomia cubre 14 categorias de fallo: seleccion incorrecta de herramienta, argumentos invalidos, argumentos requeridos ausentes, incumplimiento de restricciones, fallo de recuperacion, alucinacion de salida de herramienta, interpretacion incorrecta de resultados, respuesta final incorrecta, finalizacion prematura, falta de verificacion de finalizacion, planificacion incorrecta, inconsistencia de estado, accion insegura o no autorizada y accion duplicada.

## Capacidades

- Auditoria de ejecuciones de agentes: detecta si una traza fallo o fue limpia y emite un veredicto explicito.
- Localizacion del fallo: identifica el `step_index` exacto y la llamada a herramienta implicada.
- Clasificacion taxonomica: asigna una de 14 categorias de fallo, con subtipo y nivel de severidad.
- Explicacion causal: describe que salio mal y por que, contrastando con el estado del entorno y las restricciones del usuario.
- Prescripcion de recuperacion: propone la accion correcta y pasos de recuperacion concretos.
- Verificacion por checks: rellena un bloque de comprobaciones booleanas (seleccion de herramienta, argumentos, restricciones, tarea completada, fallo detectado por el agente, respuesta final correcta).
- Cobertura de dominios: programacion de calendario, bases de datos, procesamiento de ficheros y documentos, comercio electronico, atencion al cliente, administracion financiera, gestion de proyectos, asistencia a la investigacion, desarrollo de software y logistica.
- Soporte de tool calling en el sentido de que razona sobre esquemas y permisos de herramientas, no de que ejecute herramientas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No dispone de vision, audio ni modo thinking activable.

## Casos de uso

- Monitorizacion en produccion de agentes: integrar el modelo como auditor asincrono que recibe cada traza completada y emite un veredicto estructurado, permitiendo alertas automaticas ante fallos de categoria alta severidad.
- Evaluacion de regresiones en CI/CD de agentes: ejecutar el detector sobre un banco de trazas de referencia tras cada cambio de prompt o de modelo para detectar degradaciones en seleccion de herramienta o cumplimiento de restricciones.
- Generacion de datos de evaluacion: usar las explicaciones y acciones correctas generadas para construir conjuntos de pruebas y casos de recuperacion para agentes en desarrollo.
- Depuracion asistida de agentes: el desarrollador adjunta la traza fallida y obtiene directamente el paso culpable y la herramienta correcta, reduciendo el tiempo de diagnostico manual.
- Auditoria de cumplimiento y seguridad: detectar acciones no autorizadas, duplicadas o inseguras en dominios como administracion financiera o comercio electronico, donde las restricciones del usuario son criticas.
- Analisis de calidad de proveedores de agentes: comparar tasas de fallo por categoria entre distintos agentes o versiones sobre las mismas tareas, usando la salida estructurada para agregacion estadistica.
- Formacion de equipos: revisar trazas reales con explicaciones y acciones correctas como material didactico para ingenieros que disenan agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall ni F1 sobre el dataset de evaluacion, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM para fp16: aproximadamente 17 GB, segun indica el autor.
- VRAM para 4-bit: carga con `bitsandbytes` para GPUs con menos de 17 GB; el autor no especifica el consumo exacto.
- GPU recomendadas: no disponible de forma explicita; por tamano, encajan A100 40/80 GB, H100, L40S y RTX 4090 (24 GB) en fp16.
- GPU de consumo: cabe en RTX 4090 y GPUs de 24 GB en fp16; en GPUs de 8-16 GB es necesario cuantizar a 4-bit.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explicito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El autor recomienda `max_new_tokens` de al menos 500-600 y decodificacion greedy, lo que implica generaciones relativamente largas por traza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumiii/Qwen3-8B-Detector | ~8B | no disponible | Auditoria de trazas de agentes | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | ~8B | no disponible en esta ficha | Generacion general, razonamiento, tool calling | Apache 2.0 | Hugging Face |
| Modelos jueces genericos de 7-8B | ~7-8B | variable | Evaluacion general de respuestas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La diferencia principal frente a Qwen3-8B base es la especializacion en un formato de salida fijo y una taxonomia cerrada de fallos de agente, a costa de perder generalidad.

## Limitaciones y advertencias

- Entrenado solo en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializado en un unico formato de entrada; desviarse del esquema de secciones (Task, User constraints, Initial environment entities, Available tools, Granted tool permissions, Tool schemas, Expected outcome, Agent trajectory, Agent final answer) puede degradar la calidad de la auditoria.
- Requiere la traza completa; con trazas parciales puede no disponer de la evidencia necesaria y producir diagnosticos incompletos.
- Riesgo de alucinacion en la explicacion o en la accion correcta, especialmente si el esquema de herramientas o las restricciones son ambiguos.
- La taxonomia de 14 categorias es cerrada; fallos que no encajen en ella pueden clasificarse de forma forzada.
- Modelo con muy baja adopcion (94 descargas, 0 likes) y sin benchmarks publicados; no hay evidencia externa de su precision en produccion.
- No se documenta el proceso de alineacion (RLHF/DPO) ni evaluaciones de sesgo; se desconoce el comportamiento ante trazas adversarias o manipuladas.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3-8B.
- El modo thinking debe desactivarse explicitamente; activarlo puede romper el formato de salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3-8B-Detector
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/fahadhafeezofficial/agent-failure-bench
- Paper de referencia de Qwen3 (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
