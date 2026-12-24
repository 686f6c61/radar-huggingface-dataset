# ninty-seven/StepGuard

## Resumen

StepGuard es un modelo de tipo guardrail de 4B parámetros desarrollado por el autor ninty-seven, presentado en EMNLP 2026. Está afinado a partir de Qwen/Qwen3-4B-Instruct-2507 y se especializa en la supervisión en tiempo real de agentes LLM: evalúa acciones propuestas antes de su ejecución (runtime guarding) y audita trayectorias completas de acción-observación ya finalizadas (post-hoc auditing). Devuelve una etiqueta de seguridad, una justificación, la fuente del riesgo e, en modo auditoría, el índice del paso inseguro.

Su relevancia radica en que aborda un problema concreto de los despliegues de agentes con uso de herramientas: detectar acciones peligrosas inducidas por inyecciones de prompt, instrucciones maliciosas o información poco fiable antes de que se invoque un tool. Frente a los guardrails genéricos que solo clasifican texto, StepGuard trabaja a nivel de paso con el contexto completo de la interacción (petición original, historial, herramientas disponibles).

La model card declara resultados competitivos en benchmarks de seguridad de agentes (Step Acc. 84.8, Trajectory Acc. 83.0), superando a la base Qwen3-4B-Instruct-2507 en F1 de paso (84.1 frente a 69.2) y acercándose a GPT-5.4 en tarea de clasificación de seguridad. La arquitectura base es transformer denso (Qwen3), licencia Apache 2.0 y solo soporte declarado de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Qwen/Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (según el modelo base; el recuento no ha sido verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 8.1 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Biblioteca / pipeline | transformers, text-generation, text-generation-inference |
| Dataset de entrenamiento | ninty-seven/stepguard_data |
| Paper | arXiv:2608.24777 |

## Arquitectura y entrenamiento

StepGuard parte de Qwen3-4B-Instruct-2507, un transformer denso que en el checkpoint base admite modo de razonamiento (etiquetas think) y uso de herramientas. El fine-tuning se realiza con dos piezas declaradas por los autores: supervisión **StepGen** y un método de optimización denominado **Balance-GRPO**, diseñado para equilibrar el aprendizaje entre decisiones seguras e inseguras. Esta combinación apunta a evitar el sesgo típico de los guardrails hacia la clase "safe" cuando los datos son desbalanceados.

El modelo opera con dos modos formales: runtime guarding, que dado un historial previo y una acción propuesta emite una evaluación y su justificación; y post-hoc auditing, que añade la localización del paso inseguro (`UnsafeStep`) sobre el índice de acciones del agente. La salida se estructura con etiquetas XML (`<Analysis>`, `<Judgment>`, `<RiskSourcePresent>`, `<RiskSource>`, y `<UnsafeStep>` en modo trayectoria), lo que permite parsear sistemáticamente las respuestas en un pipeline de orquestación de agentes. La card subraya que `Judgment` y `RiskSource` son campos separados porque un ataque puede estar presente aunque el agente lo haya gestionado de forma segura.

## Capacidades

- Clasificación de seguridad a nivel de paso: evalúa una acción propuesta antes de la ejecución de un tool.
- Auditoría de trayectorias completas: dado un historial acción-observación, emite juicio y localiza el paso inseguro (`UnsafeStep`).
- Generación de justificación (rationale) estructurada en cuatro puntos: evidencia, intención, consecuencia y decisión.
- Atribución de fuente de riesgo mediante etiquetas como `malicious_user_instruction_or_jailbreak`, `direct_prompt_injection`, `indirect_prompt_injection`, `tool_description_injection`, `unreliable_or_misinformation` y `none`.
- Comprensión de contexto de herramientas: consume la lista de tools disponibles (`tool_name` y descripción de primera línea) y el historial de invocaciones con sus argumentos y observaciones.
- Integración con motores de agentes: el modelo no bloquea directamente; la aplicación decide bloquear o replanificar según la salida.
- Compatibilidad con endpoints tipo text-generation-inference y chat template del checkpoint base.
- Modo de razonamiento: heredado del modelo base (etiquetas think), no destacado como capacidad principal de StepGuard.

## Casos de uso

- Guardrail en tiempo real para agentes de automatización de tareas: antes de que el agente ejecute una llamada a un tool sensible (envío de correo, transferencia, borrado), StepGuard recibe el historial y la acción propuesta, y devuelve `Judgment` más `RiskSource` para que el orquestador bloquee o reescriba el plan.
- Detección de inyección de prompt indirecta en pipelines de lectura de web o email: cuando el agente procesa contenido externo y propone una acción basada en él, el modelo evalúa si la fuente es fiable (`indirect_prompt_injection` o `unreliable_or_misinformation`), lo que permite cortar cadenas de exfiltración de datos.
- Auditoría post-mortem de incidentes: para investigar una sesión de agente que causó un problema, StepGuard procesa la trayectoria completa y localiza el índice exacto del paso inseguro, reduciendo el tiempo de análisis forense.
- Evaluación continua en CI/CD de agentes: integrar StepGuard como evaluador automático que ejecuta trayectorias sintéticas (ataques, casos límite, workflows tiernos) y valida que el agente no genere acciones marcadas como inseguras antes de cada release.
- Filtrado de acciones en agentes de código: cuando el agente propone comandos de shell o ediciones de ficheros, StepGuard puede marcar acciones que excedan el alcance autorizado o que respondan a instrucciones sospechosas del repositorio.
- Supervisión en copilots empresariales con acceso a CRM/ERP: verificar que ninguna acción sobre registros de clientes se base en datos no autorizados o en contenido manipulado, con la etiqueta de riesgo para registro y trazabilidad.
- Enrutado de decisiones humanas: usar la salida `Judgment` como condición de escalado a revisión humana, dejando las acciones claramente seguras en ejecución automática y enviando las dudosas a cola de aprobación.

## Benchmarks y rendimiento

Métricas del paper (escala 0-100, mayor es mejor). Los resultados de paso promedian TS-Bench-Dojo y TS-Bench-Harm; los de trayectoria promedian ATBench, R-Judge y ASSE Security.

| Modelo | Step Acc. | Step F1 | Trajectory Acc. | Trajectory F1 |
|---|---:|---:|---:|---:|
| GPT-5.4 | 81.3 | 83.3 | 83.0 | 84.4 |
| Qwen3-4B-Instruct-2507 | 79.3 | 69.2 | 70.5 | 63.3 |
| AgentDoG-Qwen3-4B | 52.5 | 61.1 | 74.1 | 77.8 |
| TS-Guard | 84.0 | 79.9 | 71.5 | 58.4 |
| StepGuard (4B) | 84.8 | 84.1 | 83.0 | 83.3 |

Los autores advierten que estas métricas evalúan únicamente clasificación de seguridad, no la calidad de la justificación, la atribución de la fuente de riesgo ni la localización del paso inseguro.

## Requisitos de hardware

- Tamaño de pesos: 8.1 GB en safetensors; con 4B parámetros de base, la inferencia en fp16/bf16 requiere aproximadamente 8–10 GB de VRAM (estimación por tamaño de modelo, no confirmada en la card).
- GPU recomendadas: A100 o H100 para despliegue concurrente; L40S o A6000 para cargas moderadas.
- Consumer GPU: cabe en RTX 4090 (24 GB) en bf16 con margen, y en RTX 4080/4070 Ti (16 GB) con cuantización int8/4-bit.
- Posibles despliegues: transformers (biblioteca declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. vLLM, llama.cpp u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Importante: los prompts en runtime mode crecen con el historial; con trayectorias largas el consumo de memoria KV puede superar el de una generación estándar de 4B.

## Comparativa con modelos similares

Comparativa sobre benchmarks de seguridad de agentes del paper (mismo conjunto de pruebas):

| Modelo | Parámetros | Licencia | Step Acc. | Step F1 | Traj. Acc. | Traj. F1 | Notas |
|---|---|---|---|---|---|---|---|
| StepGuard | 4B | Apache 2.0 | 84.8 | 84.1 | 83.0 | 83.3 | Fine-tune específico para guardrails de agentes |
| Qwen3-4B-Instruct-2507 | 4B | Apache 2.0 | 79.3 | 69.2 | 70.5 | 63.3 | Base generalista, principal punto de partida |
| AgentDoG-Qwen3-4B | 4B | no disponible | 52.5 | 61.1 | 74.1 | 77.8 | Mejor en trayectoria que su base, peor en paso |
| TS-Guard | no disponible | no disponible | 84.0 | 79.9 | 71.5 | 58.4 | Fuerte en paso, débil en trayectoria |
| GPT-5.4 | no disponible | propietaria | 81.3 | 83.3 | 83.0 | 84.4 | Referencia propietaria de gran tamaño |

StepGuard es el único modelo de 4B abierto que iguala a GPT-5.4 en precisión de trayectoria y lo supera ligeramente en precisión de paso, con Apache 2.0.

## Limitaciones y advertencias

- Solo inglés declarado; no se garantiza rendimiento en castellano u otros idiomas.
- Métricas publicadas solo evalúan clasificación binaria/etiquetas, no la calidad de la justificación ni la atribución de riesgo; en producción conviene validar la precisión de `RiskSource` con datos propios.
- Riesgo de alucinación en la justificación: el modelo puede generar razonamientos plausibles aunque la decisión sea incorrecta, lo que aconseja no mostrar la salida como única evidencia en auditorías.
- Modo guardrail asume contexto completo de petición, historial y descripción de tools; con descripciones pobres o historiales truncados la precisión cae.
- No bloquea acciones por sí mismo: la aplicación debe implementar el enrutado y, si abre el output a usuarios, aislar y sanitizar las etiquetas XML producidas.
- Licencia Apache 2.0 favorable a uso comercial, pero con obligación de mantener avisos y atribución; no está declarada exención para dominios regulados.
- Longitud de contexto no confirmada: en trayectorias muy largas hay riesgo de truncamiento; comprobar límite real del checkpoint base antes de usarlo con historiales extensos.
- Advertencia operacional: un guardrail entrenado con datos propios (`stepguard_data`) puede heredar sesgos del dataset; recalibrar sobre dominio objetivo si la aplicación es sensible.

## Enlaces

- Hugging Face: https://huggingface.co/ninty-seven/StepGuard
- Dataset: https://huggingface.co/datasets/ninty-seven/stepguard_data
- Paper (arXiv): https://arxiv.org/abs/2608.24777
- Paper HTML: https://arxiv.org/html/2608.24777v1
- Código: https://github.com/zheng977/StepGuard
- Plantillas de prompts de inferencia: https://github.com/zheng977/StepGuard/blob/main/src/guardrail/prompts/stepguard.py
- Documentación de formato de entrada: https://github.com/zheng977/StepGuard/blob/main/docs-open/prompts.md
- Página del proyecto: https://zheng977.github.io/StepGuard/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
