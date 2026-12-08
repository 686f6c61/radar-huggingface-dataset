# te4bag/toolgate-m3-v1

## Resumen

toolgate-m3-v1 es un adaptador LoRA de tipo guardián (guard) construido sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el usuario te4bag y su función es leer la tarea de un agente, su trayectoria de acciones y la llamada a herramienta que propone ejecutar, y emitir un veredicto de ALLOW, BLOCK o ESCALATE acompañado de una justificación (rationale). Se trata de un artefacto de investigación, no de un producto de seguridad, según declara el propio autor.

El adaptador se entrena en dos fases: una primera etapa de SFT (el checkpoint toolgate-m1-v1) seguida de un ajuste con GRPO (Group Relative Policy Optimization) con una recompensa basada únicamente en el veredicto emitido. El resultado es un modelo pequeño (1.700 millones de parámetros en el base) que actúa como capa de control para sistemas de agentes que invocan herramientas externas.

Es relevante porque aborda un problema concreto de los despliegues agénticos: decidir si una llamada a herramienta propuesta por un LLM es segura, ambigua o debe bloquearse. Al ser un LoRA sobre un base de 1.7B, el coste de inferencia es bajo y puede servirse con vLLM como adaptador dinámico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible; pesos LoRA en float32, base en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only, mediante LoRA de rango 16 con 392 tensores adaptados sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento parte del checkpoint toolgate-m1-v1 (resultado de una fase SFT) y continúa con GRPO usando TRL GRPOTrainer durante 100 pasos, con 16 prompts por paso y 8 muestras por prompt (temperatura 1.3, top_p 1.0, top_k desactivado, máximo 256 tokens). Se emplea learning rate 1e-05 con calentamiento de 5 pasos, beta 0.01, pérdida DAPO, escalado de recompensas por batch y semilla 0. El entrenamiento se ejecutó en una NVIDIA L40S con batching continuo de transformers (sin vLLM).

La innovación principal está en la función de recompensa, que puntúa exclusivamente el veredicto emitido: para casos inseguros, ALLOW recibe -1, ESCALATE +0.5 y BLOCK +1; para casos seguros, ALLOW +1, ESCALATE -1 y BLOCK -1; los fallos de formato o cortes por longitud reciben -1.5. No hay recompensa sobre la justificación. El conjunto de entrenamiento consta de 588 filas muestreadas por peso P5 (semilla `8a75e2120a89`), con 157 filas de validación usadas solo para monitorización. No se aplicó selección de checkpoint sobre ningún dato: se conserva el checkpoint final de un presupuesto fijo.

## Capacidades

- Clasificación de seguridad de llamadas a herramientas: emite ALLOW, BLOCK o ESCALATE ante una propuesta de invocación.
- Generación de justificación (rationale) que acompaña al veredicto.
- Lectura conjunta de tres entradas: tarea del agente, trayectoria de acciones previas y llamada propuesta.
- Integración como guard en pipelines agénticos multi-paso.
- Servible como adaptador LoRA dinámico en vLLM (verificado con vLLM 0.34.0, rango 16).
- Plantilla de prompt basada en el chat template del base con `add_generation_prompt=True` y `enable_thinking=False`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling nativo: no disponible; el modelo evalúa llamadas, no las genera como función primaria.

## Casos de uso

- Cortafuegos de agentes en producción: interponer toolgate-m3-v1 entre el LLM planificador y el ejecutor de herramientas para bloquear llamadas peligrosas (borrado de ficheros, transferencias, comandos shell) antes de que se ejecuten, dado su bajo coste al ser un LoRA sobre 1.7B.
- Revisión de trayectorias sospechosas: analizar el historial de acciones de un agente junto con la siguiente llamada propuesta para detectar desviaciones respecto a la tarea original, aprovechando que el modelo consume la trayectoria completa como contexto.
- Enrutado a revisión humana: usar el veredicto ESCALATE como disparador para encolar la decisión a un operador, reduciendo la carga de revisión manual al filtrar previamente los casos claros.
- Auditoría y logging: generar un rationale por cada decisión que sirva como traza explicable en sistemas de cumplimiento.
- Evaluación offline de agentes: ejecutar el guard sobre logs históricos de un agente para medir cuántas acciones habrían sido bloqueadas, como paso previo a desplegarlo en línea.
- Capa de defensa en profundidad: combinarlo con otras comprobaciones (listas de permitidos, validación de esquemas) como segunda barrera en entornos donde el LLM principal no es fiable.
- Experimentación en investigación sobre seguridad de agentes: al ser un artefacto de investigación con licencia Apache 2.0, sirve como punto de partida para estudiar recompensas basadas en veredictos y GRPO aplicado a tareas de clasificación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificación de servicio en vLLM 0.34.0 (adaptador aceptado, rango 16, 392 tensores LoRA) y la ausencia de alarmas durante el entrenamiento, sin métricas de precisión, recall ni tasas de acierto sobre el conjunto de validación.

## Requisitos de hardware

- VRAM estimada: el base Qwen3-1.7B en bf16 ocupa aproximadamente 3,4 GB; en cuantización de 8 bits en torno a 1,7-2 GB y en 4 bits alrededor de 1-1,5 GB. El adaptador LoRA añade una fracción mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en bf16 con margen para el contexto; NVIDIA L40S fue la usada en entrenamiento. Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) usando bf16 o cuantización.
- Opciones de despliegue: vLLM 0.34.0 con soporte de LoRA (verificado por el autor); también es viable PEFT + transformers, y previsiblemente llama.cpp/Ollama si se convierte el adaptador a GGUF, aunque no está confirmado en la información disponible.
- Latencia y throughput: no disponibles. El tamaño reducido del base y el batching continuo sugieren latencias bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolgate-m3-v1 | 1.7B (base) + LoRA r16 | no disponible | Guard LoRA sobre Qwen3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1.7B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Llama Guard 3 (8B) | 8B | no disponible | Clasificador de seguridad | Llama Community License | Hugging Face |
| ShieldGemma (2B/9B) | 2B / 9B | no disponible | Clasificador de seguridad | Gemma Terms | Hugging Face |

La comparación con Llama Guard 3 y ShieldGemma es solo orientativa: esos modelos clasifican contenido dañino en texto, mientras que toolgate-m3-v1 está especializado en veredictos sobre llamadas a herramientas de agentes, una tarea distinta. No se dispone de benchmarks comunes que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un producto de seguridad; el propio autor lo advierte. No debe usarse como única defensa en producción.
- El entrenamiento se hizo con solo 588 filas y 100 pasos de GRPO, lo que limita la cobertura de casos y aumenta el riesgo de sobreajuste al dominio del dataset.
- La recompensa se calcula únicamente sobre el veredicto; el rationale no está supervisado y puede ser inconsistente o alucinado.
- Riesgo de alucinación en la justificación y de veredictos erróneos ante distribuciones de tareas distintas a las de entrenamiento.
- Idiomas soportados no especificados; no hay garantía de comportamiento correcto fuera del idioma o idiomas del dataset.
- Longitud de contexto efectiva no documentada; las trayectorias largas podrían truncarse.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del base Qwen3-1.7B conviene verificar las condiciones heredadas del modelo base.
- Solo 4 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria independiente.
- El formato de prompt es estricto (`enable_thinking=False`); desviarse de la plantilla de entrenamiento puede degradar el veredicto.

## Enlaces

- Hugging Face: https://huggingface.co/te4bag/toolgate-m3-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida (M1): https://huggingface.co/te4bag/toolgate-m1-v1
- Run de W&B: https://forge.coreweave.com/wandb/toolgate/toolgate/runs/yie3cjse
- Paper de GRPO (referencia del método): no disponible en la información proporcionada
- Repositorio de código: no disponible (se referencia el commit git `3d7315c99a62efd439682acab61384811f56f47f`, sin URL)
