# TheRofli/mneme-d1

## Resumen

mneme-d1 es un adaptador LoRA sobre el modelo base baselabs/elephant-1 (familia qwen3_5) publicado por TheRofli. Se presenta como un "modelo de decisión que se explica con razones medidas": responde preguntas tipadas sobre una entrada (sí/no, una opción entre varias, una puntuación) devolviendo una probabilidad para cada opción y, en las decisiones disputadas, genera una explicación breve en la que cada hecho citado ha sido verificado empíricamente sobre el propio modelo decisor mediante perturbaciones de la entrada.

La relevancia del modelo reside en su enfoque de fidelidad de las explicaciones: en lugar de generar justificaciones plausibles, el sistema modifica la entrada, vuelve a consultar al modelo y solo reporta los factores que realmente desplazan la decisión. Además, la explicación se produce mediante un adaptador conmutable que está desactivado durante el cálculo de la decisión, de modo que las probabilidades son idénticas con y sin explicación (deriva de decisión declarada de 0).

El checkpoint completo tiene 9.409.813.744 parámetros (el adaptador LoRA se distribuye sobre los pesos del modelo base), soporta seis idiomas (inglés, ruso, español, alemán, francés y chino) y está pensado para tareas de clasificación, enrutamiento y triaje. La licencia es Apache 2.0. El repositorio ocupa 19,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia qwen3_5) con adaptador LoRA conmutable para explicaciones |
| Parametros totales | 9.409.813.744 (checkpoint completo); el adaptador se distribuye vía PEFT |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru, es, de, fr, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

mneme-d1 se construye como un adaptador LoRA (librería PEFT) sobre baselabs/elephant-1, un modelo de 9B parámetros de la familia qwen3_5. La innovación principal no es la arquitectura del transformer en sí, sino el mecanismo de explicación: un adaptador conmutable que se activa únicamente para redactar la justificación y que permanece desactivado cuando se calcula la decisión. Esto garantiza que la explicación no altere la distribución de probabilidad de las opciones.

El procedimiento de atribución es empírico: el sistema perturba la entrada, vuelve a interrogar al modelo y conserva solo aquellos hechos cuya modificación desplaza la decisión. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada. El autor publica un informe técnico en el repositorio que presumiblemente cubre estos aspectos.

## Capacidades

- Clasificación de texto con salida probabilística por opción (sí/no, elección múltiple, puntuación).
- Generación de explicaciones atribuidas y verificadas mediante perturbación de la entrada.
- Explicaciones fieles: cada hecho citado ha sido probado sobre el modelo decisor.
- Decisiones deterministas e independientes de la explicación (deriva de decisión de 0).
- Soporte multilingüe en seis idiomas: inglés, ruso, español, alemán, francés y chino.
- Orientación a enrutamiento, triaje y toma de decisiones tipo "system one" (rápida, de un solo paso).
- Calibración de probabilidades declarada como capacidad objetivo del modelo.
- No se documenta soporte de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada ticket en categorías de urgencia o equipo responsable devolviendo una probabilidad por categoría, y para los casos ambiguos genera una explicación que cita los fragmentos del ticket que realmente influyen en la asignación.
- Enrutamiento de leads comerciales: dada una ficha de cliente potencial, el modelo decide la prioridad (por ejemplo, frío/templado/caliente) con probabilidades calibradas y explica qué atributos del lead desplazan la decisión, lo que permite auditar la lógica comercial.
- Moderación de contenido con justificación auditable: clasifica publicaciones como aptas o no aptas y, en los casos disputados, indica qué términos o pasajes concretos han movido la decisión, facilitando la revisión humana.
- Clasificación documental en back office: asignación de facturas, contratos o correos a colas de procesamiento, con explicaciones que citan los campos determinantes para cumplimiento y auditoría.
- Detección de fraude o riesgo con trazabilidad: el modelo puntúa operaciones y, en las decisiones límite, señala las variables de la operación que han alterado la probabilidad, útil para equipos de riesgo que necesitan justificar rechazos.
- Investigación en explicabilidad (XAI): sirve como banco de pruebas para estudiar fidelidad de atribuciones, ya que permite comparar explicaciones generadas frente a explicaciones verificadas por perturbación sobre el mismo checkpoint.
- Asistencia a la decisión clínica o legal de bajo riesgo: clasificación de casos en categorías de derivación con explicaciones que citan únicamente los hechos relevantes, siempre con supervisión humana dado el dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente), sobre el conjunto mneme-d1-bench-v0 (test reservado, decisiones disputadas):

| Metrica | Valor |
|---|---|
| Explicación correcta, global (%) | 60,6 |
| Cita un hecho que no mueve al modelo (%) | 28,4 |
| Mayor cambio en la probabilidad de decisión causado por explicar | 0 |

El autor compara la tasa de citas irrelevantes (28,4 %) con el rango del 61–90 % que atribuye a otros sistemas de 9B, si bien no se detallan los modelos concretos de esa comparación ni los resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9,4B parámetros, en FP16 se requieren aproximadamente 19 GB de VRAM, y en cuantizaciones de 8 o 4 bits bajaría a rangos de 10 GB y 6 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: una sola GPU de 24 GB o superior (A100 40/80 GB, H100, L40S, RTX 4090) para FP16; el autor indica "una sola GPU" y unos 3 segundos por decisión explicada.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en FP16 y en GPUs de 8–12 GB con cuantización, aunque no se documentan ficheros GGUF.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base baselabs/elephant-1 junto con el adaptador; vLLM o TGI son opciones razonables para el modelo base, aunque no se confirma compatibilidad explícita con el adaptador.
- Latencia y throughput: el autor declara aproximadamente 3 segundos por decisión explicada en una sola GPU; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| mneme-d1 | 9,4B (adaptador LoRA) | no disponible | Decisiones clasificatorias con explicaciones verificadas por perturbación | Apache 2.0 |
| baselabs/elephant-1 | 9B (base) | no disponible | Modelo base de la familia qwen3_5 | no disponible en la informacion |
| Otros sistemas de 9B citados por el autor | 9B | no disponible | Explicaciones generadas sin verificación (61–90 % de citas irrelevantes según el autor) | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas en benchmarks estándar; la comparación publicada por el autor se limita a la tasa de citas irrelevantes en explicaciones.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados de forma independiente y proceden de un conjunto de evaluación propio del autor (mneme-d1-bench-v0), lo que limita su comparabilidad.
- Un 28,4 % de las explicaciones citan al menos un hecho que no mueve la decisión; la fidelidad es mejor que la de sistemas generativos, pero no perfecta.
- Un 60,6 % de explicaciones correctas implica que cerca del 40 % de las explicaciones en decisiones disputadas no son plenamente correctas.
- No se documentan datos de sesgo, toxicidad ni evaluación de robustez fuera del conjunto propio.
- No hay información sobre la longitud de contexto soportada, lo que dificulta planificar su uso con entradas largas.
- Al ser un adaptador LoRA, el despliegue exige cargar el modelo base, con el coste de memoria asociado.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni ficheros listos para llama.cpp u Ollama.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar la licencia del modelo base baselabs/elephant-1, no disponible en la información proporcionada.
- El modelo está orientado a clasificación y decisión, no a generación abierta de texto; usarlo fuera de ese marco puede producir resultados pobres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheRofli/mneme-d1
- Repositorio de código: https://github.com/TheRofli/mneme-d1
- Informe técnico: https://huggingface.co/TheRofli/mneme-d1/blob/main/docs/TECHNICAL_REPORT.md
- Documentación de benchmarks: https://huggingface.co/TheRofli/mneme-d1/blob/main/docs/BENCHMARK.md
- Limitaciones: https://huggingface.co/TheRofli/mneme-d1/blob/main/docs/LIMITATIONS.md
- Modelo base: https://huggingface.co/baselabs/elephant-1
