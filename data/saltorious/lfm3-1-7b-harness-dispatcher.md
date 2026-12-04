# Saltorious/lfm3-1.7b-harness-dispatcher

## Resumen

LFM3 1.7B Harness Dispatcher es un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B desarrollado por el usuario Saltorious. El modelo está especializado en una tarea muy concreta: actuar como despachador de trabajo para los agentes de una persona dentro de una aplicación llamada Harness. Es decir, se encarga de redactar títulos de hilos, briefs, partes de agentes, check-ins, respuestas, preguntas, notas de elementos abiertos, explicaciones de pausa y actualizaciones del compositor de voz, además de evaluar informes de agentes, traspasos (handoffs), rechazos, preguntas de estado y alertas de vigilancia. Es un modelo exclusivamente de texto.

La relevancia de este modelo es doble. Por un lado, demuestra cómo un modelo pequeño (1.700 millones de parámetros) puede especializarse mediante LoRA en un conjunto acotado de tareas de enrutamiento y juicio con una mejora sustancial del rendimiento determinista: en la puerta de validación de 109 casos, la tasa de acierto pasó del 61,5 % al 91,7 % con la versión v3 en cuantización Q8_0. Por otro lado, es un ejemplo de despliegue práctico en formato GGUF, pensado para ejecutarse en presupuestos de memoria ajustados y con llama.cpp.

El modelo se distribuye únicamente en dos cuantizaciones GGUF (Q8_0 por defecto y Q6_K), lo que facilita su integración en entornos locales o de borde. La licencia LFM Open License v1.0 impone un límite al uso comercial cuando los ingresos anuales superan los 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (1,72 GiB, por defecto) y Q6_K (1,33 GiB) |
| Idiomas soportados | no disponible (la model card no los enumera; el ajuste es en inglés) |
| Licencia | LFM Open License v1.0 (lfm1.0), con límite de uso comercial por encima de 10 M USD de ingresos anuales |
| Formato de pesos | GGUF (pesos base en safetensors según el repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de identificarlo como LiquidAI/LFM3-1.7B. El ajuste se realizó mediante un LoRA con rango 32, alpha 64 y tasa de aprendizaje 1,5e-4, entrenado sobre 1.554 ejemplos auditados (1.693 en total repartidos entre las 19 tareas del despachador, incluida voice_composer). El conjunto de entrenamiento se rebalanceó con negativos duros bloqueados de judge_handoff al 50/50, pings coloquiales y concisos de judge_status, rechazos educados de judge_declined, una expansión 5x de parts con divisiones de tres agentes, casos de brief con already_tried y standing.guests, títulos sin sesgo y casos de question con no_agent.

Los datos se generaron con Gemini 4 Neon (0 % Claude) con validación determinista y sin fuga de datos respecto a suites en vivo reservadas. El mejor checkpoint se alcanzó en la época 2,04 sobre una partición de validación estratificada de 139 filas, con una pérdida de evaluación que bajó de 2,59 a 0,97 y una precisión de tokens del 74,2 %. Los pesos se fusionaron y cuantizaron con llama.cpp b12032. No se documentan innovaciones arquitectónicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Redacción de títulos de hilos (title) para conversaciones y tareas.
- Generación de briefs de trabajo con casos como already_tried y standing.guests.
- Creación de partes de agentes (parts), incluidas divisiones de tres agentes.
- Check-ins, respuestas, preguntas y notas de elementos abiertos.
- Explicaciones de pausa y actualizaciones del compositor de voz (voice_composer).
- Evaluación de informes de agentes, traspasos (judge_handoff), rechazos (judge_declined), preguntas de estado (judge_status) y alertas de vigilancia.
- Capacidad de juicio con negativos duros bloqueados y rechazos educados.
- Modelo exclusivamente de texto; no se documentan capacidades de visión, audio ni tool calling nativo.
- Soporte de conversación multiturno según la etiqueta conversational del repositorio.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Enrutamiento de tareas dentro de un asistente multiagente: el modelo decide qué agente debe recibir un trabajo y redacta el brief correspondiente, gracias a su entrenamiento específico en las 19 tareas del despachador.
- Generación automática de títulos de hilos: útil en interfaces de chat o paneles de agentes para etiquetar conversaciones de forma coherente; la v3 elevó la tasa de acierto de title del 18,2 % al 81,8 %.
- Evaluación de traspasos entre agentes (judge_handoff): el modelo juzga si un handoff es correcto, con negativos duros bloqueados que reducen falsos positivos; pasó del 52,6 % al 84,2 %.
- Gestión de rechazos y pausas: redacta rechazos educados (judge_declined) y explicaciones de pausa, adecuado para flujos donde la cortesía y la claridad importan.
- Seguimiento de estado y alertas: responde a pings de estado concisos (judge_status) y genera alertas de vigilancia, con una tasa del 100 % en la validación de la v3.
- Compositor de voz: genera actualizaciones para el compositor de voz, una tarea que en la v2 no funcionaba (0 %) y que en la v3 alcanzó el 81,3 %.
- Despliegue local en presupuesto ajustado: con Q6_K (1,33 GiB) puede ejecutarse en entornos con poca memoria, lo que lo hace apto para aplicaciones de escritorio o integraciones embebidas que necesiten un despachador de agentes.

## Benchmarks y rendimiento

| Metrica | v2 (Q8_0) | v3 (Q8_0) |
|---|---|---|
| Tasa de acierto determinista (109 casos) | 61,5 % (67/109) | 91,7 % (100/109) |
| voice_composer | 0 % | 81,3 % |
| title | 18,2 % | 81,8 % |
| judge_status | 50 % | 100 % |
| judge_handoff | 52,6 % | 84,2 % |
| judge_declined | 85,7 % | 100 % |
| parts | 88,9 % | 100 % |
| brief | 80,0 % | 93,3 % |

La v3 logró +33 victorias y 0 regresiones en la puerta de validación de 109 casos (auditoría del 2 de diciembre). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,72 GiB para Q8_0 y 1,33 GiB para Q6_K, más el overhead de la ventana de contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas e incluso en sistemas con memoria unificada.
- Opciones de despliegue: llama.cpp (versión b12032 o superior, usada para la cuantización), Ollama y otros runtimes compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3 1.7B Harness Dispatcher | 1.728.801.600 | no disponible | LFM Open License v1.0 (límite comercial 10 M USD) | GGUF en Hugging Face | Especializado en despacho de agentes; validación determinista del 91,7 % |
| LiquidAI/LFM3-1.7B (base) | 1.700 M aprox. | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base sin el ajuste de despacho; no se dispone de sus métricas en esta información |
| Alternativas de 1-2 B para enrutamiento | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa de rendimiento queda limitada a la evolución v2-v3 del propio modelo.

## Limitaciones y advertencias

- Modelo especializado: está entrenado para las 19 tareas del despachador de Harness; su rendimiento fuera de ese dominio no está documentado.
- Solo texto: no admite visión, audio ni otras modalidades.
- Idiomas: la model card no enumera idiomas soportados; el ajuste se realizó en inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se documentan evaluaciones de alucinación; en tareas de juicio (handoff, declined, status) un falso positivo o negativo puede propagarse a la orquestación de agentes.
- Sesgos: no se documentan análisis de sesgos; los datos de entrenamiento se generaron con Gemini 4 Neon, lo que puede introducir sesgos del generador.
- Licencia: LFM Open License v1.0 limita el uso comercial cuando los ingresos anuales superan los 10 M USD; es necesario revisar el archivo LICENSE antes de un despliegue comercial.
- Contexto: la longitud de contexto no está disponible, lo que impide planificar conversaciones largas con garantías.
- Datos de validación limitados: la puerta de validación consta de 109 casos, por lo que las métricas tienen un intervalo de confianza amplio.
- Fecha de creación del repositorio: 2026-11-26, según los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Saltorious/lfm3-1.7b-harness-dispatcher
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: incluida en el archivo LICENSE del repositorio
- llama.cpp (usado para cuantización, versión b12032): no se proporciona enlace en la información disponible
