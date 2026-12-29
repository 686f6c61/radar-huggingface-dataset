# psyche-org/qwen3.5-9b-centaur-lora-p101-all

## Resumen
`psyche-org/qwen3.5-9b-centaur-lora-p101-all` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-9B-Base`, publicado por el usuario `psyche-org` el 29 de diciembre de 2026. No es un modelo completo, sino un conjunto de pesos de adaptación (5,2 GB en el repositorio) entrenado para predecir respuestas humanas en experimentos de comportamiento, un caso de uso de modelado de participantes sinteticos.

El adaptador se ha ajustado un unico epoch sobre el conjunto de datos `psyche-org/centaur-psych-101-size-all-studies-full-sessions`, que contiene 80.874 transcripciones. Las respuestas humanas se marcan en el texto con la etiqueta `<<response>>` y la funcion de perdida se calcula exclusivamente sobre los tokens de respuesta, de modo que el modelo aprende a generar respuestas de participantes y no la formulacion del experimento.

Su interes actual es metodologico: forma parte de una curva de escalado que repite la misma receta en conjuntos anidados R1, R2 y R3 y en varios tamanos de modelo, e incluye instantaneas (snapshots) del adaptador a 5M, 10M, 20M, 50M, 100M, 200M y 500M de tokens de entrenamiento, lo que permite estudiar el efecto de la escala del ajuste sobre la fidelidad de las respuestas simuladas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Qwen3.5-9B-Base) |
| Parametros totales | No disponible para el adaptador; 9B en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por transcripcion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA configurado con rango 64, alpha 64, rsLoRA activado y dropout 0, aplicado sobre 10 tipos de modulo objetivo del modelo base `Qwen/Qwen3.5-9B-Base` (revision `68c46c4b3498877f3ef123c856ecfde50c39f404`). El entrenamiento duro 2.528 pasos de optimizador con acumulacion de gradiente de 32, micro-batch 1, tasa de aprendizaje de 5e-05 con planificacion lineal y 127 pasos de calentamiento, semilla 3407 y normalizacion de perdida por paso.

El conjunto de datos contiene 80.874 transcripciones (revision `e5c5b564c4276fbf8405c59bd69d1dccd7cae7f5`). En total se procesaron 528.857.801 tokens de entrenamiento, de los que 13.403.259 son tokens de respuesta repartidos en 10.517.082 respuestas. No se menciona RLHF, DPO ni tecnicas de alineacion adicionales en la informacion disponible. El repositorio incluye los ficheros `training-manifest.json` y `train-audit.json` con el registro completo de la ejecucion.

## Capacidades
- Generacion de texto autoregresiva sobre el modelo base Qwen3.5-9B-Base.
- Prediccion de respuestas de participantes humanos en transcripciones de experimentos de psicologia y comportamiento, delimitadas por la etiqueta `<<response>>`.
- Condicionamiento por contexto largo, hasta 131.072 tokens por transcripcion, lo que permite incluir multiples sesiones y estudios en una misma ventana.
- Soporte de versionado por escala: instantaneas del adaptador a 5M, 10M, 20M, 50M, 100M, 200M y 500M de tokens para analisis de curvas de escalado.
- Capacidades de tool calling, razonamiento multi-paso, agentes, vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Simulacion de participantes en estudios psicologicos: dado el texto de un experimento, el adaptador genera la respuesta que predeciria un participante humano, lo que permite estimar tasas de respuesta y efectos antes de reclutar sujetos reales.
- Aumento de datos para analisis estadistico: generar multiples respuestas sinteticas por condicion experimental para explorar la variabilidad esperada y disenar el tamano de muestra.
- Audicion de instrumentos de medida: comparar respuestas simuladas con respuestas reales para detectar preguntas ambiguas o sesgos de redaccion en cuestionarios.
- Investigacion sobre curva de escalado: usar las instantaneas a distintos volumenes de tokens para trazar como mejora la fidelidad de la simulacion con mas datos, sin reentrenar.
- Analisis de sesiones largas: aprovechar la ventana de 131.072 tokens para procesar transcripciones completas de multiples sesiones y mantener coherencia entre respuestas sucesivas del mismo participante.
- Evaluacion de modelos fundacionales en tareas de teoria de la mente o razonamiento social: usar el adaptador como linea base especializada frente al modelo base sin ajustar.
- Prototipado de asistentes de apoyo a la investigacion: integrar el adaptador en un flujo que resuma estudios y proponga respuestas esperadas como material de revision para el investigador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador LoRA no puede ejecutarse solo: requiere cargar el modelo base Qwen3.5-9B-Base (9B parametros) ademas de los pesos del adaptador (5,2 GB en el repositorio, incluidas las instantaneas).
- VRAM estimada para FP16/BF16: aproximadamente 18-20 GB para los pesos del modelo base mas overhead de activaciones; con cuantizacion de 4 bits en torno a 6-8 GB, aunque los tipos de cuantizacion del adaptador no estan documentados.
- GPUs recomendadas: A100 40 GB u H100 para inferencia en precision completa con la ventana de 131.072 tokens; RTX 4090 (24 GB) cabe en BF16 con contextos moderados y requiere atencion eficiente o cuantizacion para ventanas largas.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se cuantiza el modelo base; en GPUs de 8 GB solo con cuantizacion agresiva y contextos reducidos.
- Opciones de despliegue: transformers con PEFT (flujo documentado en la model card); vLLM y TGI pueden servir adaptadores LoRA sobre el base; llama.cpp/Ollama requeririan convertir y fusionar el adaptador con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psyche-org/qwen3.5-9b-centaur-lora-p101-all | LoRA sobre 9B | 131.072 tokens | Simulacion de respuestas humanas en estudios | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B-Base | 9B | No disponible en la informacion | Modelo base generalista | No disponible en la informacion | Hugging Face |
| Otros adaptadores de la curva de escalado de psyche-org (R1, R2, R3) | LoRA sobre Qwen3.5-9B-Base | 131.072 tokens | Misma receta, subconjuntos anidados | No disponible | Mencionados en la model card, sin enlace |
| Alternativas de simulacion de participantes (p. ej. Centaur) | No disponible | No disponible | Ajuste sobre datos de comportamiento humano | No disponible | No disponible |

## Limitaciones y advertencias
- El adaptador hereda los sesgos y el conocimiento del modelo base Qwen3.5-9B-Base; no se documenta ningun proceso de mitigacion.
- Riesgo de alucinacion: el modelo predice respuestas plausibles, no respuestas reales de participantes concretos; no debe usarse como sustituto de datos empiricos en decisiones clinicas o de politica.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial del adaptador ni del modelo base; conviene verificar la licencia de Qwen3.5-9B-Base antes de produccion.
- El adaptador esta entrenado con una unica epoca y una receta fija (rango 64, lr 5e-05, semilla 3407); no hay datos de validacion ni de generalizacion a estudios fuera de `centaur-psych-101`.
- El formato de respuesta depende literalmente de la etiqueta `<<response>>`; un prompt sin esa convencion puede degradar la calidad de la generacion.
- La longitud de contexto de 131.072 tokens es la del entrenamiento; el rendimiento efectivo en ventanas muy largas no esta medido en la informacion disponible.
- Repositorio recien creado (0 descargas, 0 likes) y sin auditoria externa; los ficheros `training-manifest.json` y `train-audit.json` son la unica trazabilidad del entrenamiento.
- El repositorio ocupa 5,2 GB principalmente por las instantaneas intermedias; para inferencia basta cargar una sola instantanea del subdirectorio `snapshots/`.

## Enlaces
- Hugging Face: https://huggingface.co/psyche-org/qwen3.5-9b-centaur-lora-p101-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Conjunto de datos: https://huggingface.co/datasets/psyche-org/centaur-psych-101-size-all-studies-full-sessions
