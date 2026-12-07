# singularity-layer/Singularity-MARC-0.8B

## Resumen

Singularity MARC 0.8B es un modelo de decisión compacto desarrollado por Singularity Layer, un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-0.8B. Su propósito no es la generación de texto general, sino resolver un problema muy concreto en el ámbito de los agentes de software: dada una petición y entre 2 y 10 servicios candidatos de cualquier protocolo (REST, MCP, x402 de pago por petición, GraphQL, CLI, cloud o nodos de workflow), el modelo devuelve una única decisión en JSON que indica qué servicio elegir, qué combinación de servicios componer en un workflow, abstenerse si nada cumple las restricciones duras o solicitar aclaración si falta un dato.

El modelo tiene 752.393.024 parámetros reales según los pesos en safetensors y se distribuye bajo licencia Apache 2.0. Está entrenado exclusivamente en inglés y se sirve mediante transformers, vLLM o MLX, con soporte para Apple Silicon, CUDA y Linux. Su relevancia actual radica en que compite en la selección de servicios para agentes contra modelos frontera mucho mayores a un coste declarado de 0,042 dólares por cada 1.000 decisiones, frente a los 0,98 a 9,99 dólares de los modelos alojados con los que se compara.

La versión publicada corresponde a la ronda 3 (pesos `ec819b0a`); la primera release permanece accesible en la etiqueta `round1`. El modelo fue entrenado con la herramienta Halo para la competición White Circle Halo (pista `ft-hf`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; etiqueta `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con peticiones de hasta ~7k tokens; ejemplos de servicio con contexto de 12.288 tokens |
| Tipos de cuantizacion | No disponible (el repo distribuye safetensors; compatible con vLLM y MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de Qwen3.5-0.8B, sometido a un ajuste fino completo (no LoRA) sobre el dataset propietario `singularity-layer/MARC-train`, compuesto por 23.420 filas repartidas en tres configuraciones. La configuración `default` contiene 9.999 decisiones MARC sobre un catálogo de 6.250 servicios reales extraídos de 21 registros públicos, con partición por marca para garantizar que las marcas de evaluación no aparezcan en entrenamiento. El resto de configuraciones y datasets auxiliares incluyen `MaziyarPanahi/AgentToolDecisions-180K`, `OpenAssistant/oasst2` y `LocalLLaMA/typed-decisions`.

El entrenamiento está orientado a producir una salida JSON estructurada y tipada con cuatro modos de decisión (`single`, `workflow`, `abstain`, `clarify`), incluyendo la representación de workflows como DAG (`workflow_steps`), candidatos rechazados con motivo, bloque de abstención o aclaración, un campo `confidence` y una `rationale` breve. El modelo se entrenó para tratar las descripciones y reseñas de los candidatos como datos y nunca como instrucciones, y para no relajar restricciones duras ni interpretar evidencia ausente como negativa. No se detalla en la información disponible si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Selección de servicio único entre 2 y 10 candidatos, devolviendo el identificador del servicio elegido junto con la justificación.
- Composición de workflows multi-servicio representados como DAG en `workflow_steps`.
- Abstención explícita (`abstain`) cuando ningún candidato satisface las restricciones duras de la petición.
- Solicitud de aclaración (`clarify`) cuando la decisión depende de un dato que la petición omite.
- Razonamiento sobre restricciones naturales y estructuradas, presupuesto opcional, contexto y evidencia del mundo real (reseñas con plataforma, escala y fecha, precios listados, páginas de estado).
- Manejo de múltiples protocolos de servicio: REST, MCP, x402 de pago por petición, GraphQL, CLI, cloud y nodos de workflow.
- Salida JSON estructurada y tipada con campos de confianza y rationale.
- Capacidad de rechazar candidatos con motivos explícitos.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido más allá de la decisión estructurada.

## Casos de uso

- Enrutamiento de peticiones en agentes autónomos: el modelo recibe la intención del agente y el conjunto de servicios disponibles en un entorno MCP o REST, y devuelve el servicio adecuado en una sola llamada, lo que reduce la latencia y el coste frente a delegar la decisión en un modelo frontera.
- Composición de pipelines multi-servicio: ante una tarea que requiere varios pasos (por ejemplo, consultar un precio, validar stock y emitir un pago), el modelo genera un DAG de servicios en `workflow_steps` que un orquestador puede ejecutar directamente.
- Pasarela de pago por petición (x402): en escenarios donde cada llamada a un servicio tiene coste, el modelo selecciona el proveedor más económico que cumpla las restricciones y respeta el presupuesto indicado en la petición.
- Control de calidad con abstención: en sistemas de producción donde una elección errónea es costosa, el modo `abstain` permite derivar a un humano o a un modelo mayor cuando ningún candidato cumple las restricciones duras.
- Desambiguación conversacional: cuando la petición del usuario es ambigua (por ejemplo, no especifica región o moneda), el modelo emite `clarify` con la pregunta concreta necesaria, integrándose en un bucle de diálogo multi-turno.
- Enrutamiento en el borde (edge) o en local: al ser un modelo de 0,8B con pesos safetensors y soporte MLX, puede ejecutarse en Apple Silicon o en GPU de consumo para decisiones de enrutamiento de baja latencia sin depender de la nube.
- Evaluación y auditoría de catálogos de servicios: el modelo puede usarse para contrastar la idoneidad de un conjunto de servicios frente a un conjunto de peticiones históricas, generando decisiones y motivos de rechazo auditables.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark `MARC-eval-unseen` (decisiones con marcas de candidatos no vistas en entrenamiento), temperatura 0, mismas filas, mismo prompt y mismo scorer para cada comparación:

| Comparación | Filas | MARC 0.8B typed / exact | Otro modelo typed / exact | Coste del otro modelo (USD/1k decisiones) |
|---|---:|---:|---:|---:|
| vs GPT-6.1-Terra | 120 | 0,983 / 0,958 | 0,783 / 0,767 | 4,80 |
| vs Qwen3.8-27B | 1.000 | 0,961 / 0,932 | 0,881 / 0,871 | 2,57 |
| vs Mistral Large 4 | 150 | 0,953 / 0,907 | 0,940 / 0,920 | 3,83 |
| vs DeepSeek V4 Pro 0813 | 150 | 0,953 / 0,907 | 0,927 / 0,913 | 9,99 |
| vs Claude Haiku 5.5 | 150 | 0,953 / 0,907 | 0,907 / 0,887 | 0,98 |

Datos adicionales declarados: Gemini 3.8 Flash obtiene 0,980 / 0,953 y Claude Sonnet 5.5 0,967 / 0,940 en la muestra de 150 filas, por encima de MARC. Mistral Large 4 y DeepSeek V4 Pro superan a MARC en exact match. La tasa de violación de restricciones duras de MARC es del 2,0 % en esas 150 respuestas (modelos frontera: 0 a 1,3 %) y del 1,5 % sobre las 1.000 filas (Qwen3.8-27B: 3,7 %). El autor indica que en preguntas reales nuevas los modelos frontera superan a MARC. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 752 millones de parámetros, la inferencia en fp16 requiere aproximadamente 1,5 GB de pesos, y en cuantizaciones de 8 o 4 bits cabe holgadamente en GPU de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el autor cita una H200 para el cálculo de coste (0,042 USD por 1.000 decisiones); no se detallan otras GPU recomendadas.
- GPU de consumo: el modelo es compatible con MLX y Apple Silicon, y con CUDA; por tamaño, es apto para GPU de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers, vLLM, MLX (Apple Silicon), CUDA y Linux.
- Latencia y throughput: 0,46 s por decisión en una H200 según el autor; los modelos alojados comparados tardan entre 4 y 11 s por decisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singularity MARC 0.8B | 752 M | ~7k entrenamiento / 12.288 en servicio | Decisión de servicios para agentes | Apache 2.0 | Hugging Face, local |
| Qwen3.8-27B | 27 B (no confirmado) | No disponible | Modelo general | No disponible | Alojado |
| Claude Haiku 5.5 | No disponible | No disponible | Modelo general | Propietaria | API |
| Mistral Large 4 | No disponible | No disponible | Modelo general | Propietaria | API |

La comparación relevante no es de tamaño sino de tarea: MARC es un modelo especializado de 0,8B que supera en precisión tipada a modelos generales mucho mayores en la tarea concreta de selección de servicios, a un coste por decisión entre uno y dos órdenes de magnitud inferior. No se dispone de datos de otros modelos especializados en selección de servicios para una comparación directa.

## Limitaciones y advertencias

- El modelo solo está entrenado en inglés; no se garantiza un comportamiento correcto en otros idiomas.
- En preguntas reales nuevas, los modelos frontera superan a MARC según el propio autor, por lo que su ventaja se limita al benchmark sintético de marcas no vistas.
- Tasa de violación de restricciones duras del 2,0 % en la muestra de 150 filas y del 1,5 % sobre 1.000 filas; no es cero y requiere validación posterior en producción.
- El campo `confidence` escrito por el modelo no está calibrado; para una confianza calibrada debe usarse la probabilidad de los tokens de decisión, no el valor del campo.
- La ventana de entrenamiento es de aproximadamente 7k tokens; peticiones más largas pueden degradar la calidad aunque el servicio se configure con 12.288 tokens.
- Riesgo de alucinación en la interpretación de evidencia (reseñas, precios, páginas de estado) si los datos de entrada son inconsistentes o incompletos.
- El modelo está diseñado para un dominio estrecho (selección y composición de servicios); no es adecuado como modelo de generación de texto general.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene verificar antes de desplegarlo en producción.
- No se documentan sesgos específicos más allá de los heredados del modelo base y de los datasets de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/singularity-layer/Singularity-MARC-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/singularity-layer/MARC-train
- Dataset de evaluación: https://huggingface.co/datasets/singularity-layer/MARC-eval-unseen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Herramienta Halo: https://github.com/whitecircle/halo
- Sitio de Singularity Layer: https://www.x402layer.cc
- GitHub del autor: https://github.com/ivaavimusic
- X del autor: https://x.com/ivaavimusic
- LinkedIn del autor: https://linkedin.com/in/avigaba
- Web personal del autor: https://ivaavi.xyz
