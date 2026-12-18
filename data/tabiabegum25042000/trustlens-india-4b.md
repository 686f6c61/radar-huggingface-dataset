# tabiabegum25042000/trustlens-india-4b

## Resumen

TrustLens India 4B es un modelo de lenguaje de 4.000 millones de parámetros obtenido mediante ajuste fino (LoRA) de `Qwen/Qwen3.5-4B` con la plataforma Adaption AutoScientist. Su propósito es clasificar mensajes recibidos por usuarios en India (SMS, WhatsApp o correo electrónico) y devolver un veredicto estructurado en JSON que indica si el mensaje es una estafa, la categoría concreta del fraude, las frases exactas que actúan como señales de alarma, una explicación en lenguaje llano y recomendaciones de actuación.

El modelo aborda un problema con cifras oficiales: según datos del Ministerio del Interior de India citados en la model card, en 2025 se perdieron 22.495 crore de rupias por fraude cibernético en más de 24 lakh de denuncias. La propuesta es un modelo pequeño, con pesos abiertos y licencia Apache 2.0, pensado para ejecutarse en servidores propios de bancos, operadores de telecomunicaciones o aplicaciones de mensajería, evitando enviar mensajes privados (que pueden contener OTP o datos bancarios) a servicios en la nube de terceros.

La relevancia actual radica en su enfoque de salida estructurada y su especialización en patrones de estafa indios (falso empleo, KYC, mensajería, "arresto digital", lotería, devolución de impuestos, multas electrónicas, facturas de electricidad), frente a chatbots generales que responden en texto libre y no son viables económicamente para filtrar millones de mensajes al día.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B, ajuste fino con LoRA) |
| Parámetros totales | 4B (según nombre del modelo y model card; recuento no verificado por Hugging Face) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y se ajusta mediante LoRA con la herramienta AutoScientist de Adaption. No se detalla en la información disponible la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención) ni el proceso de entrenamiento completo (número de pasos, hiperparámetros, si hubo RLHF o DPO).

El conjunto de entrenamiento se generó con "Invent a Dataset" de Adaption: 2.000 filas de instrucciones en las que cada entrada es un mensaje y la salida es un veredicto JSON. La distribución es 50% estafas y 50% mensajes genuinos que se parecen a estafas (mensajes reales de reclutadores, alertas bancarias, avisos de mensajería, notificaciones de policía/TRAI, cashback, impuestos, multas y facturas de electricidad), con el objetivo de que el modelo aprenda a distinguir un fraude de un mensaje legítimo similar. Adaption asignó al dataset una puntuación de calidad de 7,6 (grado B) y una puntuación de diversidad de 0,22.

Las instrucciones de generación exigían que las frases señaladas como red flags se copiaran literalmente del mensaje, que no se incluyeran números de teléfono reales ni URL funcionales, y que las recomendaciones nunca indicaran al usuario hacer clic en un enlace ni llamar a un número presente en el mensaje.

## Capacidades

- Clasificación de mensajes como estafa o legítimos, con ocho categorías de fraude: `fake_job`, `kyc_bank`, `courier`, `digital_arrest`, `lottery_prize`, `tax_refund`, `echallan`, `electricity_bill`, más la categoría `legit`.
- Salida estructurada en JSON con los campos `verdict`, `category`, `red_flags`, `explanation` y `advice`.
- Extracción literal de las frases del mensaje que constituyen señales de alarma.
- Generación de explicaciones en lenguaje llano sobre por qué un mensaje es sospechoso.
- Recomendaciones de actuación concretas (por ejemplo, no pagar tasas de registro, denunciar en cybercrime.gov.in o llamar al 1930).
- Procesamiento de texto de un único mensaje como entrada.
- Detección basada en el contenido del mensaje, no en la reputación del remitente, lo que permite detectar estafas enviadas desde números nuevos.
- Capacidad de operar sobre mensajes de WhatsApp (extremo a extremo cifrados) cuando el usuario los reenvía al modelo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Filtrado de SMS en aplicaciones de mensajería: el modelo puede etiquetar automáticamente los SMS entrantes como estafa o legítimos antes de que el usuario los vea, con una salida JSON que la aplicación puede interpretar directamente sin parsear texto libre.
- Protección en banca y UPI: un banco o una aplicación de pagos puede integrar el modelo en su servidor para analizar mensajes reenviados por el cliente y mostrar una advertencia con la categoría del fraude y los pasos a seguir, sin enviar datos bancarios a la nube.
- Moderación en operadores de telecomunicaciones: el modelo puede complementar los filtros de reputación del remitente analizando el contenido de mensajes que superan esos filtros, detectando estafas desde números nuevos o enlaces nuevos.
- Asistente de reenvío en WhatsApp: un número de WhatsApp al que el usuario reenvía mensajes sospechosos y recibe de vuelta el veredicto JSON con explicación y recomendaciones, aprovechando que el modelo lee el contenido y no depende de la identidad del remitente.
- Educación y concienciación ciudadana: organizaciones no gubernamentales o programas de alfabetización digital pueden desplegar el modelo para explicar a los usuarios, en lenguaje llano, qué frases de un mensaje son señales de estafa y qué hacer al respecto.
- Análisis forense de denuncias: equipos de respuesta a incidentes pueden procesar lotes de mensajes reportados por víctimas para clasificarlos por categoría de fraude y extraer las frases red flag, facilitando la elaboración de informes y la detección de patrones.
- Integración en aplicaciones de correo: filtrado de correos sospechosos en clientes de correo que ejecuten el modelo en local o en servidor propio, con salida estructurada para acciones automáticas como mover a carpeta de spam o mostrar avisos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la precisión medida en esta tarea se publica y es reproducible, y enlaza cuadernos de evaluación en el repositorio de GitHub (`notebooks/`), pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 9,1 GB, pero la model card no detalla el formato de los pesos ni las cuantizaciones disponibles; no se debe inferir el tamaño de los pesos a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores en la información proporcionada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La model card incluye una comparación cualitativa frente a "chatbots generales" (ejecución en la nube del proveedor frente a on-premise; coste por mensaje de API frente a casi cero una vez alojado; salida en texto libre frente a JSON fijo; sin entrenamiento específico en patrones indios frente a entrenamiento específico; precisión no publicada frente a publicada y reproducible), pero no ofrece números ni nombres de modelos concretos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TrustLens India 4B | 4B (no verificado) | No disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recuento de parámetros de 4B procede del nombre del modelo y de la model card; Hugging Face indica que el recuento no está verificado. No se deben inferir el tamaño de los pesos ni los requisitos de VRAM a partir de él.
- El modelo solo está entrenado y etiquetado para inglés (`en`), aunque las estafas descritas son específicas de India; no se documenta soporte para hindi, tamil, telugu u otros idiomas indios.
- El conjunto de entrenamiento tiene 2.000 filas y una puntuación de diversidad de 0,22, lo que puede limitar la generalización a patrones de estafa no representados.
- Riesgo de alucinación en las explicaciones y en las frases red flag: aunque se pidió que las frases se copiaran literalmente del mensaje, no se documenta una validación automática de que la salida cumpla siempre el esquema JSON ni de que las frases extraídas aparezcan en la entrada.
- El modelo no sustituye a los filtros de telecomunicaciones existentes; la model card lo presenta como complemento a sistemas como el de Airtel, que se basan en comportamiento del remitente y listas negras.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a mensajes adversariales.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución específicas más allá de las de la propia licencia.
- Los canales de acceso para usuarios finales (número de WhatsApp, aplicación móvil, etiquetado automático de SMS, integración en banca o UPI) no están construidos según la propia model card; se describen como hoja de ruta.
- El modelo fue creado para el Adaptive Intelligence Challenge (Adaption × HackCulture) en diciembre de 2026; no se documenta un proceso de mantenimiento o actualización posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tabiabegum25042000/trustlens-india-4b
- Modelo en Kaggle: https://www.kaggle.com/models/tabiabegum/trustlens-india
- Dataset de entrenamiento en Hugging Face: https://huggingface.co/datasets/tabiabegum25042000/adaption-indian-msg-scam-detection
- Cuadernos de evaluación (baseline, merge/test/publish): https://github.com/tabiabegum/trustlens_repo/tree/HEAD/notebooks/
- Repositorio de código: https://github.com/tabiabegum/trustlens_repo
- Datos de entrenamiento (JSONL): https://github.com/tabiabegum/trustlens_repo/blob/HEAD/data/training_data.jsonl
- Prompt de generación del dataset: https://github.com/tabiabegum/trustlens_repo/blob/HEAD/data/invent_prompt.txt
- Caso de estudio de GSMA sobre la solución de detección de spam de Airtel: https://www.gsma.com/solutions-and-impact/technologies/security/scams/gsma_study/airtel-spam-detection-solution/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
