# thtesche/laya-minecraft-english

## Resumen

Laya Minecraft English es un checkpoint especializado del modelo base Laya (ModernBERT-large) de Convai Innovations, ajustado por el desarrollador thtesche para tomar decisiones de agente en Minecraft. No es un modelo generativo de texto: es un cabezal de decisión no autorregresivo que, en una sola pasada hacia delante, elige la siguiente acción válida de un agente y evalúa un gate binario de peligro. El código del agente filtra previamente las acciones imposibles según precondiciones y árbol tecnológico, y el modelo solo elige entre las opciones factibles, con probabilidades calibradas.

El modelo resuelve un problema concreto de los agentes basados en LLM: la latencia y la falta de calibración al decidir paso a paso. Al sustituir la generación autoregresiva por una clasificación sobre un conjunto cerrado de opciones, elimina el parseo de texto y la posibilidad de alucinación de argumentos de herramienta. Su relevancia actual radica en que demuestra un patrón de "System-1" (decisión rápida y calibrada) complementario a los "System-2" generativos, con métricas de calibración (ECE, Brier) como criterio principal de calidad.

El checkpoint tiene 421,3 millones de parámetros, se distribuye en safetensors y emplea licencia Apache 2.0. Está pensado para integrarse en el bucle de agente LangGraph del proyecto minecraft-laya-training, que percibe el estado del servidor MCP, decide con este modelo, verifica el resultado y solo usa como positivos los ticks con progreso confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con cabezal de decisión sobre opciones; base convaiinnovations/laya |
| Parametros totales | 421.293.830 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | inglés (checkpoint English del modelo base); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, tokenizer/, encoder/) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint English de Laya, construido sobre ModernBERT-large, y añade un cabezal de decisión que responde preguntas de tipo `choice` sobre un conjunto cerrado de opciones. En cada tick el agente formula dos preguntas: `in_danger` (gate binario de seguridad) y `intent` (siguiente acción entre las opciones válidas que el código no ha descartado). La inferencia es una única pasada no autorregresiva; el modelo no emite texto ni argumentos de herramienta. El encoder se mantiene congelado y solo se entrena el cabezal.

El ajuste se realizó con RLCD (Reinforcement Learning for Calibrated Decisions), una variante de REINFORCE con línea base de media de grupo y reglas de puntuación estrictamente propias. El corpus consta de 6.459 ítems de ticks de decisión de las ejecuciones 187–219, más la ejecución 220 incorporada mediante un profesor offline que revisa cada decisión a posteriori y solo conserva correcciones que superan una prueba de intercambio A/B de posiciones (unas 13 correcciones estables). Se filtraron los ticks de ping-pong (seis o más repeticiones de una etiqueta sin ganancia de ítems) y `stow_surplus` solo cuenta como progreso si un ítem sale realmente del inventario. Entrenamiento: 4 épocas, micro-lote de 8, 3.232 actualizaciones del optimizador, tasas de aprendizaje de 1e-4 para el cabezal y 2,5e-5 para el encoder (coseno, mínimo 1e-6). La calibración usa una temperatura por tipo de pregunta y número de opciones, ajustada sobre 400 ítems reservados (temperatura de elección 1,197).

## Capacidades

- Clasificación de intención entre opciones válidas de un agente de Minecraft, en una sola pasada.
- Gate binario de peligro (`in_danger`) para decidir entre actuar de inmediato o trabajar con calma.
- Probabilidades calibradas por opción, con umbrales de abstención documentados (`choice:2` → 0,5181; `choice:3-5` → 0,5907).
- Integración con el bucle de agente LangGraph (`perceive → decide → guard → execute → verify`) y con el servidor MCP del proyecto.
- Sustitución directa del checkpoint English integrado mediante la variable `LAYA_EXTRA_MODELS`.
- Sin generación de texto ni tool calling: la resolución de la etiqueta elegida en llamadas MCP la hace un ejecutor en Python.
- Capacidades multilingües: no disponibles (checkpoint English).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Agentes de Minecraft automatizados: el modelo actúa como cerebro System-1 que elige la siguiente acción entre las factibles en cada tick, mientras el código gestiona precondiciones y el árbol tecnológico. Adecuado por su latencia de una sola pasada y su calibración.
- Investigación en calibración de decisiones: sirve como banco de pruebas para comparar ECE y Brier de políticas de decisión frente a alternativas generativas, gracias a los informes de calibración incluidos en el repo.
- Sustitución de un LLM generativo en el bucle de decisión: reduce el coste por tick al evitar generación autoregresiva y elimina el parseo de argumentos de herramienta.
- Evaluación de políticas con abstención: los umbrales de abstención permiten derivar a un sistema superior (o a un humano) las decisiones con baja confianza.
- Reproducción de experimentos de RLCD: el corpus de ticks y el código de entrenamiento permiten replicar el ajuste con recompensa basada en el mundo (progreso verificado) en lugar de etiquetas humanas.
- Docencia y demostraciones de agentes jerárquicos: ilustra la separación entre percepción narrativa, filtrado simbólico de acciones y decisión calibrada, con un modelo pequeño (421 M parámetros) desplegable en hardware modesto.
- Integración en pipelines de agentes con verificación: el verificador compara objetivo y estado real, y solo los ticks con progreso confirmado se reutilizan como datos positivos, lo que facilita ciclos de mejora continua.

## Benchmarks y rendimiento

Evaluación sobre 415 ítems de las ejecuciones 206–208 (periodo no cubierto por el corpus de entrenamiento), comparando el checkpoint con su base congelada del 2026-10-28:

| Métrica | Antes del ajuste | Después del ajuste |
|---|---|---|
| Accuracy | 0,9181 | 0,9108 |
| Confianza media | 0,868 | 0,900 |
| ECE (menor es mejor) | 0,0585 | 0,0262 |
| Brier (menor es mejor) | 0,1470 | 0,1322 |
| Brier top-1 (menor es mejor) | 0,0765 | 0,0647 |

Comparación con el cabezal anterior del 2026-11-07 sobre la misma evaluación re-renderizada: 0,9205 de accuracy y 0,0396 de ECE frente a 0,9108 y 0,0262 del checkpoint actual. El autor advierte que 6 de los 415 ítems se solapan con datos de entrenamiento o calibración, por lo que no es una evaluación estrictamente reservada. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 421 M parámetros en fp16, aproximadamente 0,85 GB de pesos más overhead de activaciones y tokenizador; en fp32, unos 1,7 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM debería bastar para inferencia en fp16; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: la librería `laya` (carga directa con `laya.load`), el router `LAYA_EXTRA_MODELS` para el agente, y el ecosistema estándar de safetensors (transformers). vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles. El diseño de una sola pasada no autorregresiva sugiere latencias muy inferiores a un LLM generativo del mismo tamaño, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thtesche/laya-minecraft-english | 421 M | no disponible | Decisión de agente Minecraft (clasificación calibrada) | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (base English) | no disponible en la información | no disponible | Decisiones de agente con opciones | no disponible | Hugging Face |
| LLM generativo de propósito general (p. ej. familia de 7-8 B) | 7-8 B | 8k-128k típicamente | Generación de texto y tool calling | variable | Hugging Face y APIs |

La comparación directa con LLM generativos no es homogénea: este checkpoint no genera texto y solo resuelve elección entre opciones cerradas, por lo que su ventaja es latencia y calibración, no amplitud de capacidades. No se dispone de datos de benchmarks comparables con otras políticas de decisión para Minecraft en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo decide entre opciones de Minecraft previamente filtradas por código; no es utilizable como modelo de propósito general.
- No genera texto ni argumentos de herramienta; requiere un ejecutor externo que traduzca la etiqueta elegida en llamadas MCP.
- Evaluación no estrictamente reservada: 6 de los 415 ítems de evaluación se solapan con entrenamiento o calibración.
- El ajuste sacrifica 0,7 puntos de accuracy top-1 frente a su base en el conjunto evaluado; su valor está en la calibración y en restaurar la coherencia entre entrenamiento e inferencia tras un cambio de redacción de criterios.
- Dependencia del renderizado narrativo: el cabezal se entrenó con la redacción exacta de narrativa y criterios actual, por lo que cambios en el texto de entrada pueden degradar el rendimiento.
- Sesgos conocidos: no documentados por el autor; al entrenarse con ejecuciones de un único agente, puede heredar sesgos de su política y de las condiciones de esas partidas.
- Riesgo de alucinación: bajo por diseño al no generar texto, pero persiste el riesgo de elegir una acción válida sintácticamente y contraproducente; el verificador del bucle mitiga este punto.
- Idioma: solo inglés; no se documentan otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- Corpus pequeño (6.459 ítems) y con solo 13 correcciones del profesor offline; la generalización a escenarios no vistos está acotada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thtesche/laya-minecraft-english
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Código del agente: https://github.com/thtesche/minecraft-laya-training
- Corpus de entrenamiento: https://huggingface.co/datasets/thtesche/laya-minecraft-training-data
