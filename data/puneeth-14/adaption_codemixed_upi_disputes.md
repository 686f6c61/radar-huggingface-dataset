# Puneeth-14/adaption_codemixed_upi_disputes

## Resumen

Qwen3-4B-UPI-Dispute-Assistant es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3-4B-Base, desarrollado por Puneeth-14 en el marco del Adaptive Intelligence Challenge de Adaption Labs. El modelo está especializado en la resolución de disputas de pagos UPI y códigos QR minoristas en la India, un dominio donde los usuarios plantean reclamaciones en inglés, hinglish, tenglish y tanglish (mezclas de inglés con hindi, telugu y tamil respectivamente). Su función principal es clasificar la intención de la disputa, extraer entidades como el identificador de transacción o el importe, y determinar el plazo de resolución aplicable según las políticas NPCI/RBI (T+1 para persona a persona, T+5 para persona a comercio).

La propuesta diferencial del modelo es la generación de una salida JSON determinista de seis claves que combina clasificación de idioma, intención, entidades extraídas, cronograma SLA, indicador de seguridad anti-phishing y una respuesta al cliente. Esto lo orienta a sistemas de triaje automatizado en atención al cliente fintech, donde la consistencia estructural de la salida es tan importante como la calidad del texto generado.

El modelo parte de la arquitectura Qwen3 de 4.000 millones de parámetros, un tamaño que permite despliegue en hardware de gama alta de consumo con cuantización. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 0,3 GB, lo que sugiere que contiene únicamente los adaptadores LoRA y no los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste mediante LoRA |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base); el repositorio contiene adaptadores LoRA de 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base Qwen3 admite cuantizaciones estandar de la comunidad, pero no se especifican en la model card) |
| Idiomas soportados | Ingles, hinglish (hindi-ingles), tenglish (telugu-ingles), tanglish (tamil-ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parámetros. Los hiperparámetros del adaptador son r=32, alpha=64 y dropout=0. El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 1e-5, planificador coseno y 5 evaluaciones intermedias, sobre una única GPU NVIDIA H100 de 80 GB.

El conjunto de datos partió de 1.000 filas semilla que se ampliaron a 19.890 filas mediante expansión de dominio y diversidad. La model card reporta una mejora del 80,4 % sobre la línea base, con pérdida de entrenamiento que descendió de 1,46 a 1,159 y pérdida de validación de 1,31 a 1,20. No se detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el proceso descrito es exclusivamente SFT (supervised fine-tuning) con LoRA.

La innovación técnica principal no reside en la arquitectura sino en el formato de salida: un esquema JSON determinista de seis claves (detected_language, intent, extracted_entities, sla_timeline, safety_flag y customer_reply) que fuerza al modelo a producir respuestas estructuradas y verificables, adecuadas para integración en pipelines de atención al cliente.

## Capacidades

- Clasificación de idioma y de mezcla de códigos en entradas que combinan inglés con hindi, telugu o tamil.
- Clasificación de intención de disputas de pago UPI y QR minoristas.
- Extracción de entidades: identificador de transacción, importe, UTR y otros campos relevantes.
- Determinación del plazo SLA aplicable según políticas NPCI/RBI (T+1 para P2P, T+5 para P2M).
- Evaluación de riesgo anti-phishing mediante el campo safety_flag.
- Generación de respuestas al cliente en formato de texto libre dentro del esquema JSON.
- Producción de salida estructurada determinista de seis claves, apta para consumo programático.
- Comprensión de entradas multilingües code-mixed, un caso poco cubierto por modelos generalistas.

## Casos de uso

- Triaje automatizado de reclamaciones UPI en centros de atención: el modelo recibe el mensaje del usuario en hinglish, tenglish o tanglish y devuelve intención, entidades y plazo SLA, lo que permite enrutar el caso al equipo correcto sin intervención humana inicial.
- Extracción de datos estructurados para sistemas de ticketing: la salida JSON de seis claves se puede insertar directamente en una base de datos o en un CRM, eliminando el parseo manual de mensajes informales.
- Detección temprana de phishing en reclamaciones: el campo safety_flag permite marcar conversaciones con indicios de fraude y derivarlas al helpline 1930 de ciberdelincuencia.
- Generación de respuestas iniciales al cliente: el campo customer_reply ofrece un borrador de respuesta con el plazo aplicable, que un agente humano puede revisar antes de enviar.
- Soporte multilingüe en fintech india: el modelo cubre cuatro combinaciones lingüísticas frecuentes en el mercado minorista indio, reduciendo la dependencia de traductores intermedios.
- Análisis de tendencias de disputas: al procesar lotes de reclamaciones, la clasificación de intención y las entidades extraídas permiten agregar métricas sobre tipos de disputa y plazos más frecuentes.
- Formación y educación del usuario: la respuesta generada puede explicar la diferencia entre plazos T+1 y T+5 según el tipo de transacción, con fines divulgativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas de entrenamiento:

| Metrica | Linea base | Tras ajuste |
|---|---|---|
| Perdida de entrenamiento | 1,46 | 1,159 |
| Perdida de validacion | 1,31 | 1,20 |
| Mejora reportada | — | +80,4 % |

## Requisitos de hardware

- El repositorio contiene solo adaptadores LoRA (0,3 GB); es necesario descargar el modelo base Qwen3-4B-Base para la inferencia.
- VRAM estimada para el modelo base en precisión completa (fp16): aproximadamente 8 GB, más el espacio de activaciones y caché KV.
- En cuantización de 4 bits, el modelo base puede ocupar alrededor de 2,5-3 GB de VRAM, lo que permite ejecución en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- Para entrenamiento o ajuste adicional se recomienda una GPU de 80 GB como la H100 empleada por el autor, aunque el ajuste LoRA con r=32 podría realizarse en GPUs de 24 GB con técnicas de ahorro de memoria.
- Opciones de despliegue: transformers con PEFT para cargar los adaptadores, vLLM y TGI para servir el modelo fusionado, llama.cpp u Ollama si se convierte a GGUF.
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Qwen3-4B-UPI-Dispute-Assistant | 4.000 M (base) + LoRA | No disponible | Disputas UPI code-mixed | Apache 2.0 |
| Qwen3-4B-Base | 4.000 M | No disponible | Proposito general | Apache 2.0 |
| Modelos fintech generalistas | No disponible | No disponible | Atencion al cliente financiero | Variable |

No se dispone de información sobre otros modelos especializados en disputas UPI code-mixed con los que comparar directamente. El modelo base Qwen3-4B-Base sirve como referencia de partida, pero no se han publicado comparaciones de rendimiento frente a alternativas en el dominio específico.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para triaje de soporte y educación; no sustituye asesoramiento legal ni la resolución oficial de disputas.
- La model card indica que para reportar fraude debe contactarse el helpline 1930 de ciberdelincuencia; el modelo no tramita denuncias.
- El entrenamiento se realizó sobre 19.890 filas, un volumen relativamente pequeño que puede limitar la generalización a casos atípicos o a variantes dialectales no cubiertas.
- No se especifica la longitud de contexto soportada, lo que impide garantizar el manejo de conversaciones multi-turno extensas.
- El esquema de salida es determinista, pero no se documenta el mecanismo de validación ni la tasa de conformidad del JSON en producción.
- Riesgo de alucinación en la extracción de entidades (identificadores de transacción o importes) si la entrada es ambigua o contiene errores tipográficos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de los plazos SLA generados.
- No se han publicado evaluaciones de sesgo; el dominio fintech indio puede presentar sesgos lingüísticos o regionales no documentados.
- El modelo no ha sido evaluado con benchmarks estandar, por lo que su calidad relativa frente a alternativas generalistas en tareas fuera del dominio es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Puneeth-14/adaption_codemixed_upi_disputes
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
