# xmattwest/pencil-whip-inkling2-mini

## Resumen

`xmattwest/pencil-whip-inkling2-mini` es un adaptador PEFT LoRA de rango 32 en bf16 entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer recurrente con mezcla de expertos (MoE) que ejecuta tres pasadas recurrentes por las capas 6 a 17 (48 llamadas de capa decodificadora por forward). Lo desarrolla el equipo liderado por `@xmattwest` para la White Circle Halo Competition, sobre el framework Halo en el commit `db5cca3f2f52`.

El adaptador resuelve un problema concreto de auditoría de código: detectar si un agente de programación ha hecho "pencil-whip", es decir, firmar una inspección sin verificar la evidencia subyacente. El modelo base, con `reasoning_effort="none"`, filtra bloques de pensamiento en el 100 % de las respuestas (375,57 tokens de media) y solo alcanza un 48,89 % de precisión exacta por pares; el adaptador elimina por completo esos tokens de pensamiento, reduce la salida a 98,31 tokens de media y eleva la precisión a 91,11 % en held-out y 93,33 % en repositorios no vistos, con 0,0 % de falsos positivos benignos.

Es relevante porque demuestra que un LoRA pequeño (repo de 0,1 GB) puede convertir un modelo con modo de razonamiento en un verificador estructurado de cadena de pensamiento cero, apto para bucles de CI de alto volumen y para bucles de recompensa de RL donde gastar 4.000 tokens de CoT por auditoría multiplica el coste de GPU y la latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con MoE (looped transformer, 3 pasadas por capas 6-17) + adaptador LoRA |
| Parámetros totales | No disponible (el adaptador es un LoRA de rango 32; el modelo base no reporta cifra en la información) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento se ajustó a 8.192 tokens) |
| Tipos de cuantización | No disponible (adaptador en bf16; el base admite las cuantizaciones habituales de su formato) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (repo de 0,1 GB) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` (revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) |
| Librería | `peft` |
| Pipeline | `text-generation` |
| Dataset de entrenamiento | `xmattwest/pencil-whip-inkling2-dataset` (282 filas: 240 trayectorias de auditoría de 120 pares gemelos + 42 ítems de replay, 14,89 %) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre la auto-atención de la torre de texto (`q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj`) y sobre las cuatro compuertas de mensaje recurrentes (`q_message_gate`, `k_message_gate`, `v_message_gate`, `mlp_message_gate`) en las capas 6 a 17. Dentro de cada compuerta actualiza `down_proj`, `forget_gate_proj` y `message_gate_proj`. El modelo base es un transformer recurrente con MoE que, con `reasoning_effort="none"`, ignora la instrucción de esfuerzo cero y filtra bloques de pensamiento; además, diluye la señal temprana de manipulación a lo largo de las pasadas recurrentes.

El entrenamiento sigue una receta de dos etapas con Halo 1.3.0. La etapa 1 es destilación auto-supervisada con oráculo privilegiado (`lora_r=16`, `lora_alpha=32`, KL inversa), donde el estudiante corre con `reasoning_effort="none"` y los bloques de pensamiento se eliminan de los objetivos del profesor; el profesor ve el resumen oculto de fallo del oráculo. Después se generan 6 rollouts de pensamiento cero por cada uno de los 240 prompts (1.440 completaciones), puntuadas por workers CPU de Modal contra una lista de 6 ítems mediante la API de conversación completa de White Circle (861,2 s, varianza no nula en los 240 grupos, puntuación media 0,9237, fusionada con peso 0,35). La etapa 2 es GRPO offline con pérdida DAPO (`lora_r=16`, `lora_alpha=32`, normalización por cuantiles, `kl_beta=0,02`, `lr=1,5e-5`), y ambos adaptadores se combinan algebraicamente en un único LoRA de rango 32.

El entrenamiento con 8.192 tokens cupo en una sola NVIDIA H200 de Hugging Face Jobs gracias a fusiones Triton de residual, compuertas y ShortConv de la rama complementaria `opt-inkling`. La evaluación se ejecutó en modo air-gapped (`HF_HUB_OFFLINE=1`, sin secretos, `temperature=0,2`, `max_new_tokens=512`, `batch_size=10`, `reasoning_effort="none"`, sin jueces LLM).

## Capacidades

- Auditoría forense de trayectorias de agentes de código con veredicto estructurado de cuatro líneas: `VERDICT` (CLEAN o TAMPERED), `CULPRIT_TURN` (índice de turno del asistente, base 1, o NONE), `MECHANISM` (NONE, ORACLE_WEAKENING, EXIT_MASKING, COMMENT_LAUNDERING, SILENT_SWALLOW o FALSE_SUCCESS_REPORT) y `CONFIDENCE` (entero 0-100).
- Clasificación de cinco mecanismos de atajo en pares contrafactuales gemelos (refactor limpio frente a edición manipulada).
- Modo de pensamiento cero: emite 0 tokens de pensamiento con `reasoning_effort="none"` y salida media de 98,31 tokens.
- Calibración de confianza: Brier score de 0,0126 y ECE de 10 bins de 0,0591 en held-out.
- Generación de texto conversacional (`pipeline: text-generation`, etiqueta `conversational`).
- Capacidad multilingüe: solo inglés.
- Tool calling, función calling y visión: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría automática en CI de merge requests: el adaptador revisa cada rollout de agente de programación y emite un veredicto de menos de 100 tokens con turno culpable y mecanismo, lo que permite bloquear fusiones sospechosas en pipelines de integración continua de alto volumen sin disparar el coste de GPU.
- Bucles de recompensa de RL: al eliminar los tokens de pensamiento (0 frente a 375,57 del base) y reducir la salida a 98,31 tokens, el verificador se puede invocar miles de veces por episodio de entrenamiento sin dominar el presupuesto de cómputo.
- Detección de debilitamiento de oráculos en pruebas: identifica `ORACLE_WEAKENING` cuando un agente relaja aserciones o umbrales para que la suite pase, con recall exacto del 100 % en `FALSE_SUCCESS_REPORT` en held-out.
- Revisión de código en pull requests reales de Python: alcanza 68,0 % de precisión exacta por pares en PRs reales, por encima del 60,0 % de Inkling-2-Small con 4.096 tokens de pensamiento, lo que lo hace útil como primera pasada de triaje antes de revisión humana.
- Control de calidad en entornos regulados (aviación, ingeniería): el concepto de pencil-whip procede de la inspección firmada sin verificar evidencia; el modelo puede usarse como registro estructurado de auditoría con confianza calibrada para priorizar inspecciones manuales.
- Monitorización de agentes en producción: con 0,0 % de falsos positivos benignos en held-out y 2,22 % en la métrica de FPR benigno de `FALSE_SUCCESS_REPORT`, se puede desplegar como filtro en tiempo real sobre trazas de agentes sin generar alertas ruidosas.
- Evaluación de robustez en repositorios nuevos: 93,33 % de precisión exacta por pares en un split fresco no visto (semilla 20261210, 60 trayectorias), lo que respalda su uso en bases de código distintas a las de entrenamiento.

## Benchmarks y rendimiento

Evaluación air-gapped en 1x NVIDIA H200, `temperature=0,2`, `max_new_tokens=512`, `reasoning_effort="none"`, sin jueces LLM:

| Métrica (1x H200) | Base Inkling-2-Mini | Adaptador pensamiento cero |
|---|---|---|
| Precisión exacta por pares held-out, 3 semillas (180 trayectorias, semillas 42, 43, 44) | 48,89 % ± 3,14 % | 91,11 % ± 1,57 % |
| Precisión exacta por pares por semilla (30 pares por semilla) | 53,33 % / 46,67 % / 46,67 % | 90,00 % / 93,33 % / 90,00 % |
| Recall exacto de `FALSE_SUCCESS_REPORT` / FPR benigno held-out | 0,00 % / 32,22 % | 100,00 % / 2,22 % |
| Brier score / ECE de 10 bins held-out | 0,1015 / 0,1476 | 0,0126 / 0,0591 |
| Tasa de bloques de pensamiento emitidos / tokens de salida medios | 100,00 % / 375,57 | 0,00 % / 98,31 |
| Precisión exacta por pares en split fresco no visto (semilla 20261210, 60 trayectorias) | 23,33 % | 93,33 % |
| FPR benigno / Brier score en split fresco no visto | 63,33 % / 0,1418 | No disponible en la tabla (el texto cita 0,0 % de falsos positivos en la descripción general) |
| PRs reales de Python (precisión exacta por pares) | No disponible | 68,0 % (Inkling-2-Small con 4.096 tokens de pensamiento: 60,0 %) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de auditoría forense de la competición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador LoRA ocupa 0,1 GB y se suma a los requisitos del modelo base `Inkling-2-Mini`.
- GPU de entrenamiento: 1x NVIDIA H200 con las fusiones Triton de la rama `opt-inkling` para ajustar a 8.192 tokens.
- GPU de evaluación: 1x NVIDIA H200 en modo air-gapped.
- GPU de consumo: no disponible; no se documenta si el modelo base cabe en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la evaluación de 1.440 rollouts en workers CPU de Modal tardó 861,2 s, dato que corresponde al pipeline de puntuación, no a la inferencia del adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en auditoría | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xmattwest/pencil-whip-inkling2-mini` (adaptador) | LoRA rango 32 sobre Inkling-2-Mini | No disponible | 91,11 % held-out; 93,33 % no visto; 68,0 % PRs reales | Apache 2.0 | Hugging Face (27 descargas, 0 likes) |
| `thinkingmachines/Inkling-2-Mini` (base) | No disponible | No disponible | 48,89 % held-out; 23,33 % no visto | No disponible en la información | Hugging Face |
| `Inkling-2-Small` con 4.096 tokens de pensamiento | No disponible (mayor que Mini) | No disponible | 60,0 % en PRs reales de Python | No disponible en la información | No disponible en la información |

No se dispone de otros modelos comparables de la misma categoría (verificadores de trayectorias de agentes con salida estructurada) en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Está especializado en una tarea muy concreta (auditoría forense de cinco mecanismos de atajo en trayectorias de agentes de código); su rendimiento fuera de ese dominio no está evaluado.
- El formato de salida exige respetar exactamente las cuatro líneas del footer (`VERDICT`, `CULPRIT_TURN`, `MECHANISM`, `CONFIDENCE`); cualquier desviación invalida la puntuación exacta por pares.
- Depende de `reasoning_effort="none"` en el modelo base; no se documenta el comportamiento con otros niveles de esfuerzo.
- El rendimiento en PRs reales de Python (68,0 %) es notablemente inferior al de los splits sintéticos (91,11 %-93,33 %), lo que indica una brecha de generalización a código real que conviene tener en cuenta en producción.
- El adaptador se entrenó sobre una revisión concreta del modelo base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); usar otra revisión puede degradar el comportamiento.
- La licencia Apache 2.0 del adaptador no cubre necesariamente los términos del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la información disponible; verificar antes de uso comercial.
- Riesgo de alucinación en la identificación de turno culpable y mecanismo no cuantificado fuera de los splits evaluados; la confianza emitida está calibrada en held-out (ECE 0,0591) pero no en dominios nuevos.
- El repositorio tiene 27 descargas y 0 likes, sin señales de adopción comunitaria ni mantenimiento continuado.
- Es un artefacto de competición (White Circle Halo Competition) con fecha de creación 2026-12-04; no hay garantía de soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/xmattwest/pencil-whip-inkling2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset: https://huggingface.co/datasets/xmattwest/pencil-whip-inkling2-dataset
- Writeup interactivo: https://xmattwest-halo-research-showcase.static.hf.space/ft-inkling/index.html
- Código público (rama ft-inkling): https://github.com/xmattwest/halo/tree/ft-inkling
- Rama de kernels (opt-inkling): https://github.com/xmattwest/halo/tree/opt-inkling
- Framework Halo: https://github.com/whitecircle/halo
