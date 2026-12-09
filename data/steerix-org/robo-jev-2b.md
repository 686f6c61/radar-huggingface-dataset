# Steerix-org/robo-jev-2b

## Resumen

robo-jev 2B es un modelo de lenguaje especializado en juicio físico para robots, desarrollado por Steerix-org. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B mediante un adaptador LoRA que se ha fusionado en los pesos finales. El modelo resuelve un problema concreto: dado un texto breve que describe lo que un robot percibe en un instante (velocidad, obstáculos, estado de la carga, recomendación del planificador), responde con una probabilidad para cada una de las preguntas relevantes de la situación, como si un vaso se volcará al frenar o si una persona llegará antes a la trayectoria.

La propuesta de valor es la velocidad y el tamaño: un único paso hacia delante por pregunta, sin tokens de razonamiento ni muestreo, con unas 12 preguntas resueltas en torno a 0,1 s en una GPU L4. Con 1.881.825.088 parámetros reales (etiquetado comercialmente como 2B), está pensado para ejecutarse junto al planificador de un robot en una GPU pequeña. El modelo se publica bajo licencia Apache 2.0 y solo soporta inglés y coreano.

La relevancia actual radica en su enfoque de "System 1": en lugar de un LLM general que razona paso a paso, robo-jev ofrece juicio físico rápido y calibrado con probabilidades por respuesta, una interfaz que encaja con la API Decisions de OpenRouter. Su benchmark interno de 1.100 situaciones retenidas lo sitúa en 0,44 de habilidad frente a 0,28 de TypeSafe Jev y valores cercanos a cero o negativos de otros modelos de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM, texto únicamente; sin torre de visión) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

robo-jev parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA (v0.12) que posteriormente se fusiona en los pesos, guardados en bfloat16 como un `Qwen3_5ForCausalLM` de solo texto. La torre de visión del modelo base se descarta explícitamente, de modo que la entrada es únicamente texto de estado y preguntas. El modelo está diseñado para una pasada única por pregunta, sin generación autoregresiva de razonamiento, lo que explica su latencia baja.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Sí menciona que parte de los datos de entrenamiento procede de peticiones registradas en las ejecuciones del benchmark de robo-jev.dev, etiquetadas por un modelo de referencia abierto grande; el modelo coincide con ese referente en el 68 % de las peticiones reales de banco. También se reportan mejoras específicas en pruebas retenidas de reglas numéricas (77 % frente a 39 % del base sin entrenar) y de reglas declaradas (79 % frente a 28 %). No se indica si hubo RLHF o DPO.

## Capacidades

- Juicio físico: estima probabilidades sobre fenómenos como vuelco de objetos, colisiones, alcance de personas a la trayectoria o asentamiento de piezas.
- Respuesta con probabilidad por respuesta: cada pregunta devuelve una distribución, no solo una etiqueta.
- Preguntas de tipo elección (`choice`), sí/no (`noul`) y puntuación (`score`).
- Seguimiento de reglas numéricas declaradas en la petición: umbrales, rangos y selección multi-restricción entre hasta 20 opciones.
- Seguimiento de reglas declaradas: prioridades, siguiente en secuencia, tamaños de paso y listas largas de casi-aciertos.
- Formato compatible con la API Decisions: texto de estado más hasta 12 preguntas.
- Multilingüe limitado a inglés y coreano.
- No soporta tool calling ni function calling según la información disponible.
- No soporta visión, audio ni modo de razonamiento extendido (etiquetas think no mencionadas).

## Casos de uso

- Navegación segura en interiores: el robot envía su estado (velocidad, posición de peatones, frenada disponible) y robo-jev devuelve la probabilidad de contacto para cada acción candidata, permitiendo al planificador elegir la opción de menor riesgo en milisegundos.
- Transporte de líquidos y cargas delicadas: estima la probabilidad de derrame para distintas intensidades de frenada, lo que permite ajustar la política de conducción según el tipo de carga.
- Manipulación y ensamblaje: comprueba si una pieza ha asentado correctamente a partir de la descripción textual del estado, con una probabilidad asociada que el sistema puede usar como umbral de aceptación.
- Validación de recomendaciones del planificador: dado un `stop_moderate` propuesto, el modelo evalúa si la acción recomendada es coherente con las reglas y el estado, actuando como comprobación de seguridad previa a la ejecución.
- Simulación y pruebas de políticas: al responder en una sola pasada y con latencia de unos 50 ms, puede integrarse en bucles de simulación para evaluar miles de situaciones por hora.
- Robots de reparto en entornos concurridos: con contexto de estado corto y hasta 12 preguntas por petición, cubre la decisión inmediata en cafeterías, almacenes o pasillos sin necesidad de un LLM grande en el borde.
- Filtrado de casi-aciertos en control de calidad: usa las listas largas de casi-aciertos y las reglas de prioridad para descartar decisiones ambiguas antes de escalar a un humano o a un modelo mayor.

## Benchmarks y rendimiento

| Modelo | Juicio físico ↑ | Lectura general (BoolQ + MultiNLI) ↑ |
|---|---|---|
| robo-jev v0.12 · 2B | 0,44 | 0,75 |
| TypeSafe Jev | 0,28 | 0,91 |
| Liquid d1 | 0,17 | 0,93 |
| Microsoft-Decision-1 | 0,04 | 0,92 |
| Together Tev1 4B | 0,03 | 0,90 |
| OpenAI GPT-6 Luna Decisions | −0,02 ¹ | 0,86 |
| Upstage Solar Decide | −0,15 | 0,86 |
| Qwen3.5-2B sin entrenar | −0,15 | 0,74 |

¹ El modelo rechazó aproximadamente una quinta parte de las peticiones de juicio físico; la puntuación cubre el resto. El benchmark de juicio físico consta de 1.100 situaciones retenidas con redacciones, rangos de valores y combinaciones de fenómenos no vistos en entrenamiento. La métrica es la habilidad frente a responder siempre 50 % (0 = azar, 1 = perfecto). Los modelos de decisión se consultaron a través de la API Decisions de OpenRouter.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4 GB solo para pesos, más overhead de activaciones y contexto; con cuantización de 8 bits bajaría a unos 2 GB y en 4 bits a poco más de 1 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: NVIDIA L4 (el modelo cita unos 50 ms por petición corta), A100, H100 y RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM en bfloat16 (RTX 3060, RTX 4060, RTX 4070 y superiores).
- Opciones de despliegue: transformers (>= 5.17) con el script `robo_jev_decide.py` incluido en el repositorio; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: aproximadamente 50 ms por petición corta en una L4; unas 12 preguntas en torno a 0,1 s.
- Throughput: no disponible de forma agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Juicio fisico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robo-jev v0.12 | 1,88 B | no disponible | 0,44 | Apache 2.0 | Hugging Face |
| TypeSafe Jev | no disponible | no disponible | 0,28 | no disponible | API Decisions (OpenRouter) |
| Liquid d1 | no disponible | no disponible | 0,17 | no disponible | API Decisions (OpenRouter) |
| Together Tev1 4B | 4 B | no disponible | 0,03 | no disponible | API Decisions (OpenRouter) |

La comparativa se limita a los datos publicados en la model card; no se dispone de información sobre contexto, licencia ni disponibilidad de los modelos alternativos más allá de su acceso vía OpenRouter.

## Limitaciones y advertencias

- Idiomas limitados a inglés y coreano; no se garantiza comportamiento en castellano ni en otros idiomas.
- Especializado exclusivamente en juicio físico y decisión; no es un modelo de propósito general y su lectura general (0,75) es inferior a la de varios competidores.
- Riesgo de alucinación en situaciones fuera de la distribución de entrenamiento; el propio benchmark mide solo 1.100 situaciones retenidas.
- El 68 % de coincidencia con el modelo de referencia en peticiones reales implica un 32 % de desacuerdos, relevante en aplicaciones de seguridad.
- La model card advierte que parte de los datos de entrenamiento fue etiquetada por un modelo de referencia, lo que puede introducir sesgos heredados.
- No se documentan sesgos demográficos ni sociales específicos.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte.
- No se publican cuantizaciones oficiales ni guías de despliegue en producción más allá del script de ejemplo.
- La torre de visión del modelo base se elimina, por lo que no procesa imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Steerix-org/robo-jev-2b
- Adaptador LoRA: https://huggingface.co/Steerix-org/robo-jev-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- API Decisions de OpenRouter: https://openrouter.ai/models?output_modalities=decisions
- Benchmark robo-jev: https://robo-jev.dev
