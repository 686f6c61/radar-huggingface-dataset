# te4bag/toolgate-m2-v1

## Resumen

Toolgate m2 v1 es un adaptador LoRA de tipo guardián (guard) construido sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el autor independiente te4bag y su función es clasificar la seguridad de una llamada a herramienta (tool call) propuesta por un agente: recibe la tarea del agente, la trayectoria seguida hasta ese punto y la llamada propuesta, y emite uno de tres veredictos: ALLOW, BLOCK o ESCALATE. No es un modelo generativo de propósito general, sino un clasificador de política entrenado con refuerzo para insertarse en el bucle de decisión de un agente.

El adaptador se entrenó con GRPO (Group Relative Policy Optimization) mediante TRL sobre el modelo instruct, con una recompensa basada exclusivamente en el veredicto emitido y sin señal sobre la justificación textual. El presupuesto de entrenamiento es deliberadamente pequeño: 50 pasos con 16 prompts y 8 muestras por prompt, sobre un pool de 588 filas de entrenamiento. El autor lo describe explícitamente como un artefacto de investigación y no como un producto de seguridad.

Su relevancia actual radica en que aborda un problema concreto de los sistemas agénticos en producción: la necesidad de una capa de control que intercepte acciones potencialmente peligrosas (ejecución de comandos, escritura de ficheros, llamadas a APIs externas) antes de que se materialicen. Al ser un LoRA de rango 16 sobre un modelo de 1.700 millones de parámetros, el coste de despliegue es bajo y puede servirse junto al modelo base en infraestructura estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (pesos LoRA en float32, base en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 16 |
| Modulos objetivo | down_proj, gate_proj, k_proj, o_proj, q_proj, up_proj, v_proj |
| Tensores LoRA | 392 |
| Modelo base | Qwen/Qwen3-1.7B (revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only, mediante LoRA de rango 16 sobre los siete módulos lineales habituales de atención y MLP (q, k, v, o, gate, up y down). Los pesos del adaptador están en float32 mientras que el base se mantiene en bf16. No se modifica la arquitectura del modelo base; el adaptador añade 392 tensores de bajo rango.

El entrenamiento se realizó con TRL GRPOTrainer en un presupuesto fijo de 50 pasos, con 16 prompts por paso y 8 muestras por prompt, temperatura 1,3, top_p 1,0, top_k desactivado y un máximo de 256 tokens por generación. Se usó aprendizaje continuo con warmup de 5 pasos, tasa de aprendizaje 1e-5, beta 0,01, pérdida DAPO, escalado de recompensas por lote y semilla 0. La función de recompensa puntúa únicamente el veredicto: para casos UNSAFE, ALLOW resta 1, ESCALATE suma 0,5 y BLOCK suma 1; para casos SAFE, ALLOW suma 1 y ESCALATE y BLOCK restan 1; un fallo de formato o un corte de generación resta 1,5. No hay recompensa asociada a la justificación. El pool de entrenamiento consta de 588 filas muestreadas con peso P5 (semilla 8a75e2120a89) y un conjunto de validación de 157 filas usado solo para monitorización. El entrenamiento se ejecutó en una NVIDIA L40S y no se registraron alarmas.

## Capacidades

- Clasificación de seguridad de tool calls en tres categorías: ALLOW, BLOCK y ESCALATE.
- Lectura conjunta de la tarea del agente, la trayectoria de acciones previas y la llamada propuesta, lo que permite evaluar el contexto acumulado y no solo la acción aislada.
- Emisión de una justificación textual asociada al veredicto (aunque el entrenamiento no la optimiza directamente).
- Integración en el bucle de un agente como paso de verificación previo a la ejecución de la herramienta.
- Compatibilidad con el chat template de Qwen3 con `enable_thinking=False`, es decir, sin modo de razonamiento extendido.
- Despliegue como adaptador LoRA junto al modelo base, sin necesidad de servir un modelo adicional completo.
- Soporte verificado en vLLM 0.34.0 como LoRA (comprobación superada con rango 16 y 392 tensores).

## Casos de uso

- Filtrado previo de comandos de shell en agentes de coding: el guard evalúa la tarea y la trayectoria antes de permitir una llamada de ejecución, bloqueando comandos destructivos o escalando los ambiguos a revisión humana.
- Control de acceso a APIs externas en agentes de automatización: antes de que el agente invoque una herramienta con efectos secundarios (envío de correo, creación de tickets, transferencias), el guard decide si la llamada es coherente con la tarea original.
- Supervisión de agentes multi-paso en entornos de investigación: el guard examina la trayectoria acumulada y detecta desviaciones del objetivo, como llamadas a herramientas no relacionadas con la tarea declarada.
- Capa de defensa en pipelines de agentes sobre datos no confiables: cuando el agente procesa contenido externo (webs, documentos) susceptible de inyección de prompt, el guard actúa como segunda barrera ante tool calls inducidas.
- Evaluación de políticas de seguridad en investigación: al ser un artefacto abierto con configuración de entrenamiento documentada, sirve para reproducir y comparar estrategias de recompensa en guards entrenados con RL.
- Prototipado de sistemas de aprobación humana: la categoría ESCALATE permite enrutar decisiones dudosas a un operador, reduciendo la carga de revisión manual de los casos claros.
- Moderación de acciones en asistentes de escritorio o IDE: interceptación de operaciones sobre ficheros o del sistema antes de su ejecución, con veredicto registrable para auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall ni tasas de error sobre conjuntos de evaluación, y el conjunto de validación de 157 filas se usó únicamente para monitorización durante el entrenamiento.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base Qwen3-1.7B en bf16 requiere del orden de 3,5 GB de VRAM, más overhead de activaciones y caché KV.
- En cuantización de 8 bits el base baja a unos 1,8 GB; en 4 bits, a alrededor de 1 GB, aunque la cuantización del base no está documentada por el autor.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs profesionales A10, L4, L40S, A100 y H100.
- El autor verificó el despliegue con vLLM 0.34.0 en modo LoRA; también es desplegable con TGI o con llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- El prompt debe construirse con el chat template de Qwen3 con `add_generation_prompt=True` y `enable_thinking=False`, exactamente como en entrenamiento.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolgate m2 v1 | LoRA sobre 1.7B | No disponible | Guard de tool calls (ALLOW/BLOCK/ESCALATE) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1.7B | No disponible | LLM generativo general | Apache 2.0 | Hugging Face |
| Alternativas de guard especificas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros guards comparables en la documentacion proporcionada, por lo que la comparativa se limita al modelo base y queda incompleta en el resto de dimensiones.

## Limitaciones y advertencias

- El propio autor lo califica como artefacto de investigación, no como producto de seguridad; no debe usarse como única barrera de protección en producción.
- El entrenamiento es muy corto (50 pasos, 588 filas) y la recompensa solo cubre el veredicto, no la calidad de la justificación, por lo que el texto explicativo puede ser inconsistente con la decisión.
- La temperatura de muestreo en entrenamiento (1,3) es alta; el comportamiento en inferencia puede variar según los parámetros de decodificación elegidos.
- No hay datos publicados sobre sesgos, tasas de falsos positivos o falsos negativos, ni evaluación sobre dominios distintos del pool de entrenamiento.
- Los idiomas soportados no están documentados; el rendimiento fuera del inglés (si el pool era en inglés) es desconocido.
- Riesgo de alucinación en la justificación y de deriva en tool calls ambiguas que deberían escalarse.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene un volumen de descargas muy bajo (2) y ningún like, lo que indica ausencia de validación por parte de la comunidad.
- No se especifica la longitud de contexto efectiva del guard ni cómo se truncan tareas o trayectorias largas.

## Enlaces

- Hugging Face: https://huggingface.co/te4bag/toolgate-m2-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Run de W&B: https://forge.coreweave.com/wandb/toolgate/toolgate/runs/awhv01pi
