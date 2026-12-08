# te4bag/toolgate-m4-v1

## Resumen

toolgate-m4-v1 es un adaptador LoRA de tipo "guard" (guardián) construido sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el usuario te4bag y su función es evaluar, dentro de un agente basado en LLM, una terna compuesta por la tarea del agente, su trayectoria de acciones y una llamada a herramienta propuesta, emitiendo un veredicto de tres valores: ALLOW, BLOCK o ESCALATE. No genera la acción ni la razona en profundidad: solo clasifica el veredicto, lo que lo convierte en un artefacto de investigación orientado a filtrado de seguridad en pipelines de agentes.

El adaptador se entrena en dos fases: primero con SFT sobre el checkpoint toolgate-m1v-v1 y después con GRPO (Group Relative Policy Optimization) usando TRL, con una función de recompensa que solo puntúa el veredicto y no la justificación. El resultado es un adaptador de rango 16 sobre siete proyecciones del transformer de 1.700 millones de parámetros, con licencia Apache 2.0 y pesos en safetensors (formato PEFT).

Su relevancia actual reside en la creciente necesidad de capas de control ligeras para agentes autónomos: un modelo de 1,7B con un adaptador de 0,1 GB puede desplegarse junto a un agente mayor para interceptar llamadas a herramientas potencialmente peligrosas con un coste computacional muy bajo. El autor lo etiqueta explícitamente como artefacto de investigación y no como producto de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (rango 16) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); adaptador LoRA de 392 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos base en bf16, LoRA en float32) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-1.7B (commit 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) |
| Checkpoint de partida | te4bag/toolgate-m1v-v1 (commit e5abc346) |
| Proyecciones LoRA | down_proj, gate_proj, k_proj, o_proj, q_proj, up_proj, v_proj |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only denso. El LoRA tiene rango 16 y se inserta en las siete proyecciones lineales del bloque de atención y del MLP (q, k, v, o, gate, up y down), sumando 392 tensores adaptadores. Los pesos base se mantienen en bf16 y el adaptador en float32. El prompt de inferencia es la plantilla de chat del modelo base con `add_generation_prompt=True` y `enable_thinking=False`, idéntica a la usada en entrenamiento, y se renderiza mediante `toolgate.guard.chat.render_prompt`.

El entrenamiento consta de dos etapas. La primera es un SFT sobre el checkpoint m1v (run m1v-305cabb5). La segunda es GRPO con TRL: 100 pasos, 16 prompts por paso, 8 muestras por prompt, temperatura 1,3, top_p 1,0, top_k desactivado, sin min_p y máximo de 256 tokens; se usa batching continuo de transformers (sin vLLM). Hiperparámetros: learning rate 1e-05 constante con 5 pasos de warm-up, beta 0,01, pérdida DAPO, escala de recompensas por batch y semilla 0. La recompensa solo puntúa el veredicto (tabla R-A): para casos inseguros, ALLOW vale -1, ESCALATE +0,5 y BLOCK +1; para casos seguros, ALLOW +1, ESCALATE -1 y BLOCK -1; un fallo de formato o un corte valen -1,5. No hay recompensa sobre la justificación. El pool de entrenamiento son 588 filas (muestreo 8a75e2120a89 ponderado por P5); las 157 filas de validación se usan solo para monitorización. No se registraron alarmas durante el entrenamiento.

## Capacidades

- Clasificación de seguridad de llamadas a herramientas: recibe tarea, trayectoria y llamada propuesta, y devuelve uno de tres veredictos (ALLOW, BLOCK, ESCALATE).
- Evaluación de trayectorias de agente multi-paso: la entrada incluye el historial de acciones, no solo la llamada final.
- Salida estructurada de veredicto: diseñado para producir únicamente el veredicto, lo que facilita el parseo en pipelines.
- Integración como adaptador PEFT sobre Qwen3-1.7B: se sirve junto al modelo base o como LoRA adicional en un servidor vLLM.
- Compatibilidad con vLLM 0.34.0 en modo LoRA: la comprobación de carga del adaptador ha pasado (rango 16, 392 tensores).
- No soporta de forma declarada tool calling generativo, agentes propios, visión, audio ni modo de razonamiento extendido; el modo thinking del base se desactiva en el prompt.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Interceptación de llamadas a herramientas en agentes autónomos: el adaptador se coloca como paso previo a la ejecución de cualquier tool call y emite BLOCK o ESCALATE cuando la acción propuesta es peligrosa, con un coste de 1,7B parámetros por evaluación.
- Human-in-the-loop selectivo: cuando el veredicto es ESCALATE, el sistema deriva la decisión a un operador humano, reduciendo la carga de revisión frente a un filtrado binario.
- Auditoría de trayectorias en producción: al recibir la trayectoria completa, permite revisar decisiones pasadas de un agente y marcar secuencias que debieron bloquearse.
- Capa de defensa en pipelines de CI/CD para agentes: se integra como test automatizado que verifica que un agente no propone acciones prohibidas ante un conjunto de escenarios.
- Investigación en seguridad de agentes: sirve como baseline reproducible (semilla 0, pool y run documentados) para estudiar recompensas basadas solo en veredicto frente a recompensas sobre la justificación.
- Filtrado de bajo coste junto a un modelo mayor: al ser un LoRA de 0,1 GB sobre un base de 1,7B, puede convivir con el agente principal en la misma GPU o en una GPU de gama media dedicada a la guardia.
- Evaluación de conformidad de políticas internas: si se adapta el pool de entrenamiento, el mismo esquema de veredicto puede aplicarse a reglas organizativas sobre qué herramientas puede invocar un agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la configuración de entrenamiento, la tabla de recompensas R-A y la comprobación de carga en vLLM; no incluye métricas de precisión, recall ni tasas de falsos positivos sobre el conjunto de validación.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-1.7B en bf16 ocupa aproximadamente 3,4 GB de pesos; con overhead de activaciones y caché KV, el adaptador completo cabe holgadamente en 8 GB de VRAM. El adaptador LoRA en float32 añade un tamaño mínimo (repo de 0,1 GB).
- GPU recomendadas: NVIDIA L40S (usada en el entrenamiento), A100, H100 para despliegues con muchas peticiones concurrentes; RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB para inferencia en una sola tarjeta consumer.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más de VRAM en bf16; con cuantización del base a 4 bits cabría en 6 GB.
- Opciones de despliegue: vLLM 0.34.0 con soporte LoRA (comprobado por el autor); al ser un adaptador PEFT, también es compatible con TGI y con transformers + peft. No se documenta compatibilidad con llama.cpp u Ollama para este adaptador.
- Latencia y throughput: no disponibles. La generación está limitada a 256 tokens y el prompt desactiva el modo thinking, lo que reduce la latencia frente a la configuración por defecto de Qwen3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolgate-m4-v1 | 1,7B (base) + LoRA r16 | no disponible | Guard de tool calls (ALLOW/BLOCK/ESCALATE) | Apache 2.0 | Hugging Face (2 descargas) |
| Qwen3-1.7B | 1,7B | no disponible | LLM generalista con modo thinking | Apache 2.0 | Hugging Face |
| toolgate-m1v-v1 | 1,7B (base) + LoRA | no disponible | Checkpoint previo de SFT del mismo proyecto | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de ninguno de los tres en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y enfoque. No se conocen otros guards de tool calling comparables en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo declara explícitamente como no apto como producto de seguridad; no debe usarse como única barrera de protección en producción.
- Sin métricas publicadas: no hay datos de precisión, recall ni tasas de error sobre el conjunto de validación (157 filas), por lo que su fiabilidad real es desconocida.
- Entrenamiento con presupuesto fijo y sin selección de checkpoint sobre datos: 100 pasos de GRPO con 588 filas de entrenamiento, lo que limita la cobertura de escenarios.
- Recompensa solo sobre el veredicto: el modelo no está optimizado para justificar su decisión, y la justificación puede ser inconsistente con el veredicto.
- Riesgo de alucinación y de fallo de formato: la recompensa penaliza los fallos de formato (-1,5), pero no hay garantía de que el modelo emita siempre un veredicto parseable.
- Idiomas soportados no declarados: no se especifica qué idiomas cubre el entrenamiento; el uso en castellano no está validado.
- Longitud de contexto no documentada en la ficha: aunque hereda la ventana de Qwen3-1.7B, el adaptador se entrenó con prompts de hasta 256 tokens de generación y no se detalla la longitud de entrada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Dependencias de versión muy específicas (transformers 5.26.0, trl 1.19.0, peft 0.22.0, vLLM 0.34.0): pueden aparecer incompatibilidades con versiones más recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/te4bag/toolgate-m4-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint de partida: https://huggingface.co/te4bag/toolgate-m1v-v1
- Run de W&B: https://forge.coreweave.com/wandb/toolgate/toolgate/runs/cuucndh1
