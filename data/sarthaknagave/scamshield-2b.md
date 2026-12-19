# SarthaKNagave/ScamShield-2B

## Resumen

ScamShield-2B es un adaptador LoRA de 87 MB publicado por SarthaKNagave sobre el modelo base Qwen/Qwen3.5-2B, especializado en deteccion de fraudes y estafas en mensajes de texto, correo y guiones de llamadas telefonicas. El modelo clasifica cada mensaje con un veredicto (SCAM o SAFE), identifica una de diez familias de estafa (KYC/OTP, "digital arrest", ofertas de trabajo fraudulentas, loterias, apps de prestamos, aduanas, cripto, suplantacion familiar, phishing y soporte tecnico falso), enumera las senales de alarma y propone una accion segura. Soporta ocho idiomas: ingles, hindi, marathi, espanol, portugues, frances, indonesio y swahili.

Su relevancia radica en el enfoque de eficiencia: con solo 2.000 millones de parametros y cuantizacion de 8 bits, puede ejecutarse en un portatil con GPU de 4 GB, lo que lo hace viable para despliegues offline en contextos donde las victimas de fraude tienen acceso limitado a la nube. Segun la model card, en una evaluacion con 64 mensajes retenidos en 8 idiomas, la tasa de acierto global paso del 7,8 % en Qwen3.5-2B base al 79,7 % con el adaptador, con una tasa de falsos positivos del 0 % y una deteccion del 100 % de estafas.

El modelo fue construido integramente con la plataforma Adaption para el Adaptive Intelligence Challenge y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B base) con adaptador LoRA (r=32, alpha=64, dropout 0.05, proyecciones de atencion y MLP) |
| Parametros totales | ~2.000 millones (modelo base) + adaptador LoRA de 87 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (evaluado en 8-bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | en, hi, mr, es, pt, fr, id, sw |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere cargar el modelo base Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 con capacidad de vision-lenguaje (la model card indica que debe cargarse con `AutoModelForImageTextToText`). El adaptador se aplica sobre las proyecciones de atencion y MLP con rango 32, alpha 64 y dropout 0.05. El entrenamiento se realizo durante 4 epocas (84 pasos) con una tasa de aprendizaje maxima de 8e-5, reduciendo la perdida de validacion de 1,26 a 0,85.

Los datos de entrenamiento se generaron mediante la plataforma Adaption en dos versiones. La version v2 contiene 1.998 filas en 8 idiomas, con un 23 % de "hard negatives" (mensajes genuinos que parecen sospechosos, como alertas reales de OTP o avisos de entrega). La version publicada y limpia contiene 1.585 filas de entrenamiento y 83 de validacion tras eliminar 353 filas con explicaciones en idioma distinto al mensaje, 1 conflicto de veredicto/tipo y 2 duplicados, y anadir 26 ejemplos semilla escritos a mano. El modelo se entreno sobre las 1.998 filas originales, incluidas las 353 descartadas en la version limpia. La tasa de victoria comparativa paso de 55/45 en v1 a 77/23 en v2.

## Capacidades

- Clasificacion de mensajes con veredicto binario (SCAM / SAFE) y asignacion a una de diez familias de estafa mas la categoria `none`.
- Generacion de explicaciones con senales de alarma (RED FLAGS) y recomendaciones de accion (WHAT TO DO).
- Soporte multilingue en ocho idiomas: ingles, hindi, marathi, espanol, portugues, frances, indonesio y swahili.
- Formato de salida estructurado con claves VERDICT, TYPE, RED FLAGS y WHAT TO DO, parseable mediante la funcion `parse()` incluida en `scamshield_common.py`.
- Modo de generacion sin razonamiento (`enable_thinking=False` en la plantilla de chat).
- Capacidad de vision heredada del modelo base (cargado con la clase de vision-lenguaje), aunque la model card no detalla casos de uso visuales.
- Orientacion a seguridad: el prompt de sistema y los datos de entrenamiento incluyen reglas para no solicitar OTP, PIN ni contrasenas y para no enviar enlaces a las victimas.

## Casos de uso

- Filtrado de SMS y mensajes de WhatsApp en aplicaciones de mensajeria: el modelo clasifica cada mensaje entrante en menos de un segundo en GPU de 4 GB y devuelve un veredicto parseable que la app puede mostrar como aviso al usuario antes de que interactue con el remitente.
- Deteccion de llamadas de "digital arrest" y suplantacion de autoridades: el modelo reconoce guiones de llamada que simulan ordenes judiciales o policiales, una estafa especialmente extendida en India, y sugiere contactar con el 1930 o cybercrime.gov.in.
- Proteccion de usuarios mayores en banca movil: integrado como paso previo al envio de transferencias, el modelo analiza mensajes recientes del beneficiario y alerta si detecta patrones de suplantacion familiar o solicitudes urgentes de dinero.
- Moderacion en plataformas de comercio y marketplace: clasificacion automatica de mensajes entre compradores y vendedores para detectar intentos de phishing, falsos avisos de aduanas o solicitudes de pago fuera de la plataforma.
- Analisis offline en dispositivos de bajo recursos: al caber en 4 GB de VRAM en 8 bits, puede desplegarse en portatiles o equipos de organizaciones sin acceso a la nube, relevante para ONG y organismos de proteccion al consumidor en paises con conectividad limitada.
- Generacion de informes de fraude para equipos de soporte: la salida estructurada (veredicto, tipo, senales de alarma, accion recomendada) puede volcarse a un sistema de ticketing para que agentes humanos revisen casos marcados como SCAM.
- Educacion y concienciacion ciudadana: el modelo puede usarse en talleres o simuladores que muestran a los usuarios por que un mensaje concreto es fraudulento, con explicaciones en su propio idioma.

## Benchmarks y rendimiento

Evaluacion sobre 64 mensajes retenidos en 8 idiomas, con pesos en 8 bits:

| Metrica | Qwen3.5-2B (base) | ScamShield-2B |
|---|---|---|
| Tasa de acierto global | 7,8 % | 79,7 % |
| Respuesta en el idioma del usuario | 20 % | 95 % |
| Precision en tipo de estafa | 58 % | 83 % |
| Falsos positivos | 8 % | 0 % |
| Deteccion de estafas | no disponible | 100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2-3 GB en cuantizacion de 8 bits para el modelo base de 2B mas el adaptador LoRA de 87 MB. La model card indica que la evaluacion se ejecuto en una GPU de portatil de 4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). En GPU de datacenter (A100, H100) el modelo es sobredimensionado para la tarea.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores en 8 bits.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un adaptador PEFT sobre Qwen3.5-2B podria exportarse a GGUF fusionando el adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamShield-2B | ~2B + LoRA 87 MB | no disponible | Deteccion de estafas multilingue (8 idiomas) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-2B | ~2B | no disponible | Modelo generalista base | Apache 2.0 | Hugging Face |
| no disponible | - | - | - | - | - |

No se han identificado en la informacion disponible modelos comparables especificamente entrenados para deteccion de estafas multilingue con este tamano. El unico punto de comparacion documentado es el modelo base Qwen3.5-2B, frente al que ScamShield-2B mejora la tasa de acierto del 7,8 % al 79,7 % en la tarea.

## Limitaciones y advertencias

- La model card advierte explicitamente que ScamShield es una ayuda de seguridad, no una garantia; los usuarios deben verificar siempre por canales oficiales.
- La evaluacion se realizo sobre solo 64 mensajes retenidos, una muestra pequena que limita la confianza estadistica de las metricas reportadas.
- El modelo se entreno con 1.998 filas generadas sinteticamente mediante Adaption; la distribucion real de mensajes fraudulentos puede diferir y provocar falsos negativos en variantes no vistas.
- El adaptador se entreno sobre las 353 filas descartadas en la version limpia del dataset por desajuste de idioma, lo que puede introducir sesgos linguisticos no documentados.
- La orientacion geografica es claramente india (referencias al 1930 y cybercrime.gov.in), por lo que las recomendaciones de accion no son directamente aplicables en otros paises.
- Riesgo de alucinacion en las explicaciones (RED FLAGS): el modelo puede inventar senales de alarma plausibles pero incorrectas.
- No se documentan sesgos conocidos especificos ni evaluaciones de robustez frente a mensajes adversariales.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia ni soporte.
- El modelo requiere cargar el base con `AutoModelForImageTextToText`; usar otra clase puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SarthaKNagave/ScamShield-2B
- Dataset: https://huggingface.co/datasets/SarthaKNagave/ScamShield-2B-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
