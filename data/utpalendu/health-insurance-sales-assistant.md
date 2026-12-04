# utpalendu/health-insurance-sales-assistant

## Resumen

Health Insurance Sales Assistant es un adaptador LoRA (entrenado con QLoRA) sobre el modelo ianagra/Llama-2-7b-ALLM-virtual-sales-assistant, que a su vez deriva de Llama 2 7B de Meta. Lo desarrolla el usuario de Hugging Face utpalendu y está diseñado para simular a "Alex", un ejecutivo de ventas de seguros de salud de la ficticia WellCover Insurance, centrado en descubrimiento de cliente, identificación de preferencias de cobertura y manejo de objeciones en conversaciones comerciales.

El modelo no es un modelo base completo, sino un adaptador PEFT de aproximadamente 0,2 GB que requiere cargar el modelo base de 7 mil millones de parámetros por separado. Su relevancia es acotada: se trata de un experimento de fine-tuning vertical para un dominio muy específico (venta de seguros de salud en inglés), con un dataset propietario no publicado y sin benchmarks ni evaluación cuantitativa reportada.

Arquitectura transformer decoder-only tipo Llama 2, contexto de entrenamiento limitado a 1024 tokens, licencia "other" heredada de Llama 2 y uso previsto exclusivamente en inglés. Es una pieza de interés para quien estudie personalización de asistentes conversacionales en dominios regulados, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA sobre modelo base |
| Parametros totales | 7 mil millones (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud máxima de secuencia en entrenamiento); el contexto nativo de Llama 2 es 4096, no verificado para este adaptador |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) para el modelo base; adaptador en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | other (heredada de Llama 2; requiere revisar los términos de la licencia Llama 2 para uso comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors vía Transformers |
| Framework | PEFT, Transformers, bitsandbytes, accelerate |
| Metodo de fine-tuning | QLoRA (r=16, alpha=32, dropout=0.05, lr=2e-4, 3 épocas, batch 1, grad accum 8) |
| Modelo base | ianagra/Llama-2-7b-ALLM-virtual-sales-assistant |
| Tamano del repositorio | 0,2 GB |
| Descargas | 28 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre Llama 2 7B, que a su vez fue previamente ajustado por ianagra como "ALLM virtual sales assistant". El entrenamiento se realizó con QLoRA: el modelo base se cuantiza a 4 bits en formato NF4 con doble cuantización, y solo se entrenan los pesos del adaptador. La configuración reportada incluye learning rate 2e-4, 3 épocas, batch size 1 con acumulación de gradiente de 8 y longitud máxima de secuencia de 1024 tokens, ejecutado en Google Colab con Transformers y PEFT.

Los datos de entrenamiento son conversaciones multi-turno de venta de seguros de salud en formato de mensajes de OpenAI (system, user, assistant), con objetivos de descubrimiento de cliente, identificación de preferencias, gestión de conversación y manejo de objeciones. El dataset es propietario y no se publica en el repositorio, por lo que no es posible auditar la composición, el volumen de tokens ni la calidad de las muestras. No se reporta RLHF, DPO ni ninguna innovación técnica adicional más allá del ajuste QLoRA estándar.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, orientada a diálogos de venta.
- Simulación de rol: interpreta a "Alex", ejecutivo de seguros de salud de WellCover Insurance, con personalidad y guion comercial.
- Descubrimiento de cliente y calificación de leads (identificación de necesidades y preferencias de cobertura).
- Manejo de objeciones comerciales en conversaciones de seguros.
- Comprensión de terminología básica de seguros de salud (por ejemplo, planes POS, flexibilidad de cobertura).
- Integración en pipelines de voz (el autor menciona plataformas como ElevenLabs) para agentes de venta por voz.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita.
- Capacidades multilingües: no disponibles (solo inglés).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes de venta de seguros: el adaptador permite arrancar un chatbot vertical de seguros de salud sin entrenar desde cero, cargando el base Llama 2 7B y el adaptador en un entorno con GPU modesta.
- Descubrimiento y calificación de leads: el modelo puede conducir conversaciones estructuradas para identificar tipo de plan actual, presupuesto y necesidades de cobertura, generando un resumen previo a la intervención de un agente humano.
- Entrenamiento de equipos comerciales: uso como simulado de cliente/agente para prácticas de objeciones y role-play, revisando las respuestas generadas por el equipo de ventas.
- Generación de guiones y respuestas de objeción: alimentar el modelo con un contexto de producto y obtener borradores de réplica comercial que luego un humano revisa y valida contra la documentación oficial del seguro.
- Atención al cliente de primer nivel en seguros: respuestas a preguntas frecuentes sobre coberturas y períodos de carencia, siempre con derivación a documentación oficial y a un asesor licenciado.
- Integración en agentes de voz: el adaptador puede conectarse a un TTS/STT (por ejemplo, ElevenLabs) para construir un agente telefónico de captación, con supervisión humana y divulgación de que se trata de una IA.
- Investigación sobre fine-tuning vertical: caso de estudio de QLoRA aplicado a un dominio regulado con dataset propietario, útil para comparar estrategias de personalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas del dominio (por ejemplo, tasa de resolución de objeciones o calidad de calificación de leads). Tampoco se reportan comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en 4-bit NF4: aproximadamente 4-5 GB para los pesos del base de 7B cuantizado, más overhead de activaciones y del adaptador; en la práctica, unos 6-8 GB para secuencias cortas.
- VRAM estimada en fp16: aproximadamente 14-16 GB para los pesos del base de 7B, más overhead; se recomienda al menos 16-24 GB para comodidad.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para fp16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o T4 16 GB para 4-bit; A100/H100 solo si se necesita throughput alto o batch grande.
- Cabe en GPU de consumo: sí, en 4-bit cabe en GPUs de 8 GB o más con secuencias cortas; en fp16 requiere 16 GB o más.
- Opciones de despliegue: Transformers + PEFT + bitsandbytes (ruta documentada por el autor); vLLM y TGI no están documentados para este adaptador, aunque podrían funcionar fusionando el adaptador en el base con `merge_and_unload`; llama.cpp/Ollama requerirían conversión a GGUF del modelo fusionado, no documentada.
- Latencia y throughput: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Health Insurance Sales Assistant (este) | 7B (adaptador LoRA) | 1024 en entrenamiento | Ventas de seguros de salud, inglés | other (Llama 2) | Hugging Face, 28 descargas |
| ianagra/Llama-2-7b-ALLM-virtual-sales-assistant (base) | 7B | no disponible | Asistente de ventas genérico | other (Llama 2) | Hugging Face |
| Llama 2 7B Chat (Meta) | 7B | 4096 | Asistente general conversacional | Llama 2 Community License | Hugging Face, ampliamente adoptado |
| Mistral 7B Instruct | 7B | 8192 (nativo) | Asistente general, multilingüe | Apache 2.0 | Hugging Face |

La comparativa de rendimiento cuantitativo no está disponible: no hay benchmarks publicados para este adaptador, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. Frente a Llama 2 7B Chat y Mistral 7B Instruct, este adaptador sacrifica generalidad y contexto a cambio de especialización vertical en ventas de seguros de salud en inglés.

## Limitaciones y advertencias

- El modelo puede generar información inexacta o incompleta sobre pólizas, primas, exclusiones, períodos de carencia y coberturas; no debe tratarse como fuente autoritativa.
- No debe garantizar aprobaciones de siniestros ni elegibilidad de seguros; cualquier afirmación comercial debe verificarse contra la documentación oficial del asegurador.
- No sustituye el asesoramiento profesional de seguros; el uso en producción exige supervisión humana y cumplimiento normativo.
- Riesgo de alucinación inherente a Llama 2 7B, agravado por el ajuste a un dominio regulado donde los errores tienen consecuencias legales.
- Sesgos: no se reportan evaluaciones de sesgo; el dataset propietario no es auditable, por lo que pueden existir sesgos en el tono comercial y en la representación de perfiles de cliente.
- Limitación de idioma: solo inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Limitación de contexto: entrenado con secuencias de 1024 tokens; conversaciones largas pueden degradar la coherencia aunque el base soporte 4096.
- Licencia "other" heredada de Llama 2: el uso comercial está sujeto a los términos de la Llama 2 Community License, que incluyen restricciones y obligaciones de atribución; revisar antes de desplegar.
- El dataset de entrenamiento no se publica, lo que impide reproducir el ajuste o auditar su calidad.
- El autor advierte sobre privacidad y consentimiento del cliente, divulgación de la participación de IA y prohibición de presionar al cliente; son requisitos éticos y, en muchos jurisdicciones, legales.
- El repositorio tiene muy poca tracción (28 descargas, 0 likes) y no hay evidencia de validación externa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/utpalendu/health-insurance-sales-assistant
- Modelo base: https://huggingface.co/ianagra/Llama-2-7b-ALLM-virtual-sales-assistant
- PEFT (framework del adaptador): https://github.com/huggingface/peft
- bitsandbytes (cuantización 4-bit): https://github.com/bitsandbytes-foundation/bitsandbytes
- Transformers: https://github.com/huggingface/transformers
- Llama 2 (modelo original de Meta): https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
