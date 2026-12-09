# saltoangel/falco-swift

## Resumen

Falco-swift (identificado internamente como `support_v3`) es un modelo de clasificación de texto en castellano desarrollado por saltoangel (Salto Angel Tech) como parte del ecosistema Falco. Se trata de un ajuste fino de `microsoft/mdeberta-v3-base` con una cabeza de clasificación que responde a un conjunto fijo de cinco preguntas sobre mensajes de atención al cliente, devolviendo probabilidades calibradas para cada opción. El modelo no genera texto libre: actúa como un clasificador multi-tarea estructurado.

La relevancia del modelo reside en su función como "student model" (modelo alumno) dentro de un pipeline de destilación: fue entrenado sobre conversaciones sintéticas etiquetadas por un LLM profesor. Es el modelo semilla de la plantilla `support` de Falco, pensado para demos y desarrollo, no para producción sin validación previa. Con un tamaño de repositorio de 1,1 GB y licencia MIT, está orientado a integrarse en flujos de triaje y enrutamiento de tickets de soporte.

El modelo clasifica cada mensaje según urgencia, petición de reembolso, categoría del problema, nivel de frustración y equipo destinatario. Su arquitectura es un transformer encoder (DeBERTa-v3 multilingüe) con una cabeza ligera, lo que permite inferencia rápida y económica en comparación con modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), fine-tune de `microsoft/mdeberta-v3-base` con cabeza de clasificación multi-tarea |
| Parametros totales | no disponible (el modelo base mdeberta-v3-base tiene ~278M; el total del fine-tune no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base soporta hasta 512 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es multilingüe; las preguntas y opciones están en castellano) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un transformer encoder de la familia DeBERTa-v3 con atención desenredada y embeddings de posición relativa, al que se le añade una cabeza ligera de clasificación que responde a cinco preguntas independientes sobre el mensaje del cliente. Cada pregunta tiene su propio conjunto de opciones: dos binarias (`urgente`, `pide_reembolso`), dos de elección múltiple (`categoria` con cinco opciones, `equipo` con cinco opciones) y una ordinal (`frustracion` con cinco niveles). El modelo devuelve probabilidades calibradas para cada opción.

El entrenamiento se realizó sobre conversaciones sintéticas etiquetadas por un LLM profesor (destilación), durante 12 épocas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador). La calibración se refleja en un ECE (Expected Calibration Error) de 0,0733, lo que indica que las probabilidades predichas son razonablemente fiables.

## Capacidades

- Clasificación de texto multi-tarea sobre mensajes de atención al cliente en castellano.
- Detección de urgencia o sensibilidad temporal (binaria: sí/no).
- Detección de petición de reembolso (binaria: sí/no).
- Categorización del problema principal en cinco áreas: facturación, problema técnico, cuenta y acceso, pregunta general, otro.
- Estimación del nivel de frustración del cliente en escala ordinal de cinco niveles: ninguna, baja, media, alta, extrema.
- Asignación del equipo destinatario entre cinco opciones: problemas de facturación, cobros y reembolsos, problemas técnicos con la aplicación, errores y cuentas, agente de recomendaciones y feedback.
- Salida con probabilidades calibradas por opción (ECE 0,0733), útil para umbrales y triaje automático.
- No soporta tool calling, generación de texto libre, agentes, visión ni audio.

## Casos de uso

- Triaje automático de tickets de soporte: el modelo clasifica cada mensaje entrante por categoría y equipo destinatario, permitiendo enrutar el ticket al departamento correcto sin intervención humana y reducir el tiempo de primera respuesta.
- Priorización por urgencia: la pregunta `urgente` permite marcar mensajes que requieren atención inmediata, integrándose en un sistema de colas con prioridad dinámica.
- Detección de solicitudes de reembolso: la señal `pide_reembolso` permite derivar automáticamente estos casos al equipo de cobros y reembolsos, agilizando el cumplimiento de plazos.
- Monitorización de satisfacción y escalado: la puntuación de `frustracion` permite detectar clientes con frustración alta o extrema y escalar a un agente humano o a un supervisor antes de que el caso empeore.
- Enrutamiento a agentes especializados: la pregunta `equipo` asigna el mensaje al agente o cola adecuada (facturación, técnico, cuentas, recomendaciones), optimizando la carga de trabajo del equipo de soporte.
- Análisis de tendencias y reporting: agregando las clasificaciones a lo largo del tiempo se pueden identificar áreas problemáticas recurrentes (por ejemplo, aumento de tickets de facturación) y alimentar dashboards de calidad.
- Filtrado previo en pipelines de agentes conversacionales: como clasificador rápido y ligero, puede actuar como primera etapa que decide si un mensaje requiere un modelo generativo más costoso o puede resolverse con respuestas predefinidas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 0,8 |
| ECE (Expected Calibration Error) | 0,0733 |
| Loss | 0,6504 |
| Epocas | 12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un clasificador de tarea específica y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de ~278M de parámetros con una cabeza ligera, la inferencia en fp32 requiere aproximadamente 1,1 GB de VRAM; en fp16, alrededor de 0,6 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no datos confirmados para este fine-tune.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Para despliegues de alto throughput, una T4 o A10 es adecuada.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (nativo), vLLM no aplica (no es generativo), TGI no aplica; puede servirse con FastAPI o un servidor de inferencia ligero. El ecosistema Falco proporciona su propio mecanismo de despliegue (`falco models pull` y `docker compose up`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de pocos milisegundos por muestra en GPU y throughput alto en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saltoangel/falco-swift | ~278M (base) | no disponible | Clasificación multi-tarea de soporte | MIT | Hugging Face |
| microsoft/mdeberta-v3-base | ~278M | 512 tokens | Modelo base multilingüe (encoder) | MIT | Hugging Face |
| Modelos de clasificación de tickets genéricos | no disponible | no disponible | Clasificación de texto | variable | variable |

No se dispone de información sobre modelos comparables específicos de clasificación de tickets de soporte en castellano con los que realizar una comparativa cuantitativa. La comparación más directa es con su modelo base, del que hereda la arquitectura y al que añade la cabeza de clasificación específica.

## Limitaciones y advertencias

- Entrenado sobre conversaciones sintéticas etiquetadas por un LLM profesor: puede no generalizar bien a datos reales de clientes con distribuciones distintas. El propio autor recomienda validarlo con datos propios antes de confiar en él.
- Es un modelo semilla para demos y desarrollo, no un modelo listo para producción sin evaluación adicional.
- Accuracy de 0,8 implica que aproximadamente una de cada cinco clasificaciones es incorrecta; en producción conviene usar umbrales de confianza y revisión humana para casos ambiguos.
- No es un modelo generativo: no responde preguntas ni mantiene conversaciones; solo clasifica según un conjunto fijo de cinco preguntas.
- Idiomas soportados no confirmados: aunque el modelo base es multilingüe, las preguntas y opciones están en castellano, por lo que su rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no confirmada para este fine-tune; el modelo base soporta 512 tokens, por lo que mensajes muy largos podrían truncarse.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con datos sintéticos, puede heredar sesgos del LLM profesor.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza si la calibración se degrada en dominios fuera de distribución.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saltoangel/falco-swift
- Repositorio Falco: https://github.com/Salto-Angel-Tech/falco
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
