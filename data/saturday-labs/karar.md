# saturday-labs/karar

## Resumen

karar es un modelo de clasificación de texto en turco desarrollado por saturday-labs, especializado en la toma de decisiones sobre mensajes de clientes bancarios. A partir de un mensaje, devuelve de forma conjunta la unidad de negocio implicada (20 categorías), la intención del cliente (376 operaciones), y respuestas probabilísticas a preguntas operativas como si se requiere una herramienta o API, si hace falta consentimiento explícito, si se necesita autenticación reforzada, si existe riesgo alto o si el caso debe derivarse a un humano. Cada decisión se acompaña de una probabilidad calibrada, lo que permite fijar umbrales de automatización.

El modelo se construye sobre ytu-ce-cosmos/modernbert-tr-base, un codificador ModernBERT adaptado al turco, y añade una cabeza de decisión. Con aproximadamente 169 millones de parámetros, está pensado para inferencia en una sola pasada, sin generación de texto libre, lo que elimina el riesgo de alucinación y el coste de analizar salidas no estructuradas. Los pesos son abiertos y la licencia es Apache 2.0, de modo que puede desplegarse en infraestructura propia sin que los mensajes de los clientes salgan del entorno de la entidad.

Su relevancia actual radica en que ofrece una alternativa determinista y auditable a los modelos generativos en tareas de triaje bancario. El autor publica comparativas frente a Jev, una API comercial cerrada, con ventajas significativas en quejas reales de clientes y en preguntas trampa difíciles, y un rendimiento equivalente en conjuntos bancarios genéricos. El modelo está orientado exclusivamente al turco y al dominio bancario; no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ModernBERT (base ytu-ce-cosmos/modernbert-tr-base) con cabeza de decisión multiconsulta |
| Parametros totales | ~169 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantización no documentada) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de un codificador transformer bidireccional de la familia ModernBERT, concretamente el checkpoint turco ytu-ce-cosmos/modernbert-tr-base, y le superpone una cabeza de decisión que resuelve varias preguntas en una sola pasada. Las preguntas se proporcionan en tiempo de ejecución: el usuario define las opciones de una pregunta de elección (por ejemplo, la intención) y las preguntas de sí/no (herramienta, consentimiento, autenticación, riesgo, derivación a humano), de modo que no es necesario reentrenar para adaptar el esquema. La salida incluye la opción elegida y la distribución de probabilidades.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron fases de ajuste fino supervisado, RLHF o DPO. Sí indica que el modelo está optimizado para el dominio bancario turco y que se evaluó con conjuntos propios: quejas reales de clientes, preguntas trampa difíciles, un conjunto bancario y Banking77. La innovación principal es el enfoque de decisión calibrada sin generación de texto: una sola pasada de codificación produce todas las decisiones con sus probabilidades, lo que facilita la auditoría y el establecimiento de umbrales.

## Capacidades

- Clasificación de la unidad de negocio en 20 categorías bancarias (cuenta, transferencias, FAST, transferencias internacionales y divisas, tarjetas de crédito, seguridad de tarjetas, préstamos, inversión, divisas y metales preciosos, seguros y planes de pensiones, facturas, impuestos y pagos públicos, open banking, cheques/pagarés/POS, banca digital y seguridad, soporte y reclamaciones, entre otras).
- Clasificación de la intención del cliente entre 376 operaciones (por ejemplo, disputa de un cargo con tarjeta, denuncia de fraude, EFT, cierre de cuenta, solicitud de préstamo, orden de pago automático).
- Respuestas probabilísticas a preguntas operativas configurables: necesidad de herramienta o API, consentimiento explícito, autenticación reforzada, riesgo alto y derivación a un humano.
- Definición de opciones y preguntas de sí/no en tiempo de ejecución, sin reentrenamiento.
- Salida con probabilidades calibradas por decisión, apta para umbrales de automatización.
- Sin generación de texto libre: no hay riesgo de alucinación en la salida ni necesidad de analizar texto no estructurado.
- Capacidad multilingüe: no disponible (solo turco).
- Vision, audio, tool calling generativo o razonamiento multi-paso: no soportado; el modelo es un clasificador, no un agente.

## Casos de uso

- Enrutamiento automático de quejas y mensajes de clientes: el modelo asigna el mensaje a la unidad correcta entre 20 categorías y a la intención entre 376 operaciones, lo que permite dirigir el caso al equipo adecuado sin intervención manual.
- Capa de intención para chatbots y asistentes de voz: integrado como primer paso del pipeline, identifica qué quiere el cliente antes de que un componente generativo redacte la respuesta, reduciendo el espacio de acciones posibles.
- Triaje y priorización en centros de llamadas y sucursales: las probabilidades de riesgo alto y de derivación a humano permiten ordenar la cola de atención y marcar los casos urgentes.
- Marcado de fraude y solicitudes de riesgo: la probabilidad de riesgo alto y de autenticación reforzada sirve para activar políticas como la solicitud de OTP en operaciones sensibles.
- Activación de políticas de consentimiento y autenticación: con umbrales configurables, el modelo decide cuándo exigir consentimiento explícito o verificación de identidad antes de ejecutar un cambio de estado.
- Automatización con umbral de confianza: las operaciones con probabilidad alta se ejecutan automáticamente y las de baja confianza se derivan a un agente humano, con trazabilidad de la decisión y su probabilidad.
- Despliegue en infraestructura propia: al ser un modelo de ~169 M de parámetros con pesos abiertos, puede ejecutarse en servidores de la entidad y los mensajes de los clientes no salen del entorno.

## Benchmarks y rendimiento

Datos publicados en la model card (precisión en %, comparación con Jev, misma selección de opciones para todos los modelos):

| Conjunto | karar | Jev |
|---|---|---|
| Quejas reales de clientes | 85,0 | 63,1 |
| Preguntas trampa difíciles | 94,6 | 78,3 |
| Conjunto bancario | 90,3 | 85,7 |
| Conjunto bancario, esquema nuevo | 78,0 | 79,7 |
| Banking77 top-1 (924 ejemplos, 77 opciones) | 71,3 | 74,5 |
| Banking77 top-5 | 93,8 | 92,2 |
| Banking77 (100 ejemplos) | 73,0 | 76,0 |

El autor señala que las diferencias en quejas reales y preguntas trampa son significativas (p<0,001), mientras que en el conjunto bancario y en el esquema nuevo el rendimiento es equivalente (p>0,05). En conjuntos de aproximadamente 100 filas, el margen de error es de ±8-10 puntos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de propósito general, y el autor indica que en tareas generales (CLINC150, MASSIVE) Jev es claramente superior.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~169 M de parámetros en precisión completa (fp32) el peso ronda los 0,7 GB, por lo que en fp16 o bf16 cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; una RTX 3060, RTX 4060 o RTX 4090 es más que suficiente. Para lotes grandes, A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: el modelo no es una clase estándar de transformers; la model card proporciona inference.py con la clase KV2Agent, que requiere torch, transformers>=4.48, safetensors y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Al tratarse de una sola pasada de codificación sin generación, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karar | ~169 M | no disponible | Clasificador ModernBERT con decisiones calibradas, solo turco bancario | Apache 2.0 | Pesos abiertos en Hugging Face |
| Jev | no disponible | no disponible | API comercial cerrada de clasificación bancaria | Comercial | API de pago |
| ytu-ce-cosmos/modernbert-tr-base | no disponible | no disponible | Codificador ModernBERT turco de propósito general | no disponible | Pesos abiertos en Hugging Face |

La comparación directa disponible es con Jev, que supera a karar en Banking77 top-1 (74,5 frente a 71,3) y en tareas generales, mientras que karar gana en quejas reales y preguntas trampa. Frente a su modelo base, karar añade la cabeza de decisión y el ajuste al dominio bancario, pero no se han publicado métricas del modelo base en estos conjuntos.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para turco y para el dominio bancario; su rendimiento en otros idiomas o dominios no está garantizado y el autor reconoce que en tareas generales es inferior a Jev.
- Aunque no genera texto libre y por tanto no alucina en la salida, las probabilidades pueden estar mal calibradas en distribuciones distintas a las de entrenamiento; es necesario validar los umbrales con datos propios.
- Los conjuntos de evaluación son pequeños (n≈100 en varios casos), con márgenes de error de ±8-10 puntos, por lo que las diferencias deben interpretarse con cautela.
- El modelo no es una clase estándar de transformers: requiere el código de inference.py del repositorio, lo que añade complejidad de integración y mantenimiento.
- En operaciones críticas (pagos, cierres de cuenta, cambios de límite) el autor recomienda no aplicar las decisiones sin aprobación humana y derivar las salidas de baja confianza a una persona.
- Riesgo de sesgos: no se documenta ninguna evaluación de sesgos por género, edad u origen; al entrenarse con mensajes bancarios reales podría heredar sesgos de ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantía ni soporte por parte del autor.
- No hay información sobre la longitud máxima de contexto soportada, lo que impide planificar mensajes muy largos sin pruebas previas.
- El repositorio tiene 0 descargas y 7 likes en el momento de la consulta, por lo que la comunidad de usuarios es aún muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturday-labs/karar
- Demo en Spaces: https://huggingface.co/spaces/melikegks/karar
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
