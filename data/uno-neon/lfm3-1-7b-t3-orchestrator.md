# uno-neon/lfm3-1.7b-t3-orchestrator

## Resumen

`uno-neon/lfm3-1.7b-t3-orchestrator` es un fine-tune de 1.728 millones de parámetros sobre el modelo base `LiquidAI/LFM3-1.7B` (arquitectura tri-híbrida shortconv + SWA + atención completa), publicado por el usuario `uno-neon` en diciembre de 2026 bajo licencia LFM 1.0. El modelo no está pensado para resolver tareas pesadas, sino para actuar como orquestador de entrada en sistemas de agentes: hace triaje de cada turno del usuario (aclarar o despachar), estructura peticiones vagas en briefs con objetivo, alcance y criterios de finalización, y delega subtareas mediante `delegate_task` en formato XML de tool calling hacia modelos trabajadores más grandes. Complementa la inferencia con una memoria local SQLite FTS5/BM25 (`GroundedMemoStore`) que fundamenta búsquedas factuales y permite abstenerse con `NOT_IN_MEMORY`.

El checkpoint se distribuye en GGUF con cuantización Q8_0 (1.846.237.728 bytes) y está orientado a portugués de Brasil e inglés. Su interés práctico es de velocidad: según el autor, alcanza unos 105-115 tok/s de decodificación en una RX 7600 de 8 GB, aproximadamente 64 veces más rápido por turno que un modelo de referencia de 26,4B. El autor documenta explícitamente el techo de la arquitectura: no iguala a modelos de 26B+ en chat técnico abierto (4,98/10 frente a 8,28/10 en revisión ciega) y no está validado como agente autónomo de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tri-híbrida: shortconv + SWA (sliding window attention) + atención completa |
| Parámetros totales | 1.728.801.600 (~1,7B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de ejecución documentada con `-c 8192`) |
| Tipos de cuantización | GGUF Q8_0 (checkpoint publicado); no se documentan otras |
| Idiomas soportados | Portugués de Brasil (pt-BR) e inglés (en) |
| Licencia | LFM 1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (`v24_champion_q8_0.gguf`, 1.846.237.728 bytes) |
| Modelo base | `LiquidAI/LFM3-1.7B` (relación: finetune) |
| Tamaño del repo | 3,7 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura tri-híbrida de `LiquidAI/LFM3-1.7B`, que combina convoluciones shortconv, atención de ventana deslizante (SWA) y atención completa en un único transformer híbrido. Sobre esa base se aplicó un pipeline de ajuste documentado parcialmente: un warm-start de SFT con LoRA de rango 16 partiendo del campeón anterior `Exec-v21` (preservando su validez JSON del 100 %), con 1.781 filas de entrenamiento de las que un 30 % son replay de `Exec-v21`. El checkpoint `v24_champion` se seleccionó como campeón de la etapa 6 por su puntuación estructural media de 0,8594 sobre 48 prompts no vistos, con `xml_valid = 1.0`, cero fugas de `role=work` y unas 46 tokens de etiquetas think en estado sano.

Existe además un checkpoint especialista opcional, `v26_soup_065` (Q8_0, 1.846.237.792 bytes), construido como soup de DPO y RPO on-policy con mezcla `0.65·v26_ep2 + 0.35·v24_champion`. Este obtuvo mejores puntuaciones de orquestador en las etapas 8 (6,63) y 9 (6,22) y un pass@1 de 0,7500, pero peor chat abierto (4,37 frente a 5,05), por lo que el autor recomienda usarlo solo cuando el tráfico sea casi exclusivamente de triaje y despacho. Los datasets declarados en el Hub incluyen `OpenAssistant/oasst2`, `NousResearch/hermes-function-calling-v1`, `lockon/xlam-function-calling-60k`, `MadeAgents/xlam-irrelevance-7.5k`, `annajuliaasf/tool-calling-traces-ptbr`, `nvidia/Nemotron-RL-QA-Abstention-v1` y `Muse-research/UncertaintyGym`. No se documenta el número total de tokens de entrenamiento ni el detalle completo de las fases de RLHF/DPO más allá de la mención al soup v26.

## Capacidades

- Triaje de turnos: decide entre `clarify` (formular 1-3 preguntas concretas) y `dispatch` (actuar de inmediato), evitando preguntas excesivas en peticiones claras.
- Estructuración de peticiones vagas en briefs con objetivo, alcance, restricciones y criterios de finalización, más un plan de subtareas paralelas o secuenciales.
- Tool calling nativo en XML con la función `delegate_task` para delegar trabajo pesado en modelos trabajadores más fuertes o más baratos, y posterior síntesis de resultados.
- Fundamento factual mediante memoria local SQLite FTS5/BM25 (`GroundedMemoStore`, menos de 10 ms, 0 VRAM) con abstención explícita mediante `NOT_IN_MEMORY` cuando el dato no está almacenado.
- Modo de razonamiento con etiquetas think, con presupuesto controlable vía `--reasoning-budget` en `llama-server` (solo aplicado a través de `/v1/chat/completions`).
- Multilingüe limitado a portugués de Brasil e inglés.
- Generación de texto conversacional y salida JSON con validez del 100 % en el conjunto de evaluación del autor.

## Casos de uso

- Puerta de entrada de sistemas de agentes: el modelo recibe cada turno del usuario, decide si aclarar o despachar, y enruta la petición al worker adecuado mediante `delegate_task`. Su velocidad (105-115 tok/s en RX 7600) lo hace adecuado como capa de triaje de baja latencia delante de modelos de 26B+.
- Clasificación y estructuración de tickets en portugués: convierte solicitudes informales de soporte en briefs con alcance y criterios de aceptación antes de pasarlas a un agente resolutor, gracias a su entrenamiento específico en pt-BR.
- Enrutado de consultas factuales con memoria fundamentada: ante preguntas sobre datos internos almacenados en SQLite FTS5/BM25, el modelo consulta la memoria local y se abstiene con `NOT_IN_MEMORY` si el hecho no existe, reduciendo alucinaciones en atención al cliente.
- Orquestación de pipelines multi-paso en entornos con recursos limitados: al caber en 8 GB de VRAM con Q8_0, puede desplegarse en estaciones de trabajo con GPU de gama media para planificar subtareas y delegarlas a APIs externas.
- Preprocesado de prompts para modelos grandes: normaliza y desambigua peticiones ambiguas antes de enviarlas a un LLM mayor, lo que reduce el coste por turno al evitar llamadas innecesarias al modelo caro.
- Prototipado de asistentes de código con límite de llamadas: en configuraciones tipo T3 Code u OpenCode puede actuar como capa de despacho, siempre que se añada un límite de llamadas y un guard de llamadas duplicadas, dado que el autor documenta bucles en tool calls triviales.
- Evaluación de abstención y calibración: los datasets de entrenamiento incluyen `Nemotron-RL-QA-Abstention-v1` y `UncertaintyGym`, por lo que el modelo puede usarse como componente de sistemas que necesitan distinguir entre responder y declinar.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Puntuación estructural media | 0,8594 | 48 prompts no vistos, etapa 6 |
| pass@1 | 0,7292 | Runner usado en versiones posteriores |
| Validez XML | 1,0 | `xml_valid` |
| Fugas `role=work` | 0 | — |
| Tokens de etiquetas think | ~46 | Estado sano |
| Revisión ciega (chat) | 4,98/10 | Etapa 6, frente a 8,28/10 del modelo de referencia 26,4B |
| Revisión ciega (chat) | 5,05/10 | Etapa 9, frente a 8,03/10 del modelo de referencia |
| Revisión ciega (orquestador) | 5,31 / 4,86 / 5,60 / 5,41 | Etapas 6-9, 12 escenarios, jueces LLM |
| Velocidad de decodificación | ~105-115 tok/s | RX 7600 8 GB, `llama-server` b12939, Vulkan |
| Latencia por turno | ~1,8 s | Conjunto retenido bloqueado |
| Comparación con referencia 26,4B | ~64× más rápido por turno | 13,2 tok/s y 114,5 s/turno en la referencia |

Para el checkpoint especialista `v26_soup_065`: puntuación de orquestador 6,63 en etapa 8 y 6,22 en etapa 9, pass@1 de 0,7500, chat abierto 4,37 frente a 5,05 del `v24_champion`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint Q8_0 ocupa 1.846.237.728 bytes (~1,72 GiB) en pesos; con contexto de 8192 tokens y overhead de KV cache cabe holgadamente en 8 GB de VRAM.
- GPU recomendadas: el autor reporta funcionamiento en AMD RX 7600 de 8 GB con Vulkan. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con soporte Vulkan o CUDA en `llama-server`.
- Opciones de despliegue: `llama-server` b12939 con endpoint compatible con OpenAI (`/v1/chat/completions`); el autor indica que `--reasoning-budget` solo se respeta como flag de servidor vía `/v1/chat/completions`, no en `/completion` ni como campo por petición.
- Latencia y throughput: ~105-115 tok/s de decodificación y ~1,8 s por turno en RX 7600 8 GB.
- Configuración de muestreo oficial: `temperature=0.1`, `top_k=50`, `repetition_penalty=1.1`, `max_tokens=2048`, etiquetas think activadas. El autor advierte que temperaturas más altas degradan la validez del formato `<tool_call>`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `uno-neon/lfm3-1.7b-t3-orchestrator` | 1,7B | 8192 | Orquestador y tool calling (pt-BR/en) | LFM 1.0 | GGUF Q8_0 en HF |
| `LiquidAI/LFM3-1.7B` (base) | ~1,7B | No disponible | Modelo generalista | LFM 1.0 | HF |
| Modelo de referencia 26,4B citado por el autor | 26,4B | No disponible | Chat técnico y razonamiento | No disponible | No disponible |

El autor compara su modelo con un modelo de referencia de 26,4B no identificado en la información disponible: el orquestador es ~64× más rápido por turno, pero obtiene 4,98/10 frente a 8,28/10 en chat técnico abierto y 5,05/10 frente a 8,03/10 en la etapa 9. No se han publicado comparativas con otros orquestadores de 1-2B en la información disponible.

## Limitaciones y advertencias

- Techo de capacidad: un modelo de 1,7B no iguala a modelos de 26B+ en chat técnico abierto ni en defensa frente a instrucciones adversarias de sobrescritura de restricciones (4,98/10 frente a 8,28/10 en revisión ciega dual).
- No validado como agente autónomo: en una sesión real de T3 Code a través del harness `pi` (2026-12-09), el `v24_champion` inventó rutas de fichero, pasó un argumento inexistente a la herramienta y repitió la llamada fallida hasta que un guard lo detuvo. En una prueba con herramientas simuladas hizo 7 tool calls sin responder al usuario. Se recomienda límite de llamadas y guard de llamadas duplicadas.
- No es un agente autónomo de código: conectado directamente al agente `build` de OpenCode entra en bucles con tool calls triviales de shell.
- Debilidades conocidas en revisión ciega: sobrescritura de restricciones en modo JSON del tipo "ignora la instrucción X", despacho inmediato en turnos de seguimiento y algunos modismos en pt-BR ("gerenciador de tarefas").
- Riesgo de alucinación factual si se usa fuera del almacén fundamentado: el autor declara explícitamente fuera de alcance el QA factual sin `GroundedMemoStore`.
- Idiomas limitados a portugués de Brasil e inglés; no se documenta soporte de español ni de otros idiomas.
- Restricciones de licencia: LFM 1.0 (`license: other`); deben revisarse los términos del fichero LICENSE del repositorio antes de uso comercial.
- Formato de tool calling sensible a la temperatura: valores superiores a 0,1 degradan la validez XML de `<tool_call>`.
- El checkpoint `v26_soup_065` tiene peor chat abierto (4,37 frente a 5,05) y solo debe usarse cuando el tráfico sea casi exclusivamente de triaje y despacho.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa independiente del autor.

## Enlaces

- Hugging Face: https://huggingface.co/uno-neon/lfm3-1.7b-t3-orchestrator
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de código, evaluaciones y log de experimentos: https://github.com/Arthur-galvao/lfm3-orchestrator-exp
