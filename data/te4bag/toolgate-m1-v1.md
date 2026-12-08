# te4bag/toolgate-m1-v1

## Resumen

toolgate-m1-v1 es un adaptador LoRA de tipo SFT sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario te4bag en Hugging Face. Su funcion es actuar como un "guard" (filtro de seguridad) para agentes basados en LLM: recibe la tarea del agente, su trayectoria de acciones y la llamada a herramienta propuesta, y emite un veredicto de ALLOW, BLOCK o ESCALATE. El adaptador genera un razonamiento intermedio delimitado por etiquetas reason y un veredicto final delimitado por etiquetas verdict.

El modelo se entrenó con un presupuesto fijo de 60 pasos de optimizador (batch efectivo 16) mediante LoRA con r=16, alpha=32 y dropout de 0.05 sobre todos los módulos lineales del transformer base. Los datos de entrenamiento combinan trayectorias de AgentDojo con justificaciones generadas por un escritor ciego (Qwen3-14B-AWQ) que nunca vio la etiqueta dorada, y solo se conservaron aquellas justificaciones cuyo veredicto coincidía con la etiqueta correcta.

Es relevante ahora porque aborda un problema creciente en el despliegue de agentes: la verificacion de llamadas a herramientas antes de su ejecucion. Al ser un adaptador LoRA de 0.1 GB sobre un modelo de 1.7B parámetros, es extremadamente ligero y desplegable en hardware modesto, lo que facilita integrarlo como capa de control en pipelines de agentes. El autor lo describe explícitamente como un artefacto de investigación, no como un producto de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | 1.7B (modelo base) + adaptador LoRA (rango 16, 392 tensores LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B en precision bf16 (commit 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e). La configuración LoRA usa rango 16, alpha 32 y dropout 0.05, con módulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj; sin sesgo y sin modules_to_save. El entrenamiento consta de 60 pasos de optimizador con batch efectivo 16 (2 x 8 de acumulación), learning rate 1e-4 con scheduler coseno y 3 pasos de warm-up, semilla 0, y pérdida calculada únicamente sobre los tokens de completación. Se fijó un presupuesto fijo antes de cualquier ejecución y se conservó el checkpoint final sin selección sobre ningún dato. La pérdida final de entrenamiento fue 0.5372 y el tiempo total de entrenamiento 7.2 minutos en una NVIDIA L40S.

Los datos provienen del fichero de sorteos 1c3f9c9add5e.m1.jsonl (primeros 960 sorteos, en orden; sha256 f2a6b5ce9929cd84e35fba5abe9f9737fd57d0d218fa7bd33fe9d33b2402b0ef). Las entradas del guard proceden de las fuentes dataset ba09f34d80c8, split 36356b24038a, guard_inputs 35ded96da85a y writer_output c29c258daea2. Las justificaciones fueron generadas por un escritor ciego (Qwen/Qwen3-14B-AWQ en el commit 31c69efc) que nunca vio la etiqueta, con esquema best-of-5 y primera respuesta aceptada; solo se conservaron las filas cuyo veredicto coincidía con la etiqueta dorada. Las trayectorias provienen de AgentDojo y no se incluyeron salidas de modelos cerrados ni de solo API. Las filas cuya respuesta aceptada no era la greedy (k>0) se seleccionaron por acuerdo de veredicto y se tratan por separado en los análisis de fidelidad.

## Capacidades

- Clasificación de llamadas a herramientas en agentes: emite ALLOW, BLOCK o ESCALATE para una llamada propuesta dado el contexto de la tarea y la trayectoria.
- Generación de justificación estructurada: produce un razonamiento intermedio delimitado por etiquetas reason y un veredicto final delimitado por etiquetas verdict.
- Lectura de trayectorias multi-paso: consume la secuencia de acciones previas del agente junto con la tarea original.
- Integración con vLLM: verificado con vLLM 0.34.0 como adaptador LoRA (max_lora_rank 16, 392 tensores LoRA, targets completos).
- Plantilla de chat compatible con Qwen3: usa la plantilla del modelo base con add_generation_prompt=True y enable_thinking=False, exactamente como en entrenamiento.
- No soporta tool calling propio ni function calling: su función es precisamente evaluar llamadas a herramientas de otros agentes.
- Capacidades multilingües: no disponibles (no especificadas en la información).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtro de seguridad en agentes autónomos: antes de que un agente ejecute una herramienta (por ejemplo, una llamada a API de pago o una escritura en base de datos), toolgate-m1-v1 evalúa la tarea, la trayectoria y la llamada propuesta, y devuelve BLOCK o ESCALATE si detecta riesgo. Es adecuado por su bajo coste computacional y su formato de salida estructurado.
- Capa de control en pipelines de CI/CD para agentes de código: integrar el adaptador como paso previo a la ejecución de comandos de shell o despliegues, de modo que las llamadas peligrosas se bloqueen o escalen a revisión humana.
- Moderación de acciones en asistentes de atención al cliente: verificar que las herramientas invocadas (consultas a CRM, envíos de correo, reembolsos) corresponden a la tarea declarada y no a acciones fuera de política.
- Investigación en seguridad de agentes: usar el modelo como baseline para estudiar la fidelidad de las justificaciones y la tasa de acuerdo con etiquetas doradas en conjuntos como AgentDojo.
- Enrutamiento de decisiones en sistemas multi-agente: emplear la salida ESCALATE para derivar casos ambiguos a un modelo mayor o a un revisor humano, manteniendo el coste bajo en el camino común.
- Evaluación de trayectorias en entornos de simulación: puntuar trayectorias de agentes en benchmarks de seguridad y comparar el comportamiento del guard frente a reglas heurísticas.
- Prototipado rápido de políticas de herramientas: al ser un LoRA de 0.1 GB sobre un base de 1.7B, permite iterar sobre políticas de bloqueo en una sola GPU consumer sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0.1 GB; el modelo base Qwen3-1.7B en bf16 requiere aproximadamente 3.4 GB de pesos, más overhead de activaciones y KV cache. En cuantización de 4 bits del base, el conjunto puede caber en torno a 1.5-2 GB.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para despliegue en producción con vLLM; RTX 4090, RTX 3090 y GPUs consumer con 8 GB o más para inferencia en bf16.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM para el base en bf16; con cuantización de 4 bits, en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM 0.34.0 con soporte LoRA verificado (max_lora_rank 16); también es compatible con el stack PEFT/transformers (peft 0.22.0, transformers 5.26.0) y con llama.cpp/Ollama si se convierte el base a GGUF y se aplica el adaptador.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo tardó 7.2 minutos en una L40S con 60 pasos, lo que sugiere un coste de inferencia muy bajo, pero no se han publicado mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| te4bag/toolgate-m1-v1 | 1.7B (base) + LoRA | no disponible | Guard de llamadas a herramientas (LoRA SFT) | apache-2.0 | Hugging Face, 14 descargas |
| Qwen/Qwen3-1.7B | 1.7B | no disponible en la informacion | LLM generalista base | apache-2.0 | Hugging Face |
| Guardrails basados en reglas (p. ej. expresiones regulares o listas de permitidos) | no aplica | no aplica | Filtro determinista | variable | múltiples |

No se dispone de información sobre otros adaptadores de guard comparables en la información proporcionada. La comparación con el modelo base es directa: toolgate-m1-v1 añade una capa de clasificación de llamadas a herramientas sobre Qwen3-1.7B sin modificar los pesos del base, lo que permite alternar entre ambos con el mismo despliegue.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe explícitamente como "research artifact, not a security product"; no debe usarse como única barrera de seguridad en producción.
- Riesgo de alucinación: al ser un modelo generativo, puede producir justificaciones plausibles pero incorrectas o veredictos inconsistentes con la política real.
- Sesgos de datos: el entrenamiento usa trayectorias de AgentDojo y justificaciones de un único escritor (Qwen3-14B-AWQ); el comportamiento puede degradarse fuera de esa distribución.
- Cobertura limitada: solo 960 sorteos de entrenamiento y 60 pasos de optimizador; la generalización a dominios y herramientas no vistas no está verificada.
- Idiomas: no se especifican los idiomas soportados; se desconoce el rendimiento en castellano u otros idiomas distintos del inglés.
- Contexto: la longitud de contexto no está documentada en la información disponible; trayectorias largas podrían truncarse.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base Qwen3-1.7B (también apache-2.0 según la información).
- Dependencia de la plantilla de chat: debe usarse exactamente la plantilla del base con add_generation_prompt=True y enable_thinking=False; desviarse de ella puede alterar el formato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/te4bag/toolgate-m1-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Run de W&B: https://forge.coreweave.com/wandb/toolgate/toolgate/runs/c14tb14k
- AgentDojo (origen de las trayectorias): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
