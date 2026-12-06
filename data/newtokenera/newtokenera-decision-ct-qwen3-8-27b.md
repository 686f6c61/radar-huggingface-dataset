# NewTokenEra/newTokenEra-decision-ct-Qwen3.8-27B

## Resumen

newTokenEra-decision-ct-Qwen3.8-27B es un modelo de decisión textual desarrollado por NewTokenEra mediante post-entrenamiento con LoRA sobre el modelo base Qwen/Qwen3.8-27B. Su función no es la generación libre de texto, sino la clasificación estructurada: recibe un `state` (contenido a evaluar), unas `instructions` (qué se debe decidir) y unos `criteria` (candidatos o escalas), y devuelve un JSON con la opción seleccionada, un booleano o un nivel de puntuación. Está pensado para tareas de enrutamiento de tickets, detección de intención y evaluación semántica en entornos de producción.

El modelo conserva el tamaño del backbone original (26.085.463.280 parámetros según los pesos en safetensors, aproximadamente 27B) y se distribuye como un paquete de inferencia propio con código personalizado (`custom_code`), no como un checkpoint estándar de `transformers` invocable con `AutoModel`. Soporta tres tipos de tarea: `choice` (2 a 26 opciones), `noul` (decisión booleana) y `score` (2 a 10 niveles ordenados), con hasta 64 preguntas por petición.

Su relevancia actual radica en que ofrece una interfaz de decisión determinista y estructurada sobre un LLM grande, con un rendimiento medido del 86,60% de exactitud en un pool propio de 1.000 preguntas, frente al 75,40% del Qwen base. La licencia declarada en los metadatos es apache-2.0, aunque la propia model card advierte que el alcance de licencia del paquete completo está pendiente de aclarar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.8-27B) con adaptadores LoRA y cabeza de decisión estructurada |
| Parametros totales | 26.085.463.280 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se ha validado BF16; cuantizaciones no verificadas) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | apache-2.0 en metadatos; la model card indica que el alcance del paquete completo está pendiente de aclarar (LICENSE_SCOPE.md) |
| Formato de pesos | safetensors, con código personalizado (`custom_code`) y paquete de inferencia propio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de aproximadamente 27B parámetros, y se adapta mediante LoRA en un proceso de post-entrenamiento orientado a la toma de decisiones. La salida no es texto libre sino una estructura JSON con campos como `type`, `choice`/`decision`/`level` y `label`, generada por un módulo de lectura propio (`newtokenera_decision.DecisionModel`) que prepara una "instantánea exacta de pesos" y una etapa de lectura sobre el backbone.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset de post-entrenamiento ni si se emplearon técnicas de RLHF o DPO. Sí se documenta que el modelo se distribuye junto a su propio código de inferencia y que requiere una GPU CUDA con soporte BF16; el entorno validado es Linux, Python 3.11.15, PyTorch 2.10.0+cu126 y Transformers 5.22.1 sobre una NVIDIA H20. La innovación técnica principal es la interfaz de decisión estructurada con soporte de múltiples preguntas por petición (hasta 64) y tres modos de tarea (`choice`, `noul`, `score`), con procesamiento serial mediante bloqueo en una misma instancia.

## Capacidades

- Clasificación por elección entre 2 y 26 candidatos (`choice`), devolviendo la clave y la etiqueta seleccionadas.
- Decisión booleana sí/no (`noul`), con criterios opcionales.
- Puntuación en 2 a 10 niveles ordenados (`score`), devolviendo un entero desde 0.
- Procesamiento por lotes de hasta 64 preguntas en una sola petición.
- Enrutamiento de tickets y detección de intención en atención al cliente.
- Evaluación semántica y de condiciones de reglas de negocio.
- Soporte bilingüe chino-inglés.
- Interfaz de decisión estructurada en JSON, sin generación de texto libre.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del cliente y un conjunto de equipos candidatos (cambios, devoluciones, logística) y devuelve el equipo asignado, como muestra el ejemplo de la model card con una solicitud de cambio de talla.
- Detección de intención de compra o cancelación: con `noul` se puede determinar si el usuario solicita explícitamente un reembolso, útil para priorizar colas de atención.
- Triaje de urgencia: con `score` se asigna un nivel de prioridad (por ejemplo, 0 = normal, niveles superiores = urgente) a partir de la descripción del caso, permitiendo ordenar la cola de trabajo.
- Moderación de contenido por categorías: clasificación `choice` entre políticas predefinidas para decidir si un texto infringe una norma concreta.
- Clasificación de leads comerciales: evaluación de si un mensaje entrante cumple criterios de cualificación (presupuesto, sector, intención) mediante `noul` o `score`.
- Validación de condiciones en pipelines de negocio: comprobación estructurada de reglas (por ejemplo, si una solicitud cumple los requisitos para un reembolso) antes de ejecutar acciones automatizadas.
- Análisis de sentimiento graduado: uso de `score` con niveles de satisfacción para resumir opiniones de clientes en métricas agregadas.

## Benchmarks y rendimiento

Evaluación propia del autor sobre un pool de 1.000 preguntas (125 por cada una de ocho fuentes públicas: Tasksource JEV, BEV, QQP, PAWS-Wiki, PIT, STS-News, HeadlineCause y BBH), con muestreo aleatorio sin reemplazo y misma lista sellada para los cuatro sistemas (fecha 2026-11-18).

| Modelo / sistema | Modo de llamada | Exactitud media (8 fuentes) | Aciertos |
|---|---|---:|---:|
| newTokenEra-decision-ct-Qwen3.8-27B | GPU local | 86,60% | 866/1000 |
| TypeSafe Jev 1.14 | OpenRouter Decisions API | 82,00% | 820/1000 |
| Luna Decisions | Decisions API | 77,20% | 772/1000 |
| Qwen3.8-27B original | GPU local | 75,40% | 754/1000 |

Desglose por fuente (125 preguntas cada una):

| Fuente | newTokenEra | TypeSafe Jev 1.14 | Luna Decisions | Qwen original |
|---|---:|---:|---:|---:|
| Tasksource JEV | 77,60% (97/125) | 81,60% (102/125) | 76,00% (95/125) | 71,20% (89/125) |
| BEV | 85,60% (107/125) | 80,00% (100/125) | 75,20% (94/125) | 74,40% (93/125) |
| QQP | 88,80% (111/125) | 83,20% (104/125) | 84,80% (106/125) | 82,40% (103/125) |
| PAWS-Wiki | 88,80% (111/125) | 80,00% (100/125) | 78,40% (98/125) | 80,80% (101/125) |
| PIT | 85,60% (107/125) | 71,20% (89/125) | 73,60% (92/125) | 67,20% (84/125) |
| STS-News | 97,60% (122/125) | 95,20% (119/125) | 88,80% (111/125) | 93,60% (117/125) |
| HeadlineCause | 83,20% (104/125) | 75,20% (94/125) | 69,60% (87/125) | 64,80% (81/125) |
| BBH | 85,60% (107/125) | 89,60% (112/125) | 71,20% (89/125) | 68,80% (86/125) |
| **Total** | **86,60%** | **82,00%** | **77,20%** | **75,40%** |

Latencia medida con la misma H20, BF16, SDPA, un solo hilo de CPU, 1.000 peticiones independientes (1 pregunta por petición, concurrencia 1):

| Modelo | Media / petición | Mediana / petición | P95 / petición |
|---|---:|---:|---:|
| newTokenEra-decision-ct-Qwen3.8-27B | 1019,02 ms | 918,86 ms | 1928,57 ms |
| Qwen3.8-27B original | 114,98 ms | 84,86 ms | 260,80 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor ha validado el modelo en una configuración de aproximadamente 96 GiB de VRAM en BF16. No se han verificado configuraciones con menos memoria ni cuantizaciones.
- GPU recomendadas: NVIDIA H20 (única validada). Por tamaño de backbone (27B en BF16) se requerirían GPU de clase A100 80GB, H100 80GB o H200 para ejecución holgada; no se ha confirmado su funcionamiento.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 de 24 GiB) en BF16; no se ha validado ninguna cuantización que lo permita.
- Opciones de despliegue: el paquete incluye su propio entrypoint `newtokenera_decision.DecisionModel` con `from_pretrained` y `decide`. No se ha verificado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: media de 1019,02 ms por petición, mediana de 918,86 ms y P95 de 1928,57 ms en H20 con concurrencia 1. El procesamiento en una instancia es serial mediante bloqueo, por lo que el throughput efectivo está limitado a una petición a la vez por instancia.
- Entorno validado: Linux, Python 3.11.15, PyTorch 2.10.0+cu126, Transformers 5.22.1, CUDA con soporte BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud (pool del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| newTokenEra-decision-ct-Qwen3.8-27B | 26,1B | No disponible | 86,60% | apache-2.0 (alcance pendiente de aclarar) | Pesos en Hugging Face, paquete propio |
| TypeSafe Jev 1.14 | No disponible | No disponible | 82,00% | No disponible | API OpenRouter Decisions |
| Luna Decisions | No disponible | No disponible | 77,20% | No disponible | API Decisions |
| Qwen3.8-27B (base) | ~27B | No disponible | 75,40% | No disponible en esta ficha | Hugging Face |

La comparación se limita al pool de evaluación propio del autor; no se dispone de resultados en benchmarks estándar para ninguno de los sistemas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo devuelve decisiones estructuradas según el esquema definido.
- Idiomas limitados a chino e inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No proporciona confianza calibrada: la tarea `score` devuelve un nivel discreto, no una probabilidad.
- La licencia apache-2.0 figura en los metadatos, pero la model card advierte explícitamente que no se afirma una licencia global para el paquete completo y remite a LICENSE_SCOPE.md; conviene aclarar el alcance antes de un uso comercial.
- Solo se ha validado en BF16 sobre NVIDIA H20 con ~96 GiB de VRAM; no hay verificación con cuantización, otras GPU ni otros motores de inferencia.
- El procesamiento por instancia es serial (bloqueo), lo que limita el throughput y puede generar colas bajo carga concurrente.
- Riesgo de alucinación en la selección de opciones cuando los criterios son ambiguos o el contenido de entrada es muy corto; no se documentan mecanismos de abstención.
- Sesgos no documentados: no se detalla la composición del dataset de post-entrenamiento ni análisis de sesgo.
- Latencia elevada (media ~1 s por petición) en comparación con el modelo base (~115 ms), lo que puede ser crítico en aplicaciones de baja latencia.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewTokenEra/newTokenEra-decision-ct-Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Ejemplo de petición: examples/request.json (incluido en el repositorio)
- Ejemplo de respuesta: examples/response.json (incluido en el repositorio)
- Ejemplo multi-pregunta: examples/multi-request.json y examples/multi-response.json (incluidos en el repositorio)
- Protocolo de medición y auditoría: evaluation/aligned-local-timing-audit.json (incluido en el repositorio)
- Script de benchmark: evaluation/aligned-local-timing-benchmark.py (incluido en el repositorio)
- Figura comparativa: assets/figures/eight-source-comparison.png (incluida en el repositorio)
- Dependencias: requirements.txt (incluido en el repositorio)
- Alcance de licencia: LICENSE_SCOPE.md (incluido en el repositorio)
